#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 12 - Season 3 Act II (Beats 145-160) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 3 Act II: The Cathedral Steps & The Dual-Chair Reckoning.
Resumes deterministically from the verified Chunk 11 Season 3 Act I checkpoint
(beat_count == 144) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_11.py if beat_count != 144 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 145-160) with monotonic ISO timestamps across twin grounded fronts
(New Orleans & Savannah), validates every beat with 0 errors and 0 warnings, plants 2 new
intricate conditional triggers while colliding active Season 3 triggers live (with zero
innocent Savannah or New Orleans mortals compelled), saves cumulative world_state.json
and beats.jsonl (160 beats), and exports FULL_SCREENPLAY.fountain (zero em-dashes),
benchmark_qa.jsonl (appending rich Beat 1->160 cross-season multi-hop & trigger QA items),
and chunk_13_handoff.md (clean Season 3 Act III handoff brief).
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


def _build_beats_145_to_148() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 145-148: Katarina honoring Helena's unwatched 30-minute walk to St. Louis
    Cathedral while taking Helena's Sworn Savannah Dual-Chair Proxy; five taut minutes beneath
    the Royal Street gaslamp with equally barred Henri Delacroix; Helena returning beside
    uncompelled New Orleans Third Co-Executor Dr. Camille Bouchard-Dupre holding Adeline's
    1919 bronze counter-seal; and locking the split-river charter before flying north to Savannah."""

    # =========================================================================
    # BEAT 145: Royal Street Balcony - The Unwatched Walk
    # =========================================================================
    move_145 = (
        "Advancing seven minutes as St. Louis Cathedral's sixth twilight stroke fades across wet "
        "French Quarter slate at Friday 6:02 PM CST (7:02 PM EST), I set my Beat 59 scarred left "
        "palm openly on the parlor writing desk beside Helena's sapphire brooch and tell Helena "
        "plainly that I will not tail her a single block toward the cathedral steps or lay one "
        "ear near her cousin's boundary. Offering instead to take her wet-ink Sworn Savannah "
        "Dual-Chair Proxy onto tonight's charter north so I can face Sebastian Rochefort inside "
        "River Street Exchange at 9:40 AM EST tomorrow, I ask Magistrate Beatrice Moreau and "
        "censured Celeste over the live wire to attest the proxy right now."
    )

    beat_145_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - EVENING (FRIDAY, DEC 18, 2026 - 6:02 PM CST / 7:02 PM EST)\n\n"
        "Rain-washed air curls through open French doors above the streetlamp where Henri Delacroix "
        "still waits beside his carriage. Helena signs two crisp lines across cream Georgia vellum "
        "with steady hand, pressing Clarisse Bouchard's dark 1790 brass seal into fresh wax beside "
        "Katarina's legal name. "
        + sc(
            "W",
            "object",
            "obj_helena_savannah_dual_chair_proxy",
            50,
            {
                "spatial_location": "katarina_leather_portfolio",
                "physical_condition": "wet_ink_sworn_eighth_peer_proxy_bearing_1790_brass_seal_and_geneva_wire_attestation",
                "ownership_possession": "executed_by_helena_bouchard_for_katarina_petrova_at_sat_940am_savannah_panel",
            },
            "Sovereign Eighth Peer Helena Bouchard executed a verified Sworn Savannah Dual-Chair Proxy authorizing Katarina Petrova to represent Savannah against Rochefort",
        )
        + "\n\nHELENA\n"
        "Sworn Eighth-Peer Proxy executed under my seal and verified on Geneva's wire, Katarina "
        "Petrova, zero aliases, zero side riders. Read my face before I pick up my umbrella, though. "
        "My cousin barred Henri Delacroix and she barred you. If I walk onto St. Louis Cathedral's "
        "steps tonight and spot your shadow behind a live oak, or discover you whispered one word "
        "into a verger's ear, we are finished as partners. Give me thirty honest minutes unwatched.\n\n"
        "BEATRICE (V.O.)\n"
        "Sworn Savannah Proxy logged and countersigned on Chatham County's permanent docket at "
        "seven-zero-four Eastern! Only do not walk into River Street Exchange expecting Sebastian "
        "Rochefort to sit alone at nine-forty tomorrow, Katarina. Raymond's bell captain just "
        "spotted Antwerp Maritime Exchange Chief Notary Pieter De Vries stepping into Riverview "
        "Suite carrying a locked diplomatic case with a fresh Zurich indemnity ribbon.\n\n"
        "CELESTE (V.O.)\n"
        "Pieter De Vries! Two hundred and sixty years of Bruges-Antwerp mercantile arrogance, "
        "obsessed with double-entry guild balance sheets and allergic to Alois Gruber's messy "
        "shortcuts. If Rochefort dragged De Vries across the Atlantic, they plan to bury Savannah "
        "under pure notarized Antwerp paper tomorrow morning.\n\n"
        "Gabriel buttons his dark wool collar beside the balcony rail, clicking his Beat 1 silver "
        "pocket watch closed with steady calm while watching Helena tuck Marcel's Beat 96 "
        "German-silver dividers cleanly into her coat. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "nola_st_louis_cathedral_steps",
                "emotional": "stunned_electric_family_discovery -> fierce_sovereign_independence",
                "social_relational": "trusting_katarina_with_savannah_proxy_while_claiming_unwatched_family_ground",
            },
            "Helena left Royal Street parlor strictly alone to meet Adeline Bouchard's living heir beneath St. Louis Cathedral's lantern",
        )
        + "\n\nGABRIEL\n"
        "Nobody follows you a single paving stone, Helena. Katarina stays right here in my sight "
        "until you walk back through that door. And keep your hand near your vervain tin; your "
        "cousin may be family, yet the French Quarter still belongs to Henri Delacroix after dark.\n\n"
        "HELENA\n"
        "Not tonight it does not; she told Delacroix to stay off her steps too. Hold Savannah's "
        "wire open, Beatrice. If I am not back across this rug by six-forty-five, then you have "
        "my permission to break every polite rule on Royal Street.\n\n"
        "Helena steps briskly out into the corridor, pulling the heavy mahogany door shut behind "
        "her without looking back. Down below the balcony, Henri Delacroix glances up from his "
        "gold watch, watching her solitary umbrella vanish toward Jackson Square before lifting "
        "his gaze squarely toward Katarina.\n\n"
        "GABRIEL\n"
        "Look down at the cobbles, Katarina. She barred Henri Delacroix from the cathedral too, "
        "and he is standing under our streetlamp with twenty-five empty minutes to kill. Want to "
        "stay up here watching the clock, or step down to the courtyard arch and see why a "
        "three-hundred-eighty-year-old Creole landlord looks nervous in his own rain?"
    )

    beat_145 = {
        "turn_metadata": {
            "beat_id": 145,
            "scene_title": "The Unwatched Walk",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-19T00:02:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 6:02 PM CST / 7:02 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from Beat 144 (2026-12-18T23:55:00Z -> 2026-12-19T00:02:00Z, Fri Dec 18 6:02 PM CST / 7:02 PM EST). 14h 38m remain to Sat Dec 19 9:40 AM EST Savannah Dual-Chair panel.",
            "why_cut_here": "Immediately answers Beat 144's twin-river cliffhanger with a costly trust test (Katarina hands Helena true unwatched autonomy while taking the Sworn Savannah Proxy), seeds Antwerp Chief Notary Pieter De Vries in Savannah, and pivots smoothly toward Delacroix waiting below.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena demands thirty genuinely unwatched minutes from Katarina while entrusting her with Savannah's Eighth-Peer Proxy; Beatrice and Celeste want Katarina briefed on Antwerp's second arrival before she boards.",
                    "what_if_they_fail": "Spying on Helena shatters their hard-won equality, while missing Savannah's 9:40 AM panel lets Rochefort and De Vries freeze Atlantic arbitration.",
                    "why_now": "Adeline Bouchard's living heir waits under St. Louis Cathedral's lantern for exactly thirty minutes, and the Savannah charter clock is already running.",
                },
                "value_charge_flip": "peer_trust: verbally_declared -> actively_tested_under_blind_separation",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (14h 38m to Sat Dec 19 9:40 AM EST); trg_s3_nola_1919_bouchard_probate_dock (30-min cathedral window live).",
                "someone_behaves_badly": "Helena lays down an unvarnished ultimatum before walking out, refusing to soften her warning that one covert shadow ends their partnership.",
            },
            "core_problem": "IS: Five centuries of predator instinct tell Katarina never to let an ally walk blind into an unknown heir's meeting; SHOULD: Authentic parity requires letting Helena stand alone on the cathedral steps while Katarina prepares to face Antwerp in Savannah.",
            "pressure_and_dilemma": "Honoring Helena's boundary leaves Katarina blind to what Adeline's heir says tonight, while breaking it destroys the very unmasked partnership she bled for in Seasons 1 and 2.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena walks alone to St. Louis Cathedral to meet Adeline Bouchard's living Third Co-Executor within the 30-minute lantern window.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "14h 38m remain to Sat Dec 19 9:40 AM EST Dual-Chair panel; Helena just signed a verified Sworn Savannah Proxy authorizing Katarina Petrova to sit in her chair.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Rochefort brought Antwerp Chief Notary Pieter De Vries and a Zurich indemnity ribbon into Savannah ahead of tomorrow's 9:40 AM Dual-Chair panel.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina holds her wet-ink Sworn Savannah Dual-Chair Proxy attested live by Beatrice Moreau",
                        "Pieter De Vries arrived in Savannah beside Sebastian Rochefort carrying a Zurich-ribboned case",
                    ],
                    "falsely_believes": ["Her New Orleans cousin might be swayed into a quick treaty tonight once she sees Clarisse's 1790 brass seal"],
                    "hides": ["Quiet electric pride stepping onto St. Louis Cathedral's steps as Savannah's sovereign Eighth Peer"],
                    "must_not_know": ["That Olivier Lemaire is already preparing a 1924 tax lien strike against her cousin's Garden District workshop"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Helena walked truly alone to St. Louis Cathedral while Katarina stayed openly inside the parlor",
                        "Henri Delacroix is also barred from the cathedral steps and stands below under the gaslamp",
                    ],
                    "falsely_believes": ["Delacroix is merely waiting out the clock to gauge their flight timing"],
                    "hides": ["Sharp alertness studying Delacroix's quiet unease beneath the rain"],
                    "must_not_know": ["What specific archival grievance Adeline Bouchard's heir holds against Savannah"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina Petrova is officially logged as Savannah's Sworn Eighth-Peer Proxy for 9:40 AM EST tomorrow",
                        "Antwerp Chief Notary Pieter De Vries just joined Rochefort inside Riverview Suite carrying a Zurich indemnity ribbon",
                    ],
                    "falsely_believes": ["Rochefort and De Vries only mean to argue procedural stay technicalities tomorrow morning"],
                    "hides": ["Dry satisfaction watching Raymond's uncompelled River Street network keep beating European couriers"],
                    "must_not_know": ["That Alois Gruber secretly indemnified Rochefort Maritime for 8 million Swiss francs inside that Zurich pouch"],
                },
                "npc_celeste": {
                    "knows": [
                        "Pieter De Vries is Antwerp's 260-year-old Chief Notary obsessed with Bruges-Antwerp mercantile guild balance sheets",
                        "Katarina holds Helena's attested proxy for tomorrow's Dual-Chair hearing",
                    ],
                    "falsely_believes": ["Her own 1919 Paris banking past has nothing to do with Orleans Parish 1919-B"],
                    "hides": ["Grudging respect watching Katarina actually obey Helena's unwatched boundary"],
                    "must_not_know": ["That Gruber and Delacroix already located a dormant 1919 tie-breaker clause tied to her censured seat"],
                },
            },
            "cause_and_effect": "Adeline's heir summons Helena alone while Rochefort's Tariff Stay demands Savannah representation in 14h 45m -> Because Katarina honors Helena's boundary and takes the attested Sworn Savannah Proxy -> Helena walks unwatched to St. Louis Cathedral while Katarina and Gabriel spot equally excluded Henri Delacroix waiting below.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Thank Katarina tearfully for trusting her and promise to text every minute.",
                    "original_chosen_reaction": "Execute the legal proxy crisply, draw a cold non-negotiable line against covert tailing, and step out into the rain with Marcel's dividers in her pocket.",
                    "new_light_reframe": "Proves Helena is a genuine sovereign peer protecting her own agency rather than a sidekick asking permission.",
                    "voice_fingerprint_check": "Direct, unsentimental Savannah art restorer speaking with newly honed Eighth-Peer command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of hypervigilant survival instinct itch fiercely to follow Helena's silhouette across Jackson Square, yet keeping both hands still on the desk proves how deeply Savannah changed her.",
                    "whole_life_pressure": "Must coordinate the 9:30 PM charter north to Savannah and study Pieter De Vries's mercantile profile before tomorrow's 9:40 AM EST Dual-Chair bell.",
                    "sensory_perceptions": {
                        "sight": "Fresh red wax hardening cleanly around Clarisse Bouchard's 1790 brass seal on her sworn Savannah proxy.",
                        "hearing": "Heavy mahogany corridor door clicking shut behind Helena's brisk boots.",
                        "touch_and_kinesthetics": "Warm vellum beneath her Beat 59 scarred left palm; Beat 119 left-rib scar quiet under dark wool.",
                        "smell": "Sealing wax, rain-wet cypress, and bitter chicory.",
                        "taste": "Clean humid twilight air.",
                    },
                    "triggered_memories": ["Standing on Beat 7's Forsyth rug realizing for the first time that Helena refused to be managed like a pawn."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_restraint",
                        "hidden_underlying_emotion": "sharp_protective_tension_balanced_against_genuine_pride_in_helena",
                    },
                    "needs": ["Keep her word not to spy on Helena", "Read Henri Delacroix's quiet unease beneath the streetlamp below"],
                    "intentions": "Await player move deciding whether to step down to the Royal Street courtyard to face Henri Delacroix during the thirty-minute wait.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Katarina keep her promise without reaching for a single covert shadow deepens his quiet trust from Beat 132.",
                    "whole_life_pressure": "His Season 1 Beat 23 Austrian customs bar hangs directly on tomorrow's 9:40 AM Savannah panel.",
                    "sensory_perceptions": {
                        "sight": "Henri Delacroix checking his gold pocket watch beneath the wet gaslamp across Royal Street.",
                        "hearing": "Beatrice's encrypted speaker humming low before clicking into standby.",
                        "touch_and_kinesthetics": "Cool silver lid of his Beat 1 pocket watch resting solid against his thumb.",
                        "smell": "Rain-soaked magnolia bark and river damp.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching Katarina wait calmly in Beat 133 while Helena won Maître Broussard purely on craft."],
                    "emotions": {
                        "surface_emotion": "calm_observant_parity",
                        "hidden_underlying_emotion": "keen_tactical_curiosity_about_why_delacroix_waits_outside_the_cathedral",
                    },
                    "needs": ["Hold Katarina's flank while Helena meets her cousin", "Gauge Delacroix's next Louisiana move before boarding north"],
                    "intentions": "Walk downstairs beside Katarina if she chooses to confront Henri Delacroix under the gaslamp.",
                    "internal_monologue": "Four centuries in New Orleans, and Henri Delacroix got told to wait on the sidewalk by a thirty-one-year-old Bouchard cousin. Let us go down and ask him how the rain tastes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tisane keeps her senses razor-bright as she steps across wet Jackson Square cobbles entirely under her own name.",
                    "whole_life_pressure": "Carrying Clarisse's 1790 brass seal and Marcel's dividers while meeting living family she never knew existed.",
                    "sensory_perceptions": {
                        "sight": "A tall, poised woman in a dark rain slicker waiting beneath St. Louis Cathedral's wrought-iron lantern.",
                        "hearing": "Soft jazz trumpet drifting far off across Decatur Street.",
                        "touch_and_kinesthetics": "Sapphire brooch warm against her collarbone beneath damp wool.",
                        "smell": "Wet limestone, candle smoke, and crushed lemon vervain.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Grandmother Bouchard warning her never to let outsiders appraise family wood in dim light."],
                    "emotions": {
                        "surface_emotion": "poised_sovereign_curiosity",
                        "hidden_underlying_emotion": "electric_hope_tempered_by_healthy_lowcountry_caution",
                    },
                    "needs": ["Meet Adeline Bouchard's living heir as an equal peer", "Learn what her cousin truly wants before Dec 26"],
                    "intentions": "Introduce herself plainly beneath the cathedral lantern without velvet or apology.",
                    "internal_monologue": "No Henri Delacroix, no Katarina, just two Bouchard women under a wet lantern. Let us find out who kept Adeline's key dry for a century.",
                    "offscreen_activity": "Helena walks completely unwatched onto St. Louis Cathedral's wet limestone steps and meets Adeline Bouchard's living heir, Dr. Camille Bouchard-Dupre, face to face beneath the lantern.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_145_script},
        "player_handoff": {
            "active_dilemma": "Helena has gone truly unwatched to St. Louis Cathedral while Henri Delacroix waits equally barred beneath your Royal Street gaslamp and Antwerp Chief Notary Pieter De Vries just joined Rochefort in Savannah.",
            "prompt": "With twenty-five minutes before Helena returns, do you step down to the Royal Street courtyard archway beside Gabriel to probe Henri Delacroix's quiet unease face to face?",
        },
    }

    # =========================================================================
    # BEAT 146: Royal Street Courtyard Arch - Two Exiles Under the Gaslamp
    # =========================================================================
    move_146 = (
        "Advancing twenty minutes to Friday 6:22 PM CST without drifting one yard toward Jackson "
        "Square, I walk calmly down the hotel stairs beside Gabriel into the rain-beaded Royal "
        "Street courtyard archway where Henri Delacroix waits beneath the gaslamp. Keeping my "
        "Beat 59 scarred left palm clearly outside my coat pocket, I ask Delacroix dryly how it "
        "feels to spend four centuries owning the French Quarter only to be barred from St. Louis "
        "Cathedral's steps by a thirty-one-year-old Bouchard cousin, and press him straight on "
        "what Olivier Lemaire is filing tonight while our backs are turned."
    )

    beat_146_script = (
        "EXT. ROYAL STREET HOTEL COURTYARD ARCHWAY - NEW ORLEANS - NIGHT (FRIDAY, DEC 18, 2026 - 6:22 PM CST)\n\n"
        "Rain drips steadily off black wrought-iron magnolia leaves onto warm brick. Henri "
        "Delacroix rests both gloved hands neatly over his silver cane head beside his black "
        "carriage, amusement curving polite and thin across his Creole features as Katarina and "
        "Gabriel pause cleanly beneath the dry brick arch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_henri_delacroix",
            25,
            {
                "location": "nola_royal_street_courtyard",
                "emotional": "sharp_recalculating_respect -> silk_edged_creole_irritation",
                "knowledge_gained": "katarina_honored_the_cathedral_boundary_and_accepted_helenas_savannah_proxy",
            },
            "Henri Delacroix met Katarina and Gabriel beneath the Royal Street gaslamp during their shared thirty-minute exile from St. Louis Cathedral",
        )
        + "\n\nDELACROIX\n"
        "Touché, Katarina Petrova. You actually stayed off Jackson Square instead of clinging to "
        "a wet iron fence listening to two mortal women talk. Five centuries, and Savannah really "
        "did housebreak half your reflexes. As for Adeline Bouchard's granddaughter barring me "
        "from cathedral stone, I find stubborn Creole pride rather refreshing. Her great-grandmother "
        "had the exact same temper in 1919.\n\n"
        "GABRIEL\n"
        "Funny how refreshed you look staring at your pocket watch every ninety seconds, Henri. "
        "You forwarded ten days of Vienna dispatches to her Garden District parlor hoping she "
        "would hand you the Third Co-Executor signature over tea, and instead she locked both "
        "of us on the sidewalk. Where did Olivier Lemaire run off to twenty minutes ago with "
        "that thick parish folio?\n\n"
        "Delacroix lifts his silver cane one crisp inch, tapping a raindrop cleanly off the iron "
        "arch as his dark eyes move evenly from Gabriel's Beat 59 scarred collar line to Katarina's "
        "composed profile.\n\n"
        "DELACROIX\n"
        "Olivier is merely catching up on neglected municipal bookkeeping, Monsieur Gabriel. "
        "You see, while Savannah spent the last century polishing gilt frames and winning "
        "Viennese applause, Adeline Bouchard's New Orleans line paid every quiet Gulf wharf "
        "stewardship assessment out of pocket, right down to an unpaid 1924 collateral tax "
        "schedule sitting on her historic Garden District ironwork studio. Civil-law notaries "
        "do adore clean tax ledgers before Christmas.\n\n"
        "GABRIEL\n"
        "There it is. You cannot compel a vervain-steeped Bouchard cousin and you cannot bully "
        "Maître Broussard's vault, so you are squeezing her workshop financially to force her "
        "off the Third Co-Executor line before December twenty-sixth. Same playbook Dietrich "
        "Hofmann tried on Marcel's cellar two weeks ago, Henri, and look how expensive that "
        "turned out for Vienna.\n\n"
        "DELACROIX\n"
        "Dietrich Hofmann worked for Austrian bankers who forgot how to read county deed books, "
        "Monsieur Gabriel. My colleague Sebastian Rochefort is sitting comfortably inside "
        "Savannah's River Street Hotel Riverview Suite right now with Antwerp's Chief Notary "
        "beside him. Fly north tonight under Helena's charming proxy if you wish, Katarina; "
        "just ask yourself whether Savannah can hold Antwerp at nine-forty tomorrow while "
        "New Orleans watches Clarisse's cousin learn what a century of forgotten bills actually "
        "costs. Look up the banquette, by the way. Your thirty minutes just ended early.\n\n"
        "Up the rain-glossed brick sidewalk, two matching dark umbrellas turn cleanly under "
        "the corner gaslamp: Helena Bouchard walking briskly beside a tall, composed thirty-one-"
        "year-old Creole woman carrying a small waxed mahogany case."
    )

    beat_146 = {
        "turn_metadata": {
            "beat_id": 146,
            "scene_title": "Two Exiles Under the Gaslamp",
            "location_id": "nola_royal_street_courtyard",
            "in_world_timestamp": "2026-12-19T00:22:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 6:22 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from Beat 145 (00:02Z -> 00:22Z, Fri Dec 18 6:22 PM CST). 14h 18m remain to Sat Dec 19 9:40 AM EST Savannah Dual-Chair panel.",
            "why_cut_here": "Pays off Katarina's disciplined restraint with a sharp verbal duel against Henri Delacroix, plants the grounded civil-law threat (the 1924 Garden District workshop tax/stewardship schedule Lemaire is preparing), echoes Season 2's Riverview Suite and Bay Street squeeze, and cuts right as Helena returns WITH Adeline's heir.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want to expose Delacroix's off-stage play during the cathedral wait; Delacroix wants to rattle Katarina's split-city confidence while concealing the full scale of his Antwerp-purchased tax trap.",
                    "what_if_they_fail": "Leaving New Orleans blind tomorrow hands Delacroix a quiet municipal stranglehold over Camille's workshop before Dec 26.",
                    "why_now": "Olivier Lemaire is actively drafting the Garden District accounting filing tonight while Helena finishes her cathedral walk.",
                },
                "value_charge_flip": "tactical_read: waiting_blind -> financial_pressure_point_exposed",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (8 days to Dec 26); trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (14h 18m to Sat 9:40 AM EST).",
                "someone_behaves_badly": "Henri Delacroix smoothly taunts Katarina about Savannah housebreaking her reflexes while casually revealing he is preparing to squeeze her living cousin's workshop taxes.",
            },
            "core_problem": "IS: Henri Delacroix cannot compel Camille Bouchard-Dupre, so he is weaponizing a century-old 1924 stewardship tax schedule on her Garden District ironwork studio; SHOULD: Katarina and Gabriel must read his trap without letting him divide Savannah from New Orleans.",
            "pressure_and_dilemma": "Protecting Camille's New Orleans workshop pulls their attention south right when Rochefort and De Vries are closing their Antwerp vice on Savannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena's 30-minute cathedral meeting ends early as she brings Adeline Bouchard's living heir straight toward Royal Street parlor.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "14h 18m remain to Savannah's Dual-Chair panel; Delacroix confirms Rochefort and De Vries hold Riverview Suite.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Delacroix links tomorrow's Savannah panel directly to whether Camille signs or steps aside in Louisiana.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "Katarina stayed honestly off Jackson Square during Helena's thirty-minute window",
                        "Olivier Lemaire is preparing the 1924 Garden District collateral tax accounting filing to squeeze Camille's workshop",
                        "Helena is returning early accompanied by Dr. Camille Bouchard-Dupre herself",
                    ],
                    "falsely_believes": ["Camille is only walking back to Royal Street to read Katarina a cold rejection in person"],
                    "hides": ["Genuine irritation that Camille chose to walk straight back to Helena's hotel instead of returning to her Garden District studio"],
                    "must_not_know": ["That uncompelled Lukas Steiner in Savannah will later trace Antwerp Maritime Receivership's purchase of that 1924 lien"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Delacroix's syndicate is targeting an unpaid 1924 stewardship tax schedule on Camille's Garden District ironwork studio",
                        "Helena just walked back into sight beside Adeline Bouchard's living heir",
                    ],
                    "falsely_believes": ["The 1924 tax issue is solely a routine local Orleans Parish municipal assessment rather than an Antwerp-purchased auction trigger"],
                    "hides": ["Quiet protective steadiness clocking every millimeter of Delacroix's posture"],
                    "must_not_know": ["That Antwerp Maritime Receivership bought the 1924 lien six months ago before Vienna even began"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel confront equally barred Henri Delacroix under the Royal Street gaslamp -> Because Delacroix hints at Lemaire's 1924 Garden District tax filing just as Helena returns early beside Adeline's heir -> Both sides realize Camille is an active, independent decision-maker entering the room.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henri_delacroix",
                    "obvious_cliche_reaction": "Growl menacingly about owning New Orleans and threaten to attack Gabriel in the street.",
                    "original_chosen_reaction": "Praise Katarina's restraint with urbane Creole irony, casually reveal his municipal tax pressure on Camille's studio like polite dinner talk, and nod calmly toward the two umbrellas turning the corner.",
                    "new_light_reframe": "Keeps Delacroix frighteningly grounded, patient, and institutionally lethal rather than melodramatic.",
                    "voice_fingerprint_check": "Silk-dry 380-year-old French Quarter patrician blending civil-law precision with faint aristocratic mockery.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing Delacroix's quiet annoyance beneath his Creole polish sharpens her analytical calm; she sees the exact fissure between Delacroix and Adeline's heir.",
                    "whole_life_pressure": "Three hours until the 9:30 PM Savannah charter; must win Camille's honest respect without a flicker of compulsion.",
                    "sensory_perceptions": {
                        "sight": "Two dark umbrellas moving briskly down rain-glossed brick toward the courtyard arch.",
                        "hearing": "Rain tapping steady across wrought-iron magnolia leaves and carriage leather.",
                        "touch_and_kinesthetics": "Cool damp brick at her back; scarred left palm steady outside her wool pocket.",
                        "smell": "Wet brick, carriage polish, and night-blooming jasmine.",
                        "taste": "Humid Gulf rain.",
                    },
                    "triggered_memories": ["Hearing Dietrich Hofmann threaten Marcel's Bay Street cellar insurance in Beat 94 using the exact same financial pincer."],
                    "emotions": {
                        "surface_emotion": "razor_poised_creole_calm",
                        "hidden_underlying_emotion": "electric_curiosity_meeting_adeline_bouchards_living_heir",
                    },
                    "needs": ["Welcome Helena and her cousin cleanly upstairs", "Keep zero compulsion anywhere near Camille"],
                    "intentions": "Await player move greeting Helena and Dr. Camille Bouchard-Dupre inside the Royal Street parlor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Delacroix deploy municipal tax liens reminds him cleanly of Hofmann's Savannah squeeze, steeling his resolve not to underestimate New Orleans paperwork.",
                    "whole_life_pressure": "Mentally auditing flight times to Savannah and how to protect Helena if she stays south.",
                    "sensory_perceptions": {
                        "sight": "Waxed mahogany case tucked firmly beneath the approaching cousin's arm.",
                        "hearing": "Delacroix's silver cane clicking once cleanly onto wet flagstone.",
                        "touch_and_kinesthetics": "Damp mist on his wool lapels; Beat 59 silver scar steady beneath linen.",
                        "smell": "Rainwater and faint cedarwood.",
                        "taste": "Clean wet air.",
                    },
                    "triggered_memories": ["Standing on Whitaker Street beside Margot Beauchamp watching Savannah merchants block Haus Bruckner's building lien."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_irony",
                        "hidden_underlying_emotion": "sharp_vigilance_over_delacroixs_1924_tax_mention",
                    },
                    "needs": ["Escort Helena and Camille cleanly past Delacroix into the parlor", "Hear Camille's real terms before flight boarding"],
                    "intentions": "Open the courtyard iron gate cleanly for Helena and her cousin while keeping Delacroix squarely outside.",
                    "internal_monologue": "Helena did not just survive St. Louis Cathedral; she walked Adeline's heir right past Henri Delacroix's carriage. Whatever sits inside that waxed mahogany case, tonight is about to get honest fast.",
                },
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Camille walk past his carriage without turning her head stings four centuries of Quarter deference, though his face shows only polite amusement.",
                    "whole_life_pressure": "Coordinating Lemaire's morning Garden District service and Rochefort's 9:40 AM Savannah Dual-Chair timing.",
                    "sensory_perceptions": {
                        "sight": "Camille's dark rain slicker passing cleanly beneath the gaslamp beside Helena.",
                        "hearing": "Katarina's calm footsteps turning back toward the hotel stairs.",
                        "touch_and_kinesthetics": "Cold silver cane grip smooth beneath kidskin leather.",
                        "smell": "Wet magnolia leaves and chicory steam.",
                        "taste": "Dry cognac lingering from five o'clock.",
                    },
                    "triggered_memories": ["Adeline Bouchard shutting her 1919 parlor shutters in his face without raising her voice."],
                    "emotions": {
                        "surface_emotion": "urbane_amused_patience",
                        "hidden_underlying_emotion": "cold_determination_to_force_camilles_hand_through_the_1924_lien",
                    },
                    "needs": ["Keep Olivier Lemaire on schedule for dawn service", "Wire Rochefort confirming Katarina flies north under Helena's proxy"],
                    "intentions": "Step back into his carriage and dispatch a brief coded note to River Street Hotel in Savannah.",
                    "internal_monologue": "Let the two cousins compare heirlooms upstairs. Tomorrow morning at nine-forty Antwerp tests Savannah's proxy, and by dawn Olivier drops 1924 straight onto Camille's ironwork bench.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_146_script},
        "player_handoff": {
            "active_dilemma": "Henri Delacroix just revealed he is targeting an unpaid 1924 stewardship tax schedule on Adeline's heir's Garden District studio, right as Helena returns early bringing her living Louisiana cousin straight to your parlor.",
            "prompt": "Upstairs inside the Royal Street parlor at 6:46 PM CST, how do you greet Adeline Bouchard's living heir face to face with zero velvet glamour and full unmasked honesty?",
        },
    }

    # =========================================================================
    # BEAT 147: Royal Street Parlor - Adeline's Heir Under the Lamp
    # =========================================================================
    move_147 = (
        "Advancing twenty-four minutes to Friday 6:46 PM CST inside our lamplit Royal Street "
        "hotel parlor as Helena introduces her newly discovered New Orleans cousin, I keep both "
        "hands openly visible beside the steaming vervain tray with zero eye-contact glamour "
        "anywhere near an innocent mortal citizen. Introducing myself cleanly under my true legal "
        "name, Katarina Petrova, I acknowledge without a single velvet excuse that I locked "
        "Clarisse Bouchard's 1919 trust without asking Adeline's branch, warn her straight about "
        "the 1924 Garden District workshop tax schedule Henri Delacroix just hinted at downstairs, "
        "and wait calmly to hear her unvarnished terms."
    )

    beat_147_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - NIGHT (FRIDAY, DEC 18, 2026 - 6:46 PM CST)\n\n"
        "Warm lamplight catches water beads on a dark rain slicker. Dr. Camille Bouchard-Dupre, "
        "thirty-one, crisp architectural ironwork conservator with an antique silver vervain "
        "vinaigrette resting against her wool collar, sets her waxed mahogany box square on the "
        "parlor table and lifts out Adeline Bouchard's 1919 Bronze Magnolia Counter-Seal. "
        + sc(
            "W",
            "person_or_agent",
            "npc_camille_bouchard",
            75,
            {
                "location": "nola_french_quarter_parlor",
                "age": 31,
                "role": "mortal_tulane_architectural_ironwork_conservator_and_1919_b_third_co_executor",
                "emotional": "sharp_guarded_creole_skepticism -> flinty_unblinking_peer_appraisal",
                "compulsion_status": "immune_via_vervain_vinaigrette_and_strictly_uncompelled",
                "knowledge_gained": "katarina_admitted_1919_fideicommissum_openly_and_warned_of_delacroix_1924_tax_squeeze",
            },
            "Uncompelled Dr. Camille Bouchard-Dupre entered Royal Street parlor carrying Adeline Bouchard's 1919 Bronze Magnolia Counter-Seal to judge Katarina directly",
        )
        + "\n\nCAMILLE\n"
        "Dr. Camille Bouchard-Dupre, Tulane Historic Preservation, architectural ironwork. And "
        "relax your shoulders, Madame Petrova: I grew up wearing Adeline's silver vervain "
        "vinaigrette on my collarbone, and Helena already explained both why you share her face "
        "and why you did not sneak down to St. Louis Cathedral behind her. Good manners earn you "
        "five minutes in my chair, nothing more.\n"
        "Let us be brutally clear before anybody pours celebratory tea. In October 1919 you "
        "padlocked my great-grandmother's Gulf maritime trust behind a hundred-year civil-law "
        "fideicommissum without sending a single line to Adeline's house. For a century my "
        "family paid municipal stewardship assessments on those Mississippi slips while Savannah "
        "kept the 1790 patent and claimed Vienna's Eighth Chair. Why on earth should I sign a "
        "Third Co-Executor release tonight for a woman who locks family doors to save her own "
        "favorite man?\n\n"
        "Camille sets the heavy bronze magnolia counter-seal cleanly beside Helena's Beat 1 "
        "sapphire brooch and Clarisse's 1790 brass octagon on the rosewood tabletop. "
        + sc(
            "W",
            "object",
            "obj_1919_adeline_bronze_counterseal",
            50,
            {
                "spatial_location": "nola_french_quarter_parlor_table",
                "physical_condition": "authentic_1919_bronze_magnolia_counterseal_bearing_matching_bouchard_bevel",
                "ownership_possession": "held_by_uncompelled_third_co_executor_dr_camille_bouchard_dupre",
            },
            "Camille laid Adeline Bouchard's authentic 1919 Bronze Magnolia Counter-Seal onto the Royal Street parlor table",
        )
        + "\n\nHELENA\n"
        "Because I did not ask you to trust Katarina's century-old habits, Camille; I asked you "
        "to look at the exact bevel cut on both our family seals. Look at how Adeline's 1919 "
        "bronze matches Clarisse's 1790 brass down to the millimeter. Neither of us wants "
        "Savannah ruling New Orleans. And did you hear what Katarina just handed you free? Henri "
        "Delacroix already sent Olivier Lemaire after a 1924 tax schedule on your Garden District "
        "ironwork studio.\n\n"
        "CAMILLE\n"
        "Oh, I know about that 1924 wharf assessment, Helena; my father fought the parish clerk "
        "over those exact three pages in 1998. Here is my plain answer, Katarina Petrova, zero "
        "politeness. I am NOT signing Third Co-Executor consent tonight. Fly north to Savannah "
        "under Helena's proxy and face Antwerp at nine-forty tomorrow morning. If you trade away "
        "one inch of New Orleans's Gulf rights to buy off Sebastian Rochefort or clear Monsieur "
        "Gabriel's Austrian customs bar, I lock Adeline's bronze back in my safe and settle "
        "Louisiana on my own terms.\n\n"
        "GABRIEL\n"
        "Fair bargain, Doctor Bouchard-Dupre. Nobody in this room buys my Vienna passport stamp "
        "with your family's wharf. Hold us to open daylight tomorrow at nine-forty, and judge "
        "us strictly by what hits Geneva's wire.\n\n"
        "CAMILLE\n"
        "I intend to, Monsieur Gabriel. Helena, since your friend mentioned Pieter De Vries "
        "flies with Rochefort, grab your notebook. De Vries audited French Quarter wrought-iron "
        "reinsurance here in 1998, and I still remember the exact Antwerp guild weakness that "
        "makes that man sweat."
    )

    beat_147 = {
        "turn_metadata": {
            "beat_id": 147,
            "scene_title": "Adeline's Heir Under the Lamp",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-19T00:46:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 6:46 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances monotonically +24m from Beat 146 (00:22Z -> 00:46Z, Fri Dec 18 6:46 PM CST). 13h 54m remain to Sat Dec 19 9:40 AM EST Savannah Dual-Chair panel.",
            "why_cut_here": "Introduces uncompelled, vervain-protected Dr. Camille Bouchard-Dupre with sharp earned family friction (refusing to sign tonight until Savannah proves its loyalty at tomorrow's Dual-Chair panel), introduces Adeline's 1919 Bronze Magnolia Counter-Seal, and gives Camille proactive craft-grounded intelligence on Antwerp Chief Notary Pieter De Vries.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Camille's Third Co-Executor partnership before Dec 26; Camille wants proof that Savannah values New Orleans as an equal co-heir rather than trading Gulf rights to save Gabriel's Austrian bar.",
                    "what_if_they_fail": "If Katarina compromises New Orleans's Gulf claim at tomorrow's 9:40 AM Savannah panel, Camille walks away and Docket 1919-B escheats to Delacroix and Antwerp on Dec 26.",
                    "why_now": "Camille holds Adeline's bronze counter-seal right on the table and Katarina must fly north to Savannah tonight.",
                },
                "value_charge_flip": "third_co_executor_alliance: unknown_wildcard -> conditional_high_standards_probation",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (8 days to Dec 26; Camille refuses premature ink); trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (13h 54m to Sat 9:40 AM EST).",
                "someone_behaves_badly": "Camille refuses polite family warmth, directly calling out Katarina for locking Adeline's line out in 1919 to save Gabriel and flatly withholding her signature until Katarina proves herself under fire tomorrow.",
            },
            "core_problem": "IS: Adeline Bouchard's living heir is brilliant, proud, vervain-immune, and deeply resentful of being treated as Savannah's forgotten Louisiana footnote; SHOULD: Katarina and Helena must earn Camille's co-executor ink through daylight conduct tomorrow rather than rhetoric tonight.",
            "pressure_and_dilemma": "Katarina must defend Savannah against Rochefort and De Vries tomorrow morning without yielding a millimeter of New Orleans's Gulf rights, even if doing so keeps Gabriel's Austrian customs bar locked.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Living Third Co-Executor Dr. Camille Bouchard-Dupre formally withholds her wet-ink consent pending Savannah's conduct at tomorrow's 9:40 AM Dual-Chair hearing.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "13h 54m to Sat Dec 19 9:40 AM EST; Camille makes tomorrow's Savannah conduct the live litmus test for Dec 26 Gulf unity.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Camille offers a 1998 New Orleans clue on Rochefort's Chief Notary Pieter De Vries before Katarina flies north.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Katarina Petrova locked Clarisse's 1919 trust without consulting Adeline's line and honored Helena's unwatched cathedral boundary tonight",
                        "Henri Delacroix sent Olivier Lemaire after her studio's 1924 municipal wharf assessment",
                        "Antwerp Chief Notary Pieter De Vries audited French Quarter ironwork reinsurance in 1998 and is obsessed with Scheldt guild ledger purity",
                    ],
                    "falsely_believes": ["The 1924 tax schedule is simply the same stale parish clerk dispute her father stalled in 1998"],
                    "hides": ["Quiet genuine warmth discovering a real twenty-six-year-old Savannah cousin who restores gilt wood with the same stubborn hands"],
                    "must_not_know": ["That Antwerp Maritime Receivership already purchased that 1924 tax lien six months ago to force a Tuesday auction"],
                },
                "npc_helena": {
                    "knows": [
                        "Camille wears Adeline's silver vervain vinaigrette and holds the authentic 1919 Bronze Magnolia Counter-Seal",
                        "Camille will judge Savannah strictly on how Katarina handles Rochefort tomorrow morning",
                    ],
                    "falsely_believes": ["Staying in New Orleans beside Camille will give them an easy weekend to audit the 1924 tax books"],
                    "hides": ["Fierce quiet delight recognizing her own stubborn craft streak in a living Louisiana cousin"],
                    "must_not_know": ["That Helena's Beat 1 sapphire brooch clasp physically gauges the inner cipher sleeve of the silver Gulf Sanctuary Key"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Camille explicitly tested whether Katarina would trade New Orleans's Gulf rights to clear his Austrian customs bar",
                        "Camille holds real 1998 archival memory on Pieter De Vries",
                    ],
                    "falsely_believes": ["His Beat 23 Austrian customs bar is the main personal chip Rochefort will dangle tomorrow"],
                    "hides": ["Deep respect for Camille's zero-nonsense independence"],
                    "must_not_know": ["That Delacroix and Rochefort plan to unite physically in New Orleans on Sunday"],
                },
            },
            "cause_and_effect": "Helena brings uncompelled Dr. Camille Bouchard-Dupre upstairs -> Because Camille refuses premature ink over 1919's silent lock yet shares her 1998 dossier on Pieter De Vries -> Tomorrow's 9:40 AM Savannah Dual-Chair panel becomes the decisive test winning or losing New Orleans's Third Co-Executor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Embrace Helena warmly as a long-lost sister and hand over her signature immediately.",
                    "original_chosen_reaction": "Keep her bronze counter-seal in hand, confront Katarina bluntly over a century of unpaid Louisiana stewardship costs, refuse premature ink, and still give one sharp practical lead on Pieter De Vries.",
                    "new_light_reframe": "Makes Camille a formidable, fully realized adult equal whose trust must be earned on live record.",
                    "voice_fingerprint_check": "Crisp Tulane preservation scholar with dry Garden District poise and working artisan hands.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Taking Camille's unvarnished rebuke without reaching for charm or defense confirms how permanently Beat 131 changed her stance toward 1919.",
                    "whole_life_pressure": "Must absorb Camille's 1998 intelligence on Pieter De Vries and lock the split-city departure plan before the 9:30 PM Savannah charter.",
                    "sensory_perceptions": {
                        "sight": "Adeline's 1919 bronze magnolia seal gleaming warm beside Clarisse's dark 1790 brass and Helena's sapphire brooch.",
                        "hearing": "Camille's measured, unapologetic Garden District cadence over rain tapping the shutters.",
                        "touch_and_kinesthetics": "Open palms resting flat beside the vervain tray.",
                        "smell": "Crushed lemon vervain, wet rain slicker, and waxed mahogany.",
                        "taste": "Dry evening air.",
                    },
                    "triggered_memories": ["Helena setting her steel vervain cup down hard under Bull Street's raking lamp in Beat 131."],
                    "emotions": {
                        "surface_emotion": "composed_unflinching_accountability",
                        "hidden_underlying_emotion": "sharp_admiration_for_camilles_steel_spine",
                    },
                    "needs": ["Hear Camille's 1998 Pieter De Vries intel", "Confirm Helena stays safely sheltered in New Orleans while she and Gabriel fly north"],
                    "intentions": "Await player move locking the split-river plan and hearing Camille's De Vries briefing.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Wearing Adeline's silver vervain vinaigrette keeps her mind wholly impervious; watching Katarina absorb blunt criticism without flinching registers quietly as unexpected proof of spine.",
                    "whole_life_pressure": "A three-hundred-pound 1840s wrought-iron balcony balustrade sits mid-weld on her Garden District shop floor awaiting Monday municipal inspection.",
                    "sensory_perceptions": {
                        "sight": "Two women wearing identical cheekbones standing beside one another without a shred of deception between them.",
                        "hearing": "Gabriel refusing calmly to buy his own Austrian clearance with Louisiana's wharf.",
                        "touch_and_kinesthetics": "Cool antique bronze bevel solid beneath her thumb.",
                        "smell": "Steeped lemon vervain and damp cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Her father staying up past midnight in 1998 arguing line-by-line with an icy Antwerp reinsurance notary named Pieter De Vries."],
                    "emotions": {
                        "surface_emotion": "flinty_unblinking_skepticism",
                        "hidden_underlying_emotion": "grudging_curiosity_that_katarina_and_helena_might_actually_keep_their_word",
                    },
                    "needs": ["Protect Adeline's 1842 Garden District workshop from Delacroix", "Test Savannah's integrity live on Geneva's wire at 9:40 AM tomorrow"],
                    "intentions": "Give Katarina the exact 1998 Antwerp guild detail on Pieter De Vries and invite Helena to sleep inside her consecrated Garden District studio tonight.",
                    "internal_monologue": "Five centuries old and she did not even blink when I threw 1919 back in her lap. Fine. Let us see what Katarina Petrova does with Pieter De Vries's guild pride at nine-forty tomorrow morning.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Clarisse's 1790 brass beside Adeline's 1919 bronze anchors her sense of belonging across two southern cities.",
                    "whole_life_pressure": "Must arrange safe lodging in New Orleans while tracking tomorrow morning's Savannah Dual-Chair hearing live.",
                    "sensory_perceptions": {
                        "sight": "Matching hand-filed bevel edges gleaming on both family seals under warm lamplight.",
                        "hearing": "Camille snapping her mahogany case latch with artisan precision.",
                        "touch_and_kinesthetics": "Warm wool sleeves dry now beside the parlor hearth.",
                        "smell": "Lemon vervain and rain-wet iron.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Matching the 34mm sheared copper plate in Vienna beside Marcel's German-silver dividers."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_warmth",
                        "hidden_underlying_emotion": "fierce_determination_to_stay_in_new_orleans_beside_camille",
                    },
                    "needs": ["Stay in New Orleans to audit the 1924 workshop tax books with Camille and Broussard", "Ensure Katarina and Gabriel board north cleanly"],
                    "intentions": "Propose staying inside Camille's consecrated 1842 Garden District studio while Katarina and Gabriel fly to Savannah tonight.",
                    "internal_monologue": "Camille is everything Clarisse Bouchard would have hoped for. If I stay right here in New Orleans auditing 1924 with her and Maître Broussard while Katarina and Gabriel take Savannah tomorrow, neither Henri Delacroix nor Antwerp gets an unguarded flank.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_147_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Third Co-Executor Dr. Camille Bouchard-Dupre refuses premature ink until Savannah proves itself at 9:40 AM tomorrow, yet offers vital 1998 intelligence on Antwerp Chief Notary Pieter De Vries.",
            "prompt": "Advancing to 8:15 PM CST before the 9:30 PM Savannah charter, how do you absorb Camille's De Vries briefing and finalize the split-river watch with Helena and Gabriel?",
        },
    }

    # =========================================================================
    # BEAT 148: Royal Street Parlor - The Split-River Charter
    # =========================================================================
    move_148 = (
        "Advancing one hour and twenty-nine minutes to Friday night at 8:15 PM CST as our Lakefront "
        "charter car pulls up downstairs for the 9:30 PM flight north to Savannah, I buckle my "
        "single leather portfolio holding Helena's Sworn Eighth-Peer Proxy and zero false "
        "passports. Accepting a fresh tin of Helena's Bull Street vervain and noting every detail "
        "of Dr. Camille Bouchard-Dupre's 1998 Scheldt Clearinghouse briefing on Antwerp Chief "
        "Notary Pieter De Vries, I ask Helena plainly whether Camille's 1842 Garden District "
        "ironwork house holds a clean consecrated Bouchard threshold before Gabriel and I fly north."
    )

    beat_148_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - NIGHT (FRIDAY, DEC 18, 2026 - 8:15 PM CST / 9:15 PM EST)\n\n"
        "Packed travel coats rest across the settee beside Beatrice's encrypted handset. Camille "
        "slides a crisp photocopied 1998 Scheldt Maritime Exchange cover sheet across the table, "
        "tapping an inked Antwerp guild cipher beside Helena's fresh tin of Bull Street vervain. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "emotional": "flinty_unblinking_peer_appraisal -> crisp_tactical_provisional_cooperation",
                "knowledge_gained": "helena_will_stay_at_her_1842_garden_district_house_while_katarina_and_gabriel_fly_to_savannah",
            },
            "Camille shared her father's 1998 Scheldt guild audit sheet on Pieter De Vries and invited Helena into her consecrated 1842 Garden District house",
        )
        + "\n\nCAMILLE\n"
        "Look at Pieter De Vries's guild motto printed at the top of my father's 1998 audit sheet, "
        "Madame Petrova: 'Scheldt Double-Entry, Zero Unlisted Principals.' When my father caught "
        "Antwerp slipping an off-book Vienna reinsurer onto our wharf schedule in 1998, De Vries "
        "nearly tore up his own partner's brief out of pure seventeenth-century Flemish guild "
        "pride. If Sebastian Rochefort really walked into Savannah carrying a secret Zurich "
        "indemnity from Alois Gruber, Pieter De Vries is the one man in that hotel who despises "
        "unlisted sponsors even more than he dislikes Georgia.\n"
        "And yes, my 1842 Garden District house carries Adeline Bouchard's original consecrated "
        "deed and iron threshold. Henri Delacroix cannot step across my brick sill without my "
        "spoken invitation, and I do not invite landlords who file midnight tax liens.\n\n"
        "HELENA\n"
        "Which leaves our board clean on both rivers, Katarina. I stay right here in Camille's "
        "Garden District workshop tomorrow morning auditing that 1924 wharf schedule beside "
        "uncompelled Maître Simone Broussard, dialed live into Beatrice's Savannah speaker from "
        "nine-thirty Eastern sharp. Take my Bull Street vervain tin and keep Marcel's dividers "
        "safe in your bag? No, leave the dividers with me for Camille's seal bevels; you take "
        "my Sworn Proxy and our Beat 61 promise: zero innocent mortals touched, zero velvet masks.\n\n"
        "Gabriel slings both valises cleanly onto one shoulder, checking his Beat 1 silver pocket "
        "watch before meeting Helena's clear, steady gaze beside the open parlor door. "
        + sc(
            "W",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "nola_camille_workshop",
                "social_relational": "forming_independent_bouchard_cousin_front_in_new_orleans_while_trusting_katarina_with_savannah",
            },
            "Helena locked the split-river plan to stay in Camille's consecrated 1842 Garden District workshop while Katarina and Gabriel flew north to Savannah",
        )
        + "\n\nGABRIEL\n"
        "Lakefront charter lifts at nine-thirty Central, puts us across Forsyth Square's bolted "
        "brass sill right after midnight Savannah time. Beatrice, Margot, Marcel, Raymond, and "
        "Lukas Steiner are already holding the fort on River Street. Watch your back down here, "
        "Helena; Henri Delacroix never sends Olivier Lemaire out at sunrise for ordinary pennies.\n\n"
        "CAMILLE\n"
        "Do not worry about our iron gate, Monsieur Gabriel; I forged the deadbolt myself. "
        "Just do not blink when Sebastian Rochefort opens his leather case at nine-forty "
        "tomorrow, Katarina Petrova. New Orleans will be listening to every word on that wire."
    )

    beat_148 = {
        "turn_metadata": {
            "beat_id": 148,
            "scene_title": "The Split-River Charter",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-19T02:15:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 8:15 PM CST / 9:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 29 minutes",
            "calendar_check": "Advances monotonically +1h 29m from Beat 147 (00:46Z -> 02:15Z, Fri Dec 18 8:15 PM CST / 9:15 PM EST). 12h 25m remain to Sat Dec 19 9:40 AM EST Savannah Dual-Chair panel.",
            "why_cut_here": "Arms Katarina with Camille's exact 1998 psychological lever on culpable immortal Pieter De Vries ('Scheldt Double-Entry, Zero Unlisted Principals'), establishes Camille's consecrated 1842 Garden District threshold protecting Helena, reinforces Beat 61's zero-mortal-compulsion covenant, and launches the night flight north to Savannah.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel need actionable intelligence on Antwerp's Chief Notary and assurance Helena is safe in New Orleans; Helena and Camille want Katarina to hold Savannah clean tomorrow morning.",
                    "what_if_they_fail": "Flying blind into Savannah hands Rochefort and De Vries a clean procedural sweep, while leaving Helena unprotected in New Orleans exposes her to Delacroix.",
                    "why_now": "The 9:30 PM Lakefront charter to Savannah lifts in seventy-five minutes.",
                },
                "value_charge_flip": "antwerp_preparation: blind_against_de_vries -> surgical_guild_lever_unlocked",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (12h 25m to Sat 9:40 AM EST); trg_s3_nola_1919_bouchard_probate_dock (8 days to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Savannah and New Orleans must be defended simultaneously across four states against Antwerp and the Quarter Syndicate; SHOULD: Splitting into two equal consecrated fronts lets Helena audit New Orleans beside Camille while Katarina and Gabriel answer Antwerp in Savannah.",
            "pressure_and_dilemma": "Separating Katarina from Helena leaves neither able to physically cover the other's flank if Delacroix or Rochefort strikes early.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena stays in Camille's consecrated 1842 Garden District workshop to inspect the 1924 tax schedule with Broussard.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "12h 25m to Sat 9:40 AM EST Dual-Chair panel; Katarina and Gabriel depart for Savannah carrying Helena's Sworn Proxy.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Camille's 1998 guild sheet identifies Pieter De Vries's deep vulnerability regarding unlisted Vienna sponsors.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Pieter De Vries prides himself on Scheldt double-entry transparency and despises unlisted sponsors",
                        "Her 1842 Garden District studio carries Adeline's consecrated Bouchard threshold barring uninvited immortals",
                    ],
                    "falsely_believes": ["Her forged deadbolt and consecrated threshold are enough to hold Delacroix off through Christmas"],
                    "hides": ["Quiet relief having Helena's sharp restoration eye beside her tomorrow morning"],
                    "must_not_know": ["That Delacroix does not need to cross her threshold to trigger an accelerated Tuesday municipal tax auction"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina and Gabriel land in Savannah shortly after midnight Eastern",
                        "She keeps Marcel's German-silver dividers in New Orleans to gauge Adeline's bronze counter-seal tomorrow",
                    ],
                    "falsely_believes": ["Auditing the 1924 schedule with Camille and Maître Broussard will be straightforward civil-law accounting"],
                    "hides": ["Warm quiet pride stepping into an equal two-city command beside Katarina"],
                    "must_not_know": ["That Sebastian Rochefort will fly straight to New Orleans Saturday night after the panel"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Pieter De Vries holds a genuine Bruges-Antwerp mercantile pride lever Katarina can target without touching a single Savannah mortal",
                        "Savannah's uncompelled circle awaits them at Forsyth Square after midnight",
                    ],
                    "falsely_believes": ["Delacroix will stay occupied in New Orleans with local parish clerks over the weekend"],
                    "hides": ["Quiet eagerness to cross Forsyth Square's bolted brass sill beside Katarina again"],
                    "must_not_know": ["That Lukas Steiner will uncover Antwerp's six-month-old purchase of Camille's 1924 tax lien tomorrow afternoon"],
                },
            },
            "cause_and_effect": "Camille briefs Katarina on Pieter De Vries's 1998 Scheldt double-entry pride -> Because Helena stays safely inside Camille's consecrated 1842 Garden District house -> Katarina and Gabriel board the 9:30 PM charter north to Savannah armed with a clean, zero-mortal-compulsion angle on Antwerp.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Deliver a dramatic warning speech about evil vampires hunting her studio.",
                    "original_chosen_reaction": "Hand over a mundane 1998 reinsurance cover sheet, dryly note she forged her own iron deadbolt, and hold Katarina to live performance on Geneva's wire.",
                    "new_light_reframe": "Grounds Camille firmly in craft, material pride, and dry Louisiana realism.",
                    "voice_fingerprint_check": "Practical architectural conservator speaking in forged iron, ledgers, and clean civil-law boundaries.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing 'Scheldt Double-Entry, Zero Unlisted Principals' clicks instantly into her sharpest psychological instincts, knowing she can target 260-year-old immortal De Vries while keeping every Savannah civilian untouched.",
                    "whole_life_pressure": "Three-hour flight north to Savannah; must coordinate with Beatrice, Margot, Marcel, Raymond, and Lukas after midnight before 9:40 AM EST.",
                    "sensory_perceptions": {
                        "sight": "Photocopied 1998 Scheldt guild header tucked cleanly beside Helena's Sworn Savannah Proxy.",
                        "hearing": "Car horn tapping softly once on rain-wet Royal Street cobbles below.",
                        "touch_and_kinesthetics": "Cool tin of Bull Street vervain resting solid inside her wool pocket.",
                        "smell": "Lemon vervain, damp leather, and Gulf rain.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Planting trg_hofer_bruckner_seal_countersign on Archivist Franziska Hofer in Vienna using pure Habsburg archival honor."],
                    "emotions": {
                        "surface_emotion": "cool_focused_momentum",
                        "hidden_underlying_emotion": "quiet_gratitude_seeing_helena_stand_solid_beside_living_family",
                    },
                    "needs": ["Fly north to Savannah with Gabriel", "Brief Savannah's uncompelled circle at Forsyth Square after midnight"],
                    "intentions": "Await player move advancing across the night charter straight into Forsyth Square parlor at 12:25 AM EST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Flying home to Savannah beside Katarina with zero secrets left between them steadies every old nerve before tomorrow's panel.",
                    "whole_life_pressure": "Tomorrow morning decides whether his Season 1 Beat 23 Austrian customs bar stays locked into spring.",
                    "sensory_perceptions": {
                        "sight": "Two leather valises buckled neat with zero hidden passports.",
                        "hearing": "Camille's dry laugh mentioning her hand-forged deadbolt.",
                        "touch_and_kinesthetics": "Leather strap solid against his shoulder; silver watch warm inside his coat.",
                        "smell": "Rain and warm pine.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Walking out of River Street Exchange with Katarina on Beat 123 feeling Savannah's sun hit their faces."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_command",
                        "hidden_underlying_emotion": "fierce_quiet_anticipation_returning_to_forsyth_square_with_katarina",
                    },
                    "needs": ["Catch the 9:30 PM Lakefront charter cleanly", "Coordinate midnight intel with Beatrice and Lukas in Savannah"],
                    "intentions": "Lead Katarina downstairs to the airport car after one warm nod to Helena.",
                    "internal_monologue": "Helena has a living cousin with forged iron on her door and vervain on her collarbone. Now let us fly back to Savannah and show Sebastian Rochefort what Chatham County looks like awake.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Deep focused pride working freely alongside Margot Beauchamp and Beatrice Moreau without a hint of coercion.",
                    "whole_life_pressure": "Still sorting through his mother Ingrid's Beat 121 hand-stitched gray Viennese notebook while preparing Savannah's clerk exhibits for 9:40 AM.",
                    "sensory_perceptions": {
                        "sight": "An old Antwerp Scheldt Clearinghouse binding number, ANT-1919-74, penned neatly in his mother's margin hand.",
                        "hearing": "Kettle whistling softly inside Forsyth Square parlor while Marcel sets out warm cider.",
                        "touch_and_kinesthetics": "Waxed hemp spine of Ingrid's gray notebook familiar beneath his fingers.",
                        "smell": "Spiced apple cider and heart-pine floor wax.",
                        "taste": "Hot cinnamon cider.",
                    },
                    "triggered_memories": ["Watching his mother stitch cracked Antwerp reinsurance spines in Vienna winter light."],
                    "emotions": {
                        "surface_emotion": "sharp_methodical_excitement",
                        "hidden_underlying_emotion": "warm_belonging_waiting_inside_forsyth_square_for_katarina_and_gabriel",
                    },
                    "needs": ["Show Katarina and Beatrice the ANT-1919-74 serial in Ingrid's notebook when their flight lands"],
                    "intentions": "Wait inside Forsyth Square parlor with Beatrice, Margot, Marcel, and Raymond for Katarina and Gabriel's midnight arrival.",
                    "internal_monologue": "Wait until Katarina sees serial ANT-1919-74 in my mother's binding index. That is the exact Antwerp house ledger Pieter De Vries signed in Zurich.",
                    "offscreen_activity": "Inside Forsyth Square parlor in Savannah, uncompelled Lukas Steiner cross-checks his mother Ingrid's Beat 121 gray notebook beside Beatrice Moreau, Margot Beauchamp, Marcel, and Raymond Cleary, spotting Antwerp Clearinghouse serial ANT-1919-74 ahead of Katarina and Gabriel's midnight arrival.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_148_script},
        "player_handoff": {
            "active_dilemma": "Helena stays safely inside Camille's consecrated 1842 Garden District house while you and Gabriel board the 9:30 PM charter north armed with Camille's 1998 Antwerp guild clue on Pieter De Vries.",
            "prompt": "Advancing three hours and ten minutes across your flight north to Saturday 12:25 AM EST inside warm Forsyth Square parlor beside Beatrice Moreau, Margot, Marcel, Raymond, and uncompelled Lukas Steiner, how do you pool both cities' intelligence before 9:40 AM?",
        },
    }

    return [
        (move_145, beat_145),
        (move_146, beat_146),
        (move_147, beat_147),
        (move_148, beat_148),
    ]


def _build_beats_149_to_152() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 149-152: Midnight homecoming across Forsyth's bolted brass sill pooling
    Savannah and New Orleans intelligence via uncompelled Lukas Steiner's Beat 121 gray notebook
    and Raymond's hotel network; Marcel freely opening his Beat 3 Bay Street back safe; an
    earned hearthlit Forsyth gallery sensual night fading into Saturday 7:15 AM coffee and
    Helena's Garden District warning; and planting trg_s3_devries_antwerp_escrow_echo strictly
    on culpable Antwerp immortal Pieter De Vries with zero Savannah mortals touched."""

    # =========================================================================
    # BEAT 149: Forsyth Square Parlor - Midnight Over the Bolted Sill
    # =========================================================================
    move_149 = (
        "Advancing three hours and ten minutes across our night charter from New Orleans to "
        "Saturday morning at 12:25 AM EST in cool, mist-hung Savannah, I step openly across "
        "Beat 64's bolted brass threshold screws beside Gabriel into our warm, lamplit Forsyth "
        "Square parlor. Greeting Magistrate Beatrice Moreau, uncompelled Dr. Margot Beauchamp, "
        "Lukas Steiner, Marcel, and Raymond Cleary without a trace of velvet distance, I lay "
        "Helena's attested Sworn Eighth-Peer Proxy and Camille's 1998 Scheldt guild sheet flat "
        "on our rosewood table and ask Lukas and Raymond what they traced inside Riverview Suite."
    )

    beat_149_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SATURDAY, DEC 19, 2026 - 12:25 AM EST)\n\n"
        "Oak firelight warms the two brass threshold screws set flush in heart-pine. Uncompelled "
        "Lukas Steiner lays his mother Ingrid's Beat 121 hand-stitched gray Viennese notebook "
        "open beside Camille's 1998 Scheldt sheet while Raymond Cleary pours hot cider around "
        "Beatrice Moreau's oak folio. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "radiant_centered_resolve_for_friday_vault -> sharp_grounded_savannah_command",
            },
            "Katarina Petrova returned across Forsyth Square's bolted brass sill carrying Helena's Sworn Savannah Dual-Chair Proxy",
        )
        + "\n\nRAYMOND\n"
        "Welcome back across solid brass screws, Miss Katarina and Mister Gabriel. My bell "
        "captain down at River Street Hotel kept clean eyes on Riverview Suite until eleven "
        "sharp. Sebastian Rochefort and his Antwerp Chief Notary, Pieter De Vries, ordered "
        "cold oysters and took delivery of a red-ribboned Zurich diplomatic pouch at ten-fifteen. "
        "De Vries leaves the upper mezzanine alone at eight-oh-five sharp tomorrow morning to "
        "lodge their pre-hearing tariff exhibits at the Exchange.\n\n"
        "LUKAS STEINER\n"
        "Look straight at the top line of Doctor Bouchard-Dupre's 1998 guild sheet, Miss "
        "Katarina, and compare it right here to page nineteen of my mother's gray Viennese "
        "notebook! That exact Scheldt Clearinghouse ledger serial, ANT-1919-74, is the calfskin "
        "Antwerp book my mother rebound in Vienna twenty years ago. Notice the handwritten "
        "marginal note she penciled beside the spine: 'Reinsured via Zurich Account Haus "
        "Bruckner.' If Alois Gruber just wired Rochefort a fresh Zurich indemnity pouch tonight, "
        "serial ANT-1919-74 links them across a full century!\n\n"
        "Uncompelled Dr. Margot Beauchamp taps her spectacles lightly against Lukas's open page "
        "while Beatrice Moreau checks the crimson wax seal on Helena's Sworn Eighth-Peer Proxy. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "razor_dawn_reckoning_command -> steel_eyed_constitutional_readiness",
                "knowledge_gained": "camille_bouchard_dupre_is_living_third_co_executor_and_serial_ant_1919_74_ties_de_vries_to_gruber_zurich_indemnity",
            },
            "Beatrice Moreau verified Helena's Sworn Proxy and linked Lukas Steiner's Beat 121 notebook serial ANT-1919-74 to De Vries's Zurich pouch",
        )
        + "\n\nMARGOT\n"
        "And notice what stays spotless in Georgia, Katarina: not one Chatham County clerk was "
        "pressured, not one signature was smudged. Just Ingrid Steiner's Viennese stitching, "
        "my 1919 customhouse schedule, and Raymond's hotel friends watching our harbor.\n\n"
        "BEATRICE\n"
        "Nine hours and fifteen minutes until I call nine-forty order inside River Street "
        "Exchange, Katarina. Grafin Mathilde von Sternberg will sit live on Geneva's wire "
        "beside Celeste. Rochefort means to spring his Joint Antwerp-New Orleans Gulf Tariff "
        "Stay the second we open, betting Helena cannot be in two cities at once. If you expose "
        "Alois Gruber's Zurich indemnity ribbon on open record without breaking a single Georgia "
        "statute, Sternberg cannot hand Rochefort his ninety-day freeze.\n\n"
        "MARCEL\n"
        "Before everybody turns in, Katarina, hold your coat on five minutes. My sling has been "
        "off eleven days, my back safe down on Bay Street holds an old 1919 Savannah-Antwerp "
        "brass tally ledger I never showed Vienna, and if you want real local ink under "
        "Rochefort's nose tomorrow, walk six blocks down to my cellar with me right now."
    )

    beat_149 = {
        "turn_metadata": {
            "beat_id": 149,
            "scene_title": "Midnight Over the Bolted Sill",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-12-19T05:25:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 12:25 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from Beat 148 (02:15Z -> 05:25Z, Sat Dec 19 12:25 AM EST). 9h 15m remain to Sat Dec 19 9:40 AM EST Dual-Chair panel.",
            "why_cut_here": "Brings Katarina and Gabriel physically back into Savannah across Beat 64's bolted brass sill, pays off Season 2 Beat 121's gray Viennese notebook (serial ANT-1919-74!) and Raymond's Season 1 hotel network completely uncompelled, locks De Vries's 8:05 AM solo mezzanine window, and tees up Marcel's Beat 3 Bay Street cellar callback.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Beatrice want hard proof linking Rochefort's Tariff Stay to Alois Gruber's Zurich money before 9:40 AM; Savannah's uncompelled circle wants to pool every real archival lead cleanly.",
                    "what_if_they_fail": "Without exposing Gruber's Zurich indemnity on open Geneva record, Rochefort freezes Savannah's spring Atlantic arbitration for 90 days and keeps Gabriel's Austrian bar locked.",
                    "why_now": "Nine hours and fifteen minutes remain until the 9:40 AM EST gavel, and De Vries walks out of Riverview Suite alone at 8:05 AM.",
                },
                "value_charge_flip": "savannah_defense: scrambling_against_stay -> armed_with_ant_1919_74_and_805am_window",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (9h 15m to Sat 9:40 AM EST); trg_s3_nola_1919_bouchard_probate_dock (7 days to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Sebastian Rochefort holds authentic Antwerp-New Orleans seals and a secret Zurich indemnity pouch from Alois Gruber; SHOULD: Katarina and Savannah's uncompelled circle must align Ingrid's ANT-1919-74 serial and De Vries's 8:05 AM corridor window without bending a single mortal citizen.",
            "pressure_and_dilemma": "Even exposing Gruber's indemnity risks triggering Rochefort's Antwerp secrecy fallback if Camille's Third Co-Executor line remains unsigned in New Orleans.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena and Camille hold the New Orleans front while Beatrice logs Camille's Third Co-Executor status on Savannah's record.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "9h 15m remain to Sat 9:40 AM EST Dual-Chair panel; Katarina is officially back on Savannah soil holding Helena's Sworn Proxy.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Lukas Steiner's Beat 121 notebook serial ANT-1919-74 connects Pieter De Vries's Antwerp Clearinghouse directly to Haus Bruckner's Zurich indemnity ribbon.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "Page 19 of his mother Ingrid's Beat 121 gray Viennese notebook logs Antwerp Scheldt Clearinghouse serial ANT-1919-74 tied to Haus Bruckner Zurich reinsurance",
                        "Dr. Camille Bouchard-Dupre's 1998 guild sheet confirms Pieter De Vries's exact Scheldt serial",
                    ],
                    "falsely_believes": ["Reading ANT-1919-74 aloud tomorrow morning is purely standard appellate evidence corroboration"],
                    "hides": ["Warm quiet awe realizing his mother's Vienna stitches keep saving Savannah"],
                    "must_not_know": ["That Katarina will use ANT-1919-74 as Exception 2 to dissolve a behavioral rule on 260-year-old immortal Pieter De Vries"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Rochefort and De Vries received a red-ribboned Zurich diplomatic pouch at 10:15 PM in Riverview Suite",
                        "Pieter De Vries walks out of the upper mezzanine alone at 8:05 AM sharp tomorrow",
                    ],
                    "falsely_believes": ["De Vries is simply a stiff Flemish legal notary filing routine customs briefs"],
                    "hides": ["Quiet lowcountry pride welcoming Katarina and Gabriel back across the bolted brass sill he helped screw down"],
                    "must_not_know": ["That De Vries and Rochefort are multi-century immortals"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Helena's Sworn Eighth-Peer Proxy for Katarina Petrova is verified and legally airtight for 9:40 AM EST",
                        "Serial ANT-1919-74 and the Zurich pouch give Savannah a real counter-lever if De Vries cracks",
                    ],
                    "falsely_believes": ["Rochefort will stay in Savannah through the weekend once the panel adjourns"],
                    "hides": ["Sharp judicial readiness for her 9:40 AM duel with both Antwerp and Vienna"],
                    "must_not_know": ["That Rochefort plans to fly straight to New Orleans Saturday night after the hearing"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel return to Forsyth Square carrying Camille's 1998 Scheldt sheet -> Because uncompelled Lukas Steiner matches it to serial ANT-1919-74 in Ingrid's Beat 121 gray notebook and Raymond flags De Vries's 8:05 AM solo exit -> Katarina gains the exact non-mortal trigger architecture needed before tomorrow's 9:40 AM bell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Dramatically declare he has uncovered a dark centuries-old conspiracy.",
                    "original_chosen_reaction": "Point practically to his mother's pencil margin note on page nineteen of her gray notebook like a trained Graz clerk cross-checking an appellate docket.",
                    "new_light_reframe": "Rewards Beat 121's quiet human gift from Frau Ingrid Steiner with organic Season 3 payoff.",
                    "voice_fingerprint_check": "Methodical Austrian appellate fellow with warm, unpretentious Savannah gratitude.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stepping back across Beat 64's bolted brass screws into a room full of free neighbors warming cider hits deeper than any velvet fortress she ever owned.",
                    "whole_life_pressure": "Less than nine hours to 9:40 AM EST; must visit Marcel's cellar, catch real rest beside Gabriel, and intercept Pieter De Vries cleanly at 8:10 AM.",
                    "sensory_perceptions": {
                        "sight": "Ingrid Steiner's neat hemp stitching gleaming beside Helena's red-waxed Savannah proxy.",
                        "hearing": "Oak logs popping softly in Forsyth parlor's hearth.",
                        "touch_and_kinesthetics": "Warm cedar mug against her Beat 59 scarred left palm.",
                        "smell": "Spiced apple cider, pine wax, and cool Savannah night mist.",
                        "taste": "Warm cinnamon and tart apple.",
                    },
                    "triggered_memories": ["Stepping across this exact brass sill unmasked in Beat 64 five days after stealing Helena's brooch."],
                    "emotions": {
                        "surface_emotion": "razor_poised_homecoming_focus",
                        "hidden_underlying_emotion": "deep_quiet_anchoring_inside_chosen_savannah_circle",
                    },
                    "needs": ["Collect Marcel's 1919 Bay Street brass tally ledger", "Design a clean zero-mortal-compulsion rule for De Vries at 8:10 AM"],
                    "intentions": "Await player move walking down to Marcel's Bay Street cellar at 12:50 AM EST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing his Beat 1 silver pocket watch, Forsyth's warm hearth, and five uncompelled allies standing shoulder to shoulder quiets every 1919 ghost.",
                    "whole_life_pressure": "His Season 1 Beat 23 Austrian customs bar hangs directly on tomorrow's 9:40 AM docket.",
                    "sensory_perceptions": {
                        "sight": "Marcel flexing his healthy unslung shoulder beside the parlor mantel.",
                        "hearing": "Raymond's dry lowcountry cadence detailing Riverview Suite's oyster order.",
                        "touch_and_kinesthetics": "Warm oak floor steady beneath his boots.",
                        "smell": "Cider, woodsmoke, and damp Spanish moss outside.",
                        "taste": "Crisp spiced cider.",
                    },
                    "triggered_memories": ["Standing on Bay Street with Marcel in Beat 99 refusing to fold under Hofmann's $180,000 squeeze."],
                    "emotions": {
                        "surface_emotion": "steady_warm_readiness",
                        "hidden_underlying_emotion": "keen_protective_pride_watching_katarina_lead_openly_without_masks",
                    },
                    "needs": ["Walk down to Marcel's cellar beside Katarina", "Bring her back upstairs before 1:30 AM for honest quiet before dawn"],
                    "intentions": "Accompany Katarina, Marcel, and Raymond six blocks down to Bay Street.",
                    "internal_monologue": "Ingrid Steiner's stitching, Raymond's bell captain, and Marcel's back safe. Antwerp thinks they are fighting one lone woman tomorrow; they have no idea what Savannah actually built.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Zero compulsion anywhere in his head; opening his own back safe freely feels like burying Beat 3's ghost for good.",
                    "whole_life_pressure": "Worried privately whether another European maritime freeze could hit his Bay Street marine insurance just two weeks after Vienna lifted the last one.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing openly in her parlor with zero disguises and two pale silver scars.",
                        "hearing": "Beatrice Moreau's crisp judicial voice locking tomorrow's schedule.",
                        "touch_and_kinesthetics": "Mild cool rain stiffness in his newly unslung left shoulder.",
                        "smell": "Hot cider and old mahogany.",
                        "taste": "Warm spiced cider.",
                    },
                    "triggered_memories": ["Having his tongue hijacked over his back safe in Beat 3 versus paying four hundred eighty dollars square in Beat 64."],
                    "emotions": {
                        "surface_emotion": "dry_bay_street_grit",
                        "hidden_underlying_emotion": "guarded_anxiety_about_another_european_insurance_freeze",
                    },
                    "needs": ["Hand over his 1919 Antwerp-Savannah brass tally ledger freely", "Get an honest straight answer about his Bay Street insurance before tomorrow morning"],
                    "intentions": "Walk Katarina, Gabriel, and Raymond down to his Bay Street cellar and open the back safe on his own terms.",
                    "internal_monologue": "Six weeks ago she rewired my head to hide my back safe. Tonight I am unlocking it myself with my own two hands, and she is going to look me straight in the eye about my marine policy.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_149_script},
        "player_handoff": {
            "active_dilemma": "Lukas Steiner matched Camille's Scheldt sheet to serial ANT-1919-74 in Ingrid's Beat 121 gray notebook and Raymond flagged Pieter De Vries's 8:05 AM solo exit, while Marcel invites you down to his Bay Street cellar to unlock his 1919 Antwerp tally ledger freely.",
            "prompt": "Advancing twenty-five minutes to 12:50 AM EST inside Marcel's Bay Street Jazz & Antique Cellar beside Gabriel and Raymond, how do you meet Marcel's uncompelled candor over the exact safe where Beat 3 began?",
        },
    }

    # =========================================================================
    # BEAT 150: Marcel's Bay Street Cellar - The Bay Street Measure
    # =========================================================================
    move_150 = (
        "Advancing twenty-five minutes to Saturday 12:50 AM EST inside Marcel's quiet Bay Street "
        "Jazz & Antique Cellar beside Gabriel and Raymond Cleary, I stay cleanly on the customer "
        "side of the mahogany counter where Beat 3 began six weeks ago while Marcel unlocks his "
        "back safe completely on his own terms. Accepting his 1919 Savannah-Antwerp brass tally "
        "ledger with ungloved hands and zero velvet reassurance when he presses us hard about "
        "whether Antwerp's Tariff Stay could freeze Bay Street's marine insurance a second time, "
        "I tell him flatly what is really on the table at 9:40 AM tomorrow."
    )

    beat_150_script = (
        "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT (SATURDAY, DEC 19, 2026 - 12:50 AM EST)\n\n"
        "A single yellow brass lamp glows over gilt mirror frames and stacked vinyl records. "
        "Uncompelled Marcel spins his back safe dial smoothly with his own right hand, sets a "
        "canvas-bound 1919 Savannah-Antwerp maritime tally ledger flat on the mahogany counter, "
        "and slides a warm mug of black coffee beside it without smiling. "
        + sc(
            "W",
            "object",
            "obj_1919_bay_street_antwerp_tally",
            50,
            {
                "spatial_location": "marcel_bay_street_counter",
                "physical_condition": "authentic_1919_savannah_antwerp_brass_tally_ledger_confirming_rochefort_maritime_harbor_fees",
                "ownership_possession": "voluntarily_lent_by_uncompelled_marcel_for_sat_940am_panel",
            },
            "Uncompelled Marcel freely unlocked his Beat 3 back safe and lent his 1919 Savannah-Antwerp brass tally ledger to Katarina and Gabriel",
        )
        + "\n\nMARCEL\n"
        "Look at the irony standing right under this counter bulb, Katarina. Six weeks ago you "
        "leaned across this exact slab of mahogany and knotted my skull so I would hide my back "
        "safe and spit out fake Charleston receipts. Tonight nobody is pulling my strings, my "
        "shoulder sling is in the trash, and I am handing you my grandfather's 1919 Antwerp "
        "harbor tally ledger with my own two eyes wide open.\n"
        "Only spare me the smooth courtroom confidence before you walk out my stairs, both of "
        "you. Read me the ugly side straight. If this Belgian gentleman Rochefort wins his "
        "Tariff Stay at nine-forty tomorrow morning, does my Bay Street marine insurance freeze "
        "all over again right before Christmas?\n\n"
        "Gabriel does not soften his gaze an inch, resting one hand steady on the mahogany rail "
        "beside Marcel's brass scale while Raymond checks his quiet wristwatch.\n\n"
        "GABRIEL\n"
        "Yes, Marcel. Not your cellar deed, because Helena's 1790 patent stays bolted untouchable, "
        "yet a ninety-day Atlantic tariff freeze lets Antwerp reinsurers choke every overseas "
        "antique crate coming up the Savannah River until March. We are not feeding you sugar "
        "tonight because you earned the real odds on Tybee dock.\n\n"
        "MARCEL\n"
        "Good. I can work with honest odds; I only hate getting lied to in my own basement. Look "
        "at column four on page eleven, Raymond: Rochefort Maritime collected four percent off "
        "every Gulf-to-Savannah quarantine barge in October 1919, stamped right beside serial "
        "ANT-1919-74. That matches Lukas's mother's notebook to the single digit!\n\n"
        "RAYMOND\n"
        "And Judge Moreau just texted my phone, Miss Katarina: her clerk verified that Antwerp "
        "Notary Pieter De Vries booked a private eight-oh-five coffee walk along River Street "
        "Hotel's upper mezzanine corridor strictly alone while Rochefort reviews his Vienna wire "
        "inside Riverview Suite. Zero hotel staff assigned to that hallway until nine.\n\n"
        "MARCEL\n"
        "Take my 1919 ledger upstairs to Forsyth Square, Katarina, bring it back without water "
        "stains, and do not let Antwerp turn Bay Street into a pawnshop before noon. Go get "
        "some sleep, you two; nine-forty comes fast."
    )

    beat_150 = {
        "turn_metadata": {
            "beat_id": 150,
            "scene_title": "The Bay Street Measure",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-12-19T05:50:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 12:50 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 149 (05:25Z -> 05:50Z, Sat Dec 19 12:50 AM EST). 8h 50m remain to Sat Dec 19 9:40 AM EST Dual-Chair panel.",
            "why_cut_here": "Pays off a direct Season 1 Beat 3 thematic callback (Marcel voluntarily opening the exact back safe Katarina once compelled him over!), injects sharp grounded working-class friction over Bay Street's marine insurance, corroborates serial ANT-1919-74 on local Georgia paper, and confirms De Vries's strictly mortal-free 8:05 AM corridor window.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcel wants the unvarnished financial truth about his Bay Street marine insurance before lending his grandfather's 1919 ledger; Katarina and Gabriel want clean local corroboration of ANT-1919-74 without touching any mortal mind.",
                    "what_if_they_fail": "If Rochefort wins a 90-day Tariff Stay tomorrow morning, Marcel's international Bay Street crate underwriting chokes until March right after Vienna's freeze lifted.",
                    "why_now": "Nine hours remain before the Dual-Chair gavel, and Beatrice just confirmed De Vries's isolated 8:05 AM mezzanine window.",
                },
                "value_charge_flip": "season_1_debt: manipulated_proxy_safe -> freely_offered_equal_craft_ledger",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (8h 50m to Sat 9:40 AM EST); trg_s3_nola_1919_bouchard_probate_dock (7 days to Dec 26).",
                "someone_behaves_badly": "Marcel brings up Beat 3's compulsion bluntly under the counter lamp without smiling, refusing smooth reassurance and forcing Gabriel to confirm aloud that Bay Street's shipping insurance really is on the chopping block again.",
            },
            "core_problem": "IS: Winning Vienna did not spare Savannah's working artisans from Antwerp's new tariff squeeze, and Marcel remembers all too clearly how Katarina once used him in this very room; SHOULD: Katarina and Gabriel must honor his uncompelled candor and protect Bay Street cleanly at 9:40 AM.",
            "pressure_and_dilemma": "Katarina now carries both Camille's New Orleans wharf stakes AND Marcel's Bay Street livelihood into tomorrow's Dual-Chair panel, unable to sacrifice either.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Marcel's 1919 tally ledger links Gulf-to-Savannah quarantine barges straight to Rochefort Maritime and serial ANT-1919-74.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "8h 50m to Sat 9:40 AM EST; losing means a 90-day freeze choking Marcel's overseas marine crates.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Beatrice confirms Pieter De Vries walks River Street Hotel's deserted upper mezzanine strictly alone at 8:05 AM with zero mortal hotel staff present.",
                },
            ],
            "who_knows_what": {
                "npc_marcel": {
                    "knows": [
                        "His grandfather's 1919 Bay Street tally ledger corroborates Rochefort Maritime's 4% Gulf fee beside serial ANT-1919-74",
                        "A 90-day Tariff Stay tomorrow will choke his overseas antique crate underwriting until March even though his cellar deed stays safe",
                    ],
                    "falsely_believes": ["Rochefort is strictly a ruthless European marine underwriter playing hardball before Christmas"],
                    "hides": ["Quiet genuine respect that Gabriel and Katarina gave him the unvarnished truth instead of smooth promises"],
                    "must_not_know": ["That Katarina will plant a behavioral compulsion on immortal Antwerp Notary Pieter De Vries at 8:10 AM"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "River Street Hotel's upper mezzanine corridor has zero hotel staff assigned between 8:00 AM and 9:00 AM while De Vries walks alone",
                        "Marcel's 1919 ledger matches Lukas Steiner's ANT-1919-74 serial cleanly",
                    ],
                    "falsely_believes": ["Katarina simply plans a private diplomatic conversation with De Vries in the hotel hallway"],
                    "hides": ["Steady quiet pride watching Bay Street and Bull Street stand together"],
                    "must_not_know": ["Anything supernatural about Katarina's upcoming 8:10 AM corridor intercept"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Marcel voluntarily handed over his 1919 Bay Street ledger despite remembering Beat 3 clearly",
                        "De Vries's 8:05 AM corridor window is 100% clear of Savannah civilians",
                    ],
                    "falsely_believes": ["Exposing Gruber's Zurich indemnity tomorrow will be enough to break Rochefort's Stay cleanly before noon"],
                    "hides": ["Deep quiet tenderness wanting to bring Katarina home to Forsyth gallery before sunrise"],
                    "must_not_know": ["That Henri Delacroix is sending Olivier Lemaire onto Camille's Garden District doorstep at 6:10 AM CST tomorrow"],
                },
            },
            "cause_and_effect": "Marcel freely unlocks his Beat 3 back safe and confirms ANT-1919-74 on local Georgia paper -> Because Beatrice verifies Pieter De Vries's strictly mortal-free 8:05 AM mezzanine walk -> Katarina holds both hard Georgia corroboration and a clean zero-mortal window before tomorrow's Dual-Chair gavel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Cheerfully wave away his past trauma and tell Katarina everything is forgiven.",
                    "original_chosen_reaction": "Point directly to the exact mahogany counter where Beat 3 happened without smiling, demand the blunt financial downside for his marine insurance, and then hand over his grandfather's ledger cleanly once he gets an honest answer.",
                    "new_light_reframe": "Highlights the implicit craft-and-belonging theme without preaching: freely chosen solidarity built on unvarnished truth outlasts every compelled leash.",
                    "voice_fingerprint_check": "Gritty, sardonic Bay Street antique dealer who measures loyalty in clean bills, straight calipers, and honest odds.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing voluntarily on the customer side of Marcel's counter while he opens the safe with his own free hand measures the entire distance she traveled since Beat 1.",
                    "whole_life_pressure": "Must get honest sleep beside Gabriel in Forsyth gallery before waking at 7:15 AM for Helena's morning check-in and the 8:10 AM hotel corridor intercept.",
                    "sensory_perceptions": {
                        "sight": "Faded 1919 ink column reading 'ANT-1919-74 - Rochefort Maritime 4%' under Marcel's warm counter lamp.",
                        "hearing": "Faint night foghorn drifting across Bay Street cobbles outside.",
                        "touch_and_kinesthetics": "Worn canvas ledger binding rough against her Beat 59 scarred left palm.",
                        "smell": "Old cedar shavings, brass polish, and fresh black coffee.",
                        "taste": "Dry midnight air.",
                    },
                    "triggered_memories": ["Watching Marcel's brass caliper drop and ring on these exact floorboards in Beat 4 when her stacked leashes fractured."],
                    "emotions": {
                        "surface_emotion": "quiet_unflinching_respect",
                        "hidden_underlying_emotion": "fierce_resolve_not_to_let_antwerp_choke_bay_street_again",
                    },
                    "needs": ["Return to Forsyth gallery with Gabriel for quiet unarmored rest", "Prepare the exact guild trigger architecture for De Vries at 8:10 AM"],
                    "intentions": "Await player move returning upstairs to hearthlit Forsyth gallery with Gabriel at 1:25 AM EST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Marcel speak straight without fear affirms every hard choice since Tybee dock; his instinct now is to get Katarina warm beside Forsyth's hearth before dawn.",
                    "whole_life_pressure": "Seven hours before morning check-in with New Orleans and the hotel corridor flank watch.",
                    "sensory_perceptions": {
                        "sight": "Yellow counter lamp catching both Katarina's calm eyes and Marcel's steady hands.",
                        "hearing": "Raymond tapping Beatrice's quiet confirmation text shut.",
                        "touch_and_kinesthetics": "Cool night mist clinging to his wool coat.",
                        "smell": "Varnish, vinyl sleeves, and river fog.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing right beside this counter in Beat 3 furious at Katarina's stacked compulsions, contrasted with tonight's earned daylight trust."],
                    "emotions": {
                        "surface_emotion": "candid_grounded_steadiness",
                        "hidden_underlying_emotion": "deep_warm_desire_for_quiet_unguarded_hours_with_katarina_at_forsyth",
                    },
                    "needs": ["Walk Katarina back up to Forsyth Square", "Hold her close beside the hearth before Saturday's Dual-Chair storm"],
                    "intentions": "Lock eyes softly with Katarina as Marcel sends them home for the night.",
                    "internal_monologue": "Six weeks ago I wanted to drag her off this cellar floor by the collar. Tonight Marcel hands her his grandfather's ledger freely and sends us home to sleep. Come upstairs with me, Katarina.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_150_script},
        "player_handoff": {
            "active_dilemma": "Marcel lent his 1919 Savannah-Antwerp ledger freely and Beatrice confirmed Pieter De Vries's isolated 8:05 AM corridor window, leaving six quiet hours before Saturday morning's Dual-Chair reckoning.",
            "prompt": "Returning upstairs to hearthlit Forsyth Square gallery with Gabriel at 1:25 AM EST before fading cleanly into Saturday 7:15 AM morning coffee and Helena's New Orleans check-in wire, how do you meet him without a single guard left?",
        },
    }

    # =========================================================================
    # BEAT 151: Forsyth Square Gallery - Firelight Before the Gavel (Adult Intimacy #1)
    # =========================================================================
    move_151 = (
        "Advancing thirty-five minutes to Saturday 1:25 AM EST inside our quiet, hearthlit "
        "Forsyth Square upstairs gallery, I set Marcel's 1919 Bay Street ledger and Helena's "
        "Sworn Proxy neatly on the writing desk beside our brass house key and Gabriel's Beat 1 "
        "silver pocket watch. Turning straight into Gabriel's warm embrace with zero velvet walls "
        "left before tomorrow's Dual-Chair storm, I let his warm palms ease the travel wool off "
        "my shoulders as our lips meet slow and unhurried across jaw, throat, collarbone, and "
        "parted mouth, tracing my scarred left palm softly over his Beat 59 silver rib line in "
        "shared breath and equal weight before fading cleanly to black straight into Saturday "
        "morning at 7:15 AM EST over steaming chicory coffee as Helena's encrypted New Orleans "
        "wire rings sharp across the gallery."
    )

    beat_151_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, DEC 19, 2026 - 1:25 AM EST)\n\n"
        "Oak firelight glows steady across our bolted brass house key and Gabriel's Beat 1 silver "
        "pocket watch. Gabriel eases the dark travel wool off Katarina's shoulders, drawing her "
        "flush against his warm chest while his knuckles brush gently along her jaw and throat. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "deeply_fulfilled_new_orleans_devotion -> unguarded_hearthlit_savannah_devotion",
            },
            "Gabriel and Katarina shared unhurried, deeply consenting adult intimacy beside Forsyth gallery's hearth ahead of Saturday's Dual-Chair panel",
        )
        + "\n\nGABRIEL\n"
        "Eight hours until Antwerp and Vienna test every inch of Savannah, Katarina, and not a "
        "single clock in this bedroom gets a vote until sunrise. Come closer against my mouth "
        "and let my hands take all that Louisiana rain right out of your shoulders.\n"
        "Stay slow right here in the firelight, love. Let my lips linger warm along the curve "
        "of your neck and down into the soft hollow above your collarbone, feeling your pulse "
        "steady under my mouth while my palms slide warm along your waist and back beneath "
        "unbuttoned silk. Easy over that knitted left rib scar, just warm skin, quiet breath, "
        "and your parted lips meeting mine with zero armor and zero hurry between us.\n\n"
        "Katarina guides his warm hand gently along her waist as slow caresses and unhurried "
        "kisses deepen in amber firelight, matching Beat 59 and Beat 119 silver scars resting "
        "flush in unmasked adult parity. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "sharp_grounded_savannah_command -> centered_unarmored_parity_before_dawn",
            },
            "Katarina met Gabriel in full unguarded adult closeness before Saturday's Dual-Chair reckoning",
        )
        + "\n\nGABRIEL\n"
        "No fire escapes, no borrowed names, just you warm against my skin until morning light "
        "reaches our shutters.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (SATURDAY, DEC 19, 2026 - 7:15 AM EST / 6:15 AM CST)\n\n"
        "Crisp Saturday sun stripes two steaming chicory mugs beside Marcel's 1919 ledger as "
        "Beatrice's encrypted New Orleans receiver chimes briskly on the oak desk.\n\n"
        "HELENA (V.O.)\n"
        "Morning, Savannah! Drink your coffee fast, Katarina, because Henri Delacroix did not "
        "even wait for seven o'clock Central. Ten minutes ago Olivier Lemaire marched straight "
        "onto Camille's Garden District sidewalk serving that 1924 collateral tax accounting "
        "notice AND snapping a fresh parish affidavit certifying Camille has not signed Third "
        "Co-Executor consent!\n\n"
        "CAMILLE (V.O.)\n"
        "I kept my forged iron gate deadbolted, Madame Petrova, and caught Lemaire trying to "
        "photograph Adeline's bronze counter-seal through my studio glass! He wired that "
        "unsigned affidavit straight to Sebastian Rochefort five minutes ago, so watch your "
        "flank at nine-forty!\n\n"
        "GABRIEL\n"
        "That tells us exactly what Rochefort is holding in his breast pocket, Katarina. "
        "Fifty-five minutes until Pieter De Vries walks River Street Hotel's empty mezzanine "
        "strictly alone. Grab your wool coat; we make sure Antwerp's own guild seal opens "
        "Alois Gruber's Zurich ribbon before nine-forty."
    )

    beat_151 = {
        "turn_metadata": {
            "beat_id": 151,
            "scene_title": "Firelight Before the Gavel",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-12-19T12:15:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 7:15 AM EST / 6:15 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 25 minutes",
            "calendar_check": "Advances monotonically across night fade-to-black from Beat 150 (Sat Dec 19 05:50Z -> 12:15Z, Sat Dec 19 7:15 AM EST / 6:15 AM CST). 2h 25m remain to Sat 9:40 AM EST Dual-Chair panel; 55 minutes remain to De Vries's 8:10 AM corridor intercept.",
            "why_cut_here": "Delivers Chunk 12's first earned consensual adult sensual sequence (50% non-graphic soft-erotic literary prose paired with 50% crisp HBO fade-to-black) before cutting sharply into Saturday morning's urgent New Orleans wire revealing Lemaire just transmitted Camille's unsigned affidavit straight to Rochefort ahead of 9:40 AM.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim honest unguarded warmth before battle; at dawn Helena and Camille urgently warn Katarina that Lemaire just wired Rochefort a certified unsigned co-executor affidavit.",
                    "what_if_they_fail": "Walking into River Street Exchange blind to Lemaire's 6:10 AM affidavit would let Rochefort blindside Katarina's Antwerp play.",
                    "why_now": "Fifty-five minutes remain until De Vries steps alone into River Street Hotel's upper mezzanine at 8:10 AM.",
                },
                "value_charge_flip": "morning_clarity: peaceful_homecoming_rest -> live_two_city_counterstrike_alert",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (2h 25m to Sat 9:40 AM EST); trg_s3_nola_1919_bouchard_probate_dock (7 days to Dec 26).",
                "someone_behaves_badly": "Olivier Lemaire arrived at Camille's Garden District studio at 6:10 AM CST trying to photograph Adeline's bronze counter-seal through her glass while serving Delacroix's 1924 tax notice.",
            },
            "core_problem": "IS: Henri Delacroix just wired Sebastian Rochefort a fresh Orleans Parish affidavit certifying Camille has NOT signed joint consent, handing Rochefort live ammunition for 9:40 AM; SHOULD: Katarina must build an explicit, honest Exception 1 into her 8:10 AM guild trigger on Pieter De Vries knowing Rochefort already holds that exact paper.",
            "pressure_and_dilemma": "Because De Vries's Antwerp commercial secrecy oath genuinely bows to an unratified foreign estate affidavit, Katarina must pair her 8:10 AM trigger with a clean Exception 2 dissolution mechanism anchored in Beatrice's bell and Lukas Steiner's gray notebook.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Olivier Lemaire served Delacroix's 1924 tax notice at 6:10 AM CST and wired Rochefort a fresh Orleans Parish affidavit proving Camille has not yet executed joint consent.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "2h 25m to Sat 9:40 AM EST Dual-Chair panel; Savannah must answer both Rochefort's Stay and Lemaire's affidavit.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Rochefort now holds fresh Orleans Parish paper to weaponize at 9:40 AM unless De Vries exposes Gruber's Zurich indemnity first.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Olivier Lemaire served Delacroix's 1924 tax accounting notice on Camille at 6:10 AM CST and wired Rochefort a certified unsigned affidavit",
                        "Camille kept her forged iron gate deadbolted cleanly",
                    ],
                    "falsely_believes": ["Lemaire trying to photograph Adeline's bronze counter-seal was merely clumsy Syndicate intimidation"],
                    "hides": ["Sharp electric focus preparing to bring Maître Broussard into Camille's workshop at 8:00 AM CST"],
                    "must_not_know": ["That Adeline's bronze counter-seal physically matches the back clasp of Helena's Beat 1 sapphire brooch"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Lemaire served the 1924 tax notice and photographed her window from the public sidewalk",
                        "She warned Katarina immediately before Rochefort could ambush Savannah at 9:40 AM",
                    ],
                    "falsely_believes": ["Her 1842 workshop deed protects her from any fast parish auction"],
                    "hides": ["Unexpected warm respect realizing Katarina's warning last night saved her from opening her gate to Lemaire"],
                    "must_not_know": ["That Antwerp Maritime Receivership already holds the 1924 tax lien and can trigger a Tuesday Dec 22 auction"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Rochefort now holds Lemaire's fresh 6:10 AM affidavit proving Camille has not signed yet",
                        "Fifty-five minutes remain until Pieter De Vries steps alone into River Street Hotel's upper mezzanine at 8:10 AM",
                    ],
                    "falsely_believes": ["Katarina's 8:10 AM trigger on De Vries plus Lukas's notebook can settle Rochefort cleanly by 10:30 AM"],
                    "hides": ["Deep lingering warmth from their unguarded night before snapping cleanly into tactical guard"],
                    "must_not_know": ["That Sternberg will refuse to clear his Beat 23 Austrian customs bar until Dec 26 noon"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel share unguarded hearthlit closeness fading into Saturday 7:15 AM -> Because Helena and Camille warn them immediately that Lemaire just wired Rochefort Camille's unsigned affidavit -> Katarina heads to River Street Hotel's deserted 8:10 AM mezzanine knowing the exact Exception 1 Rochefort will throw back at De Vries.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Panic over Lemaire knocking at dawn and beg Savannah to fly back immediately.",
                    "original_chosen_reaction": "Keep her forged deadbolt shut, catch Lemaire's camera angle cold, and immediately feed Savannah crisp counter-intelligence before Rochefort can ambush them.",
                    "new_light_reframe": "Shows Camille actively leaning toward partnership through shared competence rather than helplessness.",
                    "voice_fingerprint_check": "Dry, self-possessed New Orleans craftswoman who answers intimidation with bolted iron and swift intelligence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking warm and unarmored beside Gabriel steadies her mind to razor sharpness; hearing Lemaire's affidavit gives her the exact fault line inside Pieter De Vries's guild pride.",
                    "whole_life_pressure": "Fifty-five minutes to reach River Street Hotel's deserted upper mezzanine before Pieter De Vries exits Riverview Suite at 8:10 AM.",
                    "sensory_perceptions": {
                        "sight": "Morning sun gleaming across Marcel's 1919 tally ledger and her Beat 59 scarred left palm.",
                        "hearing": "Helena and Camille's crisp twin voices chiming over Beatrice's New Orleans wire.",
                        "touch_and_kinesthetics": "Warm linen collar smooth over her newly knitted Beat 119 left-rib scar.",
                        "smell": "Fresh chicory coffee and lingering oak hearth smoke.",
                        "taste": "Rich black chicory.",
                    },
                    "triggered_memories": ["Planting trg_s3_lemaire_notarial_recusal_lock cleanly on culpable immortal Lemaire in Beat 135 with explicit Exception 1 and Exception 2."],
                    "emotions": {
                        "surface_emotion": "centered_morning_clarity",
                        "hidden_underlying_emotion": "quiet_anchored_warmth_paired_with_razor_antwerp_strategy",
                    },
                    "needs": ["Intercept culpable immortal Pieter De Vries strictly alone at 8:10 AM with zero Savannah mortals present", "Ensure Beatrice and Lukas know Exception 2's clean dissolution cue"],
                    "intentions": "Await player move advancing to River Street Hotel's deserted upper mezzanine at 8:10 AM EST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unguarded intimacy beside Forsyth's hearth leaves zero crack between them as Saturday's Dual-Chair battle opens.",
                    "whole_life_pressure": "Must guard the River Street Hotel stairwell cleanly at 8:05 AM so zero mortal hotel staff stumble into Katarina's corridor intercept.",
                    "sensory_perceptions": {
                        "sight": "Two coffee mugs steaming beside his closed Beat 1 silver pocket watch.",
                        "hearing": "Camille's dry Creole satisfaction noting she kept her forged deadbolt shut.",
                        "touch_and_kinesthetics": "Warm wool sleeves buttoned neatly over his Beat 59 silver rib scar.",
                        "smell": "Chicory coffee and crisp December air.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Guarding the wet Royal Street corner in Beat 135 while Katarina spoke cleanly to Olivier Lemaire."],
                    "emotions": {
                        "surface_emotion": "composed_morning_command",
                        "hidden_underlying_emotion": "deep_quiet_devotion_to_katarina",
                    },
                    "needs": ["Verify the upper hotel mezzanine stays 100% clear of Savannah mortals at 8:05 AM", "Walk beside Katarina into River Street Exchange at 9:35 AM"],
                    "intentions": "Grab both wool coats and check the clock toward River Street Hotel.",
                    "internal_monologue": "Fifty-five minutes until Pieter De Vries steps out of Riverview Suite. I will keep the stairwell spotless of every mortal clerk while Katarina lets Antwerp's own guild motto cut Alois Gruber's ribbon open.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_pieter_de_vries",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of proud Bruges-Antwerp mercantile guild honor bristle quietly at carrying Alois Gruber's unlisted Zurich indemnity inside his leather case.",
                    "whole_life_pressure": "Dislikes humid Georgia morning air and wants a brisk, solitary mezzanine walk before filing Rochefort's pre-hearing bundle at 8:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Red Zurich wax ribbon tucked tight inside his locked calfskin diplomatic case beside Antwerp's 1790 seal.",
                        "hearing": "Sebastian Rochefort speaking smoothly to Vienna on the suite telephone behind closed mahogany doors.",
                        "touch_and_kinesthetics": "Smooth brass case handle cold against his gloved palm.",
                        "smell": "Belgian roast coffee and river mist.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Arguing fiercely in 1998 New Orleans when a partner tried hiding a silent Vienna sponsor beneath his guild stamp."],
                    "emotions": {
                        "surface_emotion": "glacial_flemish_precision",
                        "hidden_underlying_emotion": "prickly_professional_distaste_for_rocheforts_unlisted_zurich_indemnity",
                    },
                    "needs": ["Deliver Rochefort's pre-hearing Antwerp tariff exhibits cleanly to Beatrice Moreau's clerk before 8:30 AM"],
                    "intentions": "Step alone into the quiet upper mezzanine corridor at 8:05 AM sharp.",
                    "internal_monologue": "Sebastian treats Antwerp's Scheldt guild seal like Alois Gruber's private doormat. Still, eight million Zurich francs buys a lot of silence, provided nobody asks to inspect the underlying voucher.",
                    "offscreen_activity": "Inside River Street Hotel's Riverview Suite, Antwerp Maritime Exchange Chief Notary Pieter De Vries locks Alois Gruber's wet-ink Zurich Indemnity Side-Letter beside Antwerp's 1790 Banker's Seal inside his diplomatic case ahead of his solitary 8:05 AM mezzanine walk.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_151_script},
        "player_handoff": {
            "active_dilemma": "Olivier Lemaire just wired Camille's unsigned affidavit straight to Sebastian Rochefort, while culpable 260-year-old Antwerp Chief Notary Pieter De Vries steps strictly alone into River Street Hotel's deserted upper mezzanine in fifty-five minutes.",
            "prompt": "Advancing fifty-five minutes to Saturday 8:10 AM EST inside River Street Hotel's deserted upper mezzanine corridor with Gabriel guarding the stairwell and zero Savannah mortals present, how do you plant trg_s3_devries_antwerp_escrow_echo strictly on Pieter De Vries?",
        },
    }

    # =========================================================================
    # BEAT 152: River Street Hotel Mezzanine - The Antwerp Guild Ledger (NEW TRIGGER #1)
    # =========================================================================
    move_152 = (
        "Advancing fifty-five minutes to Saturday morning at 8:10 AM EST inside River Street "
        "Hotel's hushed, completely deserted upper mezzanine corridor while Gabriel watches the "
        "stairwell ensuring zero Savannah mortals enter the hall, I step openly under my true "
        "legal name into culpable 260-year-old Antwerp Chief Notary Pieter De Vries's path as he "
        "exits Riverview Suite. Invoking his genuine 1690 Bruges-Antwerp guild motto, 'Scheldt "
        "Double-Entry, Zero Unlisted Principals,' I hold three calm seconds of eye contact and "
        "plant trg_s3_devries_antwerp_escrow_echo cleanly onto his mercantile honor: the instant "
        "Sebastian Rochefort moves his Joint Antwerp-New Orleans Gulf Tariff Stay on Magistrate "
        "Moreau's bench at 9:40 AM, De Vries's guild pride compels him to verify Scheldt serial "
        "ANT-1919-74 aloud and lay Alois Gruber's suppressed 2026 Zurich Indemnity Side-Letter "
        "flat onto open court record, suspending immediately under Exception One if Rochefort "
        "invokes the 1790 Antwerp-Vienna Sovereign Banker's Seal beside a verified Orleans Parish "
        "affidavit proving Third Co-Executor Camille Bouchard-Dupre has NOT executed joint "
        "consent, and dissolving cleanly to zero under Exception Two the instant Magistrate "
        "Beatrice Moreau strikes her oak chambers bell twice while uncompelled Lukas Steiner "
        "reads serial ANT-1919-74 aloud from his mother Ingrid's gray Viennese notebook."
    )

    beat_152_script = (
        "INT. RIVER STREET HOTEL - UPPER MEZZANINE CORRIDOR - MORNING (SATURDAY, DEC 19, 2026 - 8:10 AM EST)\n\n"
        "Tall riverfront sash windows spill pale winter sun across empty mahogany paneling. "
        "Pieter De Vries, forty-five in outward years with silver-rimmed spectacles, charcoal "
        "Flemish wool, and a locked calfskin case, halts two paces clear of Riverview Suite, "
        "his razor-cool gaze locking across three hushed seconds straight into Katarina's open "
        "eyes. "
        + sc(
            "W",
            "person_or_agent",
            "npc_pieter_de_vries",
            50,
            {
                "location": "river_street_hotel",
                "age": 260,
                "role": "antwerp_maritime_exchange_chief_notary_and_rochefort_second",
                "emotional": "glacial_flemish_precision -> bristling_guild_righteousness",
                "knowledge_gained": "katarina_petrova_cited_scheldt_1690_double_entry_guild_motto_face_to_face",
            },
            "Culpable 260-year-old Antwerp Chief Notary Pieter De Vries halted inside River Street Hotel's deserted upper mezzanine facing Katarina Petrova",
        )
        + " "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_devries_antwerp_escrow_echo",
            75,
            {
                "name": "Antwerp Chief Notary Escrow Disclosure & Double-Ledger Parity",
                "activation_status": "active",
                "condition": "Planted solely on culpable 260-year-old Antwerp Maritime Exchange Chief Notary Pieter De Vries inside River Street Hotel's deserted upper mezzanine (zero Savannah mortals present or touched), anchored in his 1690 Bruges-Antwerp mercantile guild honor: the instant Sebastian Rochefort introduces his Joint Antwerp-New Orleans Gulf Tariff Stay on Beatrice Moreau's bench at 9:40 AM, De Vries's guild pride compels him to verify Scheldt serial ANT-1919-74 aloud and lay Alois Gruber's suppressed 2026 Zurich Indemnity Side-Letter flat onto open court record.",
                "exceptions": [
                    "Exception 1: If Sebastian Rochefort invokes the 1790 Antwerp-Vienna Sovereign Banker's Seal alongside a verified Orleans Parish affidavit proving New Orleans Third Co-Executor Camille Bouchard-Dupre has NOT executed joint consent, De Vries's mercantile oath flips immediately to Antwerp commercial secrecy, sealing the side-letter back inside his case.",
                    "Exception 2: Dissolves cleanly to zero with no residue the instant Magistrate Beatrice Moreau strikes her oak chambers bell twice while uncompelled Appellate Fellow Lukas Steiner reads Antwerp Clearinghouse serial ANT-1919-74 aloud from his mother Ingrid's Beat 121 gray Viennese notebook.",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or New Orleans mortals may be compelled",
                    "Helena's ratified 1790 Bull Street and Bay Street Sanctuary Patent remains permanently inviolate",
                ],
                "intensity_driver": "1690_bruges_antwerp_guild_double_entry_pride_vs_gruber_zurich_secrecy",
                "cooldown_or_timer_hours": 3.0,
            },
            "Katarina planted trg_s3_devries_antwerp_escrow_echo strictly on culpable Antwerp immortal Pieter De Vries with zero Savannah mortals anywhere in the corridor",
            trigger_id="trg_s3_devries_antwerp_escrow_echo",
            targets=["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
        )
        + "\n\nDE VRIES\n"
        "You know our 1690 Bruges-Antwerp guild motto verbatim, Madame Petrova? 'Scheldt "
        "Double-Entry, Zero Unlisted Principals.' Remarkable, considering Sebastian Rochefort "
        "spent our entire flight across the Atlantic acting as if Antwerp's Chief Notary were "
        "a Belgian luggage porter carrying Zurich favors for Director Alois Gruber!\n"
        "Do not mistake guild discipline for Georgia charity, Madame. I am still filing "
        "Antwerp's Tariff Stay at Magistrate Moreau's clerk desk in twenty minutes. Yet if "
        "Sebastian stands before Geneva's live wire at nine-forty claiming spotless Antwerp "
        "neutrality while burying serial ANT-1919-74 and an eight-million-franc Zurich "
        "indemnity side-letter inside my case, my own Scheldt ledger oath demands I set that "
        "red ribbon squarely onto Judge Moreau's blotter myself!\n\n"
        "De Vries adjusts his silver-rimmed spectacles with brisk Flemish dignity, his gloved "
        "thumb resting cold along his brass briefcase clasp.\n\n"
        "DE VRIES\n"
        "Of course, should Sebastian invoke Antwerp's 1790 Sovereign Banker's Seal beside "
        "verified Orleans Parish proof that Clarisse Bouchard's Louisiana Third Co-Executor "
        "has refused signature, statutory Antwerp commercial secrecy binds my hand immediately "
        "and that side-letter goes straight back under lock. Now kindly clear my hallway, "
        "Madame Petrova; punctuality separates Antwerp from Vienna.\n\n"
        "De Vries marches briskly down the carpeted hall toward the brass elevator. Ten seconds "
        "later Gabriel steps quietly out from the empty stairwell arch beside Katarina, nodding "
        "once toward the sunlit river below.\n\n"
        "GABRIEL\n"
        "Zero hotel clerks on the floor, three clean seconds on a two-hundred-sixty-year-old "
        "Antwerp shark, and he just confirmed the exact sum sitting inside Gruber's Zurich "
        "pouch: eight million Swiss francs to rig Savannah's audit. And you heard him confirm "
        "Rochefort already holds Lemaire's morning affidavit for Exception One. Let us get "
        "straight to Beatrice Moreau and Lukas Steiner before nine-thirty so two bell strokes "
        "and Ingrid's gray notebook are loaded and ready."
    )

    beat_152 = {
        "turn_metadata": {
            "beat_id": 152,
            "scene_title": "The Antwerp Guild Ledger",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-12-19T13:10:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 8:10 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from Beat 151 (12:15Z -> 13:10Z, Sat Dec 19 8:10 AM EST). 1h 30m remain to Sat 9:40 AM EST Dual-Chair panel.",
            "why_cut_here": "Plants Chunk 12's first intricate new conditional trigger (trg_s3_devries_antwerp_escrow_echo) strictly on culpable 260-year-old immortal Pieter De Vries with zero Savannah mortals anywhere near the corridor, confirms Gruber's 8M-franc Zurich indemnity side-letter, and wires Exception 1 (Rochefort's 1790 seal + Lemaire's affidavit) and Exception 2 (Beatrice's bell + uncompelled Lukas Steiner reading Ingrid's Beat 121 gray notebook) for live courtroom collision in 90 minutes.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a precision guild-pride trigger on Pieter De Vries that exposes Gruber's 8M-franc Zurich indemnity without harming a single mortal; De Vries wants to preserve his Bruges-Antwerp mercantile pride.",
                    "what_if_they_fail": "Without De Vries opening the Zurich pouch on live Geneva record, Rochefort freezes Savannah's harbor for 90 days behind spotless Antwerp seals.",
                    "why_now": "De Vries only walks this deserted mezzanine alone for ten minutes before filing Rochefort's pre-hearing bundle ahead of 9:40 AM.",
                },
                "value_charge_flip": "antwerp_vulnerability: sealed_diplomatic_case -> live_guild_pride_fuse_armed",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (1h 30m to Sat 9:40 AM EST); trg_s3_devries_antwerp_escrow_echo (newly planted, 3h window); trg_s3_nola_1919_bouchard_probate_dock (7 days to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Sebastian Rochefort carries an unlisted 8M-franc Zurich indemnity from Alois Gruber inside Pieter De Vries's locked case while holding Lemaire's 6:10 AM unsigned affidavit as counter-armor; SHOULD: Katarina arms De Vries's own 1690 guild pride with a clean non-mortal off-switch so Savannah can expose Gruber and dissolve the rule cleanly before Rochefort cries foul.",
            "pressure_and_dilemma": "Even once De Vries exposes Gruber's 8M-franc indemnity, Rochefort's Exception 1 will immediately clamp Antwerp commercial secrecy back down unless Lukas Steiner and Beatrice capture serial ANT-1919-74 on open record cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Camille's unsigned Louisiana Third Co-Executor line forms the exact legal hinge of De Vries's Exception 1.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "1h 30m to Sat 9:40 AM EST Dual-Chair panel; De Vries just verified Gruber's 8M-franc Zurich indemnity.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Armed to collide head-on with trg_s3_devries_antwerp_escrow_echo inside Beatrice Moreau's courtroom at 9:40 AM.",
                },
                {
                    "trigger_id": "trg_s3_devries_antwerp_escrow_echo",
                    "status": "active_latent",
                    "targets": ["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly planted strictly on culpable immortal Pieter De Vries (zero Savannah mortals touched), linking serial ANT-1919-74 to Gruber's 8M-franc Zurich indemnity with explicit Exception 1 and Exception 2.",
                },
            ],
            "who_knows_what": {
                "npc_pieter_de_vries": {
                    "knows": [
                        "Katarina Petrova quoted his 1690 Bruges-Antwerp guild motto face to face in the hotel corridor",
                        "Sebastian Rochefort carries an 8M-franc Zurich indemnity side-letter from Alois Gruber inside his leather case",
                    ],
                    "falsely_believes": ["His fierce determination to expose Gruber's unlisted Zurich sponsor if Rochefort claims spotless neutrality is 100 percent his own seventeenth-century guild pride"],
                    "hides": ["Sharp wounded Antwerp arrogance resenting how Rochefort treats him like a bag-carrier"],
                    "must_not_know": ["That Katarina just planted trg_s3_devries_antwerp_escrow_echo on him with a two-bell + gray-notebook off-switch"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Alois Gruber secretly paid Rochefort Maritime 8 million Swiss francs in Zurich to stall Savannah's audit",
                        "Zero Savannah mortals entered the corridor during Katarina's three-second intercept",
                    ],
                    "falsely_believes": ["Exposing 8 million Zurich francs on Geneva's wire will break Gruber and Rochefort's partnership cleanly"],
                    "hides": ["Sharp admiration watching Katarina weave Ingrid Steiner's Beat 121 notebook into Exception 2"],
                    "must_not_know": ["That Mathilde von Sternberg will still hold his Austrian customs bar hostage until Dec 26 noon"],
                },
            },
            "cause_and_effect": "Katarina plants trg_s3_devries_antwerp_escrow_echo strictly on culpable immortal Pieter De Vries inside the deserted mezzanine -> Because De Vries confirms Gruber's 8M-franc Zurich indemnity while warning of Rochefort's Exception 1 -> Savannah enters the 9:40 AM Dual-Chair panel armed for a surgical courtroom collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_pieter_de_vries",
                    "obvious_cliche_reaction": "Turn glassy-eyed and monotonically obey every order like a zombie.",
                    "original_chosen_reaction": "Remain razor-sharp, prickly, and proudly Flemish, defending his own 1690 guild honor while briskly warning Katarina that statutory Antwerp commercial secrecy still binds him under Exception 1.",
                    "new_light_reframe": "Preserves the core intellectual-compulsion aesthetic: target retains full adult intelligence, pride, and legal teeth.",
                    "voice_fingerprint_check": "Crisp seventeenth-century Bruges-Antwerp mercantile jurist obsessed with double-entry books and punctuality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Planting a clean, reversible rule strictly on a 260-year-old culpable Old-World notary without touching one Savannah civilian satisfies her sharpest strategic intellect while honoring every vow made to Helena.",
                    "whole_life_pressure": "Ninety minutes until Beatrice Moreau strikes the 9:40 AM Dual-Chair gavel inside River Street Exchange.",
                    "sensory_perceptions": {
                        "sight": "Sunlight glinting off Pieter De Vries's silver-rimmed spectacles as he marches toward the brass elevator.",
                        "hearing": "Elevator chime sounding softly down the empty paneled hall.",
                        "touch_and_kinesthetics": "Warm river light against her wool sleeve; Beat 59 left-palm scar steady.",
                        "smell": "Mahogany polish and faint Belgian coffee.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Planting trg_hofer_bruckner_seal_countersign in Vienna and dissolving it cleanly before Hofer even felt a residue."],
                    "emotions": {
                        "surface_emotion": "ice_clear_tactical_poise",
                        "hidden_underlying_emotion": "keen_anticipation_for_the_940am_dual_chair_showdown",
                    },
                    "needs": ["Brief Beatrice Moreau on Exception 2's two-bell cue", "Take Helena's seat inside River Street Exchange at 9:35 AM sharp"],
                    "intentions": "Await player move advancing to River Street Exchange Magistrate Chambers at 9:35 AM EST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Katarina outmaneuver an Antwerp notary without risking a single Savannah bystander keeps his loyalty rock-solid.",
                    "whole_life_pressure": "In ninety minutes Alois Gruber and Sebastian Rochefort will dangle his Season 1 Beat 23 Austrian customs bar in open court.",
                    "sensory_perceptions": {
                        "sight": "Empty riverfront hallway gleaming spotless behind De Vries's retreating back.",
                        "hearing": "Distant harbor barge horn rolling low off Savannah River.",
                        "touch_and_kinesthetics": "Closed silver pocket watch warm inside his coat pocket.",
                        "smell": "Fresh wax and river breeze.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on Beatrice's marble floor in Beat 118 waiting for the tenth Vienna stroke to clear 1919."],
                    "emotions": {
                        "surface_emotion": "watchful_iron_steadiness",
                        "hidden_underlying_emotion": "cold_readiness_to_face_rochefort_and_gruber_without_flinching",
                    },
                    "needs": ["Walk straight to River Street Exchange with Katarina", "Stand cleanly at her shoulder when the 9:40 AM bell rings"],
                    "intentions": "Escort Katarina down the empty back stair straight toward River Street Exchange.",
                    "internal_monologue": "Eight million Swiss francs tucked inside a 'neutral' Antwerp commissioner's case. Wait until Mathilde von Sternberg hears that figure come straight out of Pieter De Vries's own mouth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_152_script},
        "player_handoff": {
            "active_dilemma": "trg_s3_devries_antwerp_escrow_echo is cleanly armed strictly on culpable immortal Pieter De Vries confirming Gruber's 8M-franc Zurich indemnity, with Rochefort holding Lemaire's fresh morning affidavit for Exception 1.",
            "prompt": "Advancing eighty-five minutes to Saturday 9:35 AM EST inside sunlit River Street Exchange Magistrate Chambers five minutes before the Dual-Chair bell, how do you take Sovereign Eighth Peer Helena's Sworn Proxy seat opposite Sebastian Rochefort and Pieter De Vries?",
        },
    }

    return [
        (move_149, beat_149),
        (move_150, beat_150),
        (move_151, beat_151),
        (move_152, beat_152),
    ]


def _build_beats_153_to_156() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 153-156: The Saturday 9:40 AM EST Dual-Chair Parity reckoning inside
    Savannah's River Street Exchange: Katarina taking Helena's Sworn Proxy chair;
    trg_s3_devries_antwerp_escrow_echo firing live to expose Gruber's 8M-franc Zurich
    indemnity before colliding with Rochefort's Exception 1; Beatrice's two bell strokes and
    uncompelled Lukas Steiner's Beat 121 gray notebook cleanly expiring De Vries's rule via
    Exception 2; and Mathilde von Sternberg locking New Trigger #2
    (trg_s3_gulf_atlantic_escrow_parity_clock) for a hard 7-day Dec 26 convergence."""

    # =========================================================================
    # BEAT 153: River Street Exchange - Five Minutes to Dual-Chair
    # =========================================================================
    move_153 = (
        "Advancing eighty-five minutes to Saturday morning at 9:35 AM EST (8:35 AM CST / 3:35 PM "
        "CET) inside sunlit River Street Exchange Magistrate Chambers, I step openly under my "
        "true legal name into Sovereign Eighth Peer Helena's Sworn Proxy chair beside Gabriel, "
        "laying Helena's red-waxed Savannah proxy and Marcel's 1919 Bay Street ledger cleanly on "
        "the oak rail. Checking that uncompelled Dr. Margot Beauchamp, Marcel, Raymond Cleary, "
        "and Lukas Steiner holding his mother's gray Viennese notebook sit clear in the gallery, "
        "I meet Sebastian Rochefort and Pieter De Vries across Beatrice Moreau's bench as the "
        "three-continent diplomatic speaker clicks live to New Orleans, Vienna, and Lake Geneva."
    )

    beat_153_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (SATURDAY, DEC 19, 2026 - 9:35 AM EST / 8:35 AM CST / 3:35 PM CET)\n\n"
        "Clear Georgia river light spills across polished oak benches. Sebastian Rochefort, "
        "early forties in outward appearance with immaculate Flemish tailoring and gold cufflinks, "
        "glances coolly from Katarina's Beat 59 scarred left palm to Helena's waxed proxy while "
        "Pieter De Vries sets his locked diplomatic case squarely beside his knee. "
        + sc(
            "M",
            "person_or_agent",
            "npc_sebastian_rochefort",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "razor_poised_savannah_landfall -> silky_condescending_assurance",
                "knowledge_gained": "katarina_seated_as_sworn_savannah_proxy_while_helena_stays_in_new_orleans_with_camille",
            },
            "Sebastian Rochefort took his Dual-Chair seat inside River Street Exchange facing Katarina Petrova seated as Helena's Sworn Savannah Proxy",
        )
        + "\n\nROCHEFORT\n"
        "Good morning, Magistrate Moreau, and compliments to your winter sunlight. How "
        "fascinating to see Katarina Petrova seated inside Clarisse Bouchard's Eighth Chair "
        "waving a fresh power of attorney while Mademoiselle Helena hides four states west "
        "chasing estranged Louisiana cousins. Does Georgia truly expect Antwerp and Vienna to "
        "arbitrate Atlantic shipping tariffs with a proxy who owns zero Bouchard blood?\n\n"
        "BEATRICE\n"
        "Mind your manners inside Chatham County chambers, Monsieur Rochefort. Sovereign Eighth "
        "Peer Helena Bouchard executed a verified proxy under her ratified 1790 seal, attested "
        "on my docket last night and live on this wire right now. New Orleans, Geneva, Vienna: "
        "confirm presence before I strike nine-forty.\n\n"
        "HELENA (V.O.)\n"
        "Sovereign Eighth Peer Helena Bouchard present live from New Orleans beside Third "
        "Co-Executor Dr. Camille Bouchard-Dupre. My Sworn Proxy carries my full voice, "
        "Monsieur Rochefort, and if you think Savannah looks away from Louisiana today, you "
        "misread both cities.\n\n"
        "STERNBERG (V.O.)\n"
        "House Sternberg present live from Vienna. Spare us parlor insults, Sebastian; we "
        "convened Dual-Chair Parity because your Antwerp brokerage hid four percent Gulf "
        "equity yesterday.\n\n"
        "GRUBER (V.O.)\n"
        "And remind Monsieur Gabriel sitting beside Katarina why punctuality matters today, "
        "Mathilde. Until this First Biennial Audit clears cleanly, Gabriel's Tybee Island "
        "Austrian customs bar remains bolted shut across Europe. One ninety-day Tariff Stay "
        "today, and he spends spring staring at Savannah brick.\n\n"
        "CELESTE (V.O.)\n"
        "Do stop rattling customs stamps from Vienna, Alois; my two-year censure still lets me "
        "count every conflict of interest on Geneva's floor. Read the clock, Beatrice.\n\n"
        "GABRIEL\n"
        "Keep my Austrian customs stamp locked in your drawer, Alois; nobody in this room "
        "trades Clarisse Bouchard's Gulf slips for a Vienna ticket. Five minutes are up, Judge "
        "Moreau. Let Monsieur Rochefort put his Antwerp paper on the oak."
    )

    beat_153 = {
        "turn_metadata": {
            "beat_id": 153,
            "scene_title": "Five Minutes to Dual-Chair",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-19T14:35:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 9:35 AM EST / 8:35 AM CST / 3:35 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Beat 152 (13:10Z -> 14:35Z, Sat Dec 19 9:35 AM EST). 5 minutes remain to the 9:40 AM EST Dual-Chair gavel.",
            "why_cut_here": "Seats every stakeholder across three time zones (Savannah courtroom, New Orleans speaker with Helena & Camille listening, Vienna & Geneva wire), delivers sharp character friction from Rochefort and Gruber baiting Gabriel's Beat 23 customs bar, and primes the live trigger collision on the stroke of 9:40 AM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rochefort and Gruber want to invalidate Katarina's proxy standing and dangle Gabriel's customs bar to force a 90-day Tariff Stay; Katarina, Beatrice, and Gabriel want the hearing opened clean so De Vries's guild fuse can fire.",
                    "what_if_they_fail": "Letting Rochefort disqualify Katarina's proxy hands Antwerp an immediate default freeze without ever opening De Vries's diplomatic case.",
                    "why_now": "Five minutes remain before the 9:40 AM EST Dual-Chair deadline expires.",
                },
                "value_charge_flip": "panel_control: antwerp_condescension -> courtroom_quorum_locked_for_collision",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (5m to Sat 9:40 AM EST); trg_s3_devries_antwerp_escrow_echo (active, ready to fire); trg_s3_nola_1919_bouchard_probate_dock (Camille listening live).",
                "someone_behaves_badly": "Sebastian Rochefort smoothly sneers at Katarina for lacking Bouchard bloodline while Alois Gruber needles Gabriel publicly over his locked Beat 23 Austrian customs bar.",
            },
            "core_problem": "IS: Antwerp and Vienna expect to freeze Savannah's spring arbitration behind spotless notary seals while Camille listens live from New Orleans to see whether Katarina blinks; SHOULD: Katarina and Beatrice hold courtroom discipline straight to 9:40 AM.",
            "pressure_and_dilemma": "Any sign of hesitation or private compromise to clear Gabriel's bar instantly loses Camille Bouchard-Dupre on the live New Orleans speaker.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena and Camille listen live over the encrypted speaker, judging whether Savannah defends New Orleans without blinking.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "335.92h / 336.0h elapsed (5m to 9:40 AM EST); Dual-Chair Parity convenes on open record with Katarina seated under Helena's Sworn Proxy.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Rochefort prepares to lodge his Joint Antwerp-New Orleans Tariff Stay straight onto Beatrice's bench at 9:40 AM.",
                },
                {
                    "trigger_id": "trg_s3_devries_antwerp_escrow_echo",
                    "status": "active_latent",
                    "targets": ["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Pieter De Vries sits two feet from Rochefort clutching the locked diplomatic case holding Gruber's 8M-franc Zurich indemnity side-letter.",
                },
            ],
            "who_knows_what": {
                "npc_sebastian_rochefort": {
                    "knows": [
                        "Katarina Petrova sits under Helena's attested Sworn Proxy while Helena and Camille listen live from New Orleans",
                        "He holds both his 1790 Antwerp-Vienna Banker's Seal and Olivier Lemaire's fresh 6:10 AM Orleans Parish unsigned affidavit",
                    ],
                    "falsely_believes": ["Pieter De Vries will keep Alois Gruber's 8M-franc Zurich indemnity safely buried inside his locked case"],
                    "hides": ["Cold amusement already holding a Saturday dusk flight charter down to New Orleans"],
                    "must_not_know": ["That Katarina planted trg_s3_devries_antwerp_escrow_echo on Pieter De Vries eighty-five minutes ago"],
                },
                "npc_pieter_de_vries": {
                    "knows": [
                        "Alois Gruber just spoke on Geneva's wire pretending Haus Bruckner is an impartial bystander while De Vries carries Gruber's 8M-franc Zurich indemnity inside his leather case",
                        "Beatrice Moreau's brass chambers bell sits directly across the oak rail beside Lukas Steiner's gray notebook",
                    ],
                    "falsely_believes": ["His mounting disgust at Gruber and Rochefort's silence is purely his own 1690 guild conscience"],
                    "hides": ["Sharp simmering annoyance tightening along his silver-rimmed spectacles"],
                    "must_not_know": ["That Katarina planted an explicit trigger on him at 8:10 AM"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina briefed her on Exception 2's exact clean release cue: two crisp bell strokes paired with uncompelled Lukas Steiner reading serial ANT-1919-74 from Ingrid's notebook",
                        "All Savannah civilians in the gallery remain 100 percent uncompelled",
                    ],
                    "falsely_believes": ["Exposing Gruber's Zurich indemnity will knock Rochefort out of Co-Chair contention completely"],
                    "hides": ["Razor judicial focus resting her hand inches from the oak chambers bell"],
                    "must_not_know": ["That Mathilde von Sternberg will still retain Rochefort as provisional Co-Chair until Dec 26 noon"],
                },
            },
            "cause_and_effect": "Katarina takes Helena's Sworn Proxy chair cleanly inside River Street Exchange -> Because Beatrice locks the three-continent quorum while Gruber baits Gabriel's customs bar -> The stage is set for Rochefort's Tariff Stay to collide head-on with De Vries's guild rule at 9:40 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "obvious_cliche_reaction": "Explode in rage that Helena dared send a proxy instead of appearing in person.",
                    "original_chosen_reaction": "Admire Savannah's winter sunlight with silky Flemish condescension and needle Katarina's lack of Bouchard bloodline while keeping his Antwerp seals crisp.",
                    "new_light_reframe": "Makes Rochefort a chillingly suave institutional adversary distinct from both Gruber's Habsburg frost and Delacroix's Creole velvet.",
                    "voice_fingerprint_check": "Polished Antwerp-Brussels maritime aristocrat using dry, smiling legal precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gabriel refuse calmly to trade Camille's wharf for his Austrian passport stamp makes her scarred left palm steady as stone on the oak rail.",
                    "whole_life_pressure": "Two minutes to Rochefort's formal motion; must time her guild cue to Pieter De Vries cleanly without speaking a single syllable toward any Savannah mortal.",
                    "sensory_perceptions": {
                        "sight": "Red Zurich wax faintly peeking beside the brass lock of Pieter De Vries's briefcase.",
                        "hearing": "Celeste's crisp Geneva rasp cutting cleanly across Alois Gruber's Vienna frost.",
                        "touch_and_kinesthetics": "Warm oak rail beneath her Beat 59 scarred left palm; Beat 119 left-rib scar steady under wool.",
                        "smell": "Old Savannah oak, river breeze, and cedar archive paper.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Standing on Palais Bruckner's green marble in Beat 118 waiting for the tenth chime to strike."],
                    "emotions": {
                        "surface_emotion": "ice_calm_sovereign_proxy_poise",
                        "hidden_underlying_emotion": "fierce_determination_to_win_camilles_respect_live_on_this_wire",
                    },
                    "needs": ["Trigger Pieter De Vries's guild disclosure the instant Rochefort moves his Tariff Stay", "Watch closely for Rochefort's Exception 1 counter-stroke"],
                    "intentions": "Await player move pressing Pieter De Vries as Rochefort lodges his 9:40 AM Tariff Stay.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Letting Alois Gruber's customs taunt bounce off without a flicker proves openly to both Katarina and Camille that he stands wholly on principle.",
                    "whole_life_pressure": "His Beat 23 Austrian customs bar stays openly weaponized across the Atlantic wire.",
                    "sensory_perceptions": {
                        "sight": "Uncompelled Lukas Steiner holding Ingrid's gray notebook ready beside Margot and Marcel in the sunlit gallery.",
                        "hearing": "Beatrice Moreau's quiet breathing poised before the 9:40 bell.",
                        "touch_and_kinesthetics": "Warm linen over his Beat 59 silver rib scar.",
                        "smell": "Polished oak and fresh ink.",
                        "taste": "Dry chicory.",
                    },
                    "triggered_memories": ["Standing at this exact rail during Beat 118 when Beatrice cracked open Hofmann's safe on the fourth stroke."],
                    "emotions": {
                        "surface_emotion": "granite_unbothered_calm",
                        "hidden_underlying_emotion": "razor_alertness_tracking_rocheforts_breast_pocket_for_lemaires_affidavit",
                    },
                    "needs": ["Back Katarina's floor play cleanly", "Track Rochefort's hands for Exception 1"],
                    "intentions": "Watch Sebastian Rochefort's right hand the second he opens his Tariff Stay folder.",
                    "internal_monologue": "Go ahead, Alois, wave my customs stamp all morning. In two minutes Pieter De Vries is going to hand Mathilde von Sternberg your eight-million-franc Zurich receipt.",
                },
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total patrician certainty in Antwerp's paperwork blinds him completely to De Vries's quiet guild-pride fuse.",
                    "whole_life_pressure": "Must lock his Tariff Stay cleanly before boarding his Saturday evening flight to New Orleans.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm dark eyes holding his without flinching across six feet of oak.",
                        "hearing": "Helena Bouchard confirming Camille sits beside her in New Orleans.",
                        "touch_and_kinesthetics": "Crisp Antwerp vellum smooth inside his leather portfolio.",
                        "smell": "Georgia river oak and Belgian cologne.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Alois Gruber assuring him over Zurich cognac that Savannah's proxy would fold once Lemaire's affidavit landed."],
                    "emotions": {
                        "surface_emotion": "silky_unhurried_assurance",
                        "hidden_underlying_emotion": "sharp_enjoyment_testing_katarina_petrovas_legendary_composure",
                    },
                    "needs": ["Enter the Joint Antwerp-New Orleans Gulf Tariff Stay at 9:40 AM sharp", "Freeze Savannah's spring arbitration for 90 days"],
                    "intentions": "Rise cleanly on the stroke of 9:40 AM and lay his Tariff Stay flat on Beatrice Moreau's bench.",
                    "internal_monologue": "Lovely composure, Katarina Petrova. Let us see how steady your scarred palm looks sixty seconds from now when I seal Savannah's spring harbor until March.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_153_script},
        "player_handoff": {
            "active_dilemma": "9:40 AM EST strikes inside River Street Exchange as Sebastian Rochefort rises to enter his Joint Antwerp-New Orleans Gulf Tariff Stay live before Geneva, Vienna, and New Orleans.",
            "prompt": "Holding completely clear of every Savannah mortal in the gallery at 9:42 AM EST, how do you trigger Pieter De Vries's 1690 guild pride the instant Rochefort moves his Tariff Stay, and brace for Rochefort's Exception 1 counter-stroke?",
        },
    }

    # =========================================================================
    # BEAT 154: River Street Exchange - The Indemnity Ribbon Collides (COLLISION #1)
    # =========================================================================
    move_154 = (
        "Holding my ground calmly two minutes past the 9:40 AM EST bell as Sebastian Rochefort "
        "lays his Joint Antwerp-New Orleans Gulf Tariff Stay onto Magistrate Moreau's bench to "
        "freeze Savannah's spring arbitration for ninety days, I keep my Beat 59 scarred left "
        "palm resting flat on the oak rail without speaking a word to any Savannah mortal. "
        "Turning my calm gaze directly onto Pieter De Vries, I ask him dryly whether the 1690 "
        "Scheldt Clearinghouse really certifies an impartial Antwerp Tariff Stay while hiding "
        "serial ANT-1919-74 and an unlisted Zurich indemnity ribbon from Haus Bruckner inside "
        "his leather case. As trg_s3_devries_antwerp_escrow_echo fires live, I stay razor-still "
        "watching Sebastian Rochefort slam his 1790 Antwerp-Vienna Sovereign Banker's Seal "
        "beside Olivier Lemaire's fresh morning New Orleans affidavit to trip Exception One."
    )

    beat_154_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (SATURDAY, DEC 19, 2026 - 9:42 AM EST)\n\n"
        "The brass wall clock passes nine-forty. Sebastian Rochefort lays his crimson-sealed "
        "Tariff Stay squarely onto Beatrice Moreau's blotter. Instantly beside him, Pieter De "
        "Vries's gloved hand halts dead over his briefcase clasp; snapping both brass locks "
        "open, De Vries lifts out a crisp red-ribboned Zurich side-letter and lays it flat in "
        "front of Beatrice Moreau's microphone. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_devries_antwerp_escrow_echo",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "peak_guild_pride_disclosure_colliding_with_exception_1",
            },
            "trg_s3_devries_antwerp_escrow_echo fired live on Beatrice Moreau's bench, compelling Pieter De Vries to expose Alois Gruber's 8M-franc Zurich indemnity side-letter",
            trigger_id="trg_s3_devries_antwerp_escrow_echo",
            targets=["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
        )
        + "\n\nDE VRIES\n"
        "No, Sebastian! Antwerp does not stamp a ninety-day Gulf Tariff Stay claiming spotless "
        "neutrality while burying an unlisted Viennese sponsor beneath our guild crest! "
        "Magistrate Moreau, log Scheldt Clearinghouse serial ANT-1919-74 onto Geneva's open "
        "transcript alongside this original wet-ink December sixth Zurich Indemnity Side-Letter: "
        "Director Alois Gruber of Haus Bruckner pledged eight million Swiss francs to Rochefort "
        "Maritime specifically to stall Savannah's First Biennial Audit until spring!\n\n"
        "CELESTE (V.O.)\n"
        "Eight million Swiss francs in hidden Zurich indemnity paid straight from Haus Bruckner "
        "to an allegedly neutral commissioner?! Hear that, Mathilde?! That is flat bribery on "
        "Lake Geneva's parliamentary record!\n\n"
        "STERNBERG (V.O.)\n"
        "Alois Gruber, did you seriously wire Antwerp eight million francs behind House "
        "Sternberg's back three days after signing our Vienna roll-call?!\n\n"
        "Every drop of Flemish warmth vanishes from Sebastian Rochefort's face. Moving with "
        "surgical, lethal precision, he draws a heavy gold-and-ebony 1790 Antwerp-Vienna "
        "Sovereign Banker's Seal from his inner coat and slams it onto Beatrice's oak directly "
        "beside Olivier Lemaire's fresh 6:10 AM Orleans Parish certified affidavit straight in "
        "Pieter De Vries's line of sight. "
        + sc(
            "W",
            "object",
            "obj_2026_gruber_zurich_indemnity_letter",
            75,
            {
                "spatial_location": "river_street_exchange_magistrate_blotter_contested",
                "physical_condition": "wet_ink_dec_6_zurich_indemnity_side_letter_8m_francs_signed_alois_gruber",
                "ownership_possession": "exposed_aloud_by_de_vries_then_reclaimed_under_exception_1",
            },
            "Alois Gruber's 8M-franc Zurich Indemnity Side-Letter was read verbatim onto Geneva's record before Rochefort tripped Exception 1",
        )
        + "\n\nROCHEFORT\n"
        "Clever little guild-pride snare you slipped into my notary's collar this morning, "
        "Katarina Petrova, even if you forgot one statutory wall! Look down at the oak, Pieter: "
        "Antwerp's 1790 Sovereign Banker's Seal paired with Orleans Parish's certified six-ten "
        "affidavit proving Louisiana Third Co-Executor Dr. Camille Bouchard-Dupre has NOT "
        "signed joint consent! Under Antwerp commercial secrecy, your disclosure suspends "
        "immediately! Seal that private Zurich voucher back inside your case!\n\n"
        "Pieter De Vries snaps board-stiff staring at the 1790 gold seal beside Lemaire's "
        "parish stamp, both gloved hands reaching mechanically to sweep the red-ribboned "
        "Zurich side-letter back off Beatrice's blotter.\n\n"
        "DE VRIES\n"
        "Unratified foreign co-executor verified under 1790 Sovereign Banker's Seal! Statutory "
        "Antwerp secrecy overrides double-entry disclosure! Magistrate Moreau, I withdraw the "
        "Zurich side-letter as privileged commercial correspondence!\n\n"
        "GABRIEL\n"
        "Too late to erase what three continents just heard, Sebastian! Judge Moreau, strike "
        "your bell twice right now, and Lukas, open your mother's gray Viennese notebook to "
        "page nineteen!"
    )

    beat_154 = {
        "turn_metadata": {
            "beat_id": 154,
            "scene_title": "The Indemnity Ribbon Collides",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-19T14:42:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 9:42 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from Beat 153 (14:35Z -> 14:42Z, Sat Dec 19 9:42 AM EST). Live inside the 9:40 AM Dual-Chair panel.",
            "why_cut_here": "Executes Chunk 12's first explosive live multi-trigger collision: trg_s3_devries_antwerp_escrow_echo fires to expose Alois Gruber's 8M-franc Zurich indemnity side-letter live before Sternberg and Celeste, then immediately collides head-on with Rochefort's Exception 1 (1790 Antwerp Banker's Seal + Lemaire's 6:10 AM unsigned Camille affidavit), cutting right as Gabriel cues Exception 2's clean dissolution.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Gruber's 8M-franc Zurich bribe nailed onto Geneva's open wire via De Vries; Rochefort wants to invoke Exception 1's commercial secrecy immediately to retract the paper and accuse Savannah of tampering.",
                    "what_if_they_fail": "If De Vries stays locked under Exception 1's unnatural rigidity, Rochefort cries compulsion in front of Geneva and invalidates the entire transcript.",
                    "why_now": "De Vries's gloved fingers are literally sweeping the Zurich side-letter back into his briefcase while Geneva's microphones stay live.",
                },
                "value_charge_flip": "evidentiary_shock: antwerp_purity_shattered -> rochefort_exception_1_clampdown",
                "active_opposition_and_clock": "trg_s3_devries_antwerp_escrow_echo (firing -> collided with Exception 1); trg_s3_atlantic_commissioner_reciprocity_veto & trg_s3_atlantic_eighth_seat_governance_audit (live on Beatrice's bench); trg_s3_nola_1919_bouchard_probate_dock (Camille's unsigned status just weaponized).",
                "someone_behaves_badly": "Sebastian Rochefort exposes Katarina's guild snare aloud before three continents while slamming Antwerp's 1790 Banker's Seal onto Beatrice's bench to bury Gruber's 8M-franc bribe behind commercial privilege.",
            },
            "core_problem": "IS: De Vries exposed Gruber's 8M-franc Zurich indemnity aloud before Geneva, yet Rochefort's Exception 1 just snapped De Vries back into rigid Antwerp secrecy; SHOULD: Beatrice and uncompelled Lukas Steiner must immediately trigger Exception 2 so De Vries is freed cleanly and ANT-1919-74 stands permanently on independent daylight proof.",
            "pressure_and_dilemma": "Leaving De Vries stiff under Exception 1 lets Rochefort void the transcript for covert interference; dissolving De Vries via Exception 2 frees his mind yet leaves the physical Zurich letter back inside Antwerp's briefcase.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Olivier Lemaire's 6:10 AM certified affidavit proving Camille has not signed just collided straight into Savannah's Dual-Chair hearing as Rochefort's Exception 1 weapon.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber's 8M-franc Zurich indemnity just exploded live in front of Mathilde von Sternberg.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Celeste uses De Vries's disclosure to denounce Gruber's bribery on Geneva's parliamentary floor.",
                },
                {
                    "trigger_id": "trg_s3_devries_antwerp_escrow_echo",
                    "status": "firing",
                    "targets": ["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Fired live exposing Gruber's 8M-franc Zurich indemnity side-letter, then collided directly with Rochefort's Exception 1 (1790 Banker's Seal + Lemaire's unsigned Camille affidavit).",
                },
            ],
            "who_knows_what": {
                "npc_sebastian_rochefort": {
                    "knows": [
                        "Katarina planted a guild-pride compulsion on Pieter De Vries before the hearing",
                        "His 1790 Antwerp Banker's Seal plus Lemaire's affidavit just tripped Exception 1 forcing De Vries to reclaim the physical letter",
                    ],
                    "falsely_believes": ["Reclaiming the physical Zurich voucher as privileged commercial paper lets him bury serial ANT-1919-74 from Geneva's record"],
                    "hides": ["Chilled fury realizing Mathilde von Sternberg just heard the exact eight-million-franc figure aloud"],
                    "must_not_know": ["That uncompelled Lukas Steiner holds independent Viennese proof of ANT-1919-74 in his mother's Beat 121 gray notebook"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Director Alois Gruber secretly pledged 8 million Swiss francs in Zurich to Rochefort Maritime three days after Vienna's roll-call",
                        "Rochefort just produced a verified Orleans Parish affidavit confirming New Orleans Third Co-Executor Camille has not signed yet",
                    ],
                    "falsely_believes": ["Both Gruber AND Savannah are playing ruthless games while House Sternberg holds the sole adult gavel"],
                    "hides": ["Icy aristocratic fury at Alois Gruber paired with sharp determination to bind both sides under a seven-day Christmas deadline"],
                    "must_not_know": ["That Delacroix and Rochefort already bought a 1924 tax lien on Camille's workshop to auction it Tuesday"],
                },
                "npc_pieter_de_vries": {
                    "knows": [
                        "He just read Gruber's 8M-franc Zurich indemnity aloud across three continents",
                        "Seeing the 1790 Banker's Seal beside Lemaire's affidavit forced his hands sharply back onto commercial secrecy",
                    ],
                    "falsely_believes": ["He caught his own lapse in time to protect Antwerp privilege"],
                    "hides": ["Sudden unsettling suspicion beneath his collar about why his hands moved so mechanically"],
                    "must_not_know": ["That two strikes of Beatrice's bell and Lukas's gray notebook are about to snap his mind cleanly free"],
                },
            },
            "cause_and_effect": "Katarina triggers Pieter De Vries's 1690 guild pride -> Because De Vries lays Gruber's 8M-franc Zurich indemnity onto Beatrice's bench before Rochefort slams his 1790 Banker's Seal and Lemaire's affidavit to trip Exception 1 -> Gabriel cues Beatrice's bell and uncompelled Lukas Steiner's gray notebook to dissolve De Vries cleanly via Exception 2.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "obvious_cliche_reaction": "Stammer in guilt and confess Alois Gruber paid him off.",
                    "original_chosen_reaction": "Clock Katarina's guild snare instantly, stay ice-cold, and counter with Antwerp's authentic 1790 Banker's Seal plus Lemaire's morning affidavit to trigger Exception 1 on the spot.",
                    "new_light_reframe": "Proves Rochefort is a formidable, razor-sharp adversary who fights back cleanly on law and timing.",
                    "voice_fingerprint_check": "Crisp, unapologetic Belgian maritime jurist turning procedural shields into weapons.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Rochefort counter cleanly with Exception 1 confirms why building a clean, zero-residue Exception 2 into every rule beats brute-force compulsion every time.",
                    "whole_life_pressure": "Must let Beatrice Moreau and uncompelled Lukas Steiner execute Exception 2 cleanly in the next ten seconds.",
                    "sensory_perceptions": {
                        "sight": "Gold-and-ebony 1790 Antwerp seal gleaming stark beside Lemaire's crimson Orleans Parish stamp.",
                        "hearing": "Mathilde von Sternberg's icy Austrian shock reverberating across the brass speaker.",
                        "touch_and_kinesthetics": "Scarred left palm flat and still along the oak rail.",
                        "smell": "Sealing wax and crisp December sun on old varnish.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Helena laying Clarisse's seal beside Marcel's dividers in Beat 141 to dissolve Lemaire cleanly before Delacroix could exploit Exception 1."],
                    "emotions": {
                        "surface_emotion": "razor_unruffled_poise",
                        "hidden_underlying_emotion": "fierce_tactical_precision_ready_for_exception_2",
                    },
                    "needs": ["Dissolve trg_s3_devries_antwerp_escrow_echo cleanly via Beatrice's bell and Lukas's Beat 121 notebook", "Lock ANT-1919-74 permanently on open independent proof"],
                    "intentions": "Await player move signaling Beatrice and uncompelled Lukas Steiner to fire Exception 2.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Gruber caught red-handed on Geneva's wire while Rochefort fights back hard keeps his instincts razor-sharp.",
                    "whole_life_pressure": "Watching both De Vries's rigid shoulders and Lukas Steiner rising calmly in the gallery.",
                    "sensory_perceptions": {
                        "sight": "Lukas Steiner lifting his mother Ingrid's waxed-hemp gray notebook above the clerk rail.",
                        "hearing": "Beatrice Moreau's hand closing squarely around her heavy oak chambers bell.",
                        "touch_and_kinesthetics": "Solid floorboards beneath his boots.",
                        "smell": "Cedar archive paper and cool river air.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Watching Owen Gallagher shout Scot-1790-Four on Tybee gangplank to free Horak cleanly in Beat 58."],
                    "emotions": {
                        "surface_emotion": "sharp_triumphant_focus",
                        "hidden_underlying_emotion": "proud_admiration_for_savannahs_uncompelled_gallery",
                    },
                    "needs": ["See De Vries released cleanly with zero compulsion residue", "Hold Sternberg's attention on Gruber's 8M-franc Zurich bribe"],
                    "intentions": "Step clear of the clerk rail so Lukas Steiner and Marcel can present independent Georgia and Viennese proof.",
                    "internal_monologue": "Swipe the letter back into your briefcase if you like, Sebastian. Two bell strokes and Ingrid Steiner's hemp stitches are about to nail ANT-1919-74 into Geneva's floor forever.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_154_script},
        "player_handoff": {
            "active_dilemma": "trg_s3_devries_antwerp_escrow_echo fired live exposing Alois Gruber's 8M-franc Zurich indemnity before Rochefort tripped Exception 1 with Antwerp's 1790 seal and Lemaire's unsigned Camille affidavit.",
            "prompt": "Twelve minutes later at 9:54 AM EST, how do you step back calmly while Magistrate Beatrice Moreau strikes her chambers bell twice and uncompelled Lukas Steiner reads serial ANT-1919-74 from Ingrid's Beat 121 gray notebook to dissolve De Vries cleanly via Exception 2?",
        },
    }

    # =========================================================================
    # BEAT 155: River Street Exchange - Two Bell Strokes and Gray Hemp (EXPIRE TRG #1)
    # =========================================================================
    move_155 = (
        "Stepping one clean pace back from the oak rail at Saturday 9:54 AM EST with both palms "
        "open and zero coercion anywhere in the chamber, I tell Sebastian Rochefort calmly that "
        "he can keep his private Zurich letter locked in his briefcase because Savannah's proof "
        "rests on uncompelled daylight craft. Yielding the floor cleanly to Magistrate Beatrice "
        "Moreau as she strikes her heavy chambers bell twice and calls uncompelled Chatham County "
        "Appellate Fellow Lukas Steiner forward with Frau Ingrid Steiner's Beat 121 gray Viennese "
        "notebook alongside Marcel's 1919 Bay Street ledger, I watch Exception Two dissolve "
        "trg_s3_devries_antwerp_escrow_echo cleanly to zero right before Antwerp and Geneva."
    )

    beat_155_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (SATURDAY, DEC 19, 2026 - 9:54 AM EST)\n\n"
        "CLANG. CLANG. Two crisp brass strokes ring clean off Beatrice Moreau's oak bench. "
        "Uncompelled Lukas Steiner steps straight up to the sunlit clerk lectern carrying his "
        "mother Ingrid's Beat 121 hand-stitched gray Viennese notebook beside Marcel's open "
        "1919 Bay Street tally ledger and Dr. Margot Beauchamp's Schedule 4-12 scan. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_devries_antwerp_escrow_echo",
            75,
            {
                "activation_status": "firing -> expired",
                "intensity_level": "dissolved_cleanly_zero_residue_via_exception_2",
            },
            "Beatrice Moreau struck her chambers bell twice while uncompelled Lukas Steiner read serial ANT-1919-74 from Ingrid's gray notebook, cleanly expiring trg_s3_devries_antwerp_escrow_echo via Exception 2",
            trigger_id="trg_s3_devries_antwerp_escrow_echo",
            targets=["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
        )
        + "\n\nLUKAS STEINER\n"
        "Entered under Georgia appellate oath, Magistrate Moreau and Geneva High Seat! Scheldt "
        "Clearinghouse serial ANT-1919-74, recorded on page nineteen of master bookbinder Frau "
        "Ingrid Steiner's Viennese binding index twenty years ago: 'Antwerp maritime ledger "
        "reinsured via Zurich Account Haus Bruckner.' Match that exact serial right here against "
        "Mister Marcel's 1919 Bay Street brass tally ledger and Dr. Beauchamp's Savannah "
        "Customhouse Schedule Four-Twelve! Zero privileged Belgian mail needed; three independent "
        "archives prove Rochefort Maritime and Haus Bruckner have shared the same Zurich sleeve "
        "for a century!\n\n"
        "Across the aisle, Pieter De Vries blinks twice as every trace of mechanical rigidity "
        "vanishes cleanly from his shoulders. Staring in chilled, completely clear-headed Flemish "
        "dismay from Lukas Steiner's hemp-bound notebook to his own locked briefcase, De Vries "
        "lowers his glasses slowly without uttering a word. "
        + sc(
            "M",
            "person_or_agent",
            "npc_pieter_de_vries",
            50,
            {
                "emotional": "bristling_guild_righteousness -> chilled_clear_headed_dismay",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_flemish_mind_wholly_free",
            },
            "Exception 2 cleanly dissolved De Vries's behavioral rule leaving his mind 100 percent free while independent daylight archives confirmed ANT-1919-74",
        )
        + "\n\nBEATRICE\n"
        "Notice the clean air in my courtroom, Monsieur Rochefort! Your Chief Notary stands "
        "wholly clear-eyed beside his own locked case, zero Savannah mortals were touched, and "
        "three independent daylight ledgers just corroborated eight million francs in concealed "
        "Zurich indemnity from Director Alois Gruber! Still care to lecture Georgia on clean "
        "standing?\n\n"
        "MARCEL\n"
        "And that Bay Street tally book came straight out of my own safe with my own two hands, "
        "buddy. Try claiming somebody bewitched an eighty-year-old Viennese bookbinding index "
        "and Chatham County's 1919 tax roll!\n\n"
        "GRUBER (V.O.)\n"
        "An ordinary European commercial reinsurance arrangement between Antwerp and Zurich, "
        "Mathilde, nothing remotely unlawful! And kindly observe the one hard legal fact "
        "Savannah still cannot bury beneath folk notebooks: Orleans Parish just certified twenty "
        "minutes ago that Adeline Bouchard's living New Orleans heir has NOT signed joint "
        "consent on Docket 1919-B!\n\n"
        "STERNBERG (V.O.)\n"
        "Quiet, Alois! You lied to House Sternberg about eight million Zurich francs, and I "
        "will settle your Vienna bill privately after this call. Meanwhile, Savannah proved "
        "Antwerp is compromised yet still lacks New Orleans's Third Co-Executor signature. "
        "Beatrice, clear your clerk desk; House Sternberg is entering its Dual-Chair ruling "
        "right now."
    )

    beat_155 = {
        "turn_metadata": {
            "beat_id": 155,
            "scene_title": "Two Bell Strokes and Gray Hemp",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-19T14:54:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 9:54 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from Beat 154 (14:42Z -> 14:54Z, Sat Dec 19 9:54 AM EST). Clean mid-hearing dissolution and independent corroboration.",
            "why_cut_here": "Cleanly dissolves trg_s3_devries_antwerp_escrow_echo to expired via Exception 2 (Beatrice's two bell strokes + uncompelled Lukas Steiner reading serial ANT-1919-74 from Ingrid's Beat 121 gray notebook), pays off Marcel's Beat 150 ledger and Margot's Schedule 4-12 completely uncompelled, strips Rochefort of any procedural tampering claim, and tees up Sternberg's costly Dual-Chair ruling.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah wants De Vries cleanly freed and Gruber's Zurich link permanently anchored in uncompelled daylight archives; Gruber and Rochefort want to pivot Sternberg back onto Camille's unsigned New Orleans line.",
                    "what_if_they_fail": "If independent archives fail to hold ANT-1919-74, Rochefort wins his 90-day freeze uncontested.",
                    "why_now": "Mathilde von Sternberg is about to pronounce House Sternberg's binding Dual-Chair ruling on Geneva's wire.",
                },
                "value_charge_flip": "evidentiary_legitimacy: contested_compulsion -> spotless_daylight_corroboration",
                "active_opposition_and_clock": "trg_s3_devries_antwerp_escrow_echo (expired_explicitly via Exception 2); trg_s3_atlantic_commissioner_reciprocity_veto & trg_s3_atlantic_eighth_seat_governance_audit (awaiting Sternberg's ruling); trg_s3_nola_1919_bouchard_probate_dock (Camille's missing signature remains Gruber's last shield).",
                "someone_behaves_badly": "Alois Gruber coolly dismisses an 8M-franc secret indemnity bribe as 'ordinary European commercial reinsurance' and mocks Ingrid Steiner's master bookbinding ledger as a 'folk notebook.'",
            },
            "core_problem": "IS: Independent Savannah and Viennese craft records just proved Gruber's 8M-franc Zurich indemnity cleanly while freeing De Vries, yet Camille's unsigned Louisiana signature still blocks Savannah from claiming sole chair; SHOULD: Mathilde von Sternberg must forge a binding compromise balancing both realities.",
            "pressure_and_dilemma": "Even a spotless courtroom performance cannot erase the hard civil-law fact that New Orleans's Third Co-Executor has not yet signed.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Gruber uses Camille's unsigned Third Co-Executor line to prevent Sternberg from handing Savannah unilateral control.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Sternberg prepares to issue her binding Dual-Chair ruling across Savannah, New Orleans, and Vienna.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Lukas Steiner's ANT-1919-74 proof validates Savannah's conflict-of-interest claim completely uncompelled.",
                },
                {
                    "trigger_id": "trg_s3_devries_antwerp_escrow_echo",
                    "status": "expired_explicitly",
                    "targets": ["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Cleanly dissolved to expired via Exception 2 (two strokes of Beatrice's chambers bell + uncompelled Lukas Steiner reading ANT-1919-74 from Ingrid's gray notebook).",
                },
            ],
            "who_knows_what": {
                "npc_pieter_de_vries": {
                    "knows": [
                        "His mind is 100 percent clear and uncompelled again",
                        "Independent Viennese and Savannah archives already matched serial ANT-1919-74 to Gruber's Zurich account without needing his physical voucher",
                    ],
                    "falsely_believes": ["Keeping total icy silence beside Rochefort protects Antwerp's remaining diplomatic dignity"],
                    "hides": ["Bitter private resentment toward both Katarina Petrova and Sebastian Rochefort for dragging his guild name through Savannah dirt"],
                    "must_not_know": ["What Rochefort plans to file with Henri Delacroix in New Orleans tomorrow"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "His mother Ingrid's Beat 121 gray notebook serial ANT-1919-74 matched Marcel's 1919 Bay Street ledger and Margot's customhouse rolls on live international record",
                        "Alois Gruber just sneered at his mother's craft as a folk notebook",
                    ],
                    "falsely_believes": ["He simply helped Judge Moreau verify an international commercial reinsurance fraud"],
                    "hides": ["Fierce Austrian pride defending his mother's craft right in Alois Gruber's teeth"],
                    "must_not_know": ["That his reading of ANT-1919-74 simultaneously dissolved a supernatural compulsion on Pieter De Vries"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Three independent daylight records confirmed Haus Bruckner's hidden Zurich tie to Rochefort Maritime",
                        "New Orleans Third Co-Executor Camille Bouchard-Dupre still has not co-signed 1919-B",
                    ],
                    "falsely_believes": ["Tying both cities to a strict seven-day Dec 26 convergence gives House Sternberg total clean leverage"],
                    "hides": ["Grudging admiration for Katarina Petrova's surgical discipline on Beatrice's floor"],
                    "must_not_know": ["That Gruber and Delacroix already queued a Tuesday municipal auction on Camille's workshop"],
                },
            },
            "cause_and_effect": "Beatrice strikes her bell twice and uncompelled Lukas Steiner reads serial ANT-1919-74 from Ingrid's Beat 121 gray notebook alongside Marcel's ledger -> Because trg_s3_devries_antwerp_escrow_echo dissolves cleanly to expired while three independent archives prove Gruber's Zurich link -> Mathilde von Sternberg prepares a binding Dual-Chair ruling uniting Savannah and New Orleans under a hard Christmas clock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Shriek in humiliation and disconnect Vienna's telephone line.",
                    "original_chosen_reaction": "Brush off an 8M-franc covert indemnity with patrician Habsburg contempt, sneer at Ingrid's gray notebook, and pivot surgically onto Camille's unsigned Louisiana line.",
                    "new_light_reframe": "Maintains Gruber's terrifying 520-year institutional composure even under live exposure.",
                    "voice_fingerprint_check": "Glacial Viennese grandmaster who treats eight million francs as pocket change and attacks procedural gaps.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching uncompelled Lukas Steiner and Marcel outshine eight million Zurich francs purely through honest craft makes every scarred mile since Beat 1 worth it.",
                    "whole_life_pressure": "Bracing for Mathilde von Sternberg's Dual-Chair ruling knowing Sternberg never gives away unchecked authority free.",
                    "sensory_perceptions": {
                        "sight": "Pieter De Vries's shoulders relaxing cleanly as his glasses drop onto his quiet fingers.",
                        "hearing": "The clean bronze ring of Beatrice Moreau's second bell stroke fading in bright air.",
                        "touch_and_kinesthetics": "Warm river sun across her wool cuff and Beat 59 left-palm scar.",
                        "smell": "Old calfskin, cedar, and brass.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner quietly tying waxed hemp around that gray notebook on Josefstädter Strasse in Beat 121."],
                    "emotions": {
                        "surface_emotion": "quiet_vindicated_poise",
                        "hidden_underlying_emotion": "watchful_bracing_for_sternbergs_price",
                    },
                    "needs": ["Hear Sternberg's exact Dual-Chair terms", "Keep both Bay Street and New Orleans's Gulf rights intact"],
                    "intentions": "Await player move absorbing Mathilde von Sternberg's binding Dual-Chair ruling and locking the new 7-day convergence compact.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Alois Gruber dismiss his mother's master bookbinding index as a folk notebook stiffens his Austrian spine cleanly.",
                    "whole_life_pressure": "Plans to call his mother Ingrid tonight and tell her Savannah just beat Haus Bruckner with page nineteen.",
                    "sensory_perceptions": {
                        "sight": "Marcel grinning crookedly beside Margot's open customhouse folder.",
                        "hearing": "Beatrice Moreau's clear judicial approval.",
                        "touch_and_kinesthetics": "Familiar waxed hemp spine warm beneath his palms.",
                        "smell": "Beeswax, cedar, and old rag paper.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Losing his Viennese consular passport two weeks ago and realizing today he never needed Haus Bruckner's seal to matter."],
                    "emotions": {
                        "surface_emotion": "crisp_appellate_composure",
                        "hidden_underlying_emotion": "fierce_quiet_pride_honoring_his_mother_openly",
                    },
                    "needs": ["Return Ingrid's gray notebook safely to his satchel", "Stay sharp for afternoon archive cross-checks with Margot"],
                    "intentions": "Step neatly back to the gallery rail beside Margot Beauchamp while Geneva rules.",
                    "internal_monologue": "Folk notebook, Director Gruber? Wait until my mother hears her twenty-year-old hemp stitching just pinned eight million Zurich francs onto your velvet coat.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_155_script},
        "player_handoff": {
            "active_dilemma": "trg_s3_devries_antwerp_escrow_echo dissolved cleanly via Exception 2 as independent Savannah and Viennese records exposed Gruber's 8M-franc Zurich indemnity, yet Camille's unsigned Louisiana line leaves Mathilde von Sternberg holding the decisive Dual-Chair gavel.",
            "prompt": "Advancing twenty-four minutes to Saturday 10:18 AM EST as Grafin Mathilde von Sternberg delivers House Sternberg's binding Dual-Chair ruling retiring the Reciprocity Veto into a seven-day Christmas convergence clock, how do you answer both Antwerp and Dr. Camille Bouchard-Dupre live on the wire?",
        },
    }

    # =========================================================================
    # BEAT 156: River Street Exchange - The Seven-Day Convergence (NEW TRIGGER #2 + EXPIRE OLD VETO)
    # =========================================================================
    move_156 = (
        "Holding completely steady twenty-four minutes later at Saturday 10:18 AM EST inside "
        "River Street Exchange as Grafin Mathilde von Sternberg delivers her binding Dual-Chair "
        "ruling, I accept the hard price openly under my true legal name without trading away a "
        "single inch of New Orleans's Gulf rights to clear Gabriel's Austrian customs bar early. "
        "As trg_s3_atlantic_commissioner_reciprocity_veto retires cleanly onto Geneva's record, "
        "I co-enter trg_s3_gulf_atlantic_escrow_parity_clock as Sovereign Eighth Peer Helena's "
        "Sworn Proxy locking both cities to Saturday December 26 at noon sharp, keeping Marcel "
        "and Margot's Savannah harbor open today while listening keenly as Dr. Camille "
        "Bouchard-Dupre speaks straight onto Geneva's wire for the first time."
    )

    beat_156_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (SATURDAY, DEC 19, 2026 - 10:18 AM EST / 9:18 AM CST / 4:18 PM CET)\n\n"
        "The emerald diplomatic lamp burns crisp across Beatrice Moreau's oak bench as Geneva's "
        "teleprinter clatters out Mathilde von Sternberg's signed Dual-Chair decree. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_atlantic_commissioner_reciprocity_veto",
            75,
            {
                "activation_status": "firing -> expired",
                "intensity_level": "superseded_cleanly_by_seven_day_gulf_atlantic_convergence_compact",
            },
            "trg_s3_atlantic_commissioner_reciprocity_veto reached its Dec 19 Dual-Chair resolution and expired cleanly into Sternberg's seven-day Dec 26 convergence compact",
            trigger_id="trg_s3_atlantic_commissioner_reciprocity_veto",
            targets=["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
        )
        + " "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_gulf_atlantic_escrow_parity_clock",
            100,
            {
                "name": "Seven-Day Gulf-Atlantic Joint Audit & Customs Parole Clock (Dec 26 Hard Convergence)",
                "activation_status": "active",
                "condition": "Co-entered on live Geneva-Savannah Dual-Chair record binding Savannah's First Biennial Audit directly to Orleans Parish Docket 1919-B's Christmas cutoff (Saturday Dec 26, 2026 at 12:00 PM CST / 18:00 UTC): Rochefort's immediate 90-day Savannah harbor freeze is denied, yet Rochefort retains Provisional Co-Chair standing and Gabriel's Beat 23 Austrian customs bar remains locked until BOTH Sovereign Eighth Peer Helena Bouchard AND living Third Co-Executor Dr. Camille Bouchard-Dupre jointly present the released silver-chased Gulf Sanctuary Key before Dec 26 noon. Joint delivery collapses Rochefort's Tariff Stay permanently, opens Haus Bruckner's 1790-1919 books, and clears Gabriel's Austrian bar forever; failing joint delivery by Dec 26 noon locks Savannah's Atlantic tariff voice for two full years and makes Gabriel's customs bar permanent.",
                "exceptions": [
                    "Exception 1: If Henri Delacroix or Sebastian Rochefort commits any documented breach of consecrated Bouchard property in Savannah or New Orleans during the 7-day window, Haus Bruckner's 8M-franc Zurich indemnity forfeits immediately to Chatham County and Orleans Parish.",
                    "Exception 2: If Katarina Petrova or any Savannah ally compels a single innocent Savannah or New Orleans mortal clerk, notary, or Bouchard cousin, Savannah forfeits Dual-Chair parity on the spot.",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or New Orleans mortals may be compelled",
                    "Helena's ratified 1790 Bull Street and Bay Street Sanctuary Patent remains permanently inviolate",
                    "Gabriel's Season 1 Beat 23 Austrian customs bar remains logged until the Dec 26 Joint Audit clears",
                ],
                "intensity_driver": "seven_day_two_river_convergence_dec_26_noon_hard_cutoff",
                "cooldown_or_timer_hours": 170.7,
            },
            "Grafin Mathilde von Sternberg, Katarina (as Sworn Proxy), Beatrice Moreau, and censured Celeste entered trg_s3_gulf_atlantic_escrow_parity_clock uniting both rivers on a hard 7-day Dec 26 noon deadline",
            trigger_id="trg_s3_gulf_atlantic_escrow_parity_clock",
            targets=["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
        )
        + "\n\nSTERNBERG (V.O.)\n"
        "Entered onto Geneva and Vienna permanent record, retiring yesterday's Reciprocity Veto "
        "into binding Seven-Day Gulf-Atlantic Convergence! First, because three uncompelled "
        "archives exposed Alois Gruber's eight-million-franc Zurich indemnity, Sebastian "
        "Rochefort's immediate ninety-day Savannah harbor freeze is DENIED; Mister Marcel's Bay "
        "Street marine crates and Doctor Beauchamp's archive stay wide open through Christmas. "
        "Second, because New Orleans Third Co-Executor Dr. Camille Bouchard-Dupre has NOT yet "
        "signed Docket 1919-B, Rochefort retains Provisional Co-Chair standing and Monsieur "
        "Gabriel's Austrian customs bar remains bolted shut until Saturday December twenty-sixth "
        "at twelve noon Central!\n"
        "Deliver the released silver-chased Gulf Sanctuary Key jointly with both Bouchard "
        "co-executors before December twenty-sixth noon, Katarina Petrova, and Savannah opens "
        "Haus Bruckner's Atlantic books while Gabriel walks free across Europe forever. Fail, "
        "and Antwerp locks Savannah's Atlantic tariff voice for two full years. Touch one "
        "innocent mortal mind in Georgia or Louisiana, and you forfeit on the spot; breach one "
        "consecrated Bouchard threshold, Alois or Sebastian, and your eight million Zurich "
        "francs forfeit straight to Georgia and Louisiana!\n\n"
        "CELESTE (V.O.)\n"
        "Clean steel, Mathilde. Countersigned from Geneva's back bench, with every word of "
        "Exception One and Exception Two logged in ink.\n\n"
        "Over the New Orleans speaker, crisp Garden District poise cuts cleanly across the "
        "chamber for the first time as Dr. Camille Bouchard-Dupre steps right up to Helena's "
        "microphone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            50,
            {
                "emotional": "crisp_tactical_provisional_cooperation -> earned_watchful_respect_for_katarina",
                "knowledge_gained": "katarina_refused_to_trade_new_orleans_gulf_rights_to_buy_gabriels_customs_bar_or_settle_with_antwerp",
            },
            "Dr. Camille Bouchard-Dupre spoke live onto Geneva's wire acknowledging Katarina defended New Orleans without blinking",
        )
        + "\n\nCAMILLE (V.O.)\n"
        "Recorded from New Orleans, Grafin von Sternberg: Dr. Camille Bouchard-Dupre speaking "
        "for Adeline's line. I listened to every minute of that hearing, Katarina Petrova. You "
        "held Savannah's harbor open, you left Gabriel's Austrian bar locked rather than selling "
        "out our Mississippi wharf, and you did not bend one innocent clerk. Fly back south "
        "tomorrow morning; my Garden District workshop door opens to you at noon so we can "
        "inspect Adeline's ledger together.\n\n"
        "Sebastian Rochefort rises smoothly beside silent Pieter De Vries, buttoning his "
        "charcoal jacket with unhurried Flemish courtesy as he inclines his head toward "
        "Katarina's scarred left palm.\n\n"
        "ROCHEFORT\n"
        "Seven days until Christmas noon, Katarina Petrova, zero breached thresholds, and one "
        "lovely invitation to the Garden District. Do keep your umbrella dry tomorrow; my own "
        "charter lifts for New Orleans before dusk tonight, and Henri Delacroix sends his "
        "warmest regards."
    )

    beat_156 = {
        "turn_metadata": {
            "beat_id": 156,
            "scene_title": "The Seven-Day Convergence",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-19T15:18:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 10:18 AM EST / 9:18 AM CST / 4:18 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances monotonically +24m from Beat 155 (14:54Z -> 15:18Z, Sat Dec 19 10:18 AM EST). Exactly 170.7 hours (~7 days 2h 42m) remain to Sat Dec 26 12:00 PM CST / 18:00 UTC hard convergence.",
            "why_cut_here": "Delivers a textbook 'Yes, but at steep cost' resolution to the Savannah Dual-Chair Panel: retires trg_s3_atlantic_commissioner_reciprocity_veto cleanly, plants New Trigger #2 (trg_s3_gulf_atlantic_escrow_parity_clock) binding both rivers to Dec 26 noon with ironclad Exception 1 (no breached consecrated Bouchard thresholds) and Exception 2 (zero innocent mortals compelled), saves Marcel and Margot's harbor, earns Camille's direct Garden District invitation live on Geneva's wire, keeps Gabriel's Austrian bar locked, and ominously sends Rochefort straight to New Orleans by dusk.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Mathilde von Sternberg wants both Antwerp and Savannah bound under one decisive Christmas clock; Katarina wants Bay Street protected and Camille won over without selling out Louisiana; Rochefort wants to move the endgame onto Delacroix's home turf in New Orleans.",
                    "what_if_they_fail": "Failing joint Bouchard Gulf Key delivery by Dec 26 noon locks Savannah's Atlantic tariff voice for two full years and makes Gabriel's Austrian customs bar permanent.",
                    "why_now": "Both the Savannah Dual-Chair Panel and Orleans Parish 1919-B just fused onto the exact same seven-day Christmas clock.",
                },
                "value_charge_flip": "two_city_campaign: separate_defensive_battles -> single_seven_day_dec_26_all_or_nothing_convergence",
                "active_opposition_and_clock": "trg_s3_gulf_atlantic_escrow_parity_clock (newly planted, 7 days to Dec 26 noon); trg_s3_nola_1919_bouchard_probate_dock (7 days to Dec 26); trg_s3_atlantic_eighth_seat_governance_audit (now tied directly to Dec 26 noon); trg_s3_atlantic_commissioner_reciprocity_veto (expired_explicitly).",
                "someone_behaves_badly": "Sebastian Rochefort departs Beatrice's courtroom smiling with silky menace, informing Katarina he flies directly to New Orleans tonight to join Henri Delacroix ahead of her.",
            },
            "core_problem": "IS: Savannah defeated Rochefort's immediate 90-day harbor freeze and earned Camille's respect, yet Gabriel's customs bar stays locked and Rochefort is flying straight to New Orleans tonight to unite physically with Henri Delacroix; SHOULD: Katarina must uncover what Antwerp and Delacroix prepared in Louisiana before returning south tomorrow.",
            "pressure_and_dilemma": "Exception 1 bars Delacroix and Rochefort from breaching consecrated thresholds, which means their New Orleans move tonight will be strictly legal and devastatingly hard to stop without touching mortal clerks.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Now directly locked into Geneva's seven-day convergence clock; Camille invited Katarina to her Garden District workshop tomorrow.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Rochefort's immediate 90-day freeze denied, yet Provisional Co-Chair standing and Gabriel's Austrian bar remain tied to Dec 26 noon.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "expired_explicitly",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Reached its Dec 19 Dual-Chair conclusion and expired cleanly into trg_s3_gulf_atlantic_escrow_parity_clock.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Newly planted 7-day hard convergence compact ending Sat Dec 26 at 12:00 PM CST (18:00 UTC) with explicit Exception 1 (no breached consecrated Bouchard thresholds) and Exception 2 (zero innocent mortals compelled).",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Katarina protected Savannah's harbor, left Gabriel's customs bar locked rather than trading New Orleans, and compelled zero innocent civilians",
                        "Sebastian Rochefort is flying straight into New Orleans tonight to join Henri Delacroix",
                    ],
                    "falsely_believes": ["Exception 1 protecting consecrated Bouchard thresholds prevents Rochefort and Delacroix from touching her 1842 Garden District workshop"],
                    "hides": ["Genuine thawing respect deciding Katarina Petrova actually earned a seat at Adeline's drafting table tomorrow"],
                    "must_not_know": ["That Rochefort and Delacroix will serve a lawful Tuesday municipal tax auction notice straight through her wrought-iron gate without crossing her threshold"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "His 90-day Savannah harbor freeze failed, yet he kept Provisional Co-Chair standing and locked Gabriel's Austrian bar until Dec 26",
                        "Exception 1 bars crossing consecrated thresholds, which fits his lawful municipal tax auction and 1919 tie-breaker ambush in New Orleans perfectly",
                    ],
                    "falsely_believes": ["Camille will fold once faced with losing her 1842 family workshop at Tuesday's municipal auction"],
                    "hides": ["Cold delight knowing Alois Gruber already filed to claim censured Celeste's dormant 1919 Paris bank tie-breaker seat Wednesday"],
                    "must_not_know": ["That Helena's Beat 1 sapphire brooch clasp physically gauges the Gulf Sanctuary Key's hidden cipher sleeve"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Savannah's winter harbor stays open cleanly through Christmas and Bull/Bay Street remain inviolate",
                        "Both rivers now hinge on Dec 26 noon sharp with zero mortal compulsion permitted",
                    ],
                    "falsely_believes": ["Savannah's local circle can rest easy while Katarina returns south tomorrow"],
                    "hides": ["Quiet unease hearing Rochefort announce his immediate evening flight to New Orleans"],
                    "must_not_know": ["What Lukas Steiner is about to discover inside Chatham County's 1924 Gulf receivership rolls at Whitaker Archive"],
                },
            },
            "cause_and_effect": "Sternberg retires the Reciprocity Veto into trg_s3_gulf_atlantic_escrow_parity_clock -> Because Katarina kept Bay Street open without trading Louisiana, Camille opens her Garden District door for tomorrow while Rochefort flies south tonight -> Katarina and Gabriel head to Whitaker Archive to audit what Antwerp already planted in New Orleans.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Cheer Savannah's moral victory and banish Rochefort from Europe on the spot.",
                    "original_chosen_reaction": "Punish Gruber's hidden bribe by killing Rochefort's immediate freeze while ruthlessly using Camille's missing ink to keep both Savannah and Gabriel on a seven-day Christmas leash.",
                    "new_light_reframe": "Keeps Sternberg a realistic, unsentimental HBO power broker whose rulings sharpen rather than dissolve stakes.",
                    "voice_fingerprint_check": "Crisp Habsburg realpolitik weighing maritime balance sheets over sentiment.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Camille invite her openly into Adeline's Garden District workshop confirms that refusing to bargain away Louisiana bought something velvet never could.",
                    "whole_life_pressure": "Seven days to Dec 26 noon; Rochefort flies to New Orleans tonight; must debrief with Margot, Lukas, Arthur Pendelton, Marcel, and Raymond at Whitaker Archive this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Sebastian Rochefort buttoning his charcoal sleeve cleanly beside silent Pieter De Vries.",
                        "hearing": "Camille Bouchard-Dupre's crisp Louisiana cadence ringing warm and clear over the brass speaker.",
                        "touch_and_kinesthetics": "Scarred left palm resting lightly beside Gabriel's steady wrist on the oak rail.",
                        "smell": "Warm Savannah oak and ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Palais Sternberg's glass conservatory in Beat 115 learning that Mathilde von Sternberg always charges fair, brutal interest."],
                    "emotions": {
                        "surface_emotion": "steady_battle_tested_composure",
                        "hidden_underlying_emotion": "sharp_alarm_hearing_rochefort_fly_straight_to_new_orleans_tonight",
                    },
                    "needs": ["Cross-check Delacroix's 1924 tax lien with Margot, Lukas, and Arthur Pendelton at Whitaker Archive", "Return south to New Orleans beside Gabriel tomorrow morning"],
                    "intentions": "Await player move advancing to Whitaker Maritime Archive at 1:10 PM EST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "His Beat 23 Austrian customs bar staying locked until Dec 26 bothers him far less than Sebastian Rochefort boarding a dusk plane straight toward Helena and Camille.",
                    "whole_life_pressure": "Needs to pack fresh coats for Sunday's flight back south and hear what Lukas and Arthur find at Whitaker Archive.",
                    "sensory_perceptions": {
                        "sight": "Marcel exhaling with visible Bay Street relief beside Margot Beauchamp in the gallery.",
                        "hearing": "Heavy courtroom doors shutting smoothly behind Rochefort and De Vries.",
                        "touch_and_kinesthetics": "Beat 1 silver pocket watch heavy inside his coat.",
                        "smell": "River breeze through the cracked tall window.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching Viktor Novak walk smoothly out of River Street Exchange before striking on Tybee dock."],
                    "emotions": {
                        "surface_emotion": "granite_quiet_resolve",
                        "hidden_underlying_emotion": "sharp_protective_urgency_over_rochefort_joining_delacroix_in_new_orleans",
                    },
                    "needs": ["Debrief with Margot, Lukas, and Arthur at Whitaker Archive", "Prepare to fly back south to Helena and Camille tomorrow"],
                    "intentions": "Walk Katarina straight over to Whitaker Maritime Archive after Beatrice seals the minutes.",
                    "internal_monologue": "My Austrian bar can sit locked until December twenty-sixth; Bay Street stayed open and Camille just opened her door. Only Sebastian Rochefort does not fly straight to New Orleans at dusk unless Henri Delacroix already loaded a second trap.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_156_script},
        "player_handoff": {
            "active_dilemma": "Sternberg's Seven-Day Convergence kept Savannah's harbor open and won Camille's respect, yet locked Gabriel's Austrian bar until Dec 26 noon as Sebastian Rochefort boards an evening flight straight to Henri Delacroix in New Orleans.",
            "prompt": "Advancing two hours and fifty-two minutes to Saturday afternoon at 1:10 PM EST inside cedar-scented Whitaker Maritime Archive beside Margot Beauchamp, uncompelled Lukas Steiner, Marcel, Raymond, and Season One's Arthur Pendelton, what hidden 1924 paper trail do you uncover before tomorrow's return south?",
        },
    }

    return [
        (move_153, beat_153),
        (move_154, beat_154),
        (move_155, beat_155),
        (move_156, beat_156),
    ]


def _build_beats_157_to_160() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 157-160: Whitaker Archive's alarming discovery that Antwerp Maritime
    Receivership bought Camille's 1924 tax lien six months ago before Vienna even began;
    an earned Forsyth gallery consenting adult night fading cleanly into Sunday dawn's
    urgent Geneva call from Celeste; returning to Camille's 1842 Garden District ironwork
    studio where Helena's Beat 1 sapphire brooch clasp matches Adeline's 1919 counter-seal;
    and the costly Season 3 Midpoint Reversal & Cliffhanger as Delacroix and Rochefort
    spring their lawful 47-hour Tuesday workshop auction and Wednesday Geneva censure grab."""

    # =========================================================================
    # BEAT 157: Whitaker Maritime Archive - The Price of Open Daylight
    # =========================================================================
    move_157 = (
        "Advancing two hours and fifty-two minutes to Saturday afternoon at 1:10 PM EST inside "
        "cedar-scented Whitaker Maritime Archive beside Gabriel, I lay Beatrice Moreau's sealed "
        "Seven-Day Convergence minutes on the reading table for Dr. Margot Beauchamp, uncompelled "
        "Lukas Steiner, Marcel, Raymond Cleary, and Season One attorney Arthur Pendelton. Confirming "
        "plainly that Marcel's Bay Street crates and Margot's endowment stay open through "
        "Christmas while Gabriel's Austrian bar remains bolted until December 26, I ask Arthur "
        "and Lukas what their afternoon deep-dive into Gulf receivership filings uncovered "
        "behind Henri Delacroix's 1924 Garden District tax schedule."
    )

    beat_157_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - DAY (SATURDAY, DEC 19, 2026 - 1:10 PM EST)\n\n"
        "Afternoon sun warms stacked cedar map trays and fresh Chatham County deed copies. "
        "Uncompelled Arthur Pendelton adjusts his silver spectacles beside Dr. Margot Beauchamp, "
        "sliding a printed Gulf maritime receivership abstract across the wood straight under "
        "Lukas Steiner's pencil. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            50,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "sharp_focused_fellowship_mastery -> chilled_urgent_clarity",
                "knowledge_gained": "antwerp_maritime_receivership_purchased_camilles_1924_garden_district_tax_lien_six_months_ago_before_vienna",
            },
            "Uncompelled Lukas Steiner and Arthur Pendelton discovered Antwerp Maritime Receivership bought Camille's 1924 Garden District tax lien six months earlier",
        )
        + "\n\nARTHUR\n"
        "First the good Georgia news, Miss Katarina: Savannah's port stays wide open, Mister "
        "Marcel's winter antique shipments clear untouched, and not a single Chatham County "
        "court seal moved out of place today. Now look down at what Mister Steiner and Margot "
        "just pulled out of Louisiana's public maritime receivership index.\n"
        "Henri Delacroix did not dig up Doctor Bouchard-Dupre's 1924 Garden District tax "
        "assessment last night out of spite. That delinquent wharf tax lien was purchased "
        "quietly six months ago in June by an Antwerp shell fund called Scheldt-Gulf "
        "Receivership, directed by Sebastian Rochefort!\n\n"
        "LUKAS STEINER\n"
        "Six months BEFORE Vienna's Thirty-Day Lineage Audit even opened, Miss Katarina! Do "
        "you see what that means? Director Alois Gruber, Sebastian Rochefort, and Henri "
        "Delacroix knew about Adeline Bouchard's living New Orleans heir all summer long. "
        "Under Louisiana civil tax-lien law, an outside lienholder does not have to break a "
        "single door or cross a private sill; they can petition Orleans Parish for an "
        "accelerated forty-eight-hour municipal auction of the encumbered workshop!\n\n"
        "MARGOT\n"
        "My God, if Rochefort is already flying down to New Orleans tonight with those June "
        "purchase papers in his briefcase, he does not violate Grafin von Sternberg's Exception "
        "One by a millimeter! He walks right up to Camille's iron gate on public pavement and "
        "auctions her 1842 studio right out from under her feet!\n\n"
        "Gabriel sets his warm hand flat on the cedar tabletop, his dark gaze turning hard "
        "and candid straight onto Katarina as Marcel whistles once, low and grim.\n\n"
        "GABRIEL\n"
        "Look straight at the trap before we book tomorrow's plane, Katarina. Going back to "
        "New Orleans tomorrow puts us dead between Henri Delacroix and Sebastian Rochefort on "
        "their own civil-law ground, with zero mortal clerks we can touch and my customs bar "
        "still hanging off our belt. Are we walking straight into their ambush because we "
        "must, or because five centuries taught you to run toward the loudest blade?\n\n"
        "ARTHUR\n"
        "She goes because two Bouchard women are standing inside that bullseye right now, "
        "Gabriel, and Savannah does not leave family holding the bag. Take my certified Georgia "
        "commercial bar brief south with you tomorrow morning, Miss Katarina; Raymond and I "
        "will stay on standby beside Beatrice Moreau."
    )

    beat_157 = {
        "turn_metadata": {
            "beat_id": 157,
            "scene_title": "The Price of Open Daylight",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-12-19T18:10:00Z",
            "in_world_day_label": "Saturday, Dec 19, 2026 - 1:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 52 minutes",
            "calendar_check": "Advances monotonically +2h 52m from Beat 156 (15:18Z -> 18:10Z, Sat Dec 19 1:10 PM EST). 6 days 23h 50m remain to Sat Dec 26 12:00 PM CST hard convergence.",
            "why_cut_here": "Pays off Season 1 Beat 11/60 attorney Arthur Pendelton completely uncompelled alongside Lukas Steiner and Margot Beauchamp, reveals Antwerp purchased Camille's 1924 tax lien six months ago BEFORE Vienna even started (widening the conspiracy organically!), injects sharp earned friction from Gabriel challenging Katarina's instinct to charge into both enemies, and foreshadows Beat 160's lawful sidewalk auction ambush.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Savannah's archive circle want to anticipate Rochefort's evening flight to New Orleans; Gabriel wants Katarina to confront the real danger of stepping into Delacroix and Rochefort's pre-loaded Louisiana trap.",
                    "what_if_they_fail": "Arriving blind in New Orleans lets Rochefort and Delacroix auction Camille's 1842 workshop legally without touching her threshold.",
                    "why_now": "Rochefort lifts for New Orleans at dusk carrying June 2026 Scheldt-Gulf Receivership tax-lien papers.",
                },
                "value_charge_flip": "conspiracy_depth: reactive_december_retaliation -> six_month_premeditated_antwerp_nola_ambush",
                "active_opposition_and_clock": "trg_s3_gulf_atlantic_escrow_parity_clock & trg_s3_nola_1919_bouchard_probate_dock & trg_s3_atlantic_eighth_seat_governance_audit (all synchronized on Sat Dec 26 noon).",
                "someone_behaves_badly": "Gabriel sharply challenges Katarina in front of Arthur Pendelton and Margot over whether flying straight back into Delacroix and Rochefort's teeth is real loyalty or her five-century reflex to chase the sharpest blade.",
            },
            "core_problem": "IS: Antwerp Maritime Receivership bought Camille's 1924 workshop tax lien six months ago so Rochefort and Delacroix can launch a strictly lawful municipal auction without breaking Sternberg's Exception 1; SHOULD: Katarina and Gabriel must fly south tomorrow armed with Arthur Pendelton's commercial brief and unbroken unity.",
            "pressure_and_dilemma": "Exception 1 protects Camille's consecrated brick sill against supernatural trespass, yet offers zero shield against an accelerated Louisiana parish sheriff's auction.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Antwerp's June 2026 purchase of Camille's 1924 tax lien threatens to force Camille off the Third Co-Executor line before Dec 26.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Savannah's winter harbor stays open cleanly through Christmas while the final audit verdict hinges on Dec 26 noon.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Margot realizes a lawful parish tax auction bypasses Exception 1's consecrated-threshold protection completely without costing Gruber a single Zurich franc.",
                },
            ],
            "who_knows_what": {
                "npc_arthur_pendelton": {
                    "knows": [
                        "Scheldt-Gulf Receivership directed by Sebastian Rochefort purchased Camille's 1924 tax lien six months ago in June 2026",
                        "Savannah's port and Marcel's winter crates stay open through Christmas",
                    ],
                    "falsely_believes": ["This is strictly a predatory international maritime real-estate takeover targeting historic Bouchard estates"],
                    "hides": ["Quiet Southern satisfaction repaying Katarina for bringing him and Owen home safe off Tybee dock"],
                    "must_not_know": ["Anything supernatural about vampires, consecrated thresholds, or Geneva's immortal council"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "Alois Gruber, Rochefort, and Delacroix coordinated their Louisiana receivership buy six months before Vienna's audit began",
                        "Under Louisiana civil law an outside lienholder can petition for a 48-hour municipal auction",
                    ],
                    "falsely_believes": ["He simply spotted a coordinated European commercial cartel early enough for Savannah's lawyers to fight back"],
                    "hides": ["Deep steady pride standing shoulder to shoulder beside Arthur Pendelton and Margot Beauchamp"],
                    "must_not_know": ["Anything about immortal tribunals or Celeste's 1919 Paris banking tie-breaker"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Antwerp bought Camille's 1924 tax lien back in June before Vienna's audit even opened",
                        "Flying back to New Orleans puts them directly between Delacroix and Rochefort on Louisiana turf",
                    ],
                    "falsely_believes": ["Warning Katarina bluntly keeps them both sharp and clear-headed before tonight's rest"],
                    "hides": ["Fierce protective tension knowing how fast a pre-laid six-month trap can snap shut"],
                    "must_not_know": ["That Alois Gruber is simultaneously filing in Geneva to seize censured Celeste's dormant 1919 Paris bank tie-breaker seat"],
                },
            },
            "cause_and_effect": "Uncompelled Lukas Steiner, Margot Beauchamp, and Arthur Pendelton audit Gulf receivership rolls -> Because they uncover Antwerp's June 2026 purchase of Camille's 1924 tax lien bypassing Exception 1 -> Katarina and Gabriel prepare to fly straight back to New Orleans tomorrow morning knowing Rochefort and Delacroix planned this squeeze six months ago.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Agree heroically to charge straight to the airport without questioning the odds.",
                    "original_chosen_reaction": "Challenge Katarina candidly right across Margot's cedar table, testing whether her reflex to sprint toward both adversaries comes from genuine loyalty or centuries of chasing danger.",
                    "new_light_reframe": "Honors his Beat 62 kitchen-table pact to argue straight in daylight rather than silently brooding.",
                    "voice_fingerprint_check": "Dry, candid 140-year-old equal who refuses romantic blindness even while standing at her flank.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Arthur Pendelton defend her motive without a flicker of compulsion while Gabriel tests her straight feels like the exact honest belonging she never knew existed.",
                    "whole_life_pressure": "One final quiet night in Forsyth Square before Sunday morning's early charter straight back to New Orleans.",
                    "sensory_perceptions": {
                        "sight": "June 2026 Scheldt-Gulf Receivership purchase stamp printed stark beneath Arthur's tortoiseshell spectacles.",
                        "hearing": "Marcel letting out a low, wry Bay Street whistle across the reading room.",
                        "touch_and_kinesthetics": "Crisp Georgia legal brief heavy inside her scarred left palm.",
                        "smell": "Cedar archive cabinets, old paper, and winter rain gathering outside.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Tybee dock in Beat 60 as Arthur Pendelton promised Savannah remembers who walks into daylight for family."],
                    "emotions": {
                        "surface_emotion": "grave_unflinching_focus",
                        "hidden_underlying_emotion": "chilled_respect_realizing_gruber_and_delacroix_planned_this_since_june",
                    },
                    "needs": ["Warn Helena and Camille over the evening wire", "Share one honest, unguarded night with Gabriel in Forsyth gallery before returning to New Orleans"],
                    "intentions": "Await player move returning to Forsyth Square gallery for Saturday night before Sunday's dawn wire.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Testing Katarina out loud in front of Arthur clears the protective pressure in his chest; he knows she is going back south for Helena and Camille, not adrenaline.",
                    "whole_life_pressure": "Early 8:30 AM Sunday charter back to New Orleans Lakefront.",
                    "sensory_perceptions": {
                        "sight": "Arthur Pendelton sliding a crisp Georgia commercial brief across cedar.",
                        "hearing": "Lukas Steiner rustling Gulf receivership copies beside Margot.",
                        "touch_and_kinesthetics": "Warm cedar wood beneath his palm.",
                        "smell": "Cedar shavings and damp brick outside Whitaker Street.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Swearing on Beat 62's sunlit morning never to walk out into the rain when he has a real argument to put on the table."],
                    "emotions": {
                        "surface_emotion": "sharp_candid_vigilance",
                        "hidden_underlying_emotion": "deep_steady_pride_in_katarinas_unmasked_resolve",
                    },
                    "needs": ["Warn Helena about the June 2026 tax-lien purchase", "Hold Katarina close tonight before six days of open Louisiana war"],
                    "intentions": "Thank Arthur, Margot, Lukas, Marcel, and Raymond, then walk Katarina home to Forsyth Square.",
                    "internal_monologue": "Six months ahead of us. Fine. Let Gruber, Rochefort, and Delacroix stack every paper they bought since June; tonight belongs to Forsyth Square, and tomorrow morning we fly straight back to Helena.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_157_script},
        "player_handoff": {
            "active_dilemma": "Lukas Steiner and Arthur Pendelton proved Antwerp bought Camille's 1924 tax lien back in June 2026 to bypass Exception 1 legally, setting up an open two-empire collision in New Orleans tomorrow.",
            "prompt": "Returning to quiet, hearthlit Forsyth Square gallery with Gabriel on Saturday night at 10:30 PM EST before fading cleanly into Sunday 7:10 AM EST coffee and Celeste's urgent Geneva wire, how do you claim one unhurried night together before six days of battle?",
        },
    }

    # =========================================================================
    # BEAT 158: Forsyth Square Gallery - The Quiet Before the Gulf (Adult Intimacy #2)
    # =========================================================================
    move_158 = (
        "Advancing nine hours and twenty minutes to Saturday night at 10:30 PM EST inside our "
        "hearthlit Forsyth Square upstairs gallery after briefing Helena over the evening wire "
        "and setting Arthur Pendelton's certified commercial brief neatly beside our packed "
        "travel valises, I turn straight into Gabriel's arms without a trace of armor left. "
        "Meeting his unhurried gaze in warm firelight, I guide his palms slowly beneath my silk "
        "collar as his lips trace warm along my jaw, throat, collarbone, and parted mouth in "
        "deep consenting adult parity, letting gentle caresses, skin warmth, and quiet shared "
        "breath anchor us both before fading cleanly to black straight into Sunday morning at "
        "7:10 AM EST as Beatrice Moreau's urgent red diplomatic receiver chimes sharply beside "
        "steaming chicory coffee."
    )

    beat_158_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, DEC 19, 2026 - 10:30 PM EST)\n\n"
        "Low oak firelight stripes the floorboards beside Arthur Pendelton's ribboned brief and "
        "our solid brass house key. Gabriel cups Katarina's face gently between warm palms, "
        "smoothing dark silk off her shoulders as his thumb traces soft beneath her ear. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "granite_quiet_resolve -> deeply_anchored_unguarded_devotion",
            },
            "Gabriel and Katarina shared deeply earned, unhurried consenting adult intimacy beside Forsyth gallery's hearth before returning to New Orleans",
        )
        + "\n\nGABRIEL\n"
        "Sorry for snapping across Margot's cedar table earlier, love. Hearing Antwerp planned "
        "six months ahead made my blood run cold, not because I doubt why you fly back south, "
        "only because I finally have a life in this room worth guarding.\n"
        "Stay right here against my hands tonight, Katarina. Let my mouth linger slow along "
        "your jaw and down the warm line of your neck, kissing the soft hollow above your "
        "collarbone while my palms slide warm along your waist and back. Feel how easy your "
        "breath turns against my lips when every mask is gone, just warm skin, unhurried "
        "touch, and equal weight holding both of us steady until dawn.\n\n"
        "Katarina tilts her throat softly into his slow kisses, her scarred left palm resting "
        "warm across his chest over his silver rib line as gentle caresses deepen in amber "
        "firelight. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "grave_unflinching_focus -> deeply_centered_unmasked_belonging_before_gulf_reckoning",
            },
            "Katarina met Gabriel in full unguarded adult closeness before Sunday morning's return to New Orleans",
        )
        + "\n\nGABRIEL\n"
        "Six days until Christmas noon, Katarina Petrova, and zero ghosts left between us. "
        "Breathe slow against my mouth until morning finds our window.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (SUNDAY, DEC 20, 2026 - 7:10 AM EST / 1:10 PM CET)\n\n"
        "Gray Sunday dawn filters through tall shutters over two steaming chicory mugs as "
        "Beatrice Moreau's red diplomatic phone rings sharp on the oak nightstand.\n\n"
        "CELESTE (V.O.)\n"
        "Drop your coffee cups and listen fast, Katarina! Two hours ago on Geneva's emergency "
        "Sunday docket, Director Alois Gruber filed a sealed constitutional petition targeting "
        "my own dormant 1919 Paris Merchant Bank charter! Because my two-year enforcement "
        "censure bars me from exercising active executive trust seats, Gruber wants Geneva "
        "to transfer my old 1919 Paris bank's tie-breaker proxy straight to Haus Bruckner on "
        "Wednesday December twenty-third!\n\n"
        "BEATRICE (V.O.)\n"
        "And Helena just wired from New Orleans five minutes ago, Katarina: Sebastian "
        "Rochefort landed at Lakefront last night, and uncompelled Maître Simone Broussard "
        "just summoned Helena and Camille to Camille's Garden District studio at noon sharp! "
        "Your Savannah charter lifts in eighty minutes; get straight onto that runway!"
    )

    beat_158 = {
        "turn_metadata": {
            "beat_id": 158,
            "scene_title": "The Quiet Before the Gulf",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-12-20T12:10:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 - 7:10 AM EST / 1:10 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "18 hours",
            "calendar_check": "Advances monotonically across night fade-to-black from Beat 157 (Sat Dec 19 18:10Z -> Sun Dec 20 12:10Z, Sun Dec 20 7:10 AM EST / 1:10 PM CET). 6 days 5h 50m remain to Sat Dec 26 12:00 PM CST hard convergence.",
            "why_cut_here": "Delivers Chunk 12's second earned consensual adult sensual sequence (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black, resolving Gabriel's Beat 157 friction organically without melodrama), then cuts razor-sharp into Sunday morning's double bombshell: Gruber weaponizing Celeste's Season 2 Two-Year Censure over a dormant 1919 Paris bank tie-breaker seat on Wednesday Dec 23 while Rochefort lands in New Orleans.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim honest peace before Sunday's flight; at dawn Celeste and Beatrice warn that Gruber just weaponized Celeste's Beat 115/120 censure for Wednesday Dec 23 while Rochefort hits New Orleans.",
                    "what_if_they_fail": "If Gruber captures Celeste's dormant 1919 Paris bank tie-breaker on Wednesday AND Delacroix forces Camille out on Tuesday, Savannah loses both rivers before Dec 26.",
                    "why_now": "The Savannah charter lifts in eighty minutes and Broussard convenes at Camille's Garden District workshop at noon Central.",
                },
                "value_charge_flip": "sunday_dawn: tranquil_domestic_parity -> multi_continent_censure_ambush",
                "active_opposition_and_clock": "trg_s3_gulf_atlantic_escrow_parity_clock & trg_s3_nola_1919_bouchard_probate_dock & trg_s3_atlantic_eighth_seat_governance_audit (6 days to Dec 26; Gruber's Wednesday Dec 23 Geneva petition just dropped).",
                "someone_behaves_badly": "Director Alois Gruber files a surprise Sunday morning Geneva constitutional petition exploiting Celeste's honorable Season 2 censure to grab her dormant 1919 Paris bank tie-breaker seat.",
            },
            "core_problem": "IS: Alois Gruber just connected Vienna's Season 2 censure cost straight into New Orleans's 1919 trust by petitioning Geneva for Celeste's dormant 1919 Paris bank tie-breaker seat while Rochefort lands in Louisiana; SHOULD: Katarina and Gabriel must reach Camille's Garden District workshop by noon Central to connect every piece.",
            "pressure_and_dilemma": "Celeste's permanent Season 2 Two-Year Censure — which saved Savannah's Eighth Seat in Beat 120 — has just been turned into Gruber's surgical crowbar.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Maître Simone Broussard called an urgent Sunday noon session at Camille's Garden District studio as Rochefort arrives in New Orleans.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber's Wednesday Dec 23 Geneva petition directly threatens the Dec 26 Biennial Audit balance.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "6 days 5h 50m remain to Dec 26 noon while Gruber exploits Celeste's Beat 120 censure on Geneva's Sunday emergency docket.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Alois Gruber just petitioned Geneva's Sunday emergency docket to transfer executive control of her dormant 1919 Paris Merchant Bank charter to Haus Bruckner on Wednesday Dec 23 citing her two-year censure",
                        "She is furious because she never linked that dusty 1919 Paris bank charter to Clarisse Bouchard's New Orleans trust until right now",
                    ],
                    "falsely_believes": ["Gruber is merely harassing her back-bench standing rather than unlocking a specific New Orleans Gulf tie-breaker clause"],
                    "hides": ["Cold icy alarm realizing her Beat 120 censure just became a live Season 3 weapon"],
                    "must_not_know": ["That Adeline Bouchard's late grandfather wrote Celeste's 1919 Paris bank directly into the Bayou St. John Wharf Mortgage as alternate tie-breaker"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Sebastian Rochefort landed in New Orleans last night",
                        "Uncompelled Maître Simone Broussard called an urgent Sunday noon meeting at Camille's Garden District studio",
                    ],
                    "falsely_believes": ["Broussard simply found a clean civil-law way to stall the 1924 tax lien"],
                    "hides": ["Sharp constitutional alertness coordinating Arthur Pendelton and Lukas Steiner from Savannah"],
                    "must_not_know": ["That Delacroix and Rochefort are about to serve a 47-hour Tuesday municipal auction notice outside Camille's iron gate"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Gruber is exploiting Celeste's Season 2 censure on Wednesday Dec 23 while Rochefort is already physically in New Orleans",
                        "Their Savannah charter lifts in eighty minutes straight back to Louisiana",
                    ],
                    "falsely_believes": ["Reaching Camille's studio by noon lets them unite with Helena and Broussard before Delacroix moves"],
                    "hides": ["Deep lingering peace from Saturday night fueling iron-calm protective readiness"],
                    "must_not_know": ["What secret Adeline's 1919 diary just revealed about Helena's Beat 1 sapphire brooch"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel share unguarded consenting closeness before Sunday dawn -> Because Celeste reports Gruber's surprise Wednesday Geneva censure grab and Beatrice warns Rochefort landed in New Orleans -> Katarina and Gabriel fly immediately back south to Camille's Garden District workshop.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Wail that she should never have accepted her Season 2 censure.",
                    "original_chosen_reaction": "Deliver razor-sharp alpine triage at 7:10 AM over her 1919 Paris Merchant Bank charter without a single word of self-pity, treating Gruber's ambush like a live chessboard move.",
                    "new_light_reframe": "Pays off a permanent Season 2 cost (Celeste's Two-Year Censure from Beat 115/120) as a lethal Season 3 plot pivot!",
                    "voice_fingerprint_check": "Crisp, unsentimental 420-year-old European envoy speaking in statute, dates, and steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking warm and completely anchored beside Gabriel lets her absorb Gruber's surprise Wednesday ambush with pure analytical steel instead of panic.",
                    "whole_life_pressure": "Eighty minutes to Savannah runway; four states west sit Helena, Camille, Broussard, Henri Delacroix, and Sebastian Rochefort.",
                    "sensory_perceptions": {
                        "sight": "Red diplomatic phone light flashing beside steaming black chicory mugs and Arthur's ribboned commercial brief.",
                        "hearing": "Celeste's crisp Geneva urgency cutting across gray Sunday morning quiet.",
                        "touch_and_kinesthetics": "Warm linen collar smooth over her Beat 119 left-rib scar; Beat 59 left-palm scar steady.",
                        "smell": "Chicory coffee and faint woodsmoke.",
                        "taste": "Bitter hot chicory.",
                    },
                    "triggered_memories": ["Watching Celeste calmly unclip her silver unilateral envoy cord in Vienna snow during Beat 120."],
                    "emotions": {
                        "surface_emotion": "centered_razor_urgency",
                        "hidden_underlying_emotion": "fierce_gratitude_for_gabriels_steadiness_paired_with_alarm_for_helena_and_camille",
                    },
                    "needs": ["Reach Camille's 1842 Garden District workshop by 12:45 PM CST", "Discover how Celeste's 1919 Paris bank links to Docket 1919-B"],
                    "intentions": "Await player move advancing across Sunday's flight straight into Camille's Garden District ironwork studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Having settled Saturday's brief friction honestly in warmth leaves him wholly locked onto Katarina's flank.",
                    "whole_life_pressure": "Checking weather ceiling for the 8:30 AM Lakefront flight.",
                    "sensory_perceptions": {
                        "sight": "Packed leather valises resting neatly beside the brass house key.",
                        "hearing": "Beatrice Moreau's brisk countdown to runway boarding.",
                        "touch_and_kinesthetics": "Buttoned linen cuff over his Beat 59 silver scar.",
                        "smell": "Hot chicory and crisp Georgia morning air.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Swearing on Beat 128's twilight balcony to walk through every front door together under open sky."],
                    "emotions": {
                        "surface_emotion": "iron_morning_readiness",
                        "hidden_underlying_emotion": "deep_unshakeable_devotion_to_katarina",
                    },
                    "needs": ["Board the 8:30 AM charter cleanly with Arthur's brief", "Reach Helena and Camille before Rochefort and Delacroix close their jaw"],
                    "intentions": "Lift both valises and head straight for Savannah's runway beside Katarina.",
                    "internal_monologue": "Alois Gruber waited two weeks to turn Celeste's honorable Vienna censure into a guillotine. Grab Arthur's brief, Katarina; let us get down to New Orleans before noon.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_158_script},
        "player_handoff": {
            "active_dilemma": "Alois Gruber just petitioned Geneva to seize censured Celeste's dormant 1919 Paris bank seat on Wednesday Dec 23 while Sebastian Rochefort lands in New Orleans ahead of Maître Broussard's urgent Sunday noon session.",
            "prompt": "Advancing six hours and thirty-five minutes across your Sunday charter back to New Orleans into Dr. Camille Bouchard-Dupre's consecrated 1842 Garden District ironwork studio at 12:45 PM CST, what extraordinary 1919 discovery awaits you beside Helena, Camille, and Maître Broussard?",
        },
    }

    # =========================================================================
    # BEAT 159: Camille's 1842 Garden District Studio - The Brooch Clasp and the Iron Gate
    # =========================================================================
    move_159 = (
        "Advancing six hours and thirty-five minutes across our morning flight back to rain-darkened "
        "New Orleans to Sunday at 12:45 PM CST, I step openly under my true legal name beside "
        "Gabriel through the hand-forged wrought-iron gate of Dr. Camille Bouchard-Dupre's "
        "consecrated 1842 Garden District architectural ironwork studio. Setting Arthur Pendelton's "
        "Savannah commercial brief and Celeste's Sunday morning Geneva alert flat on Camille's "
        "drafting table beside Sovereign Eighth Peer Helena and uncompelled Maître Simone "
        "Broussard, I listen razor-sharp as Camille shows us what Adeline's 1919 diary just "
        "matched against Helena's Beat 1 sapphire brooch right before three slow brass knocks "
        "ring outside the iron garden gate."
    )

    beat_159_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - DAY (SUNDAY, DEC 20, 2026 - 12:45 PM CST)\n\n"
        "High rain-washed clerestory windows illuminate wrought-iron scroll templates, lime "
        "mortar jars, and a steaming pot of lemon vervain. On Camille's scarred oak drafting "
        "table sit Adeline Bouchard's leather 1919 diary, Adeline's bronze magnolia counter-seal, "
        "Marcel's Beat 96 German-silver dividers, and Helena's Beat 1 sapphire brooch turned "
        "clasp-up under a raking magnifying lamp. "
        + sc(
            "W",
            "location",
            "nola_camille_workshop",
            50,
            {
                "atmosphere": "consecrated_1842_creole_ironwork_sanctuary_hum_of_archival_breakthrough",
                "access_security": "hand_forged_wrought_iron_gate_and_adeline_bouchard_1842_consecrated_threshold_intact",
            },
            "Katarina and Gabriel entered Dr. Camille Bouchard-Dupre's consecrated 1842 Garden District architectural ironwork studio",
        )
        + "\n\nCAMILLE\n"
        "Welcome inside Adeline's 1842 threshold, Katarina Petrova and Monsieur Gabriel; thank "
        "you for flying straight down with Arthur Pendelton's brief. Before we even touch "
        "Antwerp's June tax-lien purchase, look under my magnifying lamp right now. Yesterday "
        "Helena measured my 1919 bronze magnolia counter-seal with Marcel's German-silver "
        "dividers, and then she unpinned her grandmother's sapphire brooch.\n"
        "Read Adeline's October 1919 diary entry beside that gold clasp: 'Clarisse foresaw "
        "the Austrian woman buying our brother-in-law's quiet safety on Bourbon Street; "
        "therefore we milled the thirty-four-millimeter bezel notch straight into our sister "
        "brooch clasp so neither Savannah nor New Orleans ever unlocks the silver Gulf key's "
        "inner cipher sleeve alone.'\n\n"
        "HELENA\n"
        "Do you hear that, Katarina?! The exact sapphire brooch you lifted off my Bull Street "
        "workbench in Beat One and handed back freely across Forsyth's rug is the physical "
        "Savannah half of Clarisse's Gulf Sanctuary Key! Clarisse did NOT curse you in 1919; "
        "she trusted that whoever held Savannah and New Orleans together would need both halves "
        "in honest daylight!\n\n"
        "Uncompelled Maître Simone Broussard lifts her tortoiseshell glasses from Arthur "
        "Pendelton's commercial brief, her Creole poise turning razor-grim as she taps her "
        "watch.\n\n"
        "BROUSSARD\n"
        "Magnificent family craftsmanship, ladies, though hold your breath because I did not "
        "call you both here on a Sunday purely to admire brooches. At eleven-thirty this morning "
        "Henri Delacroix and Antwerp's Sebastian Rochefort lodged an Emergency Municipal "
        "Interpleader outside regular probate chambers, citing June's Scheldt-Gulf tax-lien "
        "purchase AND a 1919 Bayou St. John Wharf Mortgage!\n\n"
        "Three slow, measured brass knocks strike Camille's deadbolted wrought-iron garden gate "
        "across the rain-wet brick courtyard. Through the black iron magnolias stand Henri "
        "Delacroix, Sebastian Rochefort, and Olivier Lemaire strictly on public slate pavement, "
        "holding a crimson-ribboned parish auction writ clear of the threshold. "
        + sc(
            "W",
            "person_or_agent",
            "npc_sebastian_rochefort",
            50,
            {
                "location": "nola_camille_workshop",
                "emotional": "silky_condescending_assurance -> cold_triumphant_convergence",
                "knowledge_gained": "katarina_gabriel_helena_camille_and_broussard_are_all_inside_camilles_1842_workshop",
            },
            "Sebastian Rochefort united physically with Henri Delacroix and Olivier Lemaire outside Camille's consecrated 1842 Garden District iron gate",
        )
        + "\n\nGABRIEL\n"
        "Look at their boots planted six inches back on public slate, Katarina. Zero breach of "
        "Sternberg's Exception One. Antwerp and the Quarter Syndicate just arrived together "
        "in broad Sunday daylight, and they brought paperwork instead of steel."
    )

    beat_159 = {
        "turn_metadata": {
            "beat_id": 159,
            "scene_title": "The Brooch Clasp and the Iron Gate",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-20T18:45:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 - 12:45 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 35 minutes",
            "calendar_check": "Advances monotonically +6h 35m from Beat 158 (12:10Z -> 18:45Z, Sun Dec 20 12:45 PM CST). 5 days 23h 15m remain to Sat Dec 26 12:00 PM CST hard convergence.",
            "why_cut_here": "Pays off an extraordinary Season 1 Beat 1 callback (Helena's sapphire brooch clasp physically carries the 34mm bezel notch mating with Adeline's 1919 bronze counter-seal and Clarisse's Gulf Sanctuary Key!), reunites Katarina, Gabriel, Helena, Camille, and uncompelled Maître Broussard inside Camille's consecrated 1842 studio, and brings Henri Delacroix and Sebastian Rochefort together on public pavement outside the iron gate for Beat 160's Midpoint Reversal.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Camille and Helena reveal Clarisse's true 1919 trust design uniting both branches via the Beat 1 sapphire brooch; Delacroix and Rochefort arrive outside the gate with a strictly lawful Emergency Municipal Interpleader.",
                    "what_if_they_fail": "Losing Camille's 1842 workshop or failing to answer the Bayou St. John Wharf Mortgage shatters Bouchard joint standing before Dec 26.",
                    "why_now": "Delacroix and Rochefort are standing directly outside the wrought-iron gate right now holding an accelerated parish auction writ.",
                },
                "value_charge_flip": "bouchard_unity: discovered_brooch_key_miracle -> immediately_ambushed_at_the_iron_gate",
                "active_opposition_and_clock": "trg_s3_gulf_atlantic_escrow_parity_clock & trg_s3_nola_1919_bouchard_probate_dock & trg_s3_atlantic_eighth_seat_governance_audit (all synchronized on Dec 26 noon, now colliding with Delacroix-Rochefort's Sunday Interpleader).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clarisse Bouchard designed Helena's Beat 1 sapphire brooch and Camille's 1919 bronze counter-seal to unlock the Gulf Sanctuary Key together, yet Delacroix and Rochefort just arrived strictly outside Exception 1's consecrated line carrying a lawful municipal auction writ; SHOULD: Katarina, Helena, Camille, and Broussard must step out to the iron gate and face the full Midpoint Reversal unblinking.",
            "pressure_and_dilemma": "Because Delacroix and Rochefort remain meticulously on public pavement, Exception 1 stays intact and Savannah cannot use force or compulsion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Adeline's 1919 diary proves Helena's Beat 1 sapphire brooch clasp and Camille's bronze counter-seal are the physical twin keys to the silver Gulf Sanctuary Key.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Rochefort arrived physically in New Orleans beside Delacroix to finish the Dec 26 audit fight on Louisiana soil.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Delacroix and Rochefort deliberately stop six inches back on public slate outside Camille's consecrated 1842 gate, respecting Exception 1 to the millimeter while serving lawful municipal foreclosure.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Adeline's 1919 diary proves Clarisse foresaw Katarina's sacrifice and milled the matching 34mm cipher gauge into Helena's Beat 1 sapphire brooch clasp",
                        "Henri Delacroix, Sebastian Rochefort, and Olivier Lemaire are knocking outside her wrought-iron gate with an Emergency Municipal Interpleader",
                    ],
                    "falsely_believes": ["Arthur Pendelton's commercial brief and Maître Broussard can easily delay a Sunday tax filing until after Christmas"],
                    "hides": ["Fierce Creole loyalty warming fast toward Helena and Katarina as real family"],
                    "must_not_know": ["That the auction deadline is Tuesday Dec 22 noon (47 hours) and that her grandfather's 1919 wharf mortgage names Celeste's censured Paris bank as alternate tie-breaker"],
                },
                "npc_helena": {
                    "knows": [
                        "Her grandmother's Beat 1 sapphire brooch carries the physical 34mm Bouchard bezel gauge matching Adeline's bronze counter-seal",
                        "Rochefort and Delacroix just united physically outside Camille's iron gate",
                    ],
                    "falsely_believes": ["Having both brooch and counter-seal together means they already hold the decisive upper hand"],
                    "hides": ["Electric wonder realizing Beat 1's stolen brooch was always Clarisse's twin Gulf key"],
                    "must_not_know": ["How lethal the 47-hour Tuesday auction plus Gruber's Wednesday Geneva censure grab is about to prove"],
                },
                "npc_simone_broussard": {
                    "knows": [
                        "Delacroix and Rochefort filed an Emergency Municipal Interpleader citing June's tax-lien purchase and a 1919 Bayou St. John Wharf Mortgage",
                        "She remains 100 percent uncompelled and fiercely protective of clean Louisiana civil procedure",
                    ],
                    "falsely_believes": ["The 1919 Bayou St. John Wharf Mortgage is merely an ordinary secondary commercial encumbrance"],
                    "hides": ["Sharp civil-law suspicion smelling a well-funded European trap outside the gate"],
                    "must_not_know": ["That the 1919 wharf mortgage contains a hidden tie-breaker clause naming Celeste de Montclair's former Paris bank"],
                },
            },
            "cause_and_effect": "Camille and Helena discover Helena's Beat 1 sapphire brooch clasp physically mates with Adeline's 1919 bronze counter-seal -> Because Henri Delacroix and Sebastian Rochefort simultaneously knock strictly outside Camille's consecrated iron gate carrying their Emergency Municipal Interpleader -> Both sides step to the iron bars for Season 3's irreversible Midpoint Reversal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Swoon over family destiny and hand Katarina her bronze seal immediately.",
                    "original_chosen_reaction": "Read Adeline's 1919 diary with crisp architectural-conservator precision under a magnifying lamp, measure the exact 34mm bezel gauge on Helena's brooch clasp, and walk straight to her own iron gate to answer Delacroix.",
                    "new_light_reframe": "Elevates Beat 1's iconic sapphire brooch from a stolen disguise into the literal physical bridge uniting Savannah and New Orleans across three seasons.",
                    "voice_fingerprint_check": "Grounded, razor-sharp Tulane ironwork conservator speaking in measurements, diaries, and clear boundaries.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Learning that Clarisse Bouchard foresaw her 1919 Bourbon Street sacrifice and built the twin key straight into Beat 1's sapphire brooch hits deeper than any ledger in Europe.",
                    "whole_life_pressure": "Henri Delacroix, Sebastian Rochefort, and Olivier Lemaire are standing six inches outside Camille's consecrated iron gate right now.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire brooch gleaming clasp-up beside Adeline's bronze counter-seal and Marcel's Beat 96 German-silver dividers.",
                        "hearing": "Three slow, unhurried brass knocks echoing off wet black wrought-iron magnolias outside.",
                        "touch_and_kinesthetics": "Scarred left palm resting light beside Helena's shoulder; Beat 119 left-rib scar steady under dark wool.",
                        "smell": "Beeswax, forge lime, crushed lemon vervain, and Gulf rain.",
                        "taste": "Humid winter air.",
                    },
                    "triggered_memories": ["Unpinning that exact sapphire brooch on Beat 1's Forsyth balcony never dreaming Clarisse Bouchard had milled 1919's key gauge straight into its gold clasp."],
                    "emotions": {
                        "surface_emotion": "razor_poised_alertness",
                        "hidden_underlying_emotion": "struck_quiet_awe_over_clarisses_1919_forethought_instantly_hardening_against_the_gate",
                    },
                    "needs": ["Hear Delacroix and Rochefort's exact Sunday Interpleader demand at the gate", "Keep zero innocent mortals compelled as Exception 2 demands"],
                    "intentions": "Await player move stepping out to Camille's wrought-iron garden gate to face Delacroix and Rochefort.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Pinning her grandmother's sapphire brooch back onto her collar knowing its clasp literally matches Adeline's bronze seal turns her into an unshakeable bridge between both cities.",
                    "whole_life_pressure": "Watching Delacroix and Rochefort standing side by side outside Camille's iron gate.",
                    "sensory_perceptions": {
                        "sight": "Black wrought-iron magnolia bars framing Henri Delacroix's ivory suit and Sebastian Rochefort's charcoal wool.",
                        "hearing": "Maître Simone Broussard snapping her spectacles firmly onto her nose.",
                        "touch_and_kinesthetics": "Sapphire brooch warm against her collarbone; Marcel's dividers solid in her pocket.",
                        "smell": "Wet slate and lemon vervain.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Standing face-to-face with Viktor Novak outside Bull Street in Beat 30 refusing to flinch on her own flagstones."],
                    "emotions": {
                        "surface_emotion": "luminous_unblinking_command",
                        "hidden_underlying_emotion": "fierce_protective_loyalty_toward_both_camille_and_katarina",
                    },
                    "needs": ["Walk straight to Camille's iron gate beside Katarina, Camille, Gabriel, and Broussard"],
                    "intentions": "Step out under the dry studio eaves facing both adversaries openly.",
                    "internal_monologue": "Beat One's sapphire brooch was Clarisse's twin key all along. Fine, Henri Delacroix and Sebastian Rochefort, stand out in the rain and show us whatever paper you brought.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_159_script},
        "player_handoff": {
            "active_dilemma": "Adeline's diary just proved Helena's Beat 1 sapphire brooch clasp carries the twin 34mm gauge for the Gulf Sanctuary Key, right as Henri Delacroix and Sebastian Rochefort knock strictly outside Camille's consecrated iron gate carrying an Emergency Municipal Interpleader.",
            "prompt": "Advancing twenty minutes to Sunday 1:05 PM CST at Camille's deadbolted wrought-iron garden gate for Season 3's Midpoint Reversal, how do you, Helena, Camille, Gabriel, and uncompelled Maître Broussard face Delacroix and Rochefort's twin ambush?",
        },
    }

    # =========================================================================
    # BEAT 160: Camille's Garden Gate - The Third Signature on the Ledger (SEASON 3 MIDPOINT REVERSAL!)
    # =========================================================================
    move_160 = (
        "Advancing twenty minutes to Sunday afternoon at 1:05 PM CST beneath the rain-washed "
        "eaves inside Dr. Camille Bouchard-Dupre's deadbolted wrought-iron garden gate, I stand "
        "openly under my true legal name beside Sovereign Eighth Peer Helena, Camille, Gabriel, "
        "and uncompelled Maître Simone Broussard without lifting a hand toward the latch or "
        "touching a single mortal mind. Meeting Henri Delacroix and Sebastian Rochefort squarely "
        "through the iron magnolias as Olivier Lemaire slides their crimson-ribboned Emergency "
        "Municipal Interpleader and wet-ink 1919 Bayou St. John Wharf Mortgage through the "
        "brass mail slot, I hold completely still as Maître Broussard reads the twin bombshell "
        "aloud and Season Three's Midpoint locks into place."
    )

    beat_160_script = (
        "EXT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRON GATE - DAY (SUNDAY, DEC 20, 2026 - 1:05 PM CST)\n\n"
        "Rain beads across black iron magnolias dividing public slate from Adeline's consecrated "
        "courtyard. Standing six inches outside the sill to honor Exception One, Henri Delacroix "
        "nods as Sebastian Rochefort slides a crimson parish auction writ beside an authentic "
        "1919 Bayou St. John Wharf Mortgage through the mail slot to uncompelled Maître "
        "Simone Broussard. "
        + sc(
            "W",
            "object",
            "obj_1919_bayou_st_john_wharf_mortgage_and_auction_writ",
            100,
            {
                "spatial_location": "nola_camille_workshop_courtyard_table",
                "physical_condition": "authentic_orleans_parish_tuesday_dec_22_420k_auction_writ_paired_with_1919_wharf_mortgage_naming_celeste_paris_bank_tiebreaker",
                "ownership_possession": "served_lawfully_outside_consecrated_threshold_by_delacroix_and_rochefort",
            },
            "Delacroix and Rochefort lawfully served a 47-hour Tuesday Dec 22 $420,000 municipal auction writ on Camille's 1842 studio paired with a 1919 wharf mortgage tying alternate arbitration to censured Celeste's 1919 Paris bank",
        )
        + "\n\nROCHEFORT\n"
        "Strict adherence to Exception One, Katarina Petrova: zero Belgian boots on Bouchard "
        "brick. Pure lawful Orleans Parish service of Scheldt-Gulf Receivership's June tax-lien "
        "foreclosure. Tender four hundred twenty thousand dollars cash OR sign a Third "
        "Co-Executor Recusal Waiver by Tuesday December twenty-second at twelve noon Central, "
        "forty-seven hours from now, or your 1842 workshop and every archive inside go to "
        "municipal sheriff's auction!\n\n"
        "DELACROIX\n"
        "And read clause seven of Adeline's father's 1919 Bayou St. John Wharf Mortgage aloud, "
        "Maître Broussard, so Savannah understands why Alois Gruber filed in Geneva this morning.\n\n"
        "Uncompelled Maître Broussard reads the 1919 cursive, going dead still before speaking. "
        + sc(
            "M",
            "person_or_agent",
            "npc_simone_broussard",
            75,
            {
                "location": "nola_camille_workshop",
                "emotional": "fierce_vindicated_creole_judicial_command -> stark_chilled_notarial_alarm",
                "knowledge_gained": "tuesday_dec_22_auction_triggers_1919_wharf_mortgage_tiebreaker_tied_to_celeste_1919_paris_bank",
            },
            "Uncompelled Maître Broussard verified both the lawful 47-hour Tuesday auction writ and the 1919 Paris bank tie-breaker clause",
        )
        + "\n\nBROUSSARD\n"
        "The parish seals are genuine! Clause seven states: 'Should New Orleans's Third "
        "Co-Executor recuse OR lose continuous homestead possession of the 1842 studio, "
        "alternate tie-breaking authority over the silver Gulf Sanctuary Key reverts to the "
        "1919 Paris Merchant Bank chaired by Madame Celeste de Montclair!' If Tuesday's auction "
        "strips Camille's deed, Wednesday's Geneva ruling hands Celeste's censured Paris seat "
        "straight to Alois Gruber, locking BOTH cities before December twenty-sixth!\n\n"
        "Uncompelled Dr. Camille Bouchard-Dupre presses Adeline's 1919 Bronze Magnolia "
        "Counter-Seal cleanly flush against Helena's Beat 1 sapphire brooch behind the iron "
        "bars, unflinching. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            75,
            {
                "location": "nola_camille_workshop",
                "emotional": "earned_watchful_respect_for_katarina -> fierce_unbreakable_bouchard_solidarity",
                "social_relational": "refused_recusal_waiver_standing_openly_beside_helena_katarina_and_gabriel",
            },
            "Dr. Camille Bouchard-Dupre flatly refused Rochefort's recusal waiver, locking Adeline's 1919 bronze counter-seal flush beside Helena's Beat 1 sapphire brooch",
        )
        + "\n\nCAMILLE\n"
        "Keep your recusal waiver dry, Monsieur Rochefort. Forty-seven hours to Tuesday noon, "
        "seventy-two hours until Gruber grabs Celeste's Paris seat Wednesday, and six days "
        "until December twenty-sixth. Bring your checkbook Tuesday morning, because Savannah "
        "and New Orleans are NOT splitting Clarisse's key!\n\n"
        "HELENA\n"
        "Both halves of Clarisse's key stand together inside this gate now, Henri Delacroix. "
        "We have forty-seven hours to break your Tuesday auction with zero mortals compelled.\n\n"
        "GABRIEL\n"
        "Forty-seven hours to save Camille's studio, seventy-two hours to block Gruber in "
        "Geneva, and six days until Christmas noon settles both rivers forever. Season Three "
        "just dropped its full anvil, Katarina; how do we strike back before Tuesday?\n\n"
        "Rain streams down black iron magnolias as Delacroix and Rochefort walk away down wet "
        "slate.\n\n"
        "FADE OUT."
    )

    beat_160 = {
        "turn_metadata": {
            "beat_id": 160,
            "scene_title": "The Third Signature on the Ledger",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-20T19:05:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 - 1:05 PM CST / 2:05 PM EST / 8:05 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from Beat 159 (18:45Z -> 19:05Z, Sun Dec 20 1:05 PM CST). Locks three cascading clocks entering Chunk 13: 47h to Tue Dec 22 12:00 PM CST workshop auction; ~72h to Wed Dec 23 Geneva censure grab; 5d 22h 55m to Sat Dec 26 12:00 PM CST hard convergence.",
            "why_cut_here": "Delivers Chunk 12's costly, irreversible Season 3 Midpoint Reversal & Cliffhanger: Delacroix and Rochefort honor Exception 1 to the millimeter while serving a lawful 47-hour Tuesday $420,000 municipal auction on Camille's 1842 workshop that links directly through a 1919 Bayou St. John Wharf Mortgage into censured Celeste's dormant 1919 Paris bank tie-breaker seat (which Gruber moves to seize Wednesday Dec 23!), while Camille decisively refuses recusal and locks Adeline's bronze counter-seal flush beside Helena's Beat 1 sapphire brooch.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delacroix, Rochefort, and Gruber want to force Camille's recusal or strip her 1842 homestead at Tuesday's municipal auction so Gruber grabs Celeste's censured 1919 Paris tie-breaker Wednesday; Katarina, Helena, Camille, Gabriel, and Broussard want to save Camille's workshop and block Gruber's Geneva grab cleanly without touching a mortal mind.",
                    "what_if_they_fail": "Losing Camille's workshop Tuesday hands Gruber Celeste's tie-breaker Wednesday, forfeiting the silver Gulf Sanctuary Key, locking Savannah's Atlantic tariff voice for two years, and making Gabriel's Beat 23 Austrian customs bar permanent.",
                    "why_now": "47 hours remain until Tuesday Dec 22 noon municipal auction, 72 hours until Wednesday Dec 23 Geneva ruling, and 6 days until Dec 26 noon convergence.",
                },
                "value_charge_flip": "season_3_midpoint: newly_united_bouchard_cousins -> trapped_inside_triple_clock_legal_vice",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (47h Tue Dec 22 auction + 6d Dec 26 cutoff); trg_s3_gulf_atlantic_escrow_parity_clock (5d 22h 55m to Dec 26 noon; Exception 1 unbroken, Exception 2 bars mortal compulsion); trg_s3_atlantic_eighth_seat_governance_audit (Wed Dec 23 Geneva censure grab + Dec 26 verdict).",
                "someone_behaves_badly": "Sebastian Rochefort and Henri Delacroix politely respect Sternberg's consecrated threshold rule by six exact inches while sliding a devastating Tuesday municipal foreclosure and 1919 wharf mortgage straight through Camille's own brass mail slot.",
            },
            "core_problem": "IS: Delacroix, Rochefort, and Gruber fused a six-month-old Antwerp tax-lien auction (47h to Tue Dec 22) directly into Celeste's permanent Season 2 Two-Year Geneva Censure (72h to Wed Dec 23) without violating a single letter of Exception 1; SHOULD: Entering Chunk 13 (Beats 161-176), newly united Savannah and New Orleans must raise/counter Tuesday's $420,000 municipal auction, defend Celeste's 1919 Paris bank tie-breaker in Geneva, and deliver the Gulf Sanctuary Key by Dec 26 with zero innocent mortals compelled.",
            "pressure_and_dilemma": "Raising $420,000 cash cleanly in 47 hours without triggering unlawful foreign loans OR stopping Gruber's Wednesday Geneva move while Celeste remains legally censured leaves zero velvet shortcuts.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Camille refuses recusal and locks Adeline's 1919 bronze counter-seal beside Helena's Beat 1 sapphire brooch, yet Tuesday Dec 22's $420,000 municipal auction threatens her 1842 homestead standing in 47 hours.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber's Wednesday Dec 23 Geneva petition aims to seize Celeste's dormant 1919 Paris bank tie-breaker seat using her permanent Beat 120 censure.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "5d 22h 55m to Sat Dec 26 noon hard convergence; Delacroix and Rochefort complied strictly with Exception 1 while Exception 2 keeps every Savannah and New Orleans mortal 100 percent uncompelled.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Scheldt-Gulf Receivership served a genuine 47-hour Tuesday Dec 22 $420,000 municipal auction writ on her 1842 Garden District workshop",
                        "Losing continuous homestead possession triggers clause seven of the 1919 Bayou St. John Wharf Mortgage handing tie-breaker power to Celeste's 1919 Paris bank (which Gruber moves to seize Wednesday)",
                    ],
                    "falsely_believes": ["She may have to mortgage every personal asset she owns before Tuesday noon to survive"],
                    "hides": ["Fierce electric pride standing shoulder to shoulder beside Helena and Katarina refusing to fold"],
                    "must_not_know": ["What financial or legal counter-strike Savannah's uncompelled circle and Celeste's Geneva back bench can mobilize in 47 hours"],
                },
                "npc_henri_delacroix": {
                    "knows": [
                        "Camille Bouchard-Dupre flatly refused recusal and pressed Adeline's bronze counter-seal flush beside Helena's sapphire brooch",
                        "Both Exception 1 and Exception 2 remain wholly intact while his Tuesday auction and Gruber's Wednesday Geneva move lock Savannah in a triple clock",
                    ],
                    "falsely_believes": ["Neither Savannah nor New Orleans can legally assemble $420,000 unencumbered cash AND block Gruber in Geneva within 47 to 72 hours without breaking Exception 2"],
                    "hides": ["Chilled flicker of Creole wariness seeing the exact 34mm gleam where Adeline's bronze met Clarisse's sapphire brooch clasp"],
                    "must_not_know": ["How Clarisse Bouchard's 1919 diary entry actually binds the inner cipher sleeve of the Gulf Sanctuary Key"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "The Tuesday Dec 22 noon municipal auction notice and 1919 wharf mortgage were served strictly outside the consecrated sill",
                        "Camille's refusal locks their 47-hour countdown straight into Gruber's Wednesday Dec 23 Geneva filing",
                    ],
                    "falsely_believes": ["Katarina Petrova will finally be tempted to break Exception 2 and compel a parish auction clerk by Tuesday morning"],
                    "hides": ["Smooth Flemish triumph walking away beside Henri Delacroix in the rain"],
                    "must_not_know": ["That Katarina will never compel an innocent Louisiana clerk and that Beat 1's sapphire brooch already unlocked Clarisse's hidden key mechanism"],
                },
                "npc_simone_broussard": {
                    "knows": [
                        "Both the 47-hour Tuesday $420,000 municipal auction notice and clause seven of the 1919 wharf mortgage carry genuine Orleans Parish seals",
                        "She remains 100 percent uncompelled and ready to audit every line of June's Scheldt-Gulf lien transfer under Louisiana Civil Code",
                    ],
                    "falsely_believes": ["This is the most ruthless international estate foreclosure she has ever seen in twenty-five years at the Orleans Parish bar"],
                    "hides": ["Fierce Creole indignation determined to find a lawful civil-law defect in Antwerp's June tax-lien assignment before Tuesday noon"],
                    "must_not_know": ["Anything supernatural about vampires, consecrated thresholds, or immortal councils"],
                },
            },
            "cause_and_effect": "Delacroix and Rochefort lawfully serve a 47-hour Tuesday $420,000 municipal auction writ paired with a 1919 wharf mortgage linking straight into censured Celeste's Paris bank tie-breaker -> Because Camille refuses recusal and locks Adeline's bronze counter-seal flush beside Helena's Beat 1 sapphire brooch -> Season 3 Act II closes on a high-stakes irreversible Midpoint Reversal launching Chunk 13 (Beats 161-176).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Break down in tears over losing her historic studio and beg Helena to pay the ransom.",
                    "original_chosen_reaction": "Stand dry-eyed inside her own forged iron gate, lock Adeline's 1919 bronze counter-seal visibly flush against Helena's Beat 1 sapphire brooch, and tell Rochefort to bring his checkbook Tuesday morning.",
                    "new_light_reframe": "Seals Camille's transformation from skeptical outsider into a fearless Bouchard equal entering Season 3 Act III.",
                    "voice_fingerprint_check": "Unflinching New Orleans artisan answering European bankers with forged iron and cold Creole grit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Helena's Beat 1 sapphire brooch lock flush against Adeline's bronze counter-seal while Delacroix and Rochefort turn down the wet slate clarifies everything: every permanent scar and every uncompelled friend across three seasons converges into the next six days.",
                    "whole_life_pressure": "47 hours to Tuesday Dec 22 noon municipal auction ($420,000 cash or civil-law defect); 72 hours to Wednesday Dec 23 Geneva censure grab on Celeste's 1919 Paris bank; 6 days to Dec 26 noon convergence.",
                    "sensory_perceptions": {
                        "sight": "Adeline's 1919 bronze counter-seal gleaming flush beside Helena's Beat 1 sapphire brooch behind wet wrought-iron magnolias.",
                        "hearing": "Rain hissing steady across Garden District slate as Delacroix and Rochefort's footsteps fade.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm warm against wet brick arch; Beat 119 left-rib scar steady.",
                        "smell": "Wet magnolias, beeswax, and lemon vervain.",
                        "taste": "Clean Gulf rain.",
                    },
                    "triggered_memories": ["Standing on Beat 1's Forsyth balcony wearing that stolen sapphire brooch alone, contrasted with standing beside Helena, Camille, Gabriel, and uncompelled Broussard tonight."],
                    "emotions": {
                        "surface_emotion": "razor_iron_resolve",
                        "hidden_underlying_emotion": "fierce_readiness_launching_season_3_act_iii_counterstrike",
                    },
                    "needs": ["Break Tuesday's $420,000 municipal auction legally without compelling any mortal", "Defend Celeste's censured 1919 Paris bank tie-breaker in Geneva Wednesday", "Deliver the unlocked Gulf Sanctuary Key before Dec 26 noon"],
                    "intentions": "Await player move launching Season 3 Act III (Chunk 13, Beat 161).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Feeling Camille press Adeline's bronze flush against her Beat 1 sapphire brooch replaces every shred of shock with quiet, luminous sovereign certainty.",
                    "whole_life_pressure": "47 hours to save her newly found cousin's 1842 workshop and 6 days to settle both rivers.",
                    "sensory_perceptions": {
                        "sight": "Crimson parish wax gleaming wet on the courtyard table beside Maître Broussard's open Civil Code.",
                        "hearing": "Camille's steady, unapologetic Garden District defiance ringing off the iron bars.",
                        "touch_and_kinesthetics": "Sapphire brooch warm against her collarbone; Marcel's German-silver dividers steady in her pocket.",
                        "smell": "Rain-damp jasmine and lemon vervain.",
                        "taste": "Clean wet air.",
                    },
                    "triggered_memories": ["Refusing to run to Charleston in Beat 7 and refusing to yield Bull Street to Vienna in Beat 115."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_fire",
                        "hidden_underlying_emotion": "deep_fierce_joy_finding_a_cousin_who_matches_her_spine_inch_for_inch",
                    },
                    "needs": ["Work with Broussard, Camille, Beatrice, and Arthur Pendelton to break Tuesday's auction cleanly", "Alert Celeste immediately about clause seven of the 1919 wharf mortgage"],
                    "intentions": "Turn straight back to Camille's drafting table to dial Beatrice Moreau and Celeste on the encrypted wire.",
                    "internal_monologue": "Forty-seven hours to Tuesday, seventy-two hours to Wednesday, six days to Christmas noon, and both halves of Clarisse's key standing on the same side of the gate. Let us call Savannah and Geneva right now.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching both Bouchard women stand unblinking beside Katarina while Henri Delacroix and Sebastian Rochefort walk off into the rain hardens his calm into pure granite.",
                    "whole_life_pressure": "His Beat 23 Austrian customs bar becomes permanent if Dec 26 fails, yet his eyes stay squarely on saving Camille's workshop Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Henri Delacroix and Sebastian Rochefort disappearing past rain-shrouded live oaks down the Garden District slate.",
                        "hearing": "Maître Simone Broussard already flipping rapidly through Louisiana Civil Code lien statutes.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch solid in his palm; Beat 59 silver scar quiet beneath wool.",
                        "smell": "Wet brick, iron, and crushed vervain.",
                        "taste": "Clean rain air.",
                    },
                    "triggered_memories": ["Standing on Tybee stone in Beat 59 knowing that honest scars beat velvet every time."],
                    "emotions": {
                        "surface_emotion": "granite_unshakeable_command",
                        "hidden_underlying_emotion": "fierce_quiet_admiration_watching_savannah_and_new_orleans_fuse_into_one_front",
                    },
                    "needs": ["Coordinate Tuesday's municipal auction defense and Wednesday's Geneva censure counterplay with Katarina"],
                    "intentions": "Stand squarely at Katarina's shoulder ready for Season 3 Act III's opening move.",
                    "internal_monologue": "Forty-seven hours on Tuesday's auction, seventy-two hours on Celeste's censured Paris seat, and six days until Christmas noon. Delacroix and Rochefort just showed every card they spent six months stacking; now it is our turn.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold five-century grandmaster calculation inside Palais Bruckner watching every piece of his six-month June-to-December pincer click simultaneously across two continents.",
                    "whole_life_pressure": "Preparing his Wednesday Dec 23 Geneva parliamentary motion seizing Celeste's dormant 1919 Paris bank tie-breaker seat while keeping Mathilde von Sternberg bound by strict statutory precedent.",
                    "sensory_perceptions": {
                        "sight": "Signed copy of Celeste's Beat 120 Two-Year Geneva Enforcement Censure resting cleanly atop the 1919 Bayou St. John Wharf Mortgage duplicate on his snowy Vienna desk.",
                        "hearing": "Encrypted Sunday evening courier chime confirming Rochefort and Delacroix served Camille's Tuesday auction notice cleanly outside her consecrated sill.",
                        "touch_and_kinesthetics": "Heavy gold Haus Bruckner signet cool against his fingers.",
                        "smell": "Old calfskin, cedar fire, and December Vienna snow.",
                        "taste": "Dry Austrian Riesling.",
                    },
                    "triggered_memories": ["Watching Celeste unclip her silver unilateral envoy cord in Beat 120 and instantly recognizing how a dormant 1919 Paris charter turns censure into checkmate."],
                    "emotions": {
                        "surface_emotion": "glacial_patrician_satisfaction",
                        "hidden_underlying_emotion": "sharp_watchful_curiosity_how_katarina_petrova_answers_a_triple_clock_without_mortal_compulsion",
                    },
                    "needs": ["Hold Geneva's Wednesday Dec 23 docket tight until Tuesday's New Orleans auction strips Camille's homestead standing"],
                    "intentions": "File final Wednesday verification exhibits before Lake Geneva's parliamentary clerk tonight.",
                    "internal_monologue": "Your honorable Vienna censure just unlocked New Orleans, Madame Celeste, and not one consecrated threshold was crossed. Let us see how Savannah's Eighth Peer buys four hundred twenty thousand dollars of clean daylight before Tuesday noon.",
                    "offscreen_activity": "Inside Palais Bruckner in snowy Vienna, Director Alois Gruber receives encrypted confirmation that Delacroix and Rochefort served Camille's 47-hour Tuesday auction notice strictly outside Exception 1, and submits his final Wednesday Dec 23 Geneva brief seizing censured Celeste's dormant 1919 Paris bank tie-breaker seat.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_160_script},
        "player_handoff": {
            "active_dilemma": "Season 3 Midpoint Reversal & Cliffhanger: Honoring Exception 1 by six exact inches, Delacroix and Rochefort served a lawful 47-hour Tuesday Dec 22 $420,000 municipal auction on Camille's 1842 studio paired with a 1919 wharf mortgage tying alternate Gulf arbitration to censured Celeste's dormant 1919 Paris bank (which Alois Gruber moves to seize Wednesday Dec 23!), while Camille refuses recusal and locks Adeline's 1919 bronze counter-seal flush beside Helena's Beat 1 sapphire brooch.",
            "prompt": "Launching Season 3 Act III (Chunk 13, Beat 161): with 47 hours to Tuesday's municipal auction, 72 hours to Gruber's Wednesday Geneva censure grab, 6 days to Dec 26 noon convergence, and zero innocent mortals touchable under Exception 2, how do you, Helena, Camille, Gabriel, Broussard, Beatrice, and censured Celeste strike back across both continents?",
        },
    }

    return [
        (move_157, beat_157),
        (move_158, beat_158),
        (move_159, beat_159),
        (move_160, beat_160),
    ]


def build_chunk_12_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 3 Act II beats (Beats 145-160)."""
    return (
        _build_beats_145_to_148()
        + _build_beats_149_to_152()
        + _build_beats_153_to_156()
        + _build_beats_157_to_160()
    )


def _append_custom_chunk12_qa(
    out_jsonl: Path, preserved_prior_curated: list[dict[str, Any]]
) -> int:
    """Preserve all prior curated Season 1-3 Act I QA items and append rich Beat 1->160
    cross-season multi-hop, trigger-collision, zero-mortal-compulsion, and Season 3 Act II
    Midpoint Reversal QA items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk12_items: list[dict[str, Any]] = [
        {
            "category": "season_3_cathedral_trust_and_camille_arc",
            "target_entity": "npc_camille_bouchard",
            "evidence_beats": [143, 144, 145, 147, 148, 156, 159, 160],
            "question": (
                "Trace how Katarina Petrova earned the trust of uncompelled New Orleans Third "
                "Co-Executor Dr. Camille Bouchard-Dupre across Beats 145-160 without using "
                "covert surveillance or compulsion."
            ),
            "ground_truth": {
                "unwatched_cathedral_test": "In Beat 145 Katarina honored Helena and Camille's boundary 100%, refusing to tail Helena or listen at St. Louis Cathedral while taking Helena's attested Sworn Savannah Proxy to face Antwerp at 9:40 AM EST.",
                "earned_friction_and_proving_ground": "In Beat 147 uncompelled, vervain-protected Tulane architectural ironwork conservator Dr. Camille Bouchard-Dupre (31) confronted Katarina directly over locking Clarisse's trust in 1919 without telling Adeline's line and refused to sign premature consent until Savannah proved at Saturday's Dual-Chair hearing that it would not trade Louisiana's Gulf rights to buy off Antwerp or clear Gabriel's Austrian customs bar.",
                "solidarity_at_midpoint": "After watching Katarina keep Savannah's harbor open without sacrificing New Orleans or compelling a single clerk (Beat 156), Camille invited Katarina inside her consecrated 1842 Garden District studio (Beat 159) and flatly refused Rochefort's recusal waiver at Beat 160, locking Adeline's 1919 Bronze Magnolia Counter-Seal flush against Helena's Beat 1 sapphire brooch.",
            },
        },
        {
            "category": "season_3_trigger_lifecycle_de_vries",
            "trigger_id": "trg_s3_devries_antwerp_escrow_echo",
            "targets": ["npc_pieter_de_vries", "npc_sebastian_rochefort", "npc_beatrice_moreau"],
            "evidence_beats": [145, 148, 149, 150, 152, 154, 155],
            "question": (
                "Audit the complete lifecycle of trg_s3_devries_antwerp_escrow_echo across Beats 152-155, "
                "including why zero innocent mortals were touched, how it exposed Alois Gruber's 8M-franc "
                "Zurich indemnity, how Rochefort tripped Exception 1, and how Beatrice and uncompelled "
                "Lukas Steiner dissolved it cleanly via Exception 2."
            ),
            "ground_truth": {
                "planting_beat_152": "Planted strictly on culpable 260-year-old Antwerp Maritime Exchange Chief Notary Pieter De Vries inside River Street Hotel's deserted upper mezzanine corridor (zero Savannah mortals present or touched), anchored in his 1690 Bruges-Antwerp mercantile guild motto ('Scheldt Double-Entry, Zero Unlisted Principals') revealed by Camille's 1998 audit sheet (Beat 148).",
                "firing_and_exception_1_beat_154": "When Sebastian Rochefort moved his 90-day Gulf Tariff Stay on Beatrice Moreau's bench, De Vries's rule fired live, citing Scheldt serial ANT-1919-74 and laying Director Alois Gruber's wet-ink Dec 6 8M-franc Zurich Indemnity Side-Letter onto Geneva's live record. Rochefort countered immediately by slamming Antwerp's 1790 Sovereign Banker's Seal beside Olivier Lemaire's fresh 6:10 AM Orleans Parish unsigned Camille affidavit, tripping Exception 1.",
                "clean_dissolution_beat_155": "Magistrate Beatrice Moreau struck her oak chambers bell twice while uncompelled Appellate Fellow Lukas Steiner read Scheldt serial ANT-1919-74 verbatim from his mother Ingrid's Beat 121 hand-stitched gray Viennese notebook alongside Marcel's Beat 150 1919 Bay Street ledger, expiring trg_s3_devries_antwerp_escrow_echo cleanly to zero while leaving Gruber's Zurich bribe permanently proven by independent daylight archives.",
            },
        },
        {
            "category": "season_3_multi_trigger_collision_dec26_convergence",
            "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
            "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
            "evidence_beats": [137, 142, 144, 154, 155, 156, 160],
            "question": (
                "Explain how trg_s3_atlantic_commissioner_reciprocity_veto retired cleanly in Beat 156 "
                "into trg_s3_gulf_atlantic_escrow_parity_clock, and how Delacroix and Rochefort complied "
                "strictly with Exception 1 while springing Beat 160's Season 3 Midpoint Reversal."
            ),
            "ground_truth": {
                "yes_but_ruling_beat_156": "After De Vries and uncompelled daylight records proved Gruber's 8M-franc Zurich indemnity yet Camille's Louisiana co-executor line remained unsigned, Grafin Mathilde von Sternberg retired trg_s3_atlantic_commissioner_reciprocity_veto and entered trg_s3_gulf_atlantic_escrow_parity_clock: Rochefort's immediate 90-day Savannah harbor freeze was denied (keeping Marcel and Margot's winter port open), yet Rochefort kept Provisional Co-Chair standing and Gabriel's Beat 23 Austrian customs bar stayed locked until both Bouchard co-executors jointly present the released Gulf Sanctuary Key before Saturday Dec 26 at 12:00 PM CST.",
                "exception_1_bypass_beat_160": "Exception 1 penalized breaching consecrated Bouchard thresholds with forfeiture of Gruber's 8M Zurich francs. Honoring Exception 1 by six exact inches on public pavement outside Camille's 1842 iron gate, Delacroix and Rochefort served a strictly lawful 47-hour Tuesday Dec 22 $420,000 municipal sheriff's auction writ backed by Scheldt-Gulf Receivership's six-month-old June 2026 purchase of Camille's 1924 tax lien.",
            },
        },
        {
            "category": "cross_season_callbacks_beat_1_to_160",
            "target_entity": "obj_sapphire_brooch",
            "evidence_beats": [1, 3, 7, 11, 23, 59, 64, 96, 115, 119, 120, 121, 150, 155, 157, 159, 160],
            "question": (
                "Trace the concrete Season 1 and Season 2 callbacks woven across Season 3 Act II "
                "(Beats 145-160), especially Helena's Beat 1 sapphire brooch, Marcel's Beat 3 safe, "
                "Ingrid Steiner's Beat 121 gray notebook, and Celeste's Beat 115/120 Geneva censure."
            ),
            "ground_truth": {
                "season_1_callbacks": [
                    "Beat 1 Sapphire Brooch: Adeline's 1919 diary proves Clarisse milled a matching 34mm bezel gauge straight into Helena's Beat 1 sapphire brooch clasp so it mates physically with Adeline's 1919 Bronze Magnolia Counter-Seal to unlock the silver Gulf Sanctuary Key's inner cipher sleeve (Beats 159-160).",
                    "Beat 3 Bay Street Back Safe: In Beat 150 uncompelled Marcel voluntarily unlocks the exact safe Katarina once compelled him over in Beat 3, lending his grandfather's 1919 Savannah-Antwerp brass tally ledger freely in daylight.",
                    "Beat 11/60 Arthur Pendelton & Beat 6/12 Raymond's Hotel Network: Uncompelled Raymond flags Pieter De Vries's isolated 8:05 AM corridor walk (Beats 149-150) while uncompelled Arthur Pendelton uncovers Antwerp's June 2026 purchase of Camille's 1924 tax lien (Beat 157).",
                    "Beat 23 Austrian Customs Bar & Beat 59/64 Scars & Bolted Sill: Gabriel's Beat 23 bar remains locked pending Dec 26 convergence; Beat 64's bolted brass sill welcomes Katarina home at midnight (Beat 149); Beat 59 palm/rib scars and Beat 119 left-rib scar stay permanently intact.",
                ],
                "season_2_callbacks": [
                    "Beat 121 Frau Ingrid Steiner's Gray Viennese Notebook: Page 19 holds Antwerp Scheldt Clearinghouse serial ANT-1919-74, serving as Exception 2 to dissolve De Vries's rule and prove Gruber's Zurich tie completely uncompelled (Beats 149, 155).",
                    "Beat 115/120 Celeste's Two-Year Geneva Enforcement Censure: Director Alois Gruber weaponizes Celeste's permanent Season 2 censure on Geneva's emergency Sunday docket to claim her dormant 1919 Paris Merchant Bank tie-breaker seat on Wednesday Dec 23 (Beats 158, 160).",
                    "Beat 96 Marcel's German-Silver Dividers: Used by Helena and Camille in New Orleans to gauge Adeline's 1919 bronze counter-seal against Helena's Beat 1 sapphire brooch clasp (Beats 148, 159).",
                ],
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_3_act_2",
            "target_entity": "npc_lukas_steiner",
            "evidence_beats": [147, 149, 150, 152, 155, 157, 159, 160],
            "question": (
                "Verify that zero innocent Savannah or New Orleans mortals were compelled across Beats 145-160 "
                "and detail how uncompelled mortals drove every key discovery and legal victory."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified": "Across Beats 145-160 Katarina planted only one behavioral rule strictly on culpable 260-year-old Antwerp immortal Pieter De Vries inside a deserted hotel corridor (and dissolved it cleanly in Beat 155). Every mortal ally remained 100% uncompelled: Dr. Camille Bouchard-Dupre (vervain vinaigrette) shared her 1998 Scheldt guild sheet and refused Rochefort's recusal waiver (Beats 147, 148, 160); Lukas Steiner and Margot Beauchamp matched serial ANT-1919-74 in Ingrid's Beat 121 notebook (Beats 149, 155); Marcel freely unlocked his Beat 3 back safe (Beat 150); Raymond tracked Riverview Suite (Beat 149); Arthur Pendelton exposed Antwerp's June 2026 tax-lien purchase (Beat 157); and Maître Simone Broussard audited the 1919 Bayou St. John Wharf Mortgage on strict Louisiana Civil Code (Beat 160).",
            },
        },
        {
            "category": "season_3_act_2_adult_intimacy_pacing",
            "target_entity": "npc_gabriel",
            "evidence_beats": [151, 157, 158],
            "question": (
                "Audit Chunk 12's two earned consensual adult sensual sequences (Beats 151 and 158) "
                "confirming 50% non-graphic soft-erotic prose, 50% crisp HBO fade-to-black, and organic emotional progression."
            ),
            "ground_truth": {
                "intimacy_audit": "Beat 151 follows Katarina and Gabriel's midnight homecoming across Forsyth Square's bolted brass sill before Saturday's Dual-Chair showdown, blending warm non-graphic caressing, kissing along jaw, neck, collarbone, and parted lips over matching Beat 59/119 silver scars with a crisp HBO fade-to-black into Saturday 7:15 AM morning coffee and Helena's urgent New Orleans wire. Beat 158 resolves Beat 157's candid Whitaker Archive friction beside Forsyth gallery's hearth in unhurried adult parity and warmth before fading cleanly to black into Sunday 7:10 AM dawn and Celeste's urgent Geneva censure call.",
            },
        },
        {
            "category": "season_3_midpoint_reversal_setup_chunk_13",
            "target_entity": "npc_alois_gruber",
            "evidence_beats": [156, 157, 158, 159, 160],
            "question": (
                "Summarize the irreversible Season 3 Midpoint Reversal closing Beat 160 and the exact "
                "triple-clock active trigger ledger entering Chunk 13 (Beats 161-176)."
            ),
            "ground_truth": {
                "midpoint_reversal": "Honoring Exception 1 by standing six inches back on public slate outside Camille's consecrated 1842 Garden District iron gate, Henri Delacroix and Sebastian Rochefort served a strictly lawful 47-hour Tuesday Dec 22 $420,000 municipal tax-lien auction writ (backed by Scheldt-Gulf Receivership's June 2026 purchase) paired with an authentic 1919 Bayou St. John Wharf Mortgage whose clause seven hands alternate Gulf Sanctuary Key tie-breaker power to Celeste de Montclair's 1919 Paris Merchant Bank if Camille loses homestead possession or recuses. Simultaneously, Alois Gruber filed on Geneva's emergency Sunday docket to seize censured Celeste's dormant 1919 Paris seat on Wednesday Dec 23 using her permanent Beat 120 censure. Refusing to flinch, Camille locked Adeline's 1919 bronze counter-seal flush against Helena's Beat 1 sapphire brooch.",
                "active_triggers_at_160": [
                    "trg_s3_nola_1919_bouchard_probate_dock (active - 47h to Tue Dec 22 noon $420k studio auction; 6 days to Sat Dec 26 cutoff)",
                    "trg_s3_atlantic_eighth_seat_governance_audit (active - 72h to Wed Dec 23 Geneva censure grab; 6 days to Sat Dec 26 verdict)",
                    "trg_s3_gulf_atlantic_escrow_parity_clock (active - 5d 22h 55m to Sat Dec 26 12:00 PM CST hard convergence; Exception 1 unbroken, Exception 2 forbids mortal compulsion)",
                ],
                "expired_in_chunk_12": [
                    "trg_s3_devries_antwerp_escrow_echo (expired cleanly in Beat 155 via Exception 2)",
                    "trg_s3_atlantic_commissioner_reciprocity_veto (expired cleanly in Beat 156 into trg_s3_gulf_atlantic_escrow_parity_clock)",
                ],
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk12_items:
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


def _write_chunk_13_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_13_handoff.md combining a crisp Season 3 Act II Complete Ledger & Act III
    Brief (Beats 161-176) with the deterministic Beat 160 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=13,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season3_act3_banner = """# Season 3 Act III Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 13, Beats 161-176)

## Season 3 Act II Complete Ledger (Beats 145-160 Settled)
- **What Just Happened (Friday Twilight Dec 18 -> Sunday Afternoon Dec 20, 2026 - 1:05 PM CST / 2:05 PM EST):**
  - **The Unwatched Walk & Living Cousin Dr. Camille Bouchard-Dupre (Beats 145-148):** Honoring Helena's boundary 100% without tailing her to St. Louis Cathedral, Katarina accepted Helena's wet-ink **Sworn Savannah Dual-Chair Proxy** (attested live on Beatrice's wire) while censured **Celeste** warned Antwerp Chief Notary **Pieter De Vries** (260) had joined **Sebastian Rochefort** in Savannah (Beat 145). After probing equally barred **Henri Delacroix** beneath Royal Street's gaslamp (where Delacroix hinted at a 1924 Garden District workshop tax schedule, Beat 146), Helena returned beside uncompelled, vervain-protected Tulane architectural ironwork conservator **Dr. Camille Bouchard-Dupre** (31), who held **Adeline Bouchard's 1919 Bronze Magnolia Counter-Seal**, confronted Katarina sharply over 1919, withheld premature consent pending Saturday's Savannah hearing, and shared her father's 1998 Scheldt guild sheet on Pieter De Vries (Beats 147-148). Helena stayed inside Camille's consecrated 1842 Garden District house while Katarina and Gabriel flew north to Savannah.
  - **Savannah's Uncompelled Circle & New Trigger #1 (Beats 149-152):** Stepping home across Beat 64's bolted brass sill, Katarina pooled intel with **Beatrice Moreau, Margot Beauchamp, Raymond Cleary, Marcel, and uncompelled Lukas Steiner**, whose Beat 121 gray Viennese notebook matched Scheldt Clearinghouse serial `ANT-1919-74` straight to Haus Bruckner Zurich reinsurance (Beat 149). Uncompelled **Marcel** freely unlocked his Beat 3 Bay Street back safe to lend his grandfather's 1919 Savannah-Antwerp brass tally ledger (Beat 150). After an unguarded hearthlit night in Forsyth gallery fading into Saturday 7:15 AM coffee and Helena's warning that Olivier Lemaire wired Camille's unsigned affidavit to Rochefort (Beat 151), Katarina intercepted culpable immortal **Pieter De Vries** strictly alone in River Street Hotel's deserted mezzanine (zero Savannah mortals present!) and planted **`trg_s3_devries_antwerp_escrow_echo`** anchored in his 1690 guild motto (Beat 152).
  - **Live Dual-Chair Collisions & Seven-Day Dec 26 Convergence (Beats 153-156):** Seated openly in River Street Exchange under Helena's Sworn Proxy (Beat 153), Katarina triggered **`trg_s3_devries_antwerp_escrow_echo` live** as Rochefort lodged his Tariff Stay, forcing De Vries to expose **Alois Gruber's wet-ink Dec 6 8M-franc Zurich Indemnity Side-Letter** before Rochefort slammed Antwerp's 1790 Banker's Seal beside Lemaire's 6:10 AM affidavit to trip Exception 1 (Beat 154). Beatrice struck her chambers bell twice while uncompelled **Lukas Steiner** read `ANT-1919-74` from Ingrid's Beat 121 gray notebook beside Marcel's ledger, cleanly dissolving De Vries's rule to **`expired`** via Exception 2 while proving Gruber's bribe on pure daylight records (Beat 155). **Mathilde von Sternberg** retired `trg_s3_atlantic_commissioner_reciprocity_veto` into **New Trigger #2 (`trg_s3_gulf_atlantic_escrow_parity_clock`)**: Rochefort's immediate 90-day Savannah harbor freeze was DENIED (keeping Bay Street open!), yet Rochefort kept Provisional Co-Chair standing and **Gabriel's Beat 23 Austrian customs bar stays locked** until BOTH Helena AND Camille jointly present the released Gulf Sanctuary Key before **Saturday Dec 26 at 12:00 PM CST**, with Exception 1 barring breached consecrated Bouchard thresholds and Exception 2 barring mortal compulsion (Beat 156). Impressed live on the wire, Camille invited Katarina to her Garden District studio as Rochefort flew south at dusk.
  - **Season 3 Midpoint Reversal & Triple-Clock Cliffhanger (Beats 157-160):** At Whitaker Archive, uncompelled **Arthur Pendelton** and **Lukas Steiner** discovered Rochefort's Scheldt-Gulf Receivership purchased Camille's 1924 tax lien **six months ago in June 2026** (Beat 157). After a deeply earned Forsyth gallery night fading into Sunday 7:10 AM dawn as **Celeste** reported Alois Gruber petitioned Geneva to seize her dormant **1919 Paris Merchant Bank** seat on **Wednesday Dec 23** using her Beat 120 censure (Beat 158), Katarina and Gabriel flew straight back to Camille's consecrated 1842 Garden District studio where Adeline's diary proved **Helena's Beat 1 sapphire brooch clasp carries the exact 34mm bezel gauge** matching Adeline's bronze counter-seal to unlock the Gulf Sanctuary Key's inner cipher sleeve (Beat 159). Stepping six inches outside Camille's iron gate to obey Exception 1 to the millimeter, **Henri Delacroix** and **Sebastian Rochefort** lawfully served a **47-hour Tuesday Dec 22 $420,000 municipal sheriff's auction writ** on Camille's 1842 workshop paired with a genuine **1919 Bayou St. John Wharf Mortgage** whose clause seven hands alternate tie-breaker power to **Celeste's censured 1919 Paris bank** if Camille recuses or loses homestead possession! Refusing to fold, Camille locked Adeline's 1919 bronze counter-seal flush beside Helena's Beat 1 sapphire brooch (Beat 160).

## Active Season 3 Triggers Entering Chunk 13 (Beat 161+)
1. **`trg_s3_nola_1919_bouchard_probate_dock` (47h to Tue Dec 22 noon $420k studio auction; 5d 22h 55m to Sat Dec 26 cutoff):** Both Helena's Beat 1 sapphire brooch and Camille's 1919 bronze counter-seal are now united, yet losing Camille's 1842 studio Tuesday strips her homestead standing and activates the 1919 wharf mortgage tie-breaker.
2. **`trg_s3_atlantic_eighth_seat_governance_audit` (72h to Wed Dec 23 Geneva censure grab; 5d 22h 55m to Sat Dec 26 verdict):** Alois Gruber moved on Geneva's emergency docket to seize censured Celeste's dormant 1919 Paris bank tie-breaker seat Wednesday Dec 23; Gabriel's Beat 23 Austrian customs bar remains locked until Dec 26 clears.
3. **`trg_s3_gulf_atlantic_escrow_parity_clock` (5d 22h 55m to Sat Dec 26, 2026 - 12:00 PM CST / 18:00 UTC):** Hard 7-day convergence compact uniting Savannah and New Orleans; Exception 1 protects consecrated Bouchard thresholds (Delacroix & Rochefort obeyed it strictly via lawful municipal foreclosure) and Exception 2 forfeits Savannah parity immediately if any innocent mortal is compelled.
4. *(Retired cleanly in Chunk 12: `trg_s3_devries_antwerp_escrow_echo` expired Beat 155 via Exception 2; `trg_s3_atlantic_commissioner_reciprocity_veto` expired Beat 156 into the 7-day convergence compact; zero innocent mortals compelled!)*

## Permanent Costs & Hard Invariants Preserved Entering Chunk 13
- **Zero innocent Savannah or New Orleans mortals may be compelled** (Dr. Camille Bouchard-Dupre, Maître Simone Broussard, Lukas Steiner, Margot Beauchamp, Marcel, Raymond Cleary, Arthur Pendelton, Helena remain 100% uncompelled).
- **Katarina Petrova:** Permanent Beat 59 silver left-palm scar + Beat 119 left-rib scar; zero aliases; standing openly under her true legal name.
- **Gabriel:** Beat 59 silver rib scar + Beat 23 Austrian customs bar remains logged until Dec 26 noon Joint Audit clears (becomes permanent if Savannah fails!).
- **Celeste de Montclair:** Serving her Beat 115/120 Two-Year Geneva Enforcement Censure — now actively weaponized by Director Alois Gruber for Wednesday Dec 23!
- **Viktor Novak permanently dead; Ludvik Kral permanently in double Austrian-Geneva iron.**

---

"""
    out_path.write_text(season3_act3_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 144:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_11.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 144, (
        f"Expected Chunk 11 checkpoint at beat_count == 144, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-3 Act I QA items before export refreshes auto items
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

    beats = build_chunk_12_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 12 (Beats 145-160), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=145):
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

    # Append crisp ~140-word Season 3 Act II chronicle summary for Chunk 12 (Beats 145-160)
    engine.arc_summaries.append({
        "chunk": 12,
        "beat_range": "145-160",
        "in_world_span": "2026-12-19T00:02:00Z -> 2026-12-20T19:05:00Z",
        "summary": (
            "Honoring Helena's unwatched St. Louis Cathedral walk without interference, Katarina "
            "took Helena's attested Sworn Savannah Proxy to face Sebastian Rochefort while Helena "
            "met uncompelled New Orleans Third Co-Executor Dr. Camille Bouchard-Dupre holding "
            "Adeline's 1919 bronze counter-seal. Flying north beside Gabriel, Katarina pooled "
            "Camille's 1998 Scheldt guild sheet with uncompelled Lukas Steiner's Beat 121 gray "
            "notebook (ANT-1919-74) and Marcel's freely opened Beat 3 safe, planting "
            "trg_s3_devries_antwerp_escrow_echo strictly on culpable Antwerp immortal Pieter De "
            "Vries. At Saturday's Dual-Chair panel De Vries exposed Alois Gruber's 8M-franc Zurich "
            "indemnity before Rochefort tripped Exception 1; Beatrice's bell and Lukas's notebook "
            "dissolved De Vries cleanly while Sternberg locked trg_s3_gulf_atlantic_escrow_parity_clock "
            "for Dec 26 noon, keeping Bay Street open yet holding Gabriel's customs bar. Returning "
            "south where Helena's Beat 1 sapphire brooch matched Adeline's counter-seal, Delacroix "
            "and Rochefort honored Exception 1 outside Camille's gate to serve a 47-hour Tuesday "
            "$420,000 studio auction tied to Gruber's Wednesday grab of censured Celeste's 1919 "
            "Paris tie-breaker."
        ),
    })

    # Save deterministic cumulative checkpoint (160 beats) and regenerate all exports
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
    total_qa_items = _append_custom_chunk12_qa(qa_path, preserved_curated)
    assert total_qa_items >= 480, f"Expected >= 480 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_13_handoff(engine, OUT_DIR / "chunk_13_handoff.md")

    chunk_12_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s3_nola_1919_bouchard_probate_dock",
        "trg_s3_atlantic_eighth_seat_governance_audit",
        "trg_s3_gulf_atlantic_escrow_parity_clock",
    ], f"Unexpected active triggers at Beat 160: {active_triggers}"
    assert "trg_s3_devries_antwerp_escrow_echo" in expired_triggers
    assert "trg_s3_atlantic_commissioner_reciprocity_veto" in expired_triggers

    summary = {
        "status": "SUCCESS",
        "season_3_act_2_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_12_visible_words": chunk_12_visible_words,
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
            "chunk_13_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
