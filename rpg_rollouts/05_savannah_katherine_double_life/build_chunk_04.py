#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 4 (Beats 29-40) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Resumes deterministically from the verified Chunk 3 checkpoint (beat_count == 28) via
RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via build_chunk_03.py if
beat_count != 28 for 100% reproducibility), validates every beat with 0 errors and 0
warnings, saves cumulative world_state.json and beats.jsonl (40 beats), and exports
FULL_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_05_handoff.md.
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


def build_chunk_4_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 12 sequential (player_move, beat_json) tuples for Chunk 4 (Beats 29-40)."""

    # =========================================================================
    # BEAT 29: Forsyth Parlor - The Velvet Terms of a Poison Truce
    # =========================================================================
    move_29 = (
        "Setting my palm flat beside Helena's ultraviolet 1790 conservation print without taking Celeste's "
        "hand on faith alone, I accept her fourteen-hour truce strictly on iron Old-World collateral: "
        "she swears the consecrated parlor blood-truce naming Helena, Marcel, Raymond, Gabriel, and myself "
        "inviolate until Monday at twelve-thirty sharp, signs her permanent 1712 Prague Blood-Debt waiver "
        "in wet ink across the back of Helena's conservation print right now to remain in Helena's custody "
        "as escrow, and walks two paces ahead of Gabriel in the rain while Helena texts Raymond and Marcel "
        "to touch neither the deadbolt nor a single word of invitation until we step onto Bull Street."
    )

    beat_29_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SUNDAY, 10:34 PM)\n\n"
        "Rain drums hard against the shuttered bay windows. Celeste holds Katarina's gaze over the amber "
        "candlelight for two quiet seconds, then picks up Helena's archival ink pen without a flicker of "
        "theatrics and turns the ultraviolet conservation print face down on the mahogany table.\n\n"
        "CELESTE\n"
        "Collateral on craft-table paper. Four centuries and you still write contracts like a Venetian "
        "moneylender, Katarina. Very well. I swear on consecrated hospitality ground: neither steel, "
        "compulsion, nor envoy proxy of mine touches Helena, Marcel, Raymond Cleary, Gabriel, or Katarina "
        "Petrova until Monday at twelve-thirty sharp.\n"
        "There is my Geneva seal number, my wet-ink signature, and the formal withdrawal of the 1712 Prague "
        "Blood-Debt claim. Hand it to Magistrate Moreau tomorrow once Novak is in iron, and 1712 dies forever.\n\n"
        "Celeste slides the inked sheet neatly across the mahogany wood into Helena's waiting fingers. "
        + sc(
            "W",
            "object",
            "obj_celeste_truce_waiver",
            75,
            {
                "spatial_location": "helena_coat_pocket",
                "physical_condition": "wet_ink_1712_prague_waiver_on_uv_print_verso",
                "ownership_possession": "held_in_escrow_by_helena",
            },
            "Celeste signed her permanent 1712 Prague Blood-Debt waiver on the back of Helena's UV print as truce collateral",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "cold_pragmatic_alliance_offer -> steel_eyed_bound_ally",
                "social_relational": "bound_by_consecrated_14h_truce_oath_until_monday_1230pm",
            },
            "Celeste swore the formal Old-World blood-truce naming Helena, Marcel, Raymond, Gabriel, and Katarina inviolate",
        )
        + "\n\nHELENA\n"
        "Archival pigment ink, Madame Celeste, so it will not smear in the rain. I just texted Raymond and "
        "Marcel in all caps: stay behind my walnut worktable, keep the vervain cups full, lock your tongues, "
        "and do not blink if Novak knocks twice.\n"
        "Wait. Before we step into the street, answer one plain question. If Novak co-signed my family's "
        "1790 deed under those twin-tower initials, why did he wait outside the glass instead of turning "
        "that brass key himself?\n\n"
        "Celeste pulls her soaked cashmere collar upright around her pale throat, her smile thin and bone-dry.\n\n"
        "CELESTE\n"
        "Because a 1790 co-signer's key does not pick a living Custodian's deadbolt, Miss Helena. It invokes "
        "a Founder's Revocation Clause once the Custodian opens the sill or trades the seal. Viktor Novak "
        "stood beneath your gaslamp waiting for Raymond's little camera flash to bring all four of us straight "
        "onto open brick.\n\n"
        "Gabriel lifts his black oilskin coat off the foyer rack and holds the heavy oak street door open "
        "just wide enough for rain to mist the stone threshold. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "emotional": "deeply_unguarded_sensual_devotion -> razor_watchful_command",
                "social_relational": "enforcing_strict_guard_over_celeste_en_route_to_bull_street",
            },
            "Gabriel took tactical flank position refusing to let Celeste walk behind anyone in the dark",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "emotional": "cold_galvanized_alarm -> steady_custodian_resolve",
                "knowledge_gained": "novaks_1790_key_invokes_founders_revocation_clause_if_sill_opens_or_seal_trades",
            },
            "Helena pocketed Celeste's signed Prague waiver and alerted Marcel and Raymond to keep the latch shut",
        )
        + "\n\nGABRIEL\n"
        "Then let us not keep Prague waiting. You walk two paces ahead of me in the rain, Celeste, right "
        "under the streetlamps where I can see both your wrists. Helena stays behind my left shoulder, never "
        "within arm's reach of her own glass door.\n"
        "Marcel just double-checked Helena's message with a thumbs-up. Four blocks to Bull Street, Katarina. "
        "Let us see what Novak brought off the Charleston train."
    )

    beat_29 = {
        "turn_metadata": {
            "beat_id": 29,
            "scene_title": "The Velvet Terms of a Poison Truce",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-08T22:34:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 10:34 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6 minutes from Beat 28 (22:28 -> 22:34 UTC, Sunday Nov 8, 2026); 13h 44m until Monday 12:18 PM Council Inquest.",
            "why_cut_here": "Cuts the instant Celeste's wet-ink 1712 Prague waiver enters Helena's pocket, Marcel confirms the lock holds, and Gabriel marches Celeste out into the Forsyth rain toward Bull Street.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants iron collateral binding Celeste before trusting her on Bull Street; Celeste wants Katarina moving immediately before Viktor Novak springs his street trap.",
                    "what_if_they_fail": "Celeste flips sides mid-fight or Novak talks Marcel into cracking the Bull Street latch.",
                    "why_now": "Novak is standing outside Helena's studio right now under the gaslamp with a 1790 co-signer key.",
                },
                "value_charge_flip": "celeste_hostility: mortal_enemy -> sworn_collateral_ally; bull_street_trap: hidden -> founders_revocation_clause_exposed",
                "active_opposition_and_clock": "13h 44m until Monday 12:18 PM inquest; Viktor Novak waiting outside Bull Street studio right now with Marcel and Raymond trapped inside.",
                "someone_behaves_badly": "Celeste sneers at Helena's archival print as craft-table paper, and Gabriel flatly orders a 420-year-old Council envoy to march two paces ahead where he can watch her wrists.",
            },
            "core_problem": "IS: Katarina must walk straight into a 450-year-old Prague inquisitor's chosen street trap beside a woman who hunted her for four centuries; SHOULD: Every ally on the board should be trustworthy without wet-ink collateral.",
            "pressure_and_dilemma": "Refusing Celeste's 420-year-old strength leaves them outgunned against Novak, yet marching into Novak's chosen block brings Helena straight toward her own studio threshold.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "0.1h/24.0h elapsed since Sunday 10:28 PM vault-backup firing; Owen sits bolted inside his River Street Hotel suite guarding the vault key ahead of Monday morning.",
                }
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "She just swore a binding Old-World consecrated truce until Monday 12:30 PM and placed her signed 1712 Prague waiver in Helena's pocket",
                        "Novak's 1790 co-signer key triggers a Founder's Revocation Clause only if the Custodian opens the sill or trades the seal",
                    ],
                    "falsely_believes": ["Walking four against one onto Bull Street will force Viktor Novak to back down cleanly until Monday's inquest"],
                    "hides": ["Cold respect for Katarina demanding wet-ink escrow instead of verbal promises"],
                    "must_not_know": ["That Katarina keeps a forged Vienna escape passport hidden beneath the upstairs Forsyth gallery floorboard"],
                    "nested_tom": ["Celeste knows Gabriel watches her wrists like a hawk and expects him to stay between her and Helena all night"],
                },
                "npc_helena": {
                    "knows": [
                        "She holds Celeste's signed archival-ink 1712 Prague waiver in her coat pocket",
                        "Marcel confirmed by text that both he and Raymond are locked behind the worktable drinking vervain",
                        "Novak's 1790 brass key requires her opening the sill or trading the seal to invoke revocation",
                    ],
                    "falsely_believes": ["Keeping herself ten yards off her studio door guarantees Novak cannot threaten sanctuary tonight"],
                    "hides": ["Sharp tension knowing her livelihood and two friends sit behind one pane of Bull Street glass"],
                    "must_not_know": ["What specific clause Novak carries on the missing half of the 1712 Prague ledger"],
                    "nested_tom": ["Helena sees Katarina forcing Celeste onto paper rather than trusting charm, and respects the discipline"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Celeste is legally bound by consecrated truce until Monday 12:30 PM",
                        "Novak lured them to Bull Street intentionally via Raymond's camera flash",
                    ],
                    "falsely_believes": ["Four-on-one odds in the street will keep Novak from drawing steel directly tonight"],
                    "hides": ["Tight old apprehension remembering Novak's lethal speed during the 1898 Vienna purges"],
                    "must_not_know": ["Novak carries a concealed silver-vervain stiletto beneath his gray wool cuff"],
                    "nested_tom": ["Gabriel knows Katarina will try to out-lawyer Novak before letting anyone bleed on Bull Street"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "Marcel and Raymond are drinking vervain inside Helena's studio",
                        "Raymond's photo summoned Katarina, Gabriel, Helena, and likely Celeste toward Bull Street",
                    ],
                    "falsely_believes": ["Celeste may hesitate to ally openly with Katarina on neutral Savannah brick"],
                    "hides": ["A notarized Prague Hardline Directorate seal and concealed vervain-laced stiletto"],
                    "must_not_know": ["Celeste already signed a wet-ink 1712 Prague waiver sitting in Helena's coat pocket"],
                },
            },
            "cause_and_effect": "Katarina demands wet-ink 1712 Prague escrow and a consecrated blood-truce oath -> Because Celeste signs honestly and exposes Novak's 1790 Founder's Revocation Clause -> All four march out into the rain toward Bull Street knowing Novak intentionally summoned them.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Hiss melodramatically about betrayal or stall over signing the waiver.",
                    "original_chosen_reaction": "Dryly mock Helena's craft-table paper while signing without flinching, proving her survival math is ice-clear.",
                    "new_light_reframe": "Elevates Celeste from cartoonish hunter to a razor-sharp peer forced into genuine alliance.",
                    "voice_fingerprint_check": "Crisp European aristocratic irony, legal precision, bone-dry brevity.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Argue endlessly in the parlor while Marcel and Raymond sit in danger.",
                    "original_chosen_reaction": "Set strict physical marching geometry in two sentences and open the door straight into the rain.",
                    "new_light_reframe": "Shows Gabriel's century of protective combat discipline without stealing Katarina's lead.",
                    "voice_fingerprint_check": "Economical, protective, grounded Savannah cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old strategist's pleasure at turning a 420-year-old rival into inked escrow mixes with sharp protectiveness over Helena and Gabriel.",
                    "whole_life_pressure": "Thirteen hours and forty-four minutes until Magistrate Moreau convenes Monday's dual-docket inquest.",
                    "sensory_perceptions": {
                        "sight": "Black archival ink drying crisp across the verso of Helena's glowing UV print.",
                        "hearing": "Heavy coastal rain hissing against Forsyth Square slate.",
                        "touch_and_kinesthetics": "Cool night draft sweeping across her wrists as Gabriel pulls the oak door wide.",
                        "smell": "Beeswax, wet wool, and bitter vervain steam.",
                        "taste": "Crisp rainwater mist.",
                    },
                    "triggered_memories": ["Signing a fake truce in Antwerp in 1788 and slipping out the pantry window before the ink dried."],
                    "emotions": {
                        "surface_emotion": "velvet_commanding_poise",
                        "hidden_underlying_emotion": "taut_anticipation_facing_a_450_year_old_prague_inquisitor",
                    },
                    "needs": ["Extract Marcel and Raymond safely from Bull Street", "Discover what Novak carries on the missing 1712 ledger half"],
                    "intentions": "Await player move upon reaching Bull Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of pride smart under walking two paces ahead of Gabriel, yet raw survival instinct overrides vanity.",
                    "whole_life_pressure": "Her soaked cashmere coat weighs heavy and chills her shoulders.",
                    "sensory_perceptions": {
                        "sight": "Helena folding the inked waiver neatly into an interior coat pocket.",
                        "hearing": "Gabriel's oilskin coat rustling behind her back.",
                        "touch_and_kinesthetics": "Damp wool clinging cold across her collarbone.",
                        "smell": "Rainwater, archival ink, and vervain.",
                        "taste": "Bitter damp air.",
                    },
                    "triggered_memories": ["Reading Viktor Novak's cold Vienna liquidation report in 1898 over morning chocolate."],
                    "emotions": {
                        "surface_emotion": "bone_dry_aristocratic_detachment",
                        "hidden_underlying_emotion": "real_urgency_to_outlive_novaks_purge_order",
                    },
                    "needs": ["Keep Katarina's alliance intact until Beatrice sees Novak's purge writ", "Avoid letting Novak isolate her on Bull Street"],
                    "intentions": "Step cleanly under the streetlamps ahead of Gabriel and face Novak beside Katarina.",
                    "internal_monologue": "She got my 1712 waiver on archival paper before we even crossed the threshold. Fine. Stay alive until noon, Celeste, and worry about pride on Tuesday.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's methodical calm steadies her pulse even as fear for Marcel and Raymond pushes her forward.",
                    "whole_life_pressure": "Her canvas sneakers are already damp from earlier rain and her studio roof leaks slightly near the skylight.",
                    "sensory_perceptions": {
                        "sight": "Marcel's single green thumbs-up glowing on her phone screen.",
                        "hearing": "Storm gutters rushing down Forsyth Square brick.",
                        "touch_and_kinesthetics": "Crisp folded corner of Celeste's signed waiver pressed flat inside her coat pocket.",
                        "smell": "Wet magnolias and herbal tisane.",
                        "taste": "Dry vervain aftertaste.",
                    },
                    "triggered_memories": ["Locking her studio shutters with Marcel during Tropical Storm Idalia two summers ago."],
                    "emotions": {
                        "surface_emotion": "cool_focused_determination",
                        "hidden_underlying_emotion": "fierce_fear_for_marcel_and_raymond_behind_that_glass",
                    },
                    "needs": ["Keep her distance from her own threshold so Novak cannot invoke revocation", "Bring Marcel and Raymond home intact"],
                    "intentions": "Stay strictly behind Gabriel's left shoulder and watch Novak's hands under the gaslamp.",
                    "internal_monologue": "Archival ink never runs, Celeste. Hold that deadbolt, Marcel, we are four minutes away.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective loyalty to both Katarina and Helena sharpens every combat instinct to a razor edge.",
                    "whole_life_pressure": "Needs to keep rain off his pocket watch and keep sightlines clear along Bull Street's brick alleys.",
                    "sensory_perceptions": {
                        "sight": "Yellow streetlamp reflections rippling down wet Forsyth brick.",
                        "hearing": "Distant foghorn groaning once off the Savannah River.",
                        "touch_and_kinesthetics": "Heavy oak door frame grounding his right palm.",
                        "smell": "Wet live oaks, ozone, and cold iron.",
                        "taste": "Clean storm air.",
                    },
                    "triggered_memories": ["Hearing Vienna survivors describe how quietly Novak moved before steel flashed."],
                    "emotions": {
                        "surface_emotion": "steady_lethal_command",
                        "hidden_underlying_emotion": "quiet_worry_that_novak_holds_a_card_none_of_them_have_seen_yet",
                    },
                    "needs": ["Keep Celeste in front of him", "Keep Helena safe behind his flank"],
                    "intentions": "Guide the group briskly down Bull Street with clear sightlines on every alley.",
                    "internal_monologue": "Four blocks of wet brick, an ancient enemy walking ahead of me, and a Prague butcher waiting under Helena's lamp. Stay tight on my flank, Katarina.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Patient Prague inquisitorial poise savoring the approaching footsteps.",
                    "whole_life_pressure": "Already dispatched his midnight runner toward River Street Hotel to map Owen Gallagher's morning routine.",
                    "sensory_perceptions": {
                        "sight": "Empty rain-bright Bull Street cobbles glowing amber beneath the gaslamp.",
                        "hearing": "Distant measured cadence of four pairs of boots rounding Forsyth's north edge.",
                        "touch_and_kinesthetics": "1790 brass founder's key warming steadily inside his dry leather glove.",
                        "smell": "Wet brick, linseed oil, and faint vervain seeping beneath the oak door.",
                        "taste": "Rain mist.",
                    },
                    "triggered_memories": ["Dipping a Prague goose quill into iron-gall ink in 1790 to sign Savannah's sanctuary with a hidden trapdoor."],
                    "emotions": {
                        "surface_emotion": "courteous_academic_calm",
                        "hidden_underlying_emotion": "cold_satisfaction_watching_every_target_walk_to_one_block",
                    },
                    "needs": ["Display the 1712 Prague ledger half", "Test the fracture line between Katarina, Celeste, and Helena"],
                    "intentions": "Stand motionless beneath the gaslamp and greet them like an invited historian.",
                    "internal_monologue": "Four pairs of footsteps on the wet brick. Celeste really did crawl across Katarina's threshold. Splendid; this saves me a second cab fare.",
                    "offscreen_activity": "Viktor Novak waits calmly beneath Helena's Bull Street gaslamp as his midnight runner surveys River Street Hotel's executive vault hours.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit hums quietly beneath his protective archivist pride.",
                    "whole_life_pressure": "His crooked spectacles pinch his nose bridge and his neat Scotch is nearly gone.",
                    "sensory_perceptions": {
                        "sight": "Mahogany desk chair wedged snug beneath his hotel room brass doorknob.",
                        "hearing": "Muffled elevator chime down the empty fourth-floor hall.",
                        "touch_and_kinesthetics": "Cold vault claim ticket tucked tight inside his tweed waistcoat.",
                        "smell": "Single-malt peat and hotel carpet dust.",
                        "taste": "Warm Scotch.",
                    },
                    "triggered_memories": ["Locking the certified dual-docket writ inside Box 1790 beside Diana Kessler's notary stamp."],
                    "emotions": {
                        "surface_emotion": "wired_cautious_vigilance",
                        "hidden_underlying_emotion": "quiet_pride_that_the_bohemian_thug_left_empty_handed",
                    },
                    "needs": ["Survive the night undisturbed", "Retrieve Box 1790 cleanly at 8:30 AM Monday"],
                    "intentions": "Sleep in his waistcoat with the vault claim stub buttoned over his ribs.",
                    "internal_monologue": "Let that Prague vandal rip all the photocopies he likes. Diana Kessler opens Box 1790 at eight-thirty, and Beatrice will read Arthur Pendelton's PDF verbatim.",
                    "offscreen_activity": "Owen Gallagher double-checks his hotel deadbolt and guards the Executive Vault claim slip for Box 1790.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_29_script},
        "player_handoff": {
            "active_dilemma": "Celeste has sworn the consecrated 14-hour truce and placed her wet-ink 1712 Prague waiver in Helena's pocket, Marcel and Raymond are holding silent watch behind the worktable, and all four are marching straight toward Viktor Novak beneath Helena's Bull Street gaslamp.",
            "prompt": "Arriving on rain-bright Bull Street twelve paces from Viktor Novak, how does Katarina open the confrontation while keeping Helena well back from her own studio threshold?",
        },
    }

    # =========================================================================
    # BEAT 30: Bull Street Studio - The Co-Signer Under the Gaslamp
    # =========================================================================
    move_30 = (
        "Halting squarely in the yellow gaslamp pool twelve paces from Viktor Novak while Gabriel keeps "
        "Helena strictly back by the iron garden fence and Celeste flanks my right side under our truce, "
        "I greet Prague's senior inquisitor without flinching. Calling him out flatly on his scrubbed "
        "1790 V.N. ultraviolet co-signature and his unlawful destruction of Registrar Owen Gallagher's "
        "working archive folio at River Street Hotel, I challenge him to unfold the missing half of the "
        "1712 Prague ledger right here in open street light rather than hiding behind polite knocks on "
        "a mortal restorer's glass."
    )

    beat_30_script = (
        "EXT. HELENA'S BULL STREET RESTORATION STUDIO - NIGHT (SUNDAY, 10:50 PM)\n\n"
        "Yellow gaslamp glow pools over slick brick cobbles. Viktor Novak, forty-something in outward "
        "appearance with silver-threaded dark hair and a dry charcoal overcoat, lowers his antique 1790 "
        "brass key from the studio glass and inclines his head with crisp Bohemian courtesy. Behind the "
        "frosted transom slat, Marcel and Raymond remain utterly motionless. "
        + sc(
            "W",
            "location",
            "savannah_art_restoration_studio",
            50,
            {
                "atmosphere": "bolted_watch -> rainlit_midnight_inquisitor_standoff",
            },
            "Katarina, Gabriel, Helena, and Celeste confronted Viktor Novak beneath the Bull Street gaslamp",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_viktor_novak",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "age": 450,
                "role": "prague_hardline_inquisitor_antagonist",
                "emotional": "serene_courteous_menace -> amused_clinical_command",
                "knowledge_gained": "celeste_is_standing_openly_beside_katarina_and_helena_holds_back_from_threshold",
            },
            "Viktor Novak greeted all four arrivals under the gaslamp with calm tactical dominance",
        )
        + "\n\nNOVAK\n"
        "Good evening, Katarina Petrova. Five centuries, and your timing remains immaculate. And Madame "
        "Celeste standing beside you in damp wool? Delightful. That saves the Prague Directorate an extra "
        "warrant tomorrow.\n"
        "Please do not scowl, Miss Helena. Your two loyal gentlemen inside smell strongly of boiled vervain "
        "and walnut varnish, and I have not touched a single hinge on your charming little studio.\n\n"
        "Novak draws a slim oilskin case from inside his dry overcoat and flips open a brittle, crimson-edged "
        "sheet of 1712 parchment protected in clear archive mica, holding it angled cleanly into the gaslamp. "
        + sc(
            "W",
            "object",
            "obj_prague_1712_ledger_half",
            75,
            {
                "spatial_location": "viktor_novak_gloved_hand",
                "physical_condition": "authentic_1712_blood_wax_seal_paired_with_1790_revocation_rider",
                "ownership_possession": "held_by_viktor_novak",
            },
            "Viktor Novak displayed the missing half of the 1712 Prague ledger carrying Katarina's original blood-wax seal and a 1790 revocation rider",
        )
        + "\n\nNOVAK\n"
        "You asked for open street light, Katarina, so read closely. Here sits the missing half of Prague "
        "1712, still bearing your own crimson blood-wax counter-seal from the night you broke our registry. "
        "Beside it sits the original 1790 Savannah Founder's Revocation Rider I co-signed under those initials "
        "Miss Helena discovered beneath her ultraviolet lamp.\n"
        "Read paragraph four aloud for your mortal Custodian: whenever the fugitive named in Prague 1712 "
        "claims shelter under an assumed name behind Savannah's 1790 patent, the co-signer's brass key voids "
        "maternal sanctuary completely unless the fugitive enters iron custody or the Custodian forfeits the seal.\n\n"
        "Helena stiffens beside the wrought-iron garden fence, one hand clamping tight over her coat pocket.\n\n"
        "HELENA\n"
        "That is a rigged trapdoor you hid in ink two hundred thirty-six years ago! Magistrate Moreau already "
        "recorded me as lawful mortal Custodian on the open dock today, and you ripped Registrar Gallagher's "
        "working folio in half at River Street Hotel like a common burglar!\n\n"
        "Celeste lifts her chin cleanly beside Katarina, her voice slicing cold through the rain.\n\n"
        "CELESTE\n"
        "Beatrice Moreau does not tolerate Prague hardliners vandalizing her registrar's desk, Viktor. "
        "Owen locked the certified original inside River Street Hotel's Executive Vault before you left "
        "the lobby, and I am testifying to your hotel raid on Monday's record.\n\n"
        "Novak folds the oilskin case shut with unhurried grace, smiling warmly toward River Street.\n\n"
        "NOVAK\n"
        "Sweet Celeste, still trusting hotel locks and Scottish clerks. My courier is already mapping "
        "River Street's morning vault roster, and Beatrice answers to Prague once the blood-wax ledger hits "
        "her bench. Now step aside, Katarina, or let us see how quickly your handsome protector bleeds."
    )

    beat_30 = {
        "turn_metadata": {
            "beat_id": 30,
            "scene_title": "The Co-Signer Under the Gaslamp",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-08T22:50:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 10:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16 minutes from Beat 29 (22:34 -> 22:50 UTC, Sunday Nov 8, 2026); 13h 28m until Monday 12:18 PM inquest.",
            "why_cut_here": "Cuts the instant Viktor Novak exposes both the 1790 Founder's Revocation Rider tying Helena's studio directly to Katarina's 1712 blood-wax seal and his courier already targeting River Street Hotel's Executive Vault.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Novak forced onto the defensive over Owen's ripped folio; Novak wants Katarina and Helena staring squarely at his 1790 legal kill-switch.",
                    "what_if_they_fail": "Novak voids Bull Street sanctuary legally at noon or forces immediate bloodshed on wet brick.",
                    "why_now": "Novak holds the original 1712 blood-wax ledger half and his courier is already probing River Street's Executive Vault.",
                },
                "value_charge_flip": "sanctuary_security: inviolate -> legally_mined_by_1790_revocation_rider",
                "active_opposition_and_clock": "Viktor Novak (450yo) standing twelve paces away; his courier targeting River Street Hotel Executive Vault before 8:30 AM Monday.",
                "someone_behaves_badly": "Novak patronizes Celeste as 'Sweet Celeste' and casually threatens Gabriel's blood right in front of Helena's locked studio.",
            },
            "core_problem": "IS: Savannah's 1790 sanctuary deed carries a genuine Prague founder's kill-switch co-signed by Viktor Novak that puts Helena's home directly under Katarina's 1712 blood debt; SHOULD: Katarina's past sins should never have a lawful mechanism to destroy Helena's home.",
            "pressure_and_dilemma": "Attacking Novak outside sanctuary risks getting outmatched by a 450-year-old inquisitor in front of mortal witnesses, yet letting him walk away gives him all night to compromise River Street's Executive Vault.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "0.37h/24.0h elapsed; Novak explicitly signals his courier is already mapping River Street Hotel's morning vault roster where Owen locked the certified backup.",
                }
            ],
            "who_knows_what": {
                "npc_viktor_novak": {
                    "knows": [
                        "Celeste is publicly allied with Katarina on Bull Street tonight",
                        "Helena stays strictly back from her studio door",
                        "His 1712 blood-wax ledger half and 1790 Revocation Rider can collapse Helena's sanctuary unless Katarina yields to iron custody",
                    ],
                    "falsely_believes": ["Katarina will inevitably choose her own survival over Helena's studio once the 1790 trap closes"],
                    "hides": ["Six Prague Directorate enforcers already arriving in Savannah overnight ahead of Monday noon"],
                    "must_not_know": ["Celeste already signed a wet-ink 1712 Prague waiver sitting inside Helena's coat pocket"],
                    "nested_tom": ["Novak knows Katarina realizes his courier is targeting River Street's Executive Vault next"],
                },
                "npc_helena": {
                    "knows": [
                        "Novak's 1790 Founder's Revocation Rider explicitly links Katarina's 1712 blood-wax seal to revoking Savannah sanctuary",
                        "Novak's courier is already mapping River Street Hotel's Executive Vault roster",
                    ],
                    "falsely_believes": ["Beatrice Moreau will throw out a 236-year-old hidden trapdoor on fairness alone"],
                    "hides": ["Chilled dread realizing her family's 1790 sanctuary patent was co-authored by the man trying to break it"],
                    "must_not_know": ["Novak has six Directorate enforcers converging on Savannah for Monday noon"],
                },
                "npc_celeste": {
                    "knows": [
                        "Novak holds the genuine 1712 blood-wax counter-seal and 1790 Revocation Rider",
                        "Novak intends to add her name straight onto Prague's liquidation warrant tomorrow",
                    ],
                    "falsely_believes": ["Her own 420-year-old speed plus Gabriel and Katarina can hold Novak evenly if blades come out"],
                    "hides": ["Genuine alarm at hearing Novak mention River Street's morning vault roster"],
                    "must_not_know": ["Novak's concealed blade is laced with concentrated vervain oil"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Novak just openly threatened to cut him on Bull Street and holds a genuine 1790 revocation clause",
                        "Marcel and Raymond are holding silent watch behind the frosted glass",
                    ],
                    "falsely_believes": ["Novak is bluffing about drawing steel right under a public streetlamp"],
                    "hides": ["Coiled readiness to step straight in front of Helena if Novak twitches half an inch"],
                    "must_not_know": ["Novak's hidden blade carries concentrated vervain"],
                },
            },
            "cause_and_effect": "Katarina demands Novak show the 1712 Prague ledger in open street light -> Because Novak reveals the 1790 Founder's Revocation Rider and his vault courier -> The standoff snaps from verbal chess to imminent violence right outside Helena's door.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_viktor_novak",
                    "obvious_cliche_reaction": "Monologue like an operatic villain and smash through the locked door immediately.",
                    "original_chosen_reaction": "Exhibit 1712 vellum inside archival mica like a polite museum curator while calmly exposing the legal trapdoor beneath Helena's home.",
                    "new_light_reframe": "Makes Novak terrifying precisely because he fights with charters, ink, and lethal precision simultaneously.",
                    "voice_fingerprint_check": "Polished Central European academic formality, dry ironic compliments, chilling understatement.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Cower behind Gabriel waiting to be rescued.",
                    "original_chosen_reaction": "Call out Novak's 236-year-old ink trapdoor and his hotel vandalism flatly from the fence line without yielding an inch.",
                    "new_light_reframe": "Reinforces Helena's agency as lawful mortal Custodian.",
                    "voice_fingerprint_check": "Direct, unvarnished restorer's moral outrage.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing her own 1712 crimson wax seal across three centuries jolts old Prague survival reflexes hard against her resolve to protect Helena.",
                    "whole_life_pressure": "Must secure Marcel and Raymond safely AND beat Novak's courier to River Street's vault at 8:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Her own 1712 crimson wax seal glinting sharply behind Novak's protective mica sleeve.",
                        "hearing": "Rain ticking against wrought-iron fencing and gaslamp glass.",
                        "touch_and_kinesthetics": "Wet brick cold beneath her boot heels.",
                        "smell": "Ozone, wet cedar, and faint Prague beeswax.",
                        "taste": "Cold rain mist.",
                    },
                    "triggered_memories": ["Pressing her bare thumb into hot crimson wax in a Prague cellar in 1712 believing no one would live long enough to collect."],
                    "emotions": {
                        "surface_emotion": "ice_smooth_defiance",
                        "hidden_underlying_emotion": "sharp_shock_seeing_her_1712_wax_wired_directly_to_helenas_studio",
                    },
                    "needs": ["Keep Novak off Helena's studio sill", "Force Novak to withdraw so Marcel and Raymond can clear the building"],
                    "intentions": "Await player move on the Bull Street standoff.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred fifty years of inquisitorial mastery delight in watching Katarina's eyes lock onto her own 1712 wax.",
                    "whole_life_pressure": "Prefers keeping his dry charcoal coat spotless before his midnight briefing with arriving Prague enforcers.",
                    "sensory_perceptions": {
                        "sight": "Helena's white knuckles over her coat pocket and Gabriel's coiled weight on the left flank.",
                        "hearing": "Two steady mortal pulses holding tight behind the studio oak.",
                        "touch_and_kinesthetics": "Balanced handle of a vervain-oiled stiletto snug inside his left sleeve.",
                        "smell": "Wet magnolias, vervain, and damp cashmere on Celeste.",
                        "taste": "Clean coastal rain.",
                    },
                    "triggered_memories": ["Breaking three Vienna elders in under four minutes by striking the loyal bodyguard first."],
                    "emotions": {
                        "surface_emotion": "courteous_academic_amusement",
                        "hidden_underlying_emotion": "predatory_calculation_measuring_gabriels_reaction_speed",
                    },
                    "needs": ["Leave an unmistakable blood warning tonight", "Withdraw cleanly before municipal police patrol Bull Street"],
                    "intentions": "Test Katarina's next move and strike fast if anyone blocks his line toward the studio glass.",
                    "internal_monologue": "She recognized her 1712 wax instantly. Look at the young immortal shifting left to cover the mortal girl. One clean cut across his shoulder will remind them all what four hundred fifty years moves like.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stung pride at Novak's patronizing tone fuels lethal focus under her truce oath.",
                    "whole_life_pressure": "Cold rain seeping into her silk lining.",
                    "sensory_perceptions": {
                        "sight": "Novak's gloved left wrist angling slightly inward as he closes the oilskin case.",
                        "hearing": "Distant late-night trolley bell fading off Broughton Street.",
                        "touch_and_kinesthetics": "Taut readiness across her heels on wet brick.",
                        "smell": "Wet iron and French iris.",
                        "taste": "Rainwater.",
                    },
                    "triggered_memories": ["Novak smiling the exact same polite smile before signing a Marseilles purge order in 1911."],
                    "emotions": {
                        "surface_emotion": "frosty_envoy_contempt",
                        "hidden_underlying_emotion": "sharp_alarm_recognizing_novaks_sleeve_angle",
                    },
                    "needs": ["Keep Novak from drawing first blood", "Reach River Street's Executive Vault before his courier at dawn"],
                    "intentions": "Watch Novak's left sleeve and hold the right flank beside Katarina.",
                    "internal_monologue": "He tucked his left wrist too neatly when he snapped that case shut. He is carrying steel, and he is looking straight at Gabriel.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Absolute refusal to yield an inch in front of Helena or Katarina.",
                    "whole_life_pressure": "Rain pouring steadily down the collar of his oilskin coat.",
                    "sensory_perceptions": {
                        "sight": "Novak's charcoal shoulders relaxing a millimeter too smoothly beneath the gaslamp.",
                        "hearing": "Helena's sharp indrawn breath behind his left shoulder.",
                        "touch_and_kinesthetics": "Weight centered cleanly on the balls of his boots.",
                        "smell": "Wet brick and cold steel.",
                        "taste": "Storm mist.",
                    },
                    "triggered_memories": ["Pulling Katarina out of an alley ambush in New Orleans in 1921."],
                    "emotions": {
                        "surface_emotion": "quiet_iron_stillness",
                        "hidden_underlying_emotion": "fierce_resolve_to_intercept_anything_aimed_at_helena_or_the_door",
                    },
                    "needs": ["Shield Helena and the studio threshold", "Read Novak's lunge before it lands"],
                    "intentions": "Stay planted between Novak and Helena's fence line.",
                    "internal_monologue": "He is faster than me and he knows it. Fine. He still has to come through my chest to get near Helena's glass.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Custodian pride refuses to blink even staring at a 450-year-old predator.",
                    "whole_life_pressure": "Worried whether Marcel's blood pressure is spiking behind the worktable.",
                    "sensory_perceptions": {
                        "sight": "Faint glint of Novak's brass key disappearing smoothly into his right pocket.",
                        "hearing": "Rain drumming hard on her studio awning.",
                        "touch_and_kinesthetics": "Cold wet wrought-iron fence gripping her left palm.",
                        "smell": "Wet streetlamp rust and night jasmine.",
                        "taste": "Bitter rain air.",
                    },
                    "triggered_memories": ["Her grandmother saying nobody ever built a lock that could replace standing your ground."],
                    "emotions": {
                        "surface_emotion": "fierce_clear_defiance",
                        "hidden_underlying_emotion": "cold_dread_for_gabriel_standing_directly_in_novaks_path",
                    },
                    "needs": ["Keep Katarina from trading herself on the sidewalk", "Get Marcel and Raymond safely out once Novak clears"],
                    "intentions": "Stay back by the fence as promised and watch Novak's every move.",
                    "internal_monologue": "He co-signed my great-grandmother's deed just to leave a snare inside the ink. Stay back, Gabriel, do not let him bait you.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain immunity keeps his streetwise nerve crisp behind the oak door.",
                    "whole_life_pressure": "His knees ache from crouching low behind Helena's restoration worktable.",
                    "sensory_perceptions": {
                        "sight": "Five dark silhouettes lit amber through the rain-streaked transom glass.",
                        "hearing": "Muffled crisp voices rising and falling over the rain.",
                        "touch_and_kinesthetics": "Heavy walnut framing mallet steady across his thighs.",
                        "smell": "Linseed oil, cedar, and chilled vervain.",
                        "taste": "Herbal bitterness.",
                    },
                    "triggered_memories": ["Holding his Bay Street threshold at Sunday dawn against Celeste."],
                    "emotions": {
                        "surface_emotion": "stubborn_quiet_vigilance",
                        "hidden_underlying_emotion": "sharp_relief_seeing_katarina_and_gabriel_arrive_fast",
                    },
                    "needs": ["Keep Raymond silent behind the table", "Hold the deadbolt until Helena gives the all-clear"],
                    "intentions": "Wait in absolute silence with the 1790 brass seal hidden inside the linseed crate.",
                    "internal_monologue": "They made it in ten minutes flat, and Madame Celeste is standing right beside Katarina. Keep your mallet down, Marcel, and wait for Helena's tap.",
                    "offscreen_activity": "Marcel and Raymond crouch motionless behind Helena's Bull Street worktable keeping the 1790 brass seal concealed and the deadbolt locked.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain immunity and clean mental sovereignty steady his concierge discipline.",
                    "whole_life_pressure": "Promised his sister in Pooler he would call by eleven to confirm he made it back to his apartment.",
                    "sensory_perceptions": {
                        "sight": "Soft glow of his muted phone sitting face-down beside a jar of pigment.",
                        "hearing": "Heavy boots shifting on wet Bull Street brick outside.",
                        "touch_and_kinesthetics": "Chilled stainless teacup still half full beside his knee.",
                        "smell": "Turpentine and wet wool.",
                        "taste": "Cold vervain.",
                    },
                    "triggered_memories": ["His mother Evelyn telling him never to open a front door after ten o'clock without checking the peephole twice."],
                    "emotions": {
                        "surface_emotion": "composed_watchful_quiet",
                        "hidden_underlying_emotion": "dry_disbelief_at_surviving_two_midnight_sieges_in_one_weekend",
                    },
                    "needs": ["Wait for Helena's signal", "Go straight home once the street clears"],
                    "intentions": "Keep still beside Marcel and hand Helena her roof receipt when the door finally opens.",
                    "internal_monologue": "Lord preserve me, I came over to drop off a signed roof receipt and walked into a midnight standoff in the rain. Stay quiet, Raymond.",
                    "offscreen_activity": "Raymond waits silently beside Marcel inside the locked studio clutching his mother's signed roof receipt.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_30_script},
        "player_handoff": {
            "active_dilemma": "Viktor Novak just displayed Katarina's genuine 1712 crimson blood-wax seal paired with his 1790 Founder's Revocation Rider capable of voiding Helena's sanctuary at noon, revealed his courier is already mapping River Street Hotel's morning vault roster, and openly dared Gabriel to bleed on Bull Street.",
            "prompt": "Standing twelve paces from a 450-year-old Prague inquisitor with Celeste watching his left sleeve and Gabriel shielding Helena, how does Katarina answer Novak's threat?",
        },
    }

    # =========================================================================
    # BEAT 31: Bull Street Studio - The Vervain Blade and the Sanctuary Extraction
    # =========================================================================
    move_31 = (
        "Refusing to let Viktor Novak bait Helena a single step toward her door or hand him a street "
        "brawl outside consecrated ground, I invoke Savannah's 1790 public-witness covenant aloud right "
        "under the gaslamp: pointing cleanly at Celeste standing beside me as a living Senior Council "
        "eyewitness to his unlawful hotel folio raid, I challenge Novak either to produce Magistrate "
        "Beatrice Moreau's signed purge warrant here in the rain or step twenty yards clear of Helena's "
        "curb so Marcel and Raymond can leave safely under consecrated witness escort before I drag his "
        "Prague hardline coup straight onto Monday's public docket."
    )

    beat_31_script = (
        "EXT. HELENA'S BULL STREET RESTORATION STUDIO - NIGHT (SUNDAY, 10:58 PM)\n\n"
        "Rain sheets silver between the gaslamp and the wrought-iron fence. Viktor Novak tilts his head, "
        "genuine dry appreciation warming his eyes as he slips one waxed envelope bearing a black Prague "
        "Directorate eagle halfway from his breast pocket.\n\n"
        "NOVAK\n"
        "Magnificent courtroom posture, Katarina. You always did prefer turning blades into paperwork. "
        "Save your breath on Beatrice Moreau: this black Directorate seal outranks Celeste's Geneva desk "
        "by eighty years, and Beatrice will honor it the instant your 1712 blood-wax hits her minute book.\n"
        "As for your two gentlemen behind that glass, let us test how fast Savannah loyalty moves when "
        "Prague steel says goodnight.\n\n"
        "Before a single raindrop finishes falling, Novak blurs across twelve paces straight toward Helena's "
        "transom glass with terrifying four-hundred-fifty-year-old speed. Gabriel snaps cleanly across his "
        "line, catching Novak's wrist as a slim silver stiletto slick with dark vervain oil tears clean "
        "through Gabriel's oilskin shoulder before Celeste's iron grip locks onto Novak's elbow from the "
        "flank. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "medical_injury": "shallow_vervain_laced_shoulder_slash_healing_slowly",
                "emotional": "razor_watchful_command -> grim_unflinching_protective_resolve",
            },
            "Gabriel intercepted Viktor Novak's blinding lunge toward Helena's studio and took a vervain-laced silver blade across his shoulder",
        )
        + "\n\nCELESTE\n"
        "Back off the brick, Viktor! Three against one on wet stone, and a Savannah patrol cruiser just "
        "turned off Liberty Street two blocks south. You drew blood in front of four witnesses before "
        "Monday's gavel!\n\n"
        "Novak pivots effortlessly free of both grips, wiping his dark-slick blade once across his own glove "
        "and tucking it smoothly back up his charcoal sleeve without breathing hard. Distant blue cruiser "
        "strobes flicker faintly past the oak canopy down Bull Street. "
        + sc(
            "M",
            "person_or_agent",
            "npc_viktor_novak",
            50,
            {
                "location": "bull_street_fog",
                "emotional": "amused_clinical_command -> poised_predatory_withdrawal",
            },
            "Viktor Novak drew first blood on Gabriel with vervain-edged steel and withdrew smoothly into the Bull Street fog ahead of municipal police",
        )
        + "\n\nNOVAK\n"
        "A modest reminder of the difference between one hundred forty years and four hundred fifty, "
        "Gabriel. Wash that vervain out quickly; it burns till dawn. Twelve-eighteen sharp tomorrow at "
        "River Street Exchange, Katarina. Bring your cleverest alibis, because I intend to claim both "
        "your 1712 debt and Miss Helena's brass seal before Beatrice finishes her tea.\n\n"
        "Novak melts silently into the rain-thick fog toward Jones Street. Two seconds later, Helena rushes "
        "to Gabriel's bleeding shoulder as the studio deadbolt slides back and Marcel bursts out gripping "
        "the chamois-wrapped 1790 brass seal beside a pale, furious Raymond Cleary. "
        + sc(
            "W",
            "object",
            "obj_1790_brass_seal",
            50,
            {
                "spatial_location": "helena_canvas_tote",
                "ownership_possession": "secured_directly_by_helena_from_marcel",
            },
            "Marcel handed the concealed 1790 brass seal safely back to Helena once Novak cleared Bull Street",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "crisp_uncompelled_sovereignty -> taut_shaken_resolve",
            },
            "Marcel emerged unharmed from the bolted studio returning Helena's 1790 brass seal",
        )
        + "\n\nMARCEL\n"
        "God almighty, Gabriel is bleeding through oilskin! Here is your brass seal, Helena, wrapped twice "
        "in dry chamois. Raymond and I are taking my side alley back to Bay Street right now, bolting my "
        "iron grates, and staying off Bull Street until noon. Get Gabriel back to Forsyth Square before "
        "that patrol car rolls past!\n\n"
        "GABRIEL\n"
        "Shallow cut, Helena. Just vervain oil stinging like hot salt. Let us get off this block now, "
        "Katarina, because Novak just showed us his speed and tomorrow morning starts at eight-thirty "
        "at River Street's vault."
    )

    beat_31 = {
        "turn_metadata": {
            "beat_id": 31,
            "scene_title": "The Vervain Blade and the Sanctuary Extraction",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-08T22:58:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 10:58 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8 minutes from Beat 30 (22:50 -> 22:58 UTC, Sunday Nov 8, 2026); 13h 20m until Monday 12:18 PM inquest.",
            "why_cut_here": "Cuts the instant Viktor Novak withdraws into the fog leaving Gabriel wounded by vervain-laced steel, Marcel hands Helena the 1790 brass seal safely, and the coming 8:30 AM vault race locks into focus.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Marcel and Raymond extracted without bloodshed; Novak wants to prove his 450-year-old lethal superiority and rattle their alliance before noon.",
                    "what_if_they_fail": "Gabriel or Helena takes a fatal strike or Novak seizes the studio threshold.",
                    "why_now": "Novak lunges at full ancient speed right before a Savannah police cruiser rounds Liberty Street.",
                },
                "value_charge_flip": "mortal_safety: endangered -> extracted_intact; physical_dominance: contested -> novak_proved_faster_wounding_gabriel",
                "active_opposition_and_clock": "Viktor Novak carries a senior Prague Directorate seal and proved faster than Gabriel and Celeste; River Street Executive Vault opens at 8:30 AM Monday.",
                "someone_behaves_badly": "Marcel refuses any comforting speeches, shoves the brass seal straight into Helena's hands, and declares he and Raymond are bolting Bay Street grates and staying clear until noon.",
            },
            "core_problem": "IS: Marcel, Raymond, and the 1790 brass seal survived intact, yet Novak drew real vervain-laced blood off Gabriel in under two seconds and walked away untouched; SHOULD: Legal cleverness alone should keep the people Katarina cares about from bleeding.",
            "pressure_and_dilemma": "Katarina now knows brute force cannot beat Novak one-on-one—she must out-engineer both River Street's Executive Vault and Monday noon's tribunal hall while Gabriel heals slowly from vervain.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "0.5h/24.0h elapsed; Owen's certified vault backup inside Box 1790 is now the prime morning target before 12:18 PM Monday.",
                }
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Viktor Novak moves noticeably faster than a 140-year-old immortal and fights with vervain-oiled silver steel",
                        "Marcel and Raymond got out cleanly and Helena holds the 1790 brass seal",
                        "Monday's inquest meets at River Street Exchange at 12:18 PM sharp",
                    ],
                    "falsely_believes": ["The vervain cut is merely an annoying slow burn that will close completely by sunrise"],
                    "hides": ["Sharp white-hot fire crawling across his left shoulder beneath the wet oilskin"],
                    "must_not_know": ["Novak has six Prague Directorate enforcers arriving overnight to surround River Street Exchange"],
                    "nested_tom": ["Gabriel knows Katarina will blame herself for him stepping in front of Novak's steel"],
                },
                "npc_celeste": {
                    "knows": [
                        "Novak carries a black-sealed Prague Directorate writ outranking her Geneva desk by eighty years",
                        "She just physically locked Novak's elbow to save Gabriel and Helena, cementing her enemy-of-my-enemy alliance",
                    ],
                    "falsely_believes": ["Magistrate Beatrice Moreau will still privilege Council procedural order over Prague's black seal if caught early"],
                    "hides": ["Cold shock at how easily Novak slipped free of her 420-year-old grip"],
                    "must_not_know": ["Novak already plans to trick Owen Gallagher's wet-ink signature in the morning"],
                },
                "npc_helena": {
                    "knows": [
                        "She holds the real 1790 brass seal safely in her canvas tote",
                        "Gabriel took a vervain-laced blade meant to reach her studio threshold",
                        "Marcel and Raymond are heading safely back to Bay Street",
                    ],
                    "falsely_believes": ["Locking the brass seal inside Forsyth Square's floor safe tonight keeps it totally safe until noon"],
                    "hides": ["Shaken gratitude toward Gabriel and fierce anger at Novak"],
                    "must_not_know": ["Katarina intends to plant two new conditional triggers on River Street mortals in the morning"],
                },
                "npc_marcel": {
                    "knows": [
                        "Helena has her 1790 brass seal back and Gabriel took a knife cut for them",
                        "Police strobes are rolling up Bull Street from Liberty",
                    ],
                    "falsely_believes": ["Bolting Bay Street's cellar grates keeps him and Raymond clear of the noon tribunal completely"],
                    "hides": ["Unsteady breath after watching three immortals move faster than human eyesight"],
                    "must_not_know": ["Celeste's truce expires at Monday 12:30 PM"],
                },
            },
            "cause_and_effect": "Katarina invokes public-witness law to force Novak's hand -> Because Novak lunges with vervain-edged steel and Gabriel intercepts beside Celeste -> Gabriel takes a painful vervain slash, Novak withdraws before police strobes, and Marcel safely hands Helena her 1790 brass seal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Stand passively back letting Gabriel take a fatal hit.",
                    "original_chosen_reaction": "Lock Novak's elbow cleanly on wet stone and use the approaching Savannah police cruiser to force Novak off the block.",
                    "new_light_reframe": "Proves Celeste honors her sworn truce with surgical pragmatism.",
                    "voice_fingerprint_check": "Sharp tactical observation, brisk authority.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Collapse dramatically into Katarina's arms groaning about poison.",
                    "original_chosen_reaction": "Downplay the vervain burn in five dry words and immediately point everyone toward Forsyth Square and the 8:30 AM vault deadline.",
                    "new_light_reframe": "Deepens Gabriel's quiet stoicism, making his private unarmored vulnerability in Beat 32 hit twice as hard.",
                    "voice_fingerprint_check": "Understated, protective, dry Southern composure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching dark blood seep through Gabriel's wet oilskin punctures five centuries of cool detachment faster than any threat to her own life.",
                    "whole_life_pressure": "Must clear Bull Street before the patrol cruiser passes and clean the vervain from Gabriel's cut.",
                    "sensory_perceptions": {
                        "sight": "Dark crimson streaking down Gabriel's rain-slick black sleeve under the yellow gaslamp.",
                        "hearing": "Distant wet hiss of a Savannah police cruiser rolling slowly up Bull Street.",
                        "touch_and_kinesthetics": "Cool rain stinging her cheekbones.",
                        "smell": "Sharp metallic copper, concentrated vervain oil, and wet asphalt.",
                        "taste": "Bitter damp night air.",
                    },
                    "triggered_memories": ["Swearing in 1919 never to let anyone stand between her and a blade because debts of blood always come due."],
                    "emotions": {
                        "surface_emotion": "taut_velvet_composure",
                        "hidden_underlying_emotion": "fierce_unguarded_alarm_over_gabriels_shoulder",
                    },
                    "needs": ["Get Gabriel and Helena behind Forsyth Square's consecrated walls", "Wash the vervain oil out of Gabriel's cut"],
                    "intentions": "Await player move back at Forsyth Square.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Vervain oil slows immortal clotting to a dull, burning throb across his left collarbone.",
                    "whole_life_pressure": "His torn black oilskin coat is ruined beyond repair.",
                    "sensory_perceptions": {
                        "sight": "Helena tucking the chamois-wrapped 1790 seal securely inside her canvas tote.",
                        "hearing": "Marcel's heavy boots hurrying down the side alley with Raymond.",
                        "touch_and_kinesthetics": "Hot salt-burn radiating cleanly along his left shoulder blade.",
                        "smell": "Blood, bitter vervain oil, and wet cedar.",
                        "taste": "Copper and rain.",
                    },
                    "triggered_memories": ["Tearing strips of clean linen in an attic outside Richmond after taking buckshot in 1891."],
                    "emotions": {
                        "surface_emotion": "dry_stoic_steadiness",
                        "hidden_underlying_emotion": "quiet_relief_that_helena_and_katarina_are_unscratched",
                    },
                    "needs": ["Get out of sight of the patrol car", "Flush the vervain oil out with warm water"],
                    "intentions": "Walk steadily beside Katarina back to Forsyth Square without letting anyone see how hard the cut burns.",
                    "internal_monologue": "Four hundred fifty years moves like lightning. Good to know before noon. Keep walking straight, Gabriel; Helena has her seal and Katarina is whole.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Shock and gratitude weld her loyalty firmly beside Gabriel and Katarina.",
                    "whole_life_pressure": "Her studio door needs a quick double-bolt check before they leave the curb.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's soaked black sleeve glistening dark red under the gaslamp.",
                        "hearing": "Blue cruiser tires splashing steadily closer from Liberty Street.",
                        "touch_and_kinesthetics": "Heavy 1790 brass octagon solid against her hip inside her tote.",
                        "smell": "Vervain oil, linseed, and wet brick.",
                        "taste": "Cold storm mist.",
                    },
                    "triggered_memories": ["Patching a deep chisel cut on her father's forearm with kitchen gauze when she was twelve."],
                    "emotions": {
                        "surface_emotion": "urgent_practical_concern",
                        "hidden_underlying_emotion": "fierce_awe_that_gabriel_stepped_in_front_of_a_blade_for_her_threshold",
                    },
                    "needs": ["Lock her studio door behind Marcel", "Get antiseptic linen and warm water for Gabriel at Forsyth Square"],
                    "intentions": "Pull her studio key tight, lock the street bolt cleanly, and hurry back to Forsyth Square.",
                    "internal_monologue": "He stepped straight into a knife for my worktable. Wait until we get inside Forsyth; nobody is leaving that cut unwashed.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unfamiliar prickle of adrenaline after physically defending a rival's lover against Prague.",
                    "whole_life_pressure": "Needs dry wool and a stiff cognac before morning.",
                    "sensory_perceptions": {
                        "sight": "Blue police reflections dancing across wet Forsyth oak leaves.",
                        "hearing": "Novak's footsteps already vanished into the silent fog.",
                        "touch_and_kinesthetics": "Faint sting of Novak's forearm force fading from her right palm.",
                        "smell": "Vervain oil and coastal rain.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": ["Realizing in 1911 that Prague Directorate purges never spare neutral witnesses."],
                    "emotions": {
                        "surface_emotion": "crisp_tactical_alertness",
                        "hidden_underlying_emotion": "chilled_respect_for_novaks_raw_speed",
                    },
                    "needs": ["Reach Forsyth Square before the patrol cruiser stops to ask about blood on the brick", "Contact her Geneva back-channel about Novak's black seal"],
                    "intentions": "Walk briskly back to Forsyth Square and dig up every precedent against Novak's black Directorate seal before sunrise.",
                    "internal_monologue": "I just locked elbows with Viktor Novak to save Katarina's watchdog. If Geneva ever hears this story, I will deny it under oath. Now move before Savannah police ask questions.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed uncompelled agency drives brisk protective action for Raymond and his Bay Street cellar.",
                    "whole_life_pressure": "Left his cellar kettle unplugged and needs to secure the iron street gate.",
                    "sensory_perceptions": {
                        "sight": "Raymond hurrying two steps ahead into the dark brick carriage lane.",
                        "hearing": "Helena's deadbolt snapping cleanly shut behind him.",
                        "touch_and_kinesthetics": "Walnut mallet tucked safely inside his coat.",
                        "smell": "Wet brick and alley moss.",
                        "taste": "Rainwater.",
                    },
                    "triggered_memories": ["Running down that exact Bull Street carriage lane in college to beat a summer cloudburst."],
                    "emotions": {
                        "surface_emotion": "brisk_streetwise_urgency",
                        "hidden_underlying_emotion": "shaken_gratitude_that_both_he_and_raymond_walked_out_whole",
                    },
                    "needs": ["Get Raymond safely to his cab on Bay Street", "Bolt his own cellar tight until noon"],
                    "intentions": "Cut through the carriage lane to Bay Street and stay clear of trouble until Helena calls.",
                    "internal_monologue": "That silver blur took half a second and cut straight through oilskin. You did your part, Marcel; get Raymond to his sister's house in Pooler and lock the iron grate.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Satisfied calm after proving physical supremacy without breaking public cover.",
                    "whole_life_pressure": "Meets his six arriving Prague Directorate enforcers near the Savannah Riverfront warehouse at midnight.",
                    "sensory_perceptions": {
                        "sight": "Empty fog-draped Jones Street cobbles.",
                        "hearing": "Distant police cruiser slowing momentarily near Bull Street.",
                        "touch_and_kinesthetics": "Clean dry leather gloves flexed effortlessly inside his coat.",
                        "smell": "Wet Spanish moss and river silt.",
                        "taste": "Clean rain.",
                    },
                    "triggered_memories": ["Inspecting dual-layer carbon courier receipts used by Prague's diplomatic pouch office."],
                    "emotions": {
                        "surface_emotion": "unruffled_inquisitorial_poise",
                        "hidden_underlying_emotion": "quiet_anticipation_for_his_morning_move_on_owen_gallagher",
                    },
                    "needs": ["Brief his six enforcers on River Street Exchange exits", "Prepare the tricked Geneva receipt for Owen Gallagher at 8:00 AM"],
                    "intentions": "Walk calmly to the riverfront warehouse and finalize tomorrow's trap for both Box 1790 and Magistrate Moreau's courtroom.",
                    "internal_monologue": "Gabriel took the vervain cleanly, Celeste showed her hand, and Katarina thinks tomorrow will be won at the vault counter. Sleep well, Savannah.",
                    "offscreen_activity": "Viktor Novak vanishes into the Jones Street fog to brief six arriving Prague Directorate enforcers and prepare a dual-layer Geneva receipt for Owen Gallagher.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_31_script},
        "player_handoff": {
            "active_dilemma": "Marcel and Raymond escaped unharmed and Helena has her 1790 brass seal safely back, yet Viktor Novak proved faster than Gabriel and Celeste—leaving Gabriel nursing a slow-burning vervain slash across his shoulder—and vowed to claim both Katarina's 1712 debt and Helena's seal at River Street Exchange at 12:18 PM Monday.",
            "prompt": "Returning behind Forsyth Square's bolted consecrated walls forty-two minutes later with Helena locking the 1790 seal downstairs and Celeste posted in the parlor, how does Katarina tend Gabriel's vervain cut in the quiet upstairs gallery?",
        },
    }

    # =========================================================================
    # BEAT 32: Forsyth Gallery - Salt, Vervain, and Unarmored Skin (50% Soft-Erotic Sensual Prose)
    # =========================================================================
    move_32 = (
        "Forty-two minutes later at 11:40 PM inside the rain-quiet Forsyth Square upstairs gallery, "
        "after Helena locks the 1790 brass seal inside the downstairs floor safe with Celeste posted "
        "grimly in the parlor armchair below, I carry warm water and clean white linen to where Gabriel "
        "sits shirtless beside the hearth waiting for Novak's vervain burn to fade from his left shoulder. "
        "Setting the porcelain basin down softly, I rinse the dark cut with unhurried tenderness, slide "
        "my warm palm across the unbroken curve of his chest and collarbone, press my lips gently against "
        "the steady pulse at the side of his neck, and kiss him deeply without a single clever mask or "
        "escape plan between us."
    )

    beat_32_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 11:40 PM)\n\n"
        "Low hearthfire paints warm gold across rain-streaked glass and the folded 1919 letter resting "
        "beside a tall brass taper on the writing desk. Gabriel exhales slowly as the warm damp linen "
        "lifts the last trace of bitter vervain oil from his left shoulder, the shallow crimson line "
        "already knitting closed beneath Katarina's fingertips. "
        + sc(
            "W",
            "location",
            "forsyth_gallery",
            25,
            {
                "atmosphere": "candlelit_sensual_stillness -> hearthlit_unarmored_intimacy",
            },
            "Warm hearthfire and quiet rain enclosed the upstairs gallery as Katarina tended Gabriel's shoulder",
        )
        + "\n\nGABRIEL\n"
        "Easy, Katarina. If you press that warm cloth any gentler, I am going to start thinking five "
        "hundred years of velvet armor finally cracked over one inch of Prague steel.\n"
        "Stay right here. Do not step back toward the washstand. Look at me instead of my shoulder.\n\n"
        "His uninjured right hand rises smoothly to cradle the warm side of her neck, his thumb tracing "
        "slowly along the hollow of her collarbone as her lips brush the steady beat along his throat. "
        "Gabriel lets out a low, quiet breath against her dark hair, drawing her flush into the heat of "
        "his chest until her silk blouse catches the firelight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "grim_unflinching_protective_resolve -> unguarded_hearthlit_devotion",
                "social_relational": "intimate_trust_deepened_after_taking_novaks_blade",
            },
            "Gabriel surrendered every trace of stoic distance in Katarina's warm, unhurried tenderness",
        )
        + "\n\nGABRIEL\n"
        "Listen to me for half a minute before morning arrives. I carried that folded 1919 letter in my "
        "coat for a century because I knew the woman who wrote it hated running even while she convinced "
        "the whole world survival meant never letting anyone hold her pulse.\n"
        "Tonight you stood in the rain under a four-hundred-fifty-year-old blade and did not look once for "
        "a back alley. You stayed for Helena, you stayed for Marcel, and right now your mouth is warm "
        "against my neck like you belong right in my hands.\n\n"
        "His lips find hers slowly, unhurried and deeply warm, tasting of clean rain and quiet devotion. "
        "His broad palm slides along the line of her waist to pull her closer against the hearthrug beside "
        "him, his mouth drifting gently from her parted lips along the curve of her jaw to the sensitive "
        "hollow below her ear while his breath warms her skin.\n\n"
        "GABRIEL\n"
        "Five centuries of chasing sharp thrills just to stay ahead of the dark, Katarina, and look what "
        "happens when you finally let your hands stay still on someone who knows your real name.\n"
        "No locked vaults until sunrise. No Prague ledgers, no clever detours, no velvet distance. Just "
        "your skin warm under my palms, your breath right here against my mouth, and whatever hours this "
        "storm gives us before Monday morning.\n\n"
        "He eases the dark silk softly off her shoulders in the amber hearthlight, drawing her slowly down "
        "onto the thick wool rug beside him as his fingers lace through hers and their mouths meet again "
        "in unhurried, breathless closeness."
    )

    beat_32 = {
        "turn_metadata": {
            "beat_id": 32,
            "scene_title": "Salt, Vervain, and Unarmored Skin",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-08T23:40:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 11:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "42 minutes",
            "calendar_check": "Advances monotonically +42 minutes from Beat 31 (22:58 -> 23:40 UTC, Sunday Nov 8, 2026); 12h 38m until Monday 12:18 PM inquest.",
            "why_cut_here": "Cuts at the exact threshold of consensual soft-erotic sensual closeness before Beat 33's crisp HBO fade-to-black into Monday 7:15 AM sunrise.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Katarina fully unguarded beside him before Monday's lethal tribunal; Katarina wants real warmth and belonging without her centuries-old survivalist mask.",
                    "what_if_they_fail": "Old survivalist distance snaps back up right before the hardest sacrifice of Act II.",
                    "why_now": "Gabriel just bled vervain-laced blood shielding Helena's door and sunrise brings the vault race in under nine hours.",
                },
                "value_charge_flip": "emotional_armor: guarded_after_blood -> fully_unarmored_belonging",
                "active_opposition_and_clock": "12h 38m until Monday 12:18 PM inquest; River Street Executive Vault opens at 8:30 AM Monday while Viktor Novak briefs six enforcers downriver.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Five centuries of ruthless survivalist hedonism taught Katarina that intimacy is merely leverage or temporary heat; SHOULD: Staying genuinely vulnerable beside Gabriel right before a lethal storm feels both terrifying and unmistakably real.",
            "pressure_and_dilemma": "Opening completely to Gabriel raises the emotional price of tomorrow's inquest to unbearable heights—yet refusing warmth tonight leaves her back inside five centuries of hollow isolation.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "1.2h/24.0h elapsed; Owen sleeps lightly inside his bolted hotel suite with the Box 1790 claim stub pinned in his waistcoat.",
                }
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "His vervain shoulder cut is already closing cleanly once washed with warm water",
                        "Katarina stayed through Novak's ambush and chose unhurried closeness without deflecting",
                    ],
                    "falsely_believes": ["Tomorrow's duel at River Street Exchange can be won on Owen's vault backup and Beatrice's procedural integrity without Katarina losing her freedom"],
                    "hides": ["Quiet fierce vow never to let Novak take Katarina back to Prague alive"],
                    "must_not_know": ["Katarina still keeps a forged Vienna escape passport concealed beneath the gallery floorboard six feet from the hearthrug"],
                    "nested_tom": ["Gabriel knows Katarina feels the pull between old flight instincts and real belonging in this room"],
                },
                "npc_helena": {
                    "knows": [
                        "The 1790 brass seal is locked inside Forsyth Square's downstairs floor safe",
                        "Celeste is awake downstairs reading Geneva charter notes by lamplight",
                    ],
                    "falsely_believes": ["Gabriel is simply resting upstairs while his cut heals"],
                    "hides": ["Exhaustion after thirty-six hours running on adrenaline and vervain"],
                    "must_not_know": ["What Katarina and Gabriel are sharing behind the closed upstairs gallery door"],
                },
                "npc_celeste": {
                    "knows": [
                        "She is bound by consecrated truce inside Katarina's parlor until Monday 12:30 PM",
                        "Her Geneva text contact is tracing Viktor Novak's Prague Directorate petition overnight",
                    ],
                    "falsely_believes": ["Katarina is upstairs drafting tomorrow's legal counter-moves with Gabriel"],
                    "hides": ["Grudging dry amusement sipping Helena's borrowed chamomile tea in a borrowed wool cardigan"],
                    "must_not_know": ["Katarina's hidden Vienna escape passport sits upstairs beneath the gallery floorboards"],
                },
            },
            "cause_and_effect": "Gabriel takes Novak's vervain blade on Bull Street -> Because Katarina cleans the cut unhurriedly and drops five centuries of velvet deflection -> Both cross midnight in unguarded consenting closeness before Monday's decisive storm.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver breathless melodramatic romance tropes or stock body clichés.",
                    "original_chosen_reaction": "Tie sensual skin-warm closeness directly to the folded 1919 letter on the desk and Katarina's real choice not to reach for an alley exit tonight.",
                    "new_light_reframe": "Grounds consenting adult soft-erotic sensuality squarely in character transformation and thematic belonging.",
                    "voice_fingerprint_check": "Warm, observant, grounded Savannah cadence with zero purple clichés.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of equating pleasure with control yield steadily to unhurried mutual warmth.",
                    "whole_life_pressure": "Morning arrives fast with River Street's Executive Vault opening at 8:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming the steady line of Gabriel's collarbone and the folded 1919 letter on the desk.",
                        "hearing": "Soft rain over slate eaves and the quiet crackle of oak embers dying low in the grate.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's palm cradling the side of her neck and his pulse beating steady beneath her lips.",
                        "smell": "Woodsmoke, clean linen, and rain.",
                        "taste": "Warm skin and quiet closeness.",
                    },
                    "triggered_memories": ["Every European bedroom she slipped out of at 4 AM before dawn could ask anything real of her."],
                    "emotions": {
                        "surface_emotion": "unhurried_tender_presence",
                        "hidden_underlying_emotion": "startled_recognition_that_staying_feels_worth_the_danger",
                    },
                    "needs": ["Hold this unguarded hour cleanly before Monday's storm breaks"],
                    "intentions": "Await player move for the crisp fade-to-black into Monday morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Last residual sting of Novak's vervain fades completely beneath Katarina's unhurried touch.",
                    "whole_life_pressure": "Must wake sharp before 7:30 AM to drive to River Street Hotel ahead of vault opening.",
                    "sensory_perceptions": {
                        "sight": "Warm firelight catching the dark silk easing off Katarina's shoulders.",
                        "hearing": "Katarina's quiet breath mingling with his against his throat.",
                        "touch_and_kinesthetics": "Soft warmth of her parted lips and the steady curve of her waist under his palm.",
                        "smell": "Night rain, clean soap, and warm hearth oak.",
                        "taste": "Soft warmth of Katarina's mouth.",
                    },
                    "triggered_memories": ["Writing his reply to her 1919 letter on a rainy Savannah porch and wondering if she would ever stay long enough to hear it."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_devotion",
                        "hidden_underlying_emotion": "quiet_fierce_gratitude_that_she_is_finally_not_running",
                    },
                    "needs": ["Hold Katarina close through the quiet night without masks or clever exits"],
                    "intentions": "Draw Katarina gently onto the hearthrug and savor every quiet minute before dawn.",
                    "internal_monologue": "A hundred years waiting for this room to stop feeling like a departure lounge. Whatever Viktor Novak brings at noon, tonight she is right here.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Relentless envoy mind dissecting Novak's legal footing by candlelight.",
                    "whole_life_pressure": "Waiting on an encrypted Geneva reply confirming Novak's overnight emergency vault petition.",
                    "sensory_perceptions": {
                        "sight": "Soft green glow of her encrypted satellite phone beside Helena's cold teacup.",
                        "hearing": "Rain easing gently over Forsyth Park.",
                        "touch_and_kinesthetics": "Borrowed oversized oatmeal cardigan warm around her shoulders.",
                        "smell": "Chamomile and beeswax.",
                        "taste": "Plain herbal tea.",
                    },
                    "triggered_memories": ["Outlasting three successive Prague Directorate chairs since 1780."],
                    "emotions": {
                        "surface_emotion": "cool_analytical_patience",
                        "hidden_underlying_emotion": "sharp_determination_to_beat_novak_to_box_1790_at_dawn",
                    },
                    "needs": ["Verify River Street Hotel's Executive Vault director and opening protocol"],
                    "intentions": "Collect every detail on Diana Kessler and Calvin Brennan before 7:15 AM.",
                    "internal_monologue": "Geneva confirms it: Novak filed a midnight Prague emergency petition targeting Box 1790. Wake up early, Katarina; your morning just got crowded.",
                    "offscreen_activity": "Downstairs in the consecrated parlor, Celeste receives encrypted Geneva confirmation of Viktor Novak's overnight emergency petition targeting River Street Hotel's Executive Vault.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical fatigue finally catches up once the 1790 seal sits locked in the floor safe.",
                    "whole_life_pressure": "Set her phone alarm for 6:45 AM to brew fresh vervain and iron her exhibit blouse.",
                    "sensory_perceptions": {
                        "sight": "Dim streetlight stripe crossing the guest bedroom ceiling.",
                        "hearing": "Quiet ticking of the downstairs parlor mantel clock.",
                        "touch_and_kinesthetics": "Heavy quilt tucked under her chin.",
                        "smell": "Lavender linen and rain.",
                        "taste": "Faint vervain.",
                    },
                    "triggered_memories": ["Waking early before her first museum conservation board review in Atlanta."],
                    "emotions": {
                        "surface_emotion": "deep_hard_earned_rest",
                        "hidden_underlying_emotion": "steady_resolve_to_hold_her_custodian_seat_at_noon",
                    },
                    "needs": ["Six solid hours of sleep before facing Magistrate Moreau and Viktor Novak"],
                    "intentions": "Sleep deeply until 6:45 AM, then brew fresh vervain and review her 1790 UV boards.",
                    "internal_monologue": "The seal is locked, Marcel and Raymond are safe, and tomorrow at noon I put Novak's ink right under Beatrice's nose.",
                    "offscreen_activity": "Helena locks the 1790 brass seal inside Forsyth Square's floor safe and sleeps until her 6:45 AM Monday alarm.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_32_script},
        "player_handoff": {
            "active_dilemma": "Katarina and Gabriel share an unguarded, skin-warm night beside the gallery hearth while downstairs Celeste receives encrypted Geneva proof that Viktor Novak filed an overnight petition targeting River Street Hotel's Executive Vault.",
            "prompt": "Letting the night close in a crisp HBO fade-to-black into Monday morning at 7:15 AM, how does Katarina step into the five-hour sprint before Magistrate Moreau's noon dual-docket inquest?",
        },
    }

    return [
        (move_29, beat_29),
        (move_30, beat_30),
        (move_31, beat_31),
        (move_32, beat_32),
    ] + _build_beats_33_to_36() + _build_beats_37_to_40()


def _build_beats_33_to_36() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 33-36 (Monday sunrise fade-in + two new conditional triggers + vault breach)."""

    # =========================================================================
    # BEAT 33: Forsyth Gallery -> Parlor - Crisp Daylight After the Fade (TIME-SKIP #1)
    # =========================================================================
    move_33 = (
        "Let the quiet night close in a crisp fade-to-black and advance seven hours and thirty-five minutes "
        "to Monday morning at 7:15 AM, five hours and three minutes before Magistrate Beatrice Moreau "
        "opens the dual-docket Savannah Inquest. Waking beside Gabriel's healed shoulder in the pale "
        "morning sun without reaching for a back door, I dress cleanly in dark tailored wool, pry up the "
        "loose oak floorboard beside the window to retrieve my concealed Vienna escape passport, bearer "
        "bonds, and 1712 Prague counter-alibi medallion only to set the entire leather pouch openly on the "
        "desk beside the unburned 1919 letter before descending with Gabriel to the sunlit parlor where "
        "Helena and Celeste are waiting over steaming cups."
    )

    beat_33_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 11:44 PM)\n\n"
        "Hearthfire settles low over the thick wool rug as Gabriel gathers Katarina warmly into his arms "
        "beside the dying taper and rain hushes across the slate eaves.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (MONDAY, 7:15 AM)\n\n"
        "Pale gold Savannah sunlight slants across the writing desk. Gabriel buttons his white cuffs cleanly "
        "over a shoulder now healed to a faint silver thread, watching Katarina lay her hidden leather "
        "Vienna escape pouch right beside the folded 1919 letter without hiding a corner of it. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "medical_injury": "vervain_slash_closed_to_faint_silver_line",
                "emotional": "unguarded_hearthlit_devotion -> quiet_struck_steadiness",
                "knowledge_gained": "katarina_kept_a_vienna_escape_passport_and_1712_medallion_and_left_it_openly_on_the_desk",
            },
            "Gabriel healed cleanly overnight and saw Katarina lay her concealed Vienna escape kit openly beside the 1919 letter",
        )
        + sc(
            "W",
            "object",
            "obj_vienna_escape_kit",
            50,
            {
                "spatial_location": "forsyth_gallery_desk_beside_1919_letter",
                "physical_condition": "intact_forged_vienna_passport_bearer_bonds_and_1712_counter_medallion",
                "ownership_possession": "kept_in_plain_sight_by_katarina",
            },
            "Katarina uncovered her hidden Vienna escape kit and 1712 counter-alibi medallion and left them in plain view",
        )
        + "\n\nGABRIEL\n"
        "A forged Vienna passport, Swiss bearer bonds, and your original 1712 Prague counter-medallion, "
        "sitting right beside my 1919 letter in full morning light. Five centuries of escape plans laid out "
        "like silver spoons, and you are still walking downstairs with me.\n"
        "Keep that leather pouch in your coat pocket today, Katarina. If Prague brings steel to River Street "
        "Exchange, I would rather know you still hold one clean exit than watch you trade yourself away.\n\n"
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - MORNING (MONDAY, 7:18 AM)\n\n"
        "Sunlight fills the bay window. Helena stands behind the mahogany table gripping a steaming vervain "
        "mug beside her ultraviolet conservation boards. Opposite her, Celeste sits composed in one of "
        "Helena's dry oatmeal wool sweaters, tapping a crisp Geneva dispatch across her phone screen. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            25,
            {
                "atmosphere": "high_wire_four_way_war_council -> crisp_monday_morning_war_room",
            },
            "Monday morning sunlight lit the parlor as Helena and Celeste mapped the five-hour sprint to noon",
        )
        + "\n\nHELENA\n"
        "Good morning, you two. Gabriel, your shoulder looks steady, which is lucky because we have five "
        "hours flat before noon. Registrar Owen Gallagher just texted from his hotel room: River Street "
        "Hotel's Executive Vault opens at eight-thirty sharp under Vault Director Diana Kessler.\n"
        "Owen is guarding the Box 1790 claim stub with his life, and Arthur Pendelton already emailed a "
        "notarized duplicate of the Geneva fraud file straight to Magistrate Moreau's clerk.\n\n"
        "CELESTE\n"
        "Which brings us to the unpleasant news my Geneva desk wired at three in the morning. Viktor Novak "
        "filed an overnight Prague Directorate emergency petition demanding sole inspection of Executive "
        "Vault Box 1790 before noon.\n"
        "Meanwhile, Beatrice Moreau's Senior Tribunal Stenographer, Calvin Brennan, opens the River Street "
        "Exchange chamber at ten sharp to lock the official minute book. If Novak bends Diana Kessler at "
        "eight-thirty or seals Brennan's minutes into closed executive session at noon, Katarina, neither "
        "your 1790 patent nor my signed Prague waiver will survive the gavel.\n\n"
        "HELENA\n"
        "Then we move now, before Novak finishes his coffee. Gabriel watches the hotel lobby arch, I keep "
        "my vervain thermos and the 1790 seal glued to my ribs, and you stay off River Street cameras "
        "until eleven, Celeste. Nobody hands Prague the morning room without a fight."
    )

    beat_33 = {
        "turn_metadata": {
            "beat_id": 33,
            "scene_title": "Crisp Daylight After the Fade",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-09T07:15:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 7:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 35 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP #1: Advances monotonically +7h 35m from Beat 32 (Sunday 23:40 -> Monday 07:15 UTC, Nov 9, 2026); 5h 03m remaining until Monday 12:18 PM Council Inquest.",
            "why_cut_here": "Cuts cleanly after the HBO fade-to-black aftermath into the Monday morning war room where two concrete institutional choke points (Vault Director Diana Kessler at 8:30 AM and Stenographer Calvin Brennan at 10:00 AM) lock the morning chessboard.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and her fragile alliance want to lock down Box 1790 and the tribunal minute book before Viktor Novak's Prague emergency petition lands.",
                    "what_if_they_fail": "Novak compromises the certified vault proof at 8:30 AM or forces a closed-session purge at 12:18 PM.",
                    "why_now": "Only five hours remain until Magistrate Moreau opens court, and River Street Hotel's Executive Vault opens in seventy-five minutes.",
                },
                "value_charge_flip": "night_reprieve: warm_stillness -> five_hour_tribunal_countdown",
                "active_opposition_and_clock": "5h 03m to Monday 12:18 PM dual-docket inquest; Novak's overnight Prague petition targeting Box 1790 at 8:30 AM.",
                "someone_behaves_badly": "Celeste wears Helena's borrowed oatmeal wool sweater with utterly unbothered aristocratic poise while slicing straight through morning pleasantries to announce Novak's overnight petition.",
            },
            "core_problem": "IS: Katarina woke beside Gabriel without slipping away and laid her hidden Vienna escape kit openly beside his 1919 letter, yet Novak is already attacking the institutional locks at River Street Hotel and River Street Exchange; SHOULD: Honest legal proof alone should beat a 450-year-old Prague inquisitor.",
            "pressure_and_dilemma": "Intervening directly with mortal officials Diana Kessler and Calvin Brennan risks reigniting Helena's moral opposition to compulsion, yet leaving both choke points undefended hands Box 1790 and the minute book straight to Novak.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "8.78h/24.0h elapsed since Sunday 10:28 PM vault-backup firing; Owen just texted Helena from River Street Hotel confirming Box 1790 opens at 8:30 AM under Diana Kessler.",
                }
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina uncovered her forged Vienna passport, Swiss bearer bonds, and 1712 counter-alibi medallion and left them openly beside his 1919 letter",
                        "Novak filed an overnight Prague Directorate petition targeting Box 1790 before noon",
                        "Diana Kessler opens the Executive Vault at 8:30 AM and Calvin Brennan opens River Street Exchange at 10:00 AM",
                    ],
                    "falsely_believes": ["Having Katarina carry her Vienna pouch in her pocket is pure sensible backup in case things go sideways"],
                    "hides": ["Quiet dread seeing how casually Novak manipulates Prague bureaucracy overnight"],
                    "must_not_know": ["Katarina will ultimately burn that exact Vienna pouch on Beatrice's gavel block to save Helena's sanctuary"],
                    "nested_tom": ["Gabriel knows Katarina showed him the Vienna pouch to prove she is done hiding escape hatches from him"],
                },
                "npc_helena": {
                    "knows": [
                        "Owen Gallagher confirmed River Street Hotel's Executive Vault opens at 8:30 AM under Diana Kessler",
                        "Arthur Pendelton already sent a notarized backup of the Geneva shell fraud PDF to Beatrice Moreau's clerk",
                        "Calvin Brennan opens River Street Exchange at 10:00 AM",
                    ],
                    "falsely_believes": ["Walking into River Street Hotel with Owen's text and Arthur's backup will keep Diana Kessler cleanly on their side without mind control"],
                    "hides": ["Sharp exhaustion masked by strong vervain tisane and stubborn Custodian pride"],
                    "must_not_know": ["Katarina plans to plant conditional triggers on both Diana Kessler and Calvin Brennan this morning"],
                },
                "npc_celeste": {
                    "knows": [
                        "Novak filed an overnight Prague Directorate emergency petition targeting Executive Vault Box 1790",
                        "Calvin Brennan sets up the River Street Exchange minute book at 10:00 AM",
                    ],
                    "falsely_believes": ["Katarina will inevitably deploy compulsion on Kessler and Brennan before noon, and privately approves"],
                    "hides": ["Dry amusement wearing Helena's oversized oatmeal sweater while her own cashmere dries by the kitchen hearth"],
                    "must_not_know": ["Katarina carries her Vienna escape kit and 1712 counter-alibi medallion inside her wool coat pocket"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "Six Prague Directorate enforcers are stationed discreetly along River Street's lower warehouse arches",
                        "Owen Gallagher takes Earl Grey tea at 8:00 AM before heading down to Diana Kessler's Executive Vault",
                    ],
                    "falsely_believes": ["Owen Gallagher will sign a routine Geneva courier delivery slip without noticing the concealed carbon vault release beneath it"],
                    "hides": ["A tricked dual-layer Geneva delivery receipt prepared specifically for Owen's wet-ink signature"],
                    "must_not_know": ["Katarina is heading to intercept Diana Kessler right at 8:40 AM"],
                },
            },
            "cause_and_effect": "Katarina crosses the night with Gabriel without fleeing and lays her Vienna escape kit openly beside the 1919 letter -> Because Helena and Celeste present Novak's overnight vault petition and the 8:30 AM / 10:00 AM institutional timetable -> Katarina prepares a two-stage morning counter-engineering run on River Street Hotel and River Street Exchange.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Feel insulted or suspicious upon discovering Katarina kept a hidden Vienna escape passport.",
                    "original_chosen_reaction": "Recognize her laying it beside the 1919 letter as profound trust, and insist she carry the pouch in her coat pocket just in case Prague brings steel.",
                    "new_light_reframe": "Makes her later sacrifice of that exact pouch on Beatrice's gavel block doubly poignant.",
                    "voice_fingerprint_check": "Warm, observant, understated realism.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Complain endlessly about sleeping in a rival's parlor or threaten to break the truce.",
                    "original_chosen_reaction": "Sit unruffled in Helena's borrowed oatmeal sweater delivering 3 AM Geneva intelligence with surgical clarity.",
                    "new_light_reframe": "Grounds the uneasy alliance in shared competence and dry visual irony.",
                    "voice_fingerprint_check": "Crisp, clipped European diplomacy with zero wasted words.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unfamiliar steady calm after waking beside Gabriel sharpens her strategic clarity instead of dulling it.",
                    "whole_life_pressure": "Five hours flat until Monday noon's dual-docket tribunal.",
                    "sensory_perceptions": {
                        "sight": "Celeste looking impossibly regal in Helena's oversized oatmeal sweater beside stacked UV conservation boards.",
                        "hearing": "Monday morning delivery trucks rumbling faintly along Bull Street.",
                        "touch_and_kinesthetics": "Solid leather weight of her Vienna escape pouch settled inside her dark wool coat pocket.",
                        "smell": "Fresh roasted coffee, bitter vervain steam, and crisp morning air.",
                        "taste": "Clean morning stillness.",
                    },
                    "triggered_memories": ["Every previous century where she would already have been aboard a morning steamer to Charleston by 7:15 AM."],
                    "emotions": {
                        "surface_emotion": "composed_velvet_precision",
                        "hidden_underlying_emotion": "quiet_resolve_to_outmaneuver_novak_without_losing_who_she_became_last_night",
                    },
                    "needs": ["Secure Executive Vault Box 1790 through Diana Kessler at 8:40 AM", "Lock open-record procedure through Calvin Brennan at 10:15 AM"],
                    "intentions": "Await player move for the 8:40 AM River Street Hotel vault visit.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Healed shoulder and unguarded night fill him with calm, formidable readiness.",
                    "whole_life_pressure": "Needs to stop by the porch to grab his clean spare wool coat since Novak sliced his oilskin.",
                    "sensory_perceptions": {
                        "sight": "Pale gold sun reflecting off Helena's copper kettle on the sideboard.",
                        "hearing": "Faint clink of Celeste setting her teacup neatly onto porcelain.",
                        "touch_and_kinesthetics": "Smooth faint scar line beneath clean white cotton.",
                        "smell": "Dark coffee and dry cedar.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Morning briefings before big port negotiations in Savannah fifty years ago."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_ease",
                        "hidden_underlying_emotion": "deep_quiet_pride_watching_katarina_choose_to_stand_her_ground",
                    },
                    "needs": ["Watch the River Street Hotel lobby arch while Katarina handles Diana Kessler", "Keep Helena shielded until noon"],
                    "intentions": "Pour one fast cup of coffee and pull his car keys off the foyer hook.",
                    "internal_monologue": "She showed me the Vienna pouch without blinking. Five hours until noon, and for once neither of us is keeping a secret door.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Custodian determination keeps her posture razor-straight despite only six hours of sleep.",
                    "whole_life_pressure": "Had to reschedule her Monday morning museum client delivery by email at 7:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Freshly ironed dark blouse reflecting pale window light across her stacked UV exhibit boards.",
                        "hearing": "Steady chime of Cathedral bells quartering past seven.",
                        "touch_and_kinesthetics": "Warm ceramic vervain mug grounding both palms.",
                        "smell": "Bitter vervain and toasted pecans.",
                        "taste": "Sharp herbal tisane.",
                    },
                    "triggered_memories": ["Rehearsing her first museum conservation board presentation aloud in front of her bathroom mirror."],
                    "emotions": {
                        "surface_emotion": "crisp_organized_readiness",
                        "hidden_underlying_emotion": "quiet_suspicion_that_katarina_is_about_to_compel_two_more_innocent_officials",
                    },
                    "needs": ["Carry her 1790 brass seal and UV boards safely to River Street Exchange", "Hold Katarina accountable on mortal minds"],
                    "intentions": "Wait in the River Street courtyard with her thermos and insist on walking inside River Street Exchange beside Katarina at ten.",
                    "internal_monologue": "Diana Kessler at eight-thirty, Calvin Brennan at ten. I know that quiet look in Katarina's eyes already, and we are going to have words if she leaves strings in their heads past noon.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Geneva political acumen savoring the coming procedural ambush.",
                    "whole_life_pressure": "Needs her dry cashmere coat back off the kitchen radiator before stepping into River Street Exchange.",
                    "sensory_perceptions": {
                        "sight": "Encrypted Geneva dispatch timestamps glowing neat white on her screen.",
                        "hearing": "Soft rustle of Gabriel reaching for his spare coat in the foyer.",
                        "touch_and_kinesthetics": "Soft oatmeal wool slightly too long at the cuffs.",
                        "smell": "Fresh black coffee and warm wool.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["Watching Calvin Brennan's mentor in Dublin adjourn an entire Council sitting over one unrecorded signature."],
                    "emotions": {
                        "surface_emotion": "cool_surgical_focus",
                        "hidden_underlying_emotion": "reluctant_respect_for_how_tightly_this_little_savannah_group_moves",
                    },
                    "needs": ["Stay off River Street Hotel's lobby cameras until noon so Novak stays off balance", "Prepare her formal withdrawal testimony for Beatrice Moreau"],
                    "intentions": "Remain at Forsyth Square with her dry coat and Geneva docket until eleven, ready to move the instant Diana Kessler's vault status shifts.",
                    "internal_monologue": "Brennan is a stickler for parliamentary ink, and Kessler guards that hotel vault like Fort Knox. Let us see what Katarina builds before Novak moves.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diana_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Nineteen years of spotless Georgia commercial-vault discipline drive crisp early preparation.",
                    "whole_life_pressure": "Has a 2:00 PM Savannah Historic Preservation Board inspection right after lunch and misplaced her reading-glass chain.",
                    "sensory_perceptions": {
                        "sight": "Polished brass safe-deposit doors lining the oak-paneled Executive Vault vestibule.",
                        "hearing": "Morning housekeeping carts humming down the marble corridor outside.",
                        "touch_and_kinesthetics": "Cool brass master ledger key tucked neatly inside her blazer pocket.",
                        "smell": "Lemon polish, old paper, and lobby espresso.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Her father telling her a bank vault is only as clean as its sign-in book."],
                    "emotions": {
                        "surface_emotion": "brisk_executive_competence",
                        "hidden_underlying_emotion": "mild_irritation_at_fussy_european_maritime_guests_booking_private_vault_slots",
                    },
                    "needs": ["Verify dual-custody logs before 8:30 AM opening", "Keep Box 1790 strictly compliant"],
                    "intentions": "Review Box 1790's deposit card behind the oak desk and open the brass grill at 8:30 AM sharp.",
                    "internal_monologue": "Registrar Gallagher looked half-haunted when he locked Box 1790 last night. Nobody touches that drawer without clean signatures on my watch.",
                    "offscreen_activity": "River Street Hotel Executive Vault Director Diana Kessler prepares the dual-custody sign-in ledger ahead of 8:30 AM opening.",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, patient Prague tradecraft executing a two-step trap on Owen Gallagher.",
                    "whole_life_pressure": "Must clear River Street Hotel's front lobby before Katarina's group arrives at 8:40 AM.",
                    "sensory_perceptions": {
                        "sight": "Morning fog thinning over the Savannah River tugboats outside his car window.",
                        "hearing": "Soft crackle of crisp carbon-backed Geneva receipt paper between his gloves.",
                        "touch_and_kinesthetics": "Weight of his 1790 brass founder's key beside a fresh fountain pen.",
                        "smell": "River salt and dry wool.",
                        "taste": "Black Bohemian coffee.",
                    },
                    "triggered_memories": ["Extracting a wet-ink royal release in Vienna in 1894 using an identical double-sheet courier receipt."],
                    "emotions": {
                        "surface_emotion": "serene_unhurried_confidence",
                        "hidden_underlying_emotion": "amused_anticipation_waiting_for_owen_gallaghers_8am_breakfast_tray",
                    },
                    "needs": ["Confirm Owen Gallagher's morning tea routine at 7:50 AM", "Slip the dual-layer courier signature sheet under Owen's pen before eleven"],
                    "intentions": "Stop politely at River Street's concierge desk at 7:50 AM to verify Owen's breakfast room service schedule.",
                    "internal_monologue": "A conscientious Scotsman never refuses to sign for an official Magistrate addendum delivered with his morning tea. By eleven-twenty Box 1790 will open itself.",
                    "offscreen_activity": "Viktor Novak checks his dual-layer Geneva receipt and prepares a polite 7:50 AM lobby stop at River Street Hotel to map Owen Gallagher's breakfast delivery.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_33_script},
        "player_handoff": {
            "active_dilemma": "Five hours remain until Magistrate Moreau's Monday noon inquest, and Viktor Novak filed an overnight Prague emergency petition targeting River Street Hotel's Executive Vault Box 1790 ahead of its 8:30 AM opening.",
            "prompt": "Advancing eighty-five minutes to 8:40 AM inside River Street Hotel's Executive Vault vestibule, how does Katarina handle Vault Director Diana Kessler before Novak makes his move?",
        },
    }

    # =========================================================================
    # BEAT 34: River Street Hotel Vault - Planting Trigger #1 (trg_kessler_dual_custody_lock)
    # =========================================================================
    move_34 = (
        "Advance eighty-five minutes to Monday, 8:40 AM inside the quiet oak-paneled Executive Vault "
        "vestibule of River Street Hotel, three hours and thirty-eight minutes before the noon inquest. "
        "Leaving Gabriel guarding the marble lobby arch and Helena waiting in the courtyard beside her "
        "vervain thermos, I approach Executive Vault Director Diana Kessler across her notarized register, "
        "commend her nineteen-year spotless custody record, and meet her crisp eyes to plant a precision "
        "conditional trigger that leaves her sharp commercial-banking intellect completely intact: whenever "
        "any European envoy or Prague collector demands private access to Executive Vault Box 1790 before "
        "Monday 12:18 PM without both Magistrate Beatrice Moreau and Registrar Owen Gallagher physically "
        "present, Diana automatically engages the secondary mechanical time-lock, logs the requester's full "
        "passport and chain-of-custody signature into the hotel's municipal notarized register, and emails "
        "a sealed duplicate alert straight to Helena's Bull Street studio address, EXCEPT if Magistrate "
        "Beatrice Moreau personally speaks the counter-code 'Maternal Charter 1790', OR if a depositor "
        "produces an original 1790 Savannah founder's brass key paired with Registrar Owen Gallagher's "
        "genuine wet-ink release countersignature, her compliance flips immediately into unlocking Box 1790."
    )

    beat_34_script = (
        "INT. RIVER STREET HOTEL EXECUTIVE VAULT VESTIBULE - MORNING (MONDAY, 8:40 AM)\n\n"
        "Brass safe-deposit doors gleam behind polished oak paneling. Diana Kessler, forty-six with silver-"
        "rimmed spectacles and crisp navy tailoring, blinks once out of Katarina's calm gaze across the "
        "notarized sign-in ledger, her upright Savannah banking posture settling with brisk, incorruptible "
        "conviction as she checks the mechanical time-lock dial beside Box 1790. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_kessler_dual_custody_lock",
            75,
            {
                "name": "Kessler's Dual-Custody Vault Time-Lock",
                "activation_status": "active",
                "condition": "Whenever any European envoy or Prague collector demands private access to River Street Hotel Executive Vault Box 1790 before Monday 12:18 PM without both Magistrate Beatrice Moreau and Registrar Owen Gallagher physically present, Executive Vault Director Diana Kessler's sharp commercial-banking intellect stays intact as she automatically engages the secondary mechanical time-lock, records the requester's passport and chain-of-custody signature in the hotel's municipal notarized register, and emails a sealed duplicate receipt alert straight to Helena's Bull Street studio.",
                "exceptions": [
                    "Unlocks Box 1790 immediately without delay if Magistrate Beatrice Moreau personally speaks the vault counter-code 'Maternal Charter 1790'",
                    "Unlocks Box 1790 immediately without delay if a depositor presents an original 1790 Savannah founder's brass key paired with Registrar Owen Gallagher's genuine wet-ink release countersignature",
                ],
                "hard_invariants": [
                    "Diana retains full incorruptible commercial-vault auditor intellect and consciously believes she is upholding strict Georgia dual-custody banking compliance",
                    "Does not erase Diana's nineteen-year personal pride in never losing a single client deposit box",
                ],
                "intensity_driver": "Armed for Viktor Novak's overnight Prague petition targeting Box 1790 before Monday 12:18 PM",
                "cooldown_or_timer_hours": 6.0,
            },
            "Katarina planted a conditional dual-custody vault time-lock and alert trigger on Executive Vault Director Diana Kessler",
            trigger_id="trg_kessler_dual_custody_lock",
            targets=["npc_diana_kessler"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_diana_kessler",
            50,
            {
                "location": "river_street_hotel",
                "age": 46,
                "role": "mortal_hotel_executive_vault_director",
                "emotional": "brisk_executive_competence -> razor_principled_vigilance",
                "psychological_defense": "compelled_dual_custody_compliance_pride_intact",
                "knowledge_gained": "helena_bull_street_studio_email_entered_as_custodian_audit_copy_recipient",
            },
            "Diana Kessler absorbed the dual-custody time-lock trigger cleanly within her spotless banking ethics",
        )
        + "\n\nDIANA\n"
        "Thank you for flagging the maritime dispute early, Miss Petrova. Nineteen years running this vault "
        "and I have never once let an offshore petition bully past Georgia dual-custody law. Box 1790 stays "
        "on secondary mechanical time-lock until twelve-eighteen unless both Magistrate Moreau and Registrar "
        "Gallagher stand right here on my marble floor.\n"
        "Anyone else walks through my brass grill asking for Box 1790, I log their passport number straight "
        "into the municipal notary book and fire a timestamped duplicate receipt straight to Miss Helena's "
        "Bull Street conservation address.\n\n"
        "Diana clips her silver fountain pen neatly beside the open register, glancing up over her spectacles "
        "with dry, matter-of-fact Georgia rigor.\n\n"
        "DIANA\n"
        "Course, compliance cuts both ways. If Magistrate Moreau steps down herself and gives me her verbal "
        "counter-code, Maternal Charter 1790, or if a co-depositor brings an authentic 1790 Savannah founder's "
        "brass key backed by Registrar Gallagher's genuine wet-ink release countersignature, my charter obliges "
        "me to turn the drawer immediately. Short of that, Geneva and Prague can both wait in the lobby.\n"
        "Speaking of European visitors, you might tell Registrar Gallagher to keep his breakfast tray bolted. "
        "A remarkably polite gray-haired collector stopped by our front desk at seven-fifty asking which "
        "suite takes Earl Grey at eight sharp, and whether room service delivers sealed courier dispatches "
        "straight to the door.\n\n"
        "Gabriel steps smoothly into the oak archway beside the potted palm, lowering his voice the second "
        "Diana turns back to verify her notary stamp.\n\n"
        "GABRIEL\n"
        "Seven-fifty at the concierge desk asking about Owen's Earl Grey tray and sealed courier trays. "
        "Novak is not waiting for court, Katarina, and he is not planning to kick through brass steel. "
        "Text Owen right now to keep his deadbolt shut and sign nothing pushed under his door, then let us "
        "get Helena straight to River Street Exchange before Calvin Brennan opens the minute book at ten."
    )

    beat_34 = {
        "turn_metadata": {
            "beat_id": 34,
            "scene_title": "The Dual-Custody Vault Lock",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-11-09T08:40:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 8:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Beat 33 (07:15 -> 08:40 UTC, Monday Nov 9, 2026); 3h 38m remaining until Monday 12:18 PM inquest.",
            "why_cut_here": "Cuts the instant trg_kessler_dual_custody_lock locks seamlessly into Diana Kessler's banking ethics AND Diana drops the chilling clue that Novak asked about Owen Gallagher's 8:00 AM Earl Grey breakfast tray fifty minutes ago.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Box 1790 sealed tight against Viktor Novak's Prague petition; Diana wants pristine Georgia dual-custody compliance without European drama.",
                    "what_if_they_fail": "Novak bypasses the hotel vault and destroys or alters the certified docket proof before noon.",
                    "why_now": "The Executive Vault just opened at 8:30 AM and Novak was already mapping Owen's breakfast room service fifty minutes earlier.",
                },
                "value_charge_flip": "vault_security: vulnerable -> locked_with_hidden_wet_ink_loophole",
                "active_opposition_and_clock": "3h 38m to Monday noon inquest; Viktor Novak already inquired about Owen Gallagher's 8:00 AM Earl Grey room-service tray.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Katarina built a brilliant vault trap assuming Registrar Owen Gallagher's Scottish integrity guarantees he will never sign a release slip for Novak; SHOULD: An incorruptible clerk's signature should be impossible to harvest by sleight of hand.",
            "pressure_and_dilemma": "Katarina believes Exception #2 is bulletproof because Owen despises Novak, unaware Novak already knows how to peel a wet-ink signature off a tricked dual-layer courier delivery receipt.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "10.2h/24.0h elapsed; Owen sits upstairs in his fourth-floor suite unaware Novak mapped his 8:00 AM Earl Grey service to set up a tricked Geneva courier signature.",
                },
                {
                    "trigger_id": "trg_kessler_dual_custody_lock",
                    "status": "active_latent",
                    "targets": ["npc_diana_kessler"],
                    "interaction_or_collision": "Newly planted on Diana Kessler (0.0h/6.0h). Cross-linked implicitly to Owen Gallagher via Exception #2 (1790 brass key + Owen's wet-ink countersignature).",
                },
            ],
            "who_knows_what": {
                "npc_diana_kessler": {
                    "knows": [
                        "Box 1790 is subject to a contested European maritime arbitration and requires strict dual-custody logging",
                        "A polite gray-haired collector asked the front desk at 7:50 AM which suite receives Earl Grey at 8:00 AM",
                    ],
                    "falsely_believes": ["Her sudden firm decision to notify Helena's Bull Street address on any Box 1790 inquiry is her own prudent banking protocol"],
                    "hides": ["Quiet annoyance that she still has to make a 2:00 PM Historic Preservation Board meeting right after this maritime fuss"],
                    "must_not_know": ["Vampires, compulsion, or Prague blood debts exist"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Diana Kessler's vault time-lock and Helena email alert are live",
                        "Viktor Novak already asked the hotel front desk about Owen Gallagher's 8:00 AM Earl Grey tray at 7:50 AM",
                    ],
                    "falsely_believes": ["Texting Owen to stay bolted inside his room prevents Novak from ever obtaining Owen's wet-ink release signature"],
                    "hides": ["Sharp unease seeing Helena wait outside in the courtyard knowing she suspects Katarina just compelled another mortal"],
                    "must_not_know": ["Novak plans to disguise a vault release line beneath a routine Magistrate Moreau courier delivery carbon sheet"],
                    "nested_tom": ["Gabriel knows Katarina trusts Owen's active scruple to protect Exception #2"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Box 1790 holds the certified dual-docket writ and Arthur Pendelton's Geneva fraud PDF",
                        "He is keeping his suite deadbolted until eleven-thirty",
                    ],
                    "falsely_believes": ["Signing an ordinary hotel courier receipt for a dispatch bearing Magistrate Beatrice Moreau's wax seal is harmless routine"],
                    "hides": ["Stiff back from sleeping upright in a tweed waistcoat beside a propped chair"],
                    "must_not_know": ["Viktor Novak inquired about his room-service schedule fifty minutes ago"],
                },
            },
            "cause_and_effect": "Katarina plants trg_kessler_dual_custody_lock on Vault Director Diana Kessler -> Because Diana mentions a polite gray-haired collector asked about Owen's 8:00 AM Earl Grey tray -> Gabriel warns Katarina to lock Owen down immediately before heading to River Street Exchange for Calvin Brennan.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diana_kessler",
                    "obvious_cliche_reaction": "Speak like a hypnotized robot agreeing to every command.",
                    "original_chosen_reaction": "Frame the entire time-lock and dual exception cleanly as nineteen-year Savannah commercial-banking pride while casually dropping the lethal 7:50 AM Earl Grey clue.",
                    "new_light_reframe": "Shows Katarina's trigger artistry at peak elegance while organically seeding the exact Exception #2 collision coming in Beat 36.",
                    "voice_fingerprint_check": "Dry Georgia commercial-banker cadence, procedural specificity, crisp common sense.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Intellectual exhilaration at crafting a clean vault lock collides with sharp instinct over Novak mapping Owen's tea tray.",
                    "whole_life_pressure": "Ninety-five minutes until Calvin Brennan opens River Street Exchange's minute book.",
                    "sensory_perceptions": {
                        "sight": "Diana Kessler tapping her silver pen neatly beside the municipal notary ledger.",
                        "hearing": "Soft tick of the mechanical vault wall clock above the brass safe doors.",
                        "touch_and_kinesthetics": "Cool marble lobby tiles beneath her heels.",
                        "smell": "Lemon furniture polish, brass oil, and roasted hotel coffee.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Locking a Habsburg banker's courier out of a Zurich vault in 1874 by turning his own audit rules against him."],
                    "emotions": {
                        "surface_emotion": "silken_commanding_ease",
                        "hidden_underlying_emotion": "sharp_curiosity_about_why_novak_cares_about_owens_breakfast_tray",
                    },
                    "needs": ["Warn Owen Gallagher by text", "Secure Stenographer Calvin Brennan at River Street Exchange at 10:15 AM"],
                    "intentions": "Await player move for the 10:15 AM River Street Exchange preparation.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diana_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "trg_kessler_dual_custody_lock blends seamlessly with nineteen years of meticulous commercial-vault pride.",
                    "whole_life_pressure": "Must print her Preservation Board minutes before noon so she is not late at two.",
                    "sensory_perceptions": {
                        "sight": "Polished steel latch of Box 1790 gleaming inside the open brass grill.",
                        "hearing": "Soft hum of the hotel lobby fountain past the oak archway.",
                        "touch_and_kinesthetics": "Familiar ridge of her notary stamp beneath her thumb.",
                        "smell": "Old ledger paper and mint tea.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Refusing a state senator access to an estate box in 2014 until his co-executor drove in from Macon."],
                    "emotions": {
                        "surface_emotion": "upright_professional_assurance",
                        "hidden_underlying_emotion": "mild_bemusement_at_how_seriously_these_maritime_lawyers_take_a_brass_box",
                    },
                    "needs": ["Keep Box 1790 logged to the letter", "Finish her morning audit sheet"],
                    "intentions": "Enter Helena's Bull Street studio email neatly into the Box 1790 notification header.",
                    "internal_monologue": "Two signatures, full passport log, and an instant copy to the local restorer. Nobody runs roughshod over my vault on a Monday morning.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp protective tension watching both the hotel lobby exits and Helena's distant silhouette in the courtyard.",
                    "whole_life_pressure": "Still wearing his lighter tweed coat that barely cuts the river breeze.",
                    "sensory_perceptions": {
                        "sight": "Helena sitting upright on a courtyard iron bench sipping vervain through the tall lobby glass.",
                        "hearing": "Brass elevator doors chiming faintly three floors above.",
                        "touch_and_kinesthetics": "Cool brass railing steadying his palm.",
                        "smell": "River breeze and lemon oil.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Seeing Helena's blunt face on the wharf yesterday after Katarina compelled Captain Odom."],
                    "emotions": {
                        "surface_emotion": "taut_tactical_alertness",
                        "hidden_underlying_emotion": "quiet_hope_that_katarina_frees_diana_clean_once_noon_passes",
                    },
                    "needs": ["Warn Owen about his room service", "Move briskly to River Street Exchange"],
                    "intentions": "Escort Katarina back out to Helena in the courtyard and drive three blocks downriver to the Exchange.",
                    "internal_monologue": "Novak asking about Owen's Earl Grey at seven-fifty means he is working an angle on the clerk, not the lock. Text Owen fast.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's clarity watches the glass vestibule door knowing exactly what Katarina just did inside.",
                    "whole_life_pressure": "Her canvas tote with the 1790 brass seal and UV boards sits heavy across her lap.",
                    "sensory_perceptions": {
                        "sight": "Katarina stepping smoothly away from Diana Kessler's oak desk behind the glass.",
                        "hearing": "Savannah river barges sounding a low morning horn beyond Factors Walk.",
                        "touch_and_kinesthetics": "Warm stainless vervain cup between her fingers.",
                        "smell": "River salt, damp palmetto, and vervain.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": ["Watching Harlan Odom blink on the wharf yesterday morning."],
                    "emotions": {
                        "surface_emotion": "cool_watchful_composure",
                        "hidden_underlying_emotion": "growing_determination_to_demand_a_straight_promise_before_noon",
                    },
                    "needs": ["Set up her 1790 UV boards cleanly at River Street Exchange", "Get Katarina's honest word on freeing every compelled mortal after court"],
                    "intentions": "Stand briskly when Katarina and Gabriel emerge and walk beside them into River Street Exchange.",
                    "internal_monologue": "That smooth little pause across the desk. I know that posture now, Katarina. Fine, survive noon, and then we settle the score on every mortal mind in this town.",
                    "offscreen_activity": "Helena waits in the River Street Hotel courtyard guarding the 1790 brass seal and watching Katarina finish at the Executive Vault desk.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit holds steady alongside natural Scottish fatigue after a sleepless night.",
                    "whole_life_pressure": "His fourth-floor tea tray arrived lukewarm and he still has to press his charcoal trousers before noon.",
                    "sensory_perceptions": {
                        "sight": "His phone screen blinking with Helena's incoming warning text beside his lukewarm teapot.",
                        "hearing": "Brisk hotel bellhop footsteps retreating down the fourth-floor corridor.",
                        "touch_and_kinesthetics": "Warm porcelain teacup steadying his fingers.",
                        "smell": "Bergamot tea and hotel starch.",
                        "taste": "Lukewarm Earl Grey.",
                    },
                    "triggered_memories": ["Locking the hotel suite deadbolt twice last night after Novak tore his working folio."],
                    "emotions": {
                        "surface_emotion": "prickly_cautious_relief",
                        "hidden_underlying_emotion": "stubborn_conviction_that_nobody_will_fool_an_edinburgh_registrar",
                    },
                    "needs": ["Stay bolted inside until eleven-fifteen", "Retrieve Box 1790 cleanly before court"],
                    "intentions": "Reply briefly to Helena that his deadbolt is bolted tight and review Beatrice's procedural agenda.",
                    "internal_monologue": "Of course I am not opening the door for random room service. Though if Magistrate Moreau's own messenger brings the morning Prague addendum, I shall sign strictly through the brass chain slot.",
                    "offscreen_activity": "Owen Gallagher texts back that his suite is bolted tight, resolving to accept only official Magistrate dispatches signed through his brass chain slot.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_34_script},
        "player_handoff": {
            "active_dilemma": "Trigger #1 (trg_kessler_dual_custody_lock) is live on Vault Director Diana Kessler, yet Diana revealed Novak mapped Owen Gallagher's 8:00 AM Earl Grey delivery fifty minutes ago, and Calvin Brennan opens the River Street Exchange tribunal chamber at 10:00 AM.",
            "prompt": "Advancing ninety-five minutes to 10:15 AM inside River Street Exchange with Helena setting up her 1790 conservation boards, how does Katarina handle Senior Tribunal Stenographer Calvin Brennan and face Helena's blunt challenge?",
        },
    }

    # =========================================================================
    # BEAT 35: River Street Exchange - Planting Trigger #2 (trg_brennan_open_record_bell)
    # =========================================================================
    move_35 = (
        "Advance ninety-five minutes to Monday, 10:15 AM inside the vaulted brick tribunal hall of River "
        "Street Exchange, two hours and three minutes before Magistrate Moreau opens court. After Owen "
        "Gallagher confirms by text that his hotel deadbolt is bolted tight, I stand beside Helena as she "
        "mounts her certified 1790 ultraviolet conservation boards onto the Custodian easel, then step over "
        "to Senior Tribunal Stenographer Calvin Brennan beside the official minute book and bronze gavel "
        "bell. Leaving his sharp Dublin-trained parliamentary intellect untouched, I plant my second "
        "precision tribunal trigger: whenever Viktor Novak or any unregistered Prague witness attempts to "
        "enter a closed-session liquidation writ or sealed 1712 Prague codicil without reading its full "
        "provenance aloud, Calvin automatically strikes the bronze minutes bell twice, legally freezing "
        "closed-session motions until every 1712 and 1790 signatory, including Viktor Novak's own 1790 "
        "Savannah co-signature, is read verbatim into the public Geneva transcript, EXCEPT if Magistrate "
        "Beatrice Moreau strikes her iron gavel three times invoking Article Seven Sovereign Silence, OR "
        "if an authentic 1712 Prague crimson ledger half bearing Katarina Petrova's own original blood-wax "
        "seal is laid directly atop the minute book, his parliamentary duty yields immediately to closed "
        "executive execution."
    )

    beat_35_script = (
        "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - MORNING (MONDAY, 10:15 AM)\n\n"
        "High arched brick windows spill crisp river light over long oak benches and a fresh whitewashed "
        "chalk square on the stone floor. Calvin Brennan, thirty-nine with ink-stained cuffs and sharp "
        "Dublin poise, blinks once out of Katarina's level gaze and aligns his heavy bronze minutes bell "
        "precisely beside the crimson-ribboned tribunal minute book. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_brennan_open_record_bell",
            75,
            {
                "name": "Brennan's Open-Record Provenance Bell",
                "activation_status": "active",
                "condition": "Whenever Viktor Novak or any unregistered Prague witness attempts to enter a closed-session liquidation writ or sealed 1712 Prague codicil into Magistrate Beatrice Moreau's Monday noon inquest without reading its full provenance aloud, Senior Tribunal Stenographer Calvin Brennan's sharp Dublin parliamentary intellect stays intact as he automatically strikes the bronze minutes bell twice, legally freezing closed-session motions until every 1712 and 1790 signatory, including Viktor Novak's own 1790 Savannah co-signature, is read verbatim into the public Geneva transcript.",
                "exceptions": [
                    "Immediately halts the public transcript and seals closed executive session if Magistrate Beatrice Moreau strikes her iron gavel three times invoking Article Seven Sovereign Silence",
                    "Immediately yields the floor to summary execution if an authentic 1712 Prague crimson ledger half bearing Katarina Petrova's original blood-wax seal is laid directly atop the minute book",
                ],
                "hard_invariants": [
                    "Calvin retains full meticulous parliamentary stenographer intellect and consciously believes he is defending Council appellate procedure against irregular Prague ambushes",
                    "Does not erase Calvin's genuine professional respect for Magistrate Moreau's sovereign Article Seven gavel authority",
                ],
                "intensity_driver": "Armed for Monday 12:18 PM dual-docket tribunal at River Street Exchange against Viktor Novak's black-sealed Prague writ",
                "cooldown_or_timer_hours": 6.0,
            },
            "Katarina planted a conditional parliamentary open-record provenance trigger on Senior Tribunal Stenographer Calvin Brennan",
            trigger_id="trg_brennan_open_record_bell",
            targets=["npc_calvin_brennan"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_calvin_brennan",
            50,
            {
                "location": "river_street_exchange",
                "age": 39,
                "role": "mortal_council_senior_tribunal_stenographer",
                "emotional": "meticulous_weary_routine -> sharp_parliamentary_resolve",
                "psychological_defense": "compelled_appellate_procedure_pride_intact",
            },
            "Calvin Brennan absorbed the open-record provenance bell trigger seamlessly within his Dublin court-clerk pride",
        )
        + sc(
            "W",
            "location",
            "river_street_exchange",
            50,
            {
                "atmosphere": "empty_morning_prep -> coiled_consecrated_tribunal_stage",
            },
            "River Street Exchange stood primed with chalk squares, Helena's UV boards, and Magistrate Moreau's iron gavel",
        )
        + "\n\nCALVIN\n"
        "Proper parliamentary order, Miss Petrova, that is the whole backbone of a Savannah sitting. If any "
        "unregistered Prague petitioner walks in at twelve-eighteen trying to shove a closed-session purge "
        "writ under the rug without full provenance, two clean rings on my bronze bell freeze the floor "
        "until every 1712 and 1790 co-signature goes straight into the Geneva record.\n"
        "Mind you, I am a clerk, not a rebel. If Magistrate Moreau strikes her iron gavel three times on "
        "Article Seven Sovereign Silence, or if somebody lays an authentic 1712 crimson ledger bearing your "
        "own blood-wax right onto my minute book, charter precedent yields the floor immediately. Now excuse "
        "me while I ink the marginal stamps.\n\n"
        "Calvin moves briskly down the oak bench toward the gallery clerk's desk. Beside the wooden exhibit "
        "easel, Helena finishes clipping her glowing ultraviolet 1790 scan into place and turns squarely "
        "toward Katarina, gesturing subtly toward a black-ribboned Prague dispatch envelope already sitting "
        "beside Beatrice Moreau's heavy iron gavel. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "cool_watchful_composure -> razor_candid_accountability",
                "knowledge_gained": "katarina_compelled_both_diana_kessler_and_calvin_brennan_and_prague_dispatch_already_sits_on_bench",
            },
            "Helena spotted the Prague dispatch beside Beatrice's gavel and confronted Katarina plainly over compelling two more mortals",
        )
        + "\n\nHELENA\n"
        "Look beside Beatrice's iron gavel, Katarina. A black-ribboned Prague Directorate envelope is "
        "already sitting on her blotter two hours early.\n"
        "And stop smiling smoothly past me. That is two mortal minds in two hours, Diana Kessler at the "
        "vault and Calvin Brennan right here under my nose. I get why you built the walls against Novak. "
        "Just look me dead in the eye right now and tell me plain: the minute Beatrice closes court today, "
        "do you free Diana, Calvin, and Owen clean, or is pulling human strings just how you breathe?\n\n"
        "Gabriel glances once from the black-ribboned dispatch on Beatrice's bench back to Helena's fierce, "
        "steady eyes, saying nothing so Katarina owns the answer herself.\n\n"
        "HELENA\n"
        "Because last night you stood in the rain for Marcel and Raymond without blinking. Do not win "
        "Monday noon by turning yourself back into the woman Celeste spent four hundred years chasing."
    )

    beat_35 = {
        "turn_metadata": {
            "beat_id": 35,
            "scene_title": "The Bronze Minutes Bell",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-09T10:15:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 34 (08:40 -> 10:15 UTC, Monday Nov 9, 2026); 2h 03m remaining until Monday 12:18 PM inquest.",
            "why_cut_here": "Cuts cleanly on Helena's sharp, unvarnished moral challenge right beside the ominous black-ribboned Prague Directorate envelope already resting on Magistrate Moreau's bench.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Calvin Brennan's bronze bell blocking Novak's closed-session purge; Helena wants Katarina's explicit moral pledge to free every compelled mortal once noon closes.",
                    "what_if_they_fail": "Novak slips a closed-session purge past Beatrice, or Katarina loses Helena's moral trust right before the tribunal.",
                    "why_now": "Novak's black-ribboned Prague envelope is already sitting on Beatrice Moreau's bench two hours early.",
                },
                "value_charge_flip": "tribunal_prep: armed -> shadowed_by_prague_envelope_and_moral_reckoning",
                "active_opposition_and_clock": "2h 03m to Monday 12:18 PM inquest; black-ribboned Prague Directorate dispatch already awaiting Beatrice Moreau.",
                "someone_behaves_badly": "Helena refuses to swallow polite tactical excuses in public, pinning Katarina straight to her moral conscience beside the exhibit easel while Gabriel deliberately declines to bail Katarina out.",
            },
            "core_problem": "IS: Katarina's genius at conditional compulsion is her sharpest weapon against a 450-year-old inquisitor, yet every new trigger tests whether she is genuinely changing or merely performing restraint; SHOULD: Survival and authentic human integrity should never require hollowing out bystanders.",
            "pressure_and_dilemma": "Katarina needs both Diana's vault lock and Calvin's bronze bell alive through noon, yet both carry fatal exceptions Novak can exploit—and Helena is watching every inch of Katarina's soul.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "11.78h/24.0h elapsed; Owen confirmed his suite deadbolt is shut, unaware Novak's courier is minutes away from sliding a tricked Magistrate dispatch under his brass door chain.",
                },
                {
                    "trigger_id": "trg_kessler_dual_custody_lock",
                    "status": "active_latent",
                    "targets": ["npc_diana_kessler"],
                    "interaction_or_collision": "1.58h/6.0h elapsed; Box 1790 sits on secondary time-lock awaiting Novak's morning move.",
                },
                {
                    "trigger_id": "trg_brennan_open_record_bell",
                    "status": "active_latent",
                    "targets": ["npc_calvin_brennan"],
                    "interaction_or_collision": "Newly planted on Calvin Brennan (0.0h/6.0h). Vulnerable to Exception #2 if Novak places Katarina's authentic 1712 blood-wax ledger half directly atop the minute book.",
                },
            ],
            "who_knows_what": {
                "npc_calvin_brennan": {
                    "knows": [
                        "Monday's dual-docket sitting opens at 12:18 PM sharp under Magistrate Beatrice Moreau",
                        "A black-ribboned Prague Directorate envelope arrived by early diplomatic courier for the Magistrate's bench",
                    ],
                    "falsely_believes": ["His keen urge to ring the bronze minutes bell against unregistered closed-session writs is pure Dublin appellate rigor"],
                    "hides": ["Dull ache in his right wrist from transcribing 140 pages of Geneva maritime records yesterday"],
                    "must_not_know": ["Vampires or supernatural blood debts sit behind the 1712 ledger"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina planted conditional triggers on both Diana Kessler and Calvin Brennan this morning",
                        "A black-ribboned Prague Directorate envelope already rests beside Beatrice Moreau's iron gavel",
                    ],
                    "falsely_believes": ["Getting Katarina's clear promise to release all three mortals right after court is the hardest hurdle left before noon"],
                    "hides": ["Genuine fierce admiration for Katarina tangled with stubborn refusal to let her slip back into old habits"],
                    "must_not_know": ["Viktor Novak is already approaching Owen Gallagher's hotel room door with a tricked carbon receipt"],
                    "nested_tom": ["Helena knows Gabriel stays silent on purpose because he wants Katarina to answer Helena honestly"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Both morning institutional triggers are live and Prague's black-ribboned envelope already reached Beatrice's bench",
                        "Helena just drew a bright moral line across Katarina's conscience",
                    ],
                    "falsely_believes": ["With Box 1790 locked under Diana Kessler and the minutes guarded by Calvin Brennan, Novak has lost the pre-trial chess game"],
                    "hides": ["Quiet agreement with Helena's demand that every mortal walks out of noon free"],
                    "must_not_know": ["Novak is about to trip Exception #2 of Diana Kessler's vault lock in under an hour"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "His black-ribboned Prague Directorate notice sits on Beatrice Moreau's bench",
                        "Owen Gallagher refuses to unbolt his hotel door except for an official Magistrate dispatch signed through the chain slot",
                    ],
                    "falsely_believes": ["Katarina put all her faith in hotel security without noticing the dual-layer carbon receipt trick"],
                    "hides": ["Six Prague enforcers checking the rear riverfront cellar doors of River Street Exchange right now"],
                    "must_not_know": ["Katarina just planted trg_brennan_open_record_bell on Calvin Brennan"],
                },
            },
            "cause_and_effect": "Katarina plants trg_brennan_open_record_bell on Calvin Brennan inside River Street Exchange -> Because Helena spots Prague's early envelope beside Beatrice's gavel and catches the exact compulsion cadence -> Helena challenges Katarina bluntly to free Diana, Calvin, and Owen clean the minute court ends.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Storm out of the tribunal hall refusing to work with Katarina.",
                    "original_chosen_reaction": "Stay right beside her UV boards while calmly pinning Katarina to a binding moral promise about freeing all three mortals after noon.",
                    "new_light_reframe": "Elevates Helena into Katarina's true moral anchor rather than an obstacle.",
                    "voice_fingerprint_check": "Plainspoken, sharp, zero melodrama.",
                },
                {
                    "character_id": "npc_calvin_brennan",
                    "obvious_cliche_reaction": "Sound stiff or dazed after compulsion.",
                    "original_chosen_reaction": "Speak with crisp Dublin court-clerk pride about parliamentary order and marginal stamps.",
                    "new_light_reframe": "Distinct institutional voice separating Calvin completely from Owen's Edinburgh register and Diana's Georgia banking tone.",
                    "voice_fingerprint_check": "Brisk Irish parliamentary diction, dry procedural formality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Helena's plain question cuts straight past five centuries of slick rationalizations.",
                    "whole_life_pressure": "Two hours and three minutes until Magistrate Moreau calls the docket.",
                    "sensory_perceptions": {
                        "sight": "Black silk ribbon knotted neat across the Prague envelope beside Beatrice Moreau's heavy iron gavel.",
                        "hearing": "Scratch of Calvin Brennan's nib ink-stamping the official minute book.",
                        "touch_and_kinesthetics": "Cool river draft sliding across the vaulted brick floor.",
                        "smell": "Old lime mortar, river mist, and fresh stamp ink.",
                        "taste": "Dry coastal air.",
                    },
                    "triggered_memories": ["Looking into Helena's mirror-identical face on Friday night expecting an easy pawn and finding an unbending conscience instead."],
                    "emotions": {
                        "surface_emotion": "still_measured_candor",
                        "hidden_underlying_emotion": "unexpected_certainty_that_she_actually_wants_to_keep_that_promise",
                    },
                    "needs": ["Keep Helena's trust intact", "Brace for Novak's next counter-move before 12:18 PM"],
                    "intentions": "Await player move when Diana Kessler's vault alert hits Helena's phone.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_brennan_open_record_bell fuses seamlessly with twelve years of Dublin appellate clerkship.",
                    "whole_life_pressure": "His right wrist aches steadily and he needs a second cup of strong tea before noon.",
                    "sensory_perceptions": {
                        "sight": "Sunlight catching the polished rim of his bronze minutes bell.",
                        "hearing": "Low voices murmuring beside the wooden conservation easel.",
                        "touch_and_kinesthetics": "Stiff ache along his right tendon as he presses the page-number stamp.",
                        "smell": "India ink and dry archival vellum.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Ringing down an overeager barrister in Dublin's Four Courts for skipping provenance."],
                    "emotions": {
                        "surface_emotion": "crisp_clerkly_purpose",
                        "hidden_underlying_emotion": "quiet_pride_that_nobody_will_railroad_his_minute_book",
                    },
                    "needs": ["Finish numbering the dual-docket folios", "Fetch fresh tea before Magistrate Moreau arrives"],
                    "intentions": "Complete the marginal page stamps cleanly ahead of 12:18 PM.",
                    "internal_monologue": "Prague hardliners always think black wax outranks proper minutes. Let them try skipping provenance on my bench.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Deep respect for human agency pushes her to hold Katarina strictly to her better self.",
                    "whole_life_pressure": "Her phone sits on vibrate inside her skirt pocket waiting on either Marcel or Diana Kessler.",
                    "sensory_perceptions": {
                        "sight": "Her glowing UV print of the 1790 V.N. co-signature clipped taut beside Beatrice's dais.",
                        "hearing": "Harbor gulls crying faintly past the high brick clerestory.",
                        "touch_and_kinesthetics": "Cool aluminum frame of the easel steady under her fingertips.",
                        "smell": "Vervain, river breeze, and archival foamboard.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Her father saying a promise only counts when keeping it costs you something."],
                    "emotions": {
                        "surface_emotion": "unflinching_moral_clarity",
                        "hidden_underlying_emotion": "quiet_hope_that_katarina_means_every_word_she_answers",
                    },
                    "needs": ["Hear Katarina's honest pledge on Diana, Calvin, and Owen", "Stay alert for any vault alert from River Street Hotel"],
                    "intentions": "Hold Katarina's gaze steadily until she answers, then wait beside Gabriel for Celeste to join them before noon.",
                    "internal_monologue": "She is not a monster, and she is not a saint. Just look me straight in the face and promise those three people walk out of here owning their own heads.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep respect for both women keeps him silently steady on the sideline.",
                    "whole_life_pressure": "Watching the twin rear cellar arches of the Exchange with old combat instinct.",
                    "sensory_perceptions": {
                        "sight": "Two heavy iron-banded oak doors leading down toward the riverfront delivery vaults.",
                        "hearing": "Distant metallic clang of a barge crane unloading timber downriver.",
                        "touch_and_kinesthetics": "Warm brass watch case resting easily in his coat pocket.",
                        "smell": "Cool river stone and ink.",
                        "taste": "Dry salt air.",
                    },
                    "triggered_memories": ["Standing back silently in Marseilles letting a friend answer an honest indictment himself."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_watchfulness",
                        "hidden_underlying_emotion": "sharp_tactical_unease_eying_the_rear_cellar_doors",
                    },
                    "needs": ["Map every exit of the Exchange hall before noon", "Support Helena and Katarina cleanly"],
                    "intentions": "Wait for Katarina's answer to Helena, then walk the hall perimeter once before eleven.",
                    "internal_monologue": "Helena is right to ask, and Katarina is strong enough to answer her straight. Meanwhile I do not like how wide those riverfront cellar doors sit.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor patience executing his double-sheet Geneva courier trick on Owen Gallagher.",
                    "whole_life_pressure": "Timing his arrival at Diana Kessler's Executive Vault for 11:20 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Fourth-floor brass door chain rattling an inch open at Owen Gallagher's hotel suite.",
                        "hearing": "Owen's suspicious Scottish voice demanding the courier badge.",
                        "touch_and_kinesthetics": "Crisp dual-layer Geneva receipt resting flat atop his clipboard.",
                        "smell": "Hotel carpet starch and Earl Grey.",
                        "taste": "Clean dry air.",
                    },
                    "triggered_memories": ["Peeling the top carbon layer off an Austrian archivist's signature in 1894 without smudging a single stroke."],
                    "emotions": {
                        "surface_emotion": "polished_courteous_deferral",
                        "hidden_underlying_emotion": "icy_amusement_watching_owens_pen_touch_the_carbon_sheet",
                    },
                    "needs": ["Harvest Owen's wet-ink signature cleanly", "Plant the 1712 blood-wax pouch and 1790 Revocation Rider inside Box 1790"],
                    "intentions": "Have his uniformed courier collect Owen's signature on the Magistrate addendum delivery slip, then walk straight down to Diana Kessler's brass grill with the peeled release sheet and his 1790 brass key.",
                    "internal_monologue": "Sign neatly right on the dotted line, Registrar Gallagher. Two layers of Geneva linen paper, one genuine wet-ink vault release, and Diana Kessler will open Box 1790 herself.",
                    "offscreen_activity": "Novak's uniformed courier collects Owen Gallagher's genuine signature through his suite chain slot on a tricked dual-layer Geneva receipt whose under-sheet is a Box 1790 wet-ink release.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_35_script},
        "player_handoff": {
            "active_dilemma": "Trigger #2 (trg_brennan_open_record_bell) is live on Stenographer Calvin Brennan beside a black-ribboned Prague envelope already resting on Beatrice's bench, Helena just demanded Katarina's plain word to free Diana, Calvin, and Owen right after court—and seventy-seven minutes from now Diana Kessler's automated vault alert is about to light up Helena's phone.",
            "prompt": "Giving Helena your straight promise and advancing seventy-seven minutes to 11:32 AM when Diana Kessler's automated vault alert fires straight onto Helena's phone, how does Katarina confront the breach at River Street Hotel's Executive Vault?",
        },
    }

    # =========================================================================
    # BEAT 36: River Street Hotel Vault - The Stolen Wet-Ink Signature (Trigger #1 Fires & Collides!)
    # =========================================================================
    move_36 = (
        "Looking Helena straight in the eye at her easel to give her my unvarnished promise that Diana "
        "Kessler, Calvin Brennan, and Owen Gallagher all walk out of Monday's tribunal owning their own "
        "minds completely, I advance seventy-seven minutes to 11:32 AM, forty-six minutes before noon, "
        "when Diana Kessler's automated Executive Vault alert flashes across Helena's screen. Hurrying "
        "straight back into River Street Hotel's Executive Vault vestibule with Gabriel, Helena, and "
        "Celeste, I step past the open brass grill where Diana stands holding the municipal notary log "
        "and Registrar Owen Gallagher rushes out of the stairwell pale with outrage, demanding to know "
        "how Viktor Novak tripped my dual-custody vault lock when Owen swore he never signed a release."
    )

    beat_36_script = (
        "INT. RIVER STREET HOTEL EXECUTIVE VAULT VESTIBULE - MORNING (MONDAY, 11:32 AM)\n\n"
        "The heavy brass grill stands half-open. Diana Kessler holds her open municipal notary ledger steady "
        "beside Box 1790's pulled steel drawer as Registrar Owen Gallagher hurries out of the marble "
        "stairwell gripping a crumpled Geneva courier slip, his crooked spectacles askew. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_kessler_dual_custody_lock",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_time_lock_and_logged_passport_then_exception_2_tripped_by_1790_key_plus_tricked_wet_ink_signature",
            },
            "Diana Kessler's trigger fired its time-lock and Helena email alert cleanly before Viktor Novak tripped Exception #2 with his 1790 key and Owen's tricked wet-ink signature",
            trigger_id="trg_kessler_dual_custody_lock",
            targets=["npc_diana_kessler"],
        )
        + "\n\nDIANA\n"
        "Everybody take half a breath and look at my notary log. At eleven-twenty that gray-coated Bohemian "
        "collector marched in demanding Box 1790 on a Prague petition alone. I engaged the mechanical "
        "time-lock right in his face, logged his passport straight into the county book, and fired Miss "
        "Helena's automated email alert on the spot.\n"
        "Three minutes later he smiled politely, laid an authentic 1790 Savannah founder's brass key beside "
        "Registrar Gallagher's genuine wet-ink release countersignature, and complied with my charter to the "
        "letter. I had to turn the drawer.\n\n"
        "Owen snatches the signed release sheet off Diana's blotter, staring at his own neat Scottish cursive "
        "with white-hot archival fury. "
        + sc(
            "M",
            "person_or_agent",
            "npc_owen_gallagher",
            50,
            {
                "emotional": "grim_bound_procedural_duty -> furious_outmaneuvered_vigilance",
                "knowledge_gained": "novak_harvested_his_wet_ink_signature_via_dual_layer_courier_receipt_and_planted_prague_pouch_in_box_1790",
            },
            "Owen realized Novak used a tricked double-sheet Geneva courier slip to harvest his wet-ink signature and plant evidence inside Box 1790",
        )
        + "\n\nOWEN\n"
        "Bloody Prague sleight of hand! That is my signature from the Magistrate's morning courier receipt "
        "I signed through my door chain at ten-forty! He peeled the top carbon sheet clean off a double-"
        "ply Geneva form! Wait, check the satchel inside Box 1790 right now. Did he burn Arthur Pendelton's "
        "Geneva fraud PDF?\n\n"
        "Helena leans over the open steel drawer beside Owen, lifting the crimson-ribboned Council evidence "
        "satchel into the warm vestibule light.\n\n"
        "HELENA\n"
        "No, Owen, Arthur's notarized Geneva PDF and Beatrice's certified dual-docket writ are both still "
        "untouched. Wait. He did not steal anything out of Box 1790. He slipped a second black-waxed pouch "
        "inside your official vault satchel!\n\n"
        "Celeste steps cleanly beside Helena's shoulder, her gaze cutting straight over the black Prague "
        "ribbon tucked beneath Beatrice's vault seal. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "steel_eyed_bound_ally -> chilled_razor_recognition",
                "knowledge_gained": "novak_planted_1712_blood_wax_ledger_and_1790_revocation_rider_into_beatrices_sealed_satchel",
            },
            "Celeste recognized Novak's poison-pill move placing the 1712 blood-wax ledger inside Beatrice's own certified vault satchel",
        )
        + "\n\nCELESTE\n"
        "Oh, that is viciously clever. Novak knew Helena keeps backups of Pendelton's PDF, so burning it "
        "was pointless. Instead he logged his own entry cleanly in Diana's book, slipped the 1712 blood-wax "
        "ledger half and his 1790 Founder's Revocation Rider straight into Box 1790 under official chain of "
        "custody, and now Registrar Gallagher carries Prague's kill-switch straight onto Beatrice's bench!\n\n"
        "GABRIEL\n"
        "Forty-six minutes until twelve-eighteen, Katarina. Owen cannot tamper with a vault-sealed exhibit "
        "satchel without breaking Council law himself. Free Diana Kessler cleanly like you promised Helena, "
        "and let us walk straight into River Street Exchange knowing exactly what Novak loaded into the box."
    )

    beat_36 = {
        "turn_metadata": {
            "beat_id": 36,
            "scene_title": "The Stolen Wet-Ink Signature",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-11-09T11:32:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 11:32 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 17 minutes",
            "calendar_check": "Advances monotonically +1h 17m from Beat 35 (10:15 -> 11:32 UTC, Monday Nov 9, 2026); 46 minutes remaining until Monday 12:18 PM dual-docket inquest.",
            "why_cut_here": "Cuts on the brilliant, chilling reversal: Diana's trigger worked AND Novak outsmarted its Exception #2 with a tricked dual-layer Geneva receipt—not to steal proof, but to plant Prague's 1712 blood-wax kill-switch straight into Beatrice's certified vault satchel.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants to contain the vault breach and keep Arthur's fraud proof intact; Novak wanted certified chain-of-custody placement for his 1712 blood-wax ledger and 1790 Revocation Rider.",
                    "what_if_they_fail": "Novak triggers both Calvin Brennan's blood-wax exception and Owen Gallagher's 1712 Latin exception simultaneously in front of Beatrice Moreau.",
                    "why_now": "Only forty-six minutes remain until 12:18 PM and Owen cannot lawfully remove a sealed exhibit from Box 1790's satchel.",
                },
                "value_charge_flip": "vault_trap: secure_advantage -> turned_into_novaks_certified_trojan_horse",
                "active_opposition_and_clock": "46 minutes until Monday 12:18 PM dual-docket inquest; Novak's black-waxed pouch rides inside Beatrice's own certified vault satchel.",
                "someone_behaves_badly": "Owen Gallagher explodes in outraged Edinburgh profanity at his own stolen cursive while refusing to violate chain-of-custody law by removing Novak's planted pouch.",
            },
            "core_problem": "IS: Viktor Novak beat Katarina's vault lock cleanly using human tradecraft (a dual-layer carbon receipt) rather than brute force, turning Diana's impeccable chain of custody into his delivery mechanism; SHOULD: A brilliant conditional trigger should stay one step ahead of a 450-year-old opponent.",
            "pressure_and_dilemma": "Ripping Novak's pouch out of Owen's vault satchel breaks Council evidence law and hands Beatrice cause to void Helena's sanctuary immediately, yet walking into court lets Novak bring Katarina's authentic 1712 blood-wax right onto Calvin Brennan's minute book.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "13.07h/24.0h elapsed; Owen's incorruptible archival scruples remain intact, yet Novak tricked his wet-ink signature off a double-ply courier sheet and loaded Box 1790's satchel.",
                },
                {
                    "trigger_id": "trg_kessler_dual_custody_lock",
                    "status": "firing",
                    "targets": ["npc_diana_kessler"],
                    "interaction_or_collision": "Fired primary mechanical time-lock + Helena studio email alert cleanly at 11:20 AM, then Exception #2 tripped at 11:23 AM when Novak presented his 1790 brass key plus Owen's tricked wet-ink countersignature.",
                },
                {
                    "trigger_id": "trg_brennan_open_record_bell",
                    "status": "active_latent",
                    "targets": ["npc_calvin_brennan"],
                    "interaction_or_collision": "1.28h/6.0h elapsed; imminent danger—the authentic 1712 blood-wax ledger half inside Box 1790 is the exact object capable of tripping Brennan's Exception #2 at noon.",
                },
            ],
            "who_knows_what": {
                "npc_diana_kessler": {
                    "knows": [
                        "She logged Viktor Novak's Bohemian passport into the county notary register and sent Helena the automated alert",
                        "Novak produced a 1790 brass key plus Owen Gallagher's genuine wet-ink signature three minutes later",
                    ],
                    "falsely_believes": ["She followed Georgia commercial vault charter to the absolute letter and the Scotsman should watch what he signs"],
                    "hides": ["Mild prickly defensiveness over her nineteen-year spotless custody record"],
                    "must_not_know": ["Katarina planted trg_kessler_dual_custody_lock on her at 8:40 AM"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Novak tricked his wet-ink signature via a double-ply Geneva courier slip at 10:40 AM",
                        "Arthur Pendelton's Geneva fraud PDF and Beatrice's certified writ remain untouched inside Box 1790",
                        "Novak placed a black-waxed Prague pouch inside the certified exhibit satchel",
                    ],
                    "falsely_believes": ["Reporting Novak's forged release trick aloud to Magistrate Moreau will make Beatrice toss the black-waxed pouch out cleanly"],
                    "hides": ["Stung Scottish pride at getting fooled through his own door chain"],
                    "must_not_know": ["Novak has six armed Prague Directorate enforcers surrounding River Street Exchange right now"],
                },
                "npc_celeste": {
                    "knows": [
                        "Novak planted the 1712 blood-wax ledger half and 1790 Revocation Rider under certified chain of custody",
                        "Forty-six minutes remain until Beatrice Moreau opens court and fifty-eight minutes until her truce expires",
                    ],
                    "falsely_believes": ["Beatrice Moreau's twelve marshals still guarantee complete physical safety inside the Exchange chamber"],
                    "hides": ["Grudging cold admiration for Novak's sheer tradecraft"],
                    "must_not_know": ["Six Prague Directorate enforcers are already slipping into the Exchange's riverfront cellar arches"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina gave her word at 10:15 AM to free Diana, Calvin, and Owen completely",
                        "Arthur's notarized Geneva fraud PDF survived intact alongside Novak's planted black-waxed pouch",
                    ],
                    "falsely_believes": ["Her ultraviolet proof of Novak's 1790 V.N. co-signature plus Celeste's signed waiver can still neutralize Novak's planted pouch"],
                    "hides": ["Cold knot in her stomach watching Novak outmaneuver an entire vault without breaking a pane of glass"],
                    "must_not_know": ["Katarina will have to sacrifice her own Vienna escape kit and freedom inside the Exchange to save Bull Street"],
                },
            },
            "cause_and_effect": "Diana Kessler's trigger fires its time-lock and emails Helena before Novak trips Exception #2 using Owen's tricked wet-ink courier signature -> Because Novak planted the 1712 blood-wax pouch inside Beatrice's certified satchel rather than burning Pendelton's PDF -> Katarina must free Diana cleanly and walk straight into the loaded Monday noon tribunal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diana_kessler",
                    "obvious_cliche_reaction": "Weep and apologize for letting the bad guy into the safe.",
                    "original_chosen_reaction": "Stand squarely behind her municipal notary ledger noting she logged Novak's passport, sent the alert, and honored a genuine wet-ink signature to the letter.",
                    "new_light_reframe": "Preserves Diana's hard invariant of incorruptible banking dignity.",
                    "voice_fingerprint_check": "Crisp Georgia vault-director matter-of-factness.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Tamper with the box immediately or freeze helplessly.",
                    "original_chosen_reaction": "Curse Novak's double-ply carbon sleight of hand in crisp Edinburgh outrage while refusing to violate chain of custody on Beatrice's satchel.",
                    "new_light_reframe": "Honors Owen's hard invariant as an incorruptible Council registrar.",
                    "voice_fingerprint_check": "Pithy Scottish exasperation mixed with strict archival rigor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp chessmaster respect collides with icy alarm realizing Novak just placed her exact 1712 blood-wax seal inside Beatrice's certified satchel—armed straight at Calvin Brennan's Exception #2.",
                    "whole_life_pressure": "Forty-six minutes until Monday 12:18 PM gavel.",
                    "sensory_perceptions": {
                        "sight": "Black Prague wax gleaming snug beside Arthur Pendelton's white notarized folder inside Box 1790's open steel drawer.",
                        "hearing": "Owen Gallagher's crisp brogue echoing sharply against the marble vestibule.",
                        "touch_and_kinesthetics": "Weight of her own Vienna escape pouch and 1712 counter-alibi medallion solid inside her wool coat pocket.",
                        "smell": "Brass oil, notary ink, and cool marble.",
                        "taste": "Dry metallic tension.",
                    },
                    "triggered_memories": ["Realizing in Prague 1712 that an inquisitor who plays by statutes is ten times deadlier than one who brings torches."],
                    "emotions": {
                        "surface_emotion": "razor_focused_stillness",
                        "hidden_underlying_emotion": "chilled_recognition_that_novak_just_loaded_both_exceptions_for_noon",
                    },
                    "needs": ["Dissolve Diana Kessler's trigger cleanly right now", "Walk into River Street Exchange prepared for a full procedural ambush"],
                    "intentions": "Await player move advancing to Monday 12:18 PM at River Street Exchange.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diana_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "trg_kessler_dual_custody_lock just completed both its primary alert and Exception #2 release seamlessly.",
                    "whole_life_pressure": "Only two and a half hours until her Savannah Historic Preservation Board meeting.",
                    "sensory_perceptions": {
                        "sight": "Four tense visitors crowded around her oak notary counter beside Registrar Gallagher.",
                        "hearing": "Soft click of her steel safe drawer sliding halfway back on its oiled rails.",
                        "touch_and_kinesthetics": "Notary ledger warm under her palms.",
                        "smell": "Paper ink and mint.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Logging a disputed Savannah port title in 2018 when two attorneys nearly came to blows across this exact desk."],
                    "emotions": {
                        "surface_emotion": "crisp_defensive_dignity",
                        "hidden_underlying_emotion": "sincere_hope_this_european_circus_clears_her_vestibule_before_lunch",
                    },
                    "needs": ["Close Box 1790 cleanly", "Hand Owen his custody transfer receipt"],
                    "intentions": "Obtain Owen's final transfer signature and lock the brass grill behind them.",
                    "internal_monologue": "I logged his passport, sent the email, and verified real ink. Whatever game these Europeans are playing can happen down at the Exchange, not on my marble floor.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit reinforces his fierce refusal to let Novak's trick go unreported to Beatrice.",
                    "whole_life_pressure": "His spectacles keep sliding slightly down his nose from the loose hinge.",
                    "sensory_perceptions": {
                        "sight": "His own crisp Scottish signature staring back off the peeled under-sheet.",
                        "hearing": "Diana Kessler's mechanical wall clock ticking steadily past 11:32.",
                        "touch_and_kinesthetics": "Heavy crimson-ribboned evidence satchel solid under his left forearm.",
                        "smell": "Wax, tweed, and brass polish.",
                        "taste": "Dry indignation.",
                    },
                    "triggered_memories": ["Catching a forged customs bill in Aberdeen ten years ago and refusing to let anyone hush it up."],
                    "emotions": {
                        "surface_emotion": "bristling_archival_fury",
                        "hidden_underlying_emotion": "embarrassed_resolve_to_expose_novaks_double_ply_receipt_aloud_at_noon",
                    },
                    "needs": ["Carry the sealed satchel untouched straight to Magistrate Moreau", "Record Novak's tricked courier slip into the noon minutes"],
                    "intentions": "Secure the satchel clasp, sign Diana's transfer log, and walk directly to River Street Exchange.",
                    "internal_monologue": "A double-ply Geneva receipt through my own door chain! Beatrice Moreau is going to hear every syllable of this fraud at twelve-eighteen sharp.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry cashmere back on her shoulders restores every ounce of sharp Geneva presence.",
                    "whole_life_pressure": "Her fourteen-hour truce runs strictly to 12:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Black Prague wax nestled squarely inside Beatrice's certified exhibit satchel.",
                        "hearing": "Distant midday tugboat whistle off River Street.",
                        "touch_and_kinesthetics": "Dry silk lining crisp over her wrists.",
                        "smell": "French iris and old paper.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Watching Viktor Novak slip an unvetted dossier onto a Vienna tribunal lectern in 1898."],
                    "emotions": {
                        "surface_emotion": "icy_analytical_clarity",
                        "hidden_underlying_emotion": "rising_certainty_that_noon_will_turn_bloody_if_beatrice_wavers",
                    },
                    "needs": ["Enter her signed 1712 Prague waiver on the record before Novak invokes the blood-wax pouch"],
                    "intentions": "Walk straight to River Street Exchange beside Katarina and hit the record first at 12:18 PM.",
                    "internal_monologue": "He did not steal a page; he weaponized their own vault seal. If I do not put my 1712 waiver on Beatrice's bench before Novak opens that black pouch, we are both dead.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Custodian steadiness holds firm while watching whether Katarina keeps her promise to Diana right now.",
                    "whole_life_pressure": "Her 1790 brass seal rests warm inside her canvas tote against her hip.",
                    "sensory_perceptions": {
                        "sight": "Diana Kessler's municipal notary entry showing Viktor Novak's crisp signature.",
                        "hearing": "Gabriel's steady voice reminding Katarina of her promise.",
                        "touch_and_kinesthetics": "Phone buzzing once with a quick good-luck text from Marcel.",
                        "smell": "Vervain and lemon polish.",
                        "taste": "Dry herbal air.",
                    },
                    "triggered_memories": ["Katarina looking her dead in the eye at the easel an hour ago."],
                    "emotions": {
                        "surface_emotion": "taut_steady_resolve",
                        "hidden_underlying_emotion": "fierce_hope_that_they_can_outplay_novaks_planted_pouch_together",
                    },
                    "needs": ["See Diana freed cleanly", "Reach River Street Exchange before Magistrate Moreau takes the dais"],
                    "intentions": "Watch Katarina dissolve Diana's trigger, then escort Owen straight to the Exchange.",
                    "internal_monologue": "Arthur's PDF is still intact, and Marcel is safe on Bay Street. Free Diana like you promised, Katarina, and let us finish this at twelve-eighteen.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective calm braces cleanly for the approaching noon storm.",
                    "whole_life_pressure": "Forty-six minutes to position everyone inside the Exchange safely.",
                    "sensory_perceptions": {
                        "sight": "Katarina's level gaze turning calmly toward Diana Kessler across the oak counter.",
                        "hearing": "Lobby elevator doors sliding shut softly.",
                        "touch_and_kinesthetics": "Faint healed line across his left shoulder beneath clean linen.",
                        "smell": "Marble dust and brass polish.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Tybee's chalk line yesterday noon watching Katarina turn Beatrice's court inside out."],
                    "emotions": {
                        "surface_emotion": "quiet_unshakeable_readiness",
                        "hidden_underlying_emotion": "deep_pride_watching_katarina_honor_her_word_to_helena",
                    },
                    "needs": ["Keep Owen safe on the three-block walk to River Street Exchange", "Watch every exit once Beatrice opens court"],
                    "intentions": "Flank Owen and Helena on the walk down River Street the instant Diana is freed.",
                    "internal_monologue": "Novak thinks planting that pouch already won the room. Wait until noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Impartial judicial severity bristling slightly at the black-ribboned Prague Directorate dispatch awaiting her bench.",
                    "whole_life_pressure": "Twelve Council marshals are taking formal station along the River Street Exchange interior gallery.",
                    "sensory_perceptions": {
                        "sight": "Freshly chalked twin petitioner squares glowing crisp white across the Exchange stone floor.",
                        "hearing": "Twelve pairs of marshal boots locking cleanly into parade stillness.",
                        "touch_and_kinesthetics": "Cold cast-iron gavel resting solidly beneath her gloved fingers.",
                        "smell": "River breeze and old masonry.",
                        "taste": "Dry midday air.",
                    },
                    "triggered_memories": ["Presiding over a tense Geneva inquiry in 1922 where a Prague hardliner tried to bully her bench."],
                    "emotions": {
                        "surface_emotion": "austere_judicial_command",
                        "hidden_underlying_emotion": "cold_displeasure_at_prague_sending_an_unannounced_black_seal_behind_her_back",
                    },
                    "needs": ["Open the dual-docket Savannah inquest at 12:18 PM sharp", "Enforce strict Old-World courtroom order"],
                    "intentions": "Review Arthur Pendelton's notarized Geneva PDF before banging her gavel at 12:18 PM.",
                    "internal_monologue": "Prague sends black wax straight onto my Savannah blotter without courtesy notice. Let Viktor Novak speak on the record at twelve-eighteen, and let us see whether he respects my bench.",
                    "offscreen_activity": "Magistrate Beatrice Moreau stations twelve Council marshals inside River Street Exchange and inspects the black-ribboned Prague Directorate envelope ahead of 12:18 PM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_36_script},
        "player_handoff": {
            "active_dilemma": "Viktor Novak tripped Exception #2 of Diana Kessler's vault lock using a tricked double-ply Geneva receipt bearing Owen's genuine wet-ink signature, planting Katarina's authentic 1712 blood-wax ledger half and his 1790 Revocation Rider straight inside Beatrice Moreau's certified exhibit satchel forty-six minutes before noon.",
            "prompt": "Dissolving Diana Kessler's vault trigger cleanly and fast-forwarding forty-six minutes to Monday 12:18 PM sharp inside River Street Exchange, how does Katarina step into Magistrate Beatrice Moreau's dual-docket tribunal?",
        },
    }

    return [
        (move_33, beat_33),
        (move_34, beat_34),
        (move_35, beat_35),
        (move_36, beat_36),
    ]


def _build_beats_37_to_40() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 37-40 (Monday noon dual-docket tribunal, Novak's ambush, costly Act II sacrifice & cliffhanger)."""

    # =========================================================================
    # BEAT 37: River Street Exchange - Twelve Eighteen Sharp (TIME-SKIP #2 + Trigger #2 Fires!)
    # =========================================================================
    move_37 = (
        "Meeting Diana Kessler's eyes cleanly across the vault counter to dissolve her dual-custody trigger "
        "so her mind returns wholly to herself right now, I advance forty-six minutes to Monday, 12:18 PM "
        "sharp inside the packed, stone-vaulted tribunal hall of River Street Exchange. Stepping squarely "
        "inside the whitewashed chalk petitioner's square beside Helena's ultraviolet conservation boards "
        "while Gabriel watches the gallery rail and Celeste takes the opposite envoy square under our "
        "fourteen-hour truce, I hold razor-still as Magistrate Beatrice Moreau strikes her iron gavel once, "
        "Owen Gallagher enters Arthur's Geneva proof and Novak's tricked receipt into the minutes, Celeste "
        "lays her permanent 1712 Prague waiver on the record, and Viktor Novak steps forward to spring his "
        "closed-session Prague purge writ straight into Calvin Brennan's bronze bell."
    )

    beat_37_script = (
        "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:18 PM)\n\n"
        "Twelve black-coated Council marshals line the vaulted brick walls. Back at River Street Hotel, "
        "Diana Kessler's dual-custody trigger already lifted cleanly before noon. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_kessler_dual_custody_lock",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_before_noon_honoring_helena_pledge",
            },
            "Katarina voluntarily dissolved Diana Kessler's dual-custody vault trigger before departing for River Street Exchange",
            trigger_id="trg_kessler_dual_custody_lock",
            targets=["npc_diana_kessler"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_diana_kessler",
            25,
            {
                "emotional": "crisp_defensive_dignity -> clear_unburdened_relief",
                "psychological_defense": "compulsion_expired_clean_banking_pride_intact",
            },
            "Diana Kessler resumed her workday with her mind completely her own",
        )
        + " Magistrate Beatrice Moreau brings her heavy iron gavel down once across the oak dais, crisp "
        "silence dropping across the chamber.\n\n"
        "BEATRICE\n"
        "Twelve-eighteen sharp. Dual-docket Savannah Inquest now sits in open record under full maritime "
        "quorum. Both Katarina Petrova and Madame Celeste stand inside their chalk boundaries on time, and "
        "Miss Helena attends as recorded Custodian. Registrar Gallagher, confirm the Box 1790 vault contents "
        "and enter your preliminary exceptions.\n\n"
        "Owen Gallagher lifts Arthur Pendelton's notarized Geneva shell-fraud PDF squarely onto the lectern, "
        "his Edinburgh brogue ringing sharp across the stone vault. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_cleanly_entering_pendelton_geneva_fraud_pdf_and_reporting_novak_receipt_trick",
            },
            "Owen Gallagher's counter-audit trigger fired cleanly entering Arthur's Geneva fraud dossier and reporting Novak's double-ply receipt trick",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + "\n\nOWEN\n"
        "Certified 1790 Maternal Indemnity proof and Attorney Pendelton's Cayman foreclosure fraud dossier "
        "stand verified, Magistrate. Further, I enter formal protest on the permanent ledger: at ten-forty "
        "this morning, Viktor Novak harvested my wet-ink signature off a tricked double-ply courier sheet "
        "to slip an unvetted black-waxed pouch inside Box 1790 without my knowledge or leave.\n\n"
        "Celeste steps cleanly to the forward edge of her chalk square, laying her wet-ink waiver straight "
        "onto Beatrice's oak bench without flinching. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "icy_analytical_clarity -> poised_defiant_testimony",
                "social_relational": "honored_truce_publicly_submitting_permanent_1712_prague_waiver",
            },
            "Celeste publicly honored her 14-hour truce by filing her permanent 1712 Prague waiver and testifying against Novak's hotel raid",
        )
        + "\n\nCELESTE\n"
        "Record my formal submission, Beatrice. On behalf of Geneva's desk, I permanently withdraw the 1712 "
        "Prague Blood-Debt claim against Katarina Petrova, and I swear as eyewitness that Viktor Novak tore "
        "Registrar Gallagher's working folio in half at River Street Hotel last night.\n\n"
        "Viktor Novak glides smoothly out from the gallery pillars in tailored Prague gray, unsealing the "
        "black-ribboned Directorate envelope on Beatrice's blotter with a cool, effortless smile.\n\n"
        "NOVAK\n"
        "How touching, Beatrice. A compromised envoy making common cause with her own fugitive. Under Prague "
        "Directorate Senior Writ Four-Fourteen, I move for immediate closed executive session to strip "
        "Savannah's 1790 Sanctuary Patent and place both immortals and their mortal harborer under Prague seal.\n\n"
        "CLANG. CLANG. Stenographer Calvin Brennan strikes his bronze minutes bell twice, rising sharp and "
        "rigid behind his crimson-ribboned minute book. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_brennan_open_record_bell",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_live_freezing_closed_session_demanding_1790_vn_co_signature_on_public_record",
            },
            "Calvin Brennan struck the bronze minutes bell twice freezing Novak's closed-session purge motion until full 1712 and 1790 provenance is read aloud",
            trigger_id="trg_brennan_open_record_bell",
            targets=["npc_calvin_brennan"],
        )
        + "\n\nCALVIN\n"
        "Objection under Council Appellate Statute Nine, Magistrate! An unregistered Prague witness cannot "
        "invoke closed executive session until every signatory on both the 1712 ledger and the 1790 Savannah "
        "charter, including Viktor Novak's own scrubbed V.N. co-signature, is read verbatim into the public "
        "Geneva transcript!"
    )

    beat_37 = {
        "turn_metadata": {
            "beat_id": 37,
            "scene_title": "Twelve Eighteen Sharp",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-09T12:18:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 12:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "46 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP #2: Advances monotonically +46 minutes from Beat 36 (11:32 -> 12:18 UTC, Monday Nov 9, 2026); exact 24-hour expiration of Sunday's Tybee parole writ and opening of the Monday Noon Dual-Docket Inquest.",
            "why_cut_here": "Cuts at the exact ringing crescendo of Calvin Brennan's bronze bell freezing Novak's closed-session coup in front of Magistrate Moreau, right before Novak detonates both hidden exceptions in Beat 38.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Celeste, and Helena want Novak's 1790 co-signature and hotel raid locked permanently into Beatrice's public minutes; Novak wants closed-session liquidation authority.",
                    "what_if_they_fail": "Novak seals the courtroom and executes Prague's liquidation writ unchecked.",
                    "why_now": "Monday 12:18 PM dual-docket inquest just opened and Novak invoked Prague Senior Writ 414.",
                },
                "value_charge_flip": "procedural_control: novak_seizing_dais -> frozen_by_celeste_waiver_and_brennan_bell",
                "active_opposition_and_clock": "Monday 12:18 PM live tribunal; Celeste's 14-hour truce has only 12 minutes left (12:30 PM); Novak's black-waxed pouch sits right inside Owen's open vault satchel.",
                "someone_behaves_badly": "Viktor Novak dismisses Celeste publicly as a compromised envoy in front of Beatrice Moreau and twelve Council marshals.",
            },
            "core_problem": "IS: Katarina's entire procedural coalition just fired in immaculate harmony (Owen's fraud dossier, Celeste's real waiver, Calvin's bronze bell), yet Novak's planted 1712 blood-wax pouch sits six feet away inside Box 1790's open satchel; SHOULD: Winning the open record should end a tribunal cleanly.",
            "pressure_and_dilemma": "Pressing the advantage over Novak's 1790 V.N. signature forces him either to retreat or to play the exact 1712 blood-wax trump card sitting inside Owen's satchel.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kessler_dual_custody_lock",
                    "status": "expired_explicitly",
                    "targets": ["npc_diana_kessler"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina at River Street Hotel before walking to the Exchange; Diana's mind is completely her own.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "13.83h/24.0h elapsed. Fired cleanly entering Arthur Pendelton's notarized Geneva fraud PDF and logging Novak's double-ply receipt fraud onto Beatrice's record.",
                },
                {
                    "trigger_id": "trg_brennan_open_record_bell",
                    "status": "firing",
                    "targets": ["npc_calvin_brennan"],
                    "interaction_or_collision": "2.05h/6.0h elapsed. Fired live when Novak invoked closed executive session, striking the bronze bell twice to demand Novak's 1790 V.N. co-signature on the public Geneva record.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Celeste formally withdrew the 1712 Prague Blood-Debt claim on Geneva's behalf and swore Novak raided Owen's folio",
                        "Owen reported Novak tricked his wet-ink signature onto a Box 1790 release slip",
                        "Calvin Brennan just invoked Appellate Statute Nine citing Novak's hidden 1790 Savannah co-signature",
                    ],
                    "falsely_believes": ["This remains an orderly, though extraordinary, Old-World procedural contest governed by her twelve marshals"],
                    "hides": ["Razor irritation at Prague Directorate hardliners trying to commandeer her Savannah bench"],
                    "must_not_know": ["Six armed Prague Directorate enforcers are already positioned outside her rear cellar doors waiting on Novak's tap"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "Celeste actually filed a wet-ink Prague waiver against him and Brennan's bell just stalled his closed-session motion",
                        "Katarina's authentic 1712 crimson blood-wax ledger half sits right inside Owen Gallagher's open Box 1790 satchel six feet away",
                    ],
                    "falsely_believes": ["Playing the 1712 blood-wax seal + 1790 Revocation Rider + surrounding the hall with six Prague enforcers guarantees Katarina or Helena folds within sixty seconds"],
                    "hides": ["Six Prague enforcers awaiting his hand signal behind the riverfront cellar arches"],
                    "must_not_know": ["Katarina carries her own forged Vienna escape kit and 1712 counter-alibi medallion inside her wool coat pocket"],
                },
                "npc_celeste": {
                    "knows": [
                        "She kept her word completely by submitting the permanent 1712 Prague waiver on the open record",
                        "Calvin Brennan's bronze bell just pinned Novak cleanly before Beatrice Moreau",
                    ],
                    "falsely_believes": ["Novak has been legally outflanked on Beatrice's own floor"],
                    "hides": ["Quiet, sharp satisfaction watching Novak's smooth composure pause for half a second"],
                    "must_not_know": ["Novak has armed Prague enforcers sealing the Exchange exits right now"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina kept her first promise by freeing Diana Kessler before noon",
                        "Celeste honored her truce and Calvin's bell just brought her 1790 UV discovery straight into the official record",
                    ],
                    "falsely_believes": ["Presenting her ultraviolet 1790 scan right now will finish Novak legally"],
                    "hides": ["Exhilaration mixed with sharp awareness of the black-waxed pouch still sitting inside Owen's open satchel"],
                    "must_not_know": ["Novak is about to trip both Brennan's and Gallagher's exceptions simultaneously"],
                },
            },
            "cause_and_effect": "Katarina frees Diana cleanly and opens the noon tribunal -> Because Owen enters the fraud record, Celeste files her permanent 1712 waiver, and Calvin's bronze bell freezes closed session over Novak's V.N. co-signature -> Novak is cornered procedurally with only his nuclear 1712 blood-wax pouch and armed Prague enforcers left.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Double-cross Katarina at the podium the moment Beatrice takes the bench.",
                    "original_chosen_reaction": "Honor her wet-ink 1712 waiver cleanly in full view of twelve marshals because Novak's black Directorate writ threatens her survival too.",
                    "new_light_reframe": "Rewards Katarina's collateral-driven diplomacy with genuine, earned dramatic payoff.",
                    "voice_fingerprint_check": "Icily composed Geneva formality.",
                },
                {
                    "character_id": "npc_calvin_brennan",
                    "obvious_cliche_reaction": "Shout melodramatically against evil inquisitors.",
                    "original_chosen_reaction": "Ring his bronze bell twice with crisp parliamentary authority citing Appellate Statute Nine verbatim.",
                    "new_light_reframe": "Makes procedural law feel like live steel in an HBO courtroom.",
                    "voice_fingerprint_check": "Sharp Dublin parliamentary cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Exhilarating symmetry of every piece clicking into place warns her ancient instincts that Novak is smiling too calmly.",
                    "whole_life_pressure": "Celeste's fourteen-hour truce runs strictly to 12:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Bronze resonance fading across Calvin's desk while Novak's gaze slides calmly toward Owen's open Box 1790 satchel.",
                        "hearing": "Low astonished murmur running down Beatrice Moreau's twelve black-coated marshals.",
                        "touch_and_kinesthetics": "Whitewashed chalk grit crisp beneath her boot soles.",
                        "smell": "River damp, beeswax, and heated brass.",
                        "taste": "Dry midday air.",
                    },
                    "triggered_memories": ["Watching a cornered Venetian doge smile right before his guards locked the palace gallery doors in 1694."],
                    "emotions": {
                        "surface_emotion": "velvet_commanding_stillness",
                        "hidden_underlying_emotion": "sharp_suspicion_seeing_novak_look_calmly_at_owens_open_satchel",
                    },
                    "needs": ["Press Helena's UV proof onto Beatrice's bench before Novak reaches for the black-waxed pouch"],
                    "intentions": "Await player move to press the 1790 V.N. ultraviolet exhibit.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce judicial impartiality demands seeing Novak's hidden 1790 signature before granting Prague closed session.",
                    "whole_life_pressure": "Her cutter La Couronne awaits tide clearance off Tybee Light at dusk.",
                    "sensory_perceptions": {
                        "sight": "Celeste's wet-ink Prague waiver resting squarely beside Novak's black-ribboned envelope.",
                        "hearing": "Clear metallic hum of Calvin Brennan's bronze bell fading into the high rafters.",
                        "touch_and_kinesthetics": "Cold iron gavel steady beneath her gloved palm.",
                        "smell": "Old lime stone, cedar, and wax.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Rebuking a Prague deputy in 1922 for omitting his own name from an evidentiary schedule."],
                    "emotions": {
                        "surface_emotion": "austere_judicial_attention",
                        "hidden_underlying_emotion": "grim_interest_seeing_katarina_and_celeste_standing_aligned_against_prague",
                    },
                    "needs": ["Verify Viktor Novak's 1790 Savannah co-signature on the public record"],
                    "intentions": "Permit Helena's ultraviolet board forward while watching Novak's gloved hands closely.",
                    "internal_monologue": "Celeste waived Prague 1712 on open record, and my own stenographer just cited Viktor Novak's hidden Savannah co-signature. Speak carefully, Viktor.",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred fifty years of merciless tactical clarity welcome the exact moment to break both clerks' scruples at once.",
                    "whole_life_pressure": "His six Directorate enforcers are already positioned outside both riverfront cellar arches.",
                    "sensory_perceptions": {
                        "sight": "The black-waxed pouch peeking half an inch above Owen Gallagher's open Box 1790 satchel.",
                        "hearing": "Soft scuff of leather boots settling quietly behind the heavy oak cellar doors.",
                        "touch_and_kinesthetics": "Cool silver lapel pin ready to tap once as his enforcers' cue.",
                        "smell": "Wax, old brick, and river mist.",
                        "taste": "Dry amusement.",
                    },
                    "triggered_memories": ["Breaking an entire Prague appeals chamber in 1712 by laying original blood-wax straight over the clerk's minute book."],
                    "emotions": {
                        "surface_emotion": "unruffled_bohemian_courtesy",
                        "hidden_underlying_emotion": "cold_delight_ready_to_spring_the_double_exception_and_armed_seal",
                    },
                    "needs": ["Wait one beat for Helena's UV board, then slam the 1712 blood-wax ledger onto Brennan's book and speak Latin at Owen"],
                    "intentions": "Let Katarina press forward, then detonate both safeguards and lock the Exchange exits simultaneously.",
                    "internal_monologue": "A clever bronze bell, Katarina. Now let us see what your Dublin clerk does when your own 1712 blood-wax touches his minute book.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of aristocratic nerve steady her posture after permanently giving away her oldest lever on Katarina.",
                    "whole_life_pressure": "Twelve minutes remaining on her consecrated parlor truce.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau scanning her wet-ink waiver with genuine judicial focus.",
                        "hearing": "Calvin Brennan's crisp Irish cadence echoing cleanly off the brick vaults.",
                        "touch_and_kinesthetics": "Warm dry wool snug around her wrists.",
                        "smell": "Ink, parchment, and French iris.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Holding her 1712 Prague dossier in Geneva for three hundred years before signing it away on archival print paper."],
                    "emotions": {
                        "surface_emotion": "regal_unyielding_poise",
                        "hidden_underlying_emotion": "razor_alertness_watching_novaks_calm_smile",
                    },
                    "needs": ["Watch Novak's hands", "Keep Helena's flank covered if Novak ignores Beatrice's bench"],
                    "intentions": "Hold her chalk square cleanly and watch Novak's every millimeter.",
                    "internal_monologue": "My waiver is stamped on the bench and Brennan rang him down. Why is Viktor still smiling like he already owns the doors?",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Custodian steadiness holds firm while gripping her easel edge.",
                    "whole_life_pressure": "The 1790 brass seal sits zipped securely inside her canvas tote at her feet.",
                    "sensory_perceptions": {
                        "sight": "Her glowing UV board displaying V.N. clearly beneath the 1790 anchor fluke.",
                        "hearing": "Owen's dry Scottish indignation fading behind Calvin's bronze bell.",
                        "touch_and_kinesthetics": "Warm wooden easel rail steady beneath her fingertips.",
                        "smell": "Vervain from her pocket flask and old mortar.",
                        "taste": "Bitter herbal edge.",
                    },
                    "triggered_memories": ["Unrolling the UV test print in Marcel's rainy cellar last night."],
                    "emotions": {
                        "surface_emotion": "focused_custodian_resolve",
                        "hidden_underlying_emotion": "sharp_unease_noticing_owen_still_holds_novaks_black_pouch",
                    },
                    "needs": ["Show Beatrice the UV V.N. scan cleanly", "Keep her 1790 brass seal untouched"],
                    "intentions": "Angle the UV exhibit board directly toward Magistrate Moreau when Katarina signals.",
                    "internal_monologue": "Three pieces landed in a row. Now let Beatrice read your scrubbed initials under ultraviolet light, Novak.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Combat instinct overrides courtroom optimism the instant he hears boots shifting behind the locked cellar oak.",
                    "whole_life_pressure": "Positioned twelve feet from Helena's easel along the low gallery rail.",
                    "sensory_perceptions": {
                        "sight": "Thin sliver of shadow crossing the lower crack beneath the rear riverfront cellar doors.",
                        "hearing": "Faint heavy iron slide of an exterior bar dropping cleanly across the riverfront delivery exit.",
                        "touch_and_kinesthetics": "Cold oak gallery rail gripping his left hand.",
                        "smell": "Cold iron, river stone, and stale wax.",
                        "taste": "Dry copper.",
                    },
                    "triggered_memories": ["Hearing iron bars drop across a Vienna wine cellar in 1898 before Novak even raised his voice."],
                    "emotions": {
                        "surface_emotion": "quiet_watchful_stillness",
                        "hidden_underlying_emotion": "cold_alarm_realizing_someone_just_barred_the_riverfront_doors",
                    },
                    "needs": ["Alert Katarina the instant Novak moves", "Stay within three paces of Helena's flank"],
                    "intentions": "Shift two quiet steps closer to Helena's easel while keeping eyes locked on both Novak and the rear cellar doors.",
                    "internal_monologue": "Wait. Something heavy just slid across the outside of those cellar doors. Novak did not come here to argue statutes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diana_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Compulsion fully dissolved; genuine unburdened Savannah banking clarity restored.",
                    "whole_life_pressure": "Gathering her folder for the 2:00 PM Historic Preservation Board meeting.",
                    "sensory_perceptions": {
                        "sight": "Locked brass grill gleaming clean across the quiet River Street Hotel vault vestibule.",
                        "hearing": "Lunchtime chatter drifting gently from the hotel dining room.",
                        "touch_and_kinesthetics": "Crisp manila folder tucked under her arm.",
                        "smell": "Lemon polish and fresh basil.",
                        "taste": "Iced tea.",
                    },
                    "triggered_memories": ["Feeling an odd knot of tension simply melt off her shoulders at eleven-thirty-five."],
                    "emotions": {
                        "surface_emotion": "brisk_light_headed_relief",
                        "hidden_underlying_emotion": "quiet_satisfaction_that_the_european_vault_drama_is_off_her_desk",
                    },
                    "needs": ["Eat a quick sandwich before her 2:00 PM board inspection"],
                    "intentions": "Lock the vault vestibule office and head to lunch completely free of any supernatural strings.",
                    "internal_monologue": "Box 1790 is signed out cleanly, my notary book is spotless, and I actually have time for lunch before two.",
                    "offscreen_activity": "Completely freed from Katarina's trigger, Diana Kessler locks the Executive Vault office cleanly and walks out to lunch.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_37_script},
        "player_handoff": {
            "active_dilemma": "Owen's fraud dossier, Celeste's real wet-ink 1712 Prague waiver, and Calvin Brennan's bronze bell just converged to freeze Viktor Novak's closed-session purge writ—yet Novak is looking straight at his black-waxed pouch inside Owen's open satchel while boots quietly bar the riverfront doors outside.",
            "prompt": "Pressing your momentary procedural edge while Calvin Brennan's bronze bell still echoes through the stone vault, how does Katarina display Helena's 1790 ultraviolet exhibit to Magistrate Moreau?",
        },
    }

    # =========================================================================
    # BEAT 38: River Street Exchange - The Blood-Wax Counter-Seal (MAJOR ACT II REVERSAL!)
    # =========================================================================
    move_38 = (
        "Pressing our procedural advantage while Calvin Brennan's bronze bell still rings across the stone "
        "vault, I angle cleanly toward Helena's ultraviolet 1790 conservation boards so Magistrate Beatrice "
        "Moreau sees Viktor Novak's scrubbed twin-tower V.N. co-signature glowing in plain sight beneath "
        "the anchor fluke, challenging Novak before the entire bench to explain why a Prague inquisitor "
        "who co-authored Savannah's 1790 sanctuary is trying to burn it off the public record today."
    )

    beat_38_script = (
        "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:24 PM)\n\n"
        "Helena swings her ultraviolet conservation board cleanly toward the dais, the scrubbed initials V.N. "
        "and twin Prague towers unmistakable in crisp daylight. Viktor Novak lets out a soft, genuinely "
        "delighted laugh, stepping calmly past the lectern to pluck the black-waxed pouch straight out of "
        "Owen Gallagher's open certified Box 1790 satchel.\n\n"
        "NOVAK\n"
        "Thank you for authenticating my co-signature on open record, Miss Helena. You just saved me ten "
        "minutes of handwriting proof. Now watch how Prague closes a Savannah statute.\n\n"
        "Novak unfurls the authentic 1712 Prague crimson ledger half bearing Katarina Petrova's own original "
        "blood-wax seal and lays it dead flat atop Calvin Brennan's open minute book. Calvin halts mid-note, "
        "lowering his bronze bell slowly onto the baize cloth. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_brennan_open_record_bell",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "exception_2_tripped_authentic_1712_blood_wax_ledger_laid_on_minute_book",
            },
            "Viktor Novak laid Katarina's authentic 1712 crimson blood-wax ledger half directly atop Calvin Brennan's minute book, tripping Exception #2",
            trigger_id="trg_brennan_open_record_bell",
            targets=["npc_calvin_brennan"],
        )
        + "\n\nCALVIN\n"
        "Original 1712 crimson blood-wax counter-seal matching the docket fugitive. Under sovereign charter "
        "precedent, the parliamentary freeze yields immediately to summary Prague execution.\n\n"
        "Novak turns smoothly toward Owen Gallagher without breaking stride, reciting the ancient Latin "
        "statute with razor-crisp Prague cadence.\n\n"
        "NOVAK\n"
        "Debitum sanguinis Pragensis, anno millesimo septingentesimo duodecimo, coupled with the 1790 "
        "Savannah Founder's Revocation Rider I co-signed under those verified initials V.N. Record both "
        "verbatim, Registrar Gallagher!\n\n"
        "Owen's upright Scottish posture snaps rigid, his hand dropping unwillingly straight onto the heavy "
        "crimson arrest stamp despite the open disgust burning across his face. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "exception_1_tripped_prague_1712_latin_decree_and_1790_revocation_rider_forced_arrest_stamp",
            },
            "Novak recited the 1712 Prague Blood-Debt Decree in Latin paired with his 1790 Revocation Rider, tripping Owen Gallagher's Exception #1",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + "\n\nOWEN\n"
        "Damn his Prague tongue! Magistrate Moreau, Celeste's Geneva waiver cannot extinguish a Prague "
        "Directorate sovereign blood-wax seal! Unless Katarina Petrova enters iron custody right now, his "
        "1790 Revocation Rider strips Miss Helena's sanctuary over Bull Street and Bay Street within sixty "
        "seconds!\n\n"
        "BOOM. Heavy iron-shod boots slam wide both rear riverfront cellar doors. Six dark-coated Prague "
        "Directorate enforcers fan swiftly across the lower arches and courtyard glass, blocking every exit "
        "behind Helena's easel with gleaming silver blades half-drawn. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            75,
            {
                "emotional": "austere_judicial_attention -> iced_furious_judicial_alarm",
                "knowledge_gained": "viktor_novak_brought_six_armed_prague_enforcers_to_seal_her_sitting_courtroom",
            },
            "Magistrate Beatrice Moreau saw six armed Prague Directorate enforcers illegally seal the exits of her sitting Savannah courtroom",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_viktor_novak",
            75,
            {
                "emotional": "poised_predatory_withdrawal -> triumphant_merciless_command",
            },
            "Viktor Novak neutralized both clerk triggers simultaneously and sealed River Street Exchange with six armed Prague enforcers",
        )
        + "\n\nBEATRICE\n"
        "Viktor Novak! You dared bring armed Prague enforcers across the doors of a sitting Magistrate's "
        "consecrated court?!\n\n"
        "NOVAK\n"
        "Merely ensuring compliance, Beatrice. Sixty seconds, Miss Helena. Your Bull Street sanctuary dies "
        "right here unless you lay that 1790 brass seal onto my ledger or Katarina Petrova steps out of her "
        "chalk square into Prague iron herself. Let us see which she loves more: five centuries of hidden "
        "escape routes, or your mortal brick walls."
    )

    beat_38 = {
        "turn_metadata": {
            "beat_id": 38,
            "scene_title": "The Blood-Wax Counter-Seal",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-09T12:24:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 12:24 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6 minutes from Beat 37 (12:18 -> 12:24 UTC, Monday Nov 9, 2026); 6 minutes remaining on Celeste's 12:30 PM truce.",
            "why_cut_here": "Cuts at the exact Act II 'All Is Lost' reversal: Novak simultaneously detonates Exception #2 on Calvin Brennan and Exception #1 on Owen Gallagher, surrounds Helena's easel with six armed Prague enforcers, and puts a sixty-second kill-switch directly on Helena's sanctuary unless Katarina yields herself.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Novak wants either Helena's 1790 brass seal or Katarina's total surrender into Prague iron; Katarina wants Helena's sanctuary preserved without letting Novak slaughter the room.",
                    "what_if_they_fail": "Helena loses Bull Street and Bay Street permanently in sixty seconds and Novak's enforcers cut down everyone inside the sealed Exchange.",
                    "why_now": "Six armed Prague enforcers just sealed the doors and Owen's crimson arrest stamp hovers half an inch over the 1790 revocation writ.",
                },
                "value_charge_flip": "tribunal_leverage: winning -> catastrophic_reversal_both_exceptions_detonated",
                "active_opposition_and_clock": "60-second 1790 Sanctuary Revocation countdown; six armed Prague Directorate enforcers sealing River Street Exchange exits.",
                "someone_behaves_badly": "Viktor Novak brazenly violates a sitting Council Magistrate's courtroom by marching six armed Prague enforcers inside with silver blades half-drawn.",
            },
            "core_problem": "IS: Every clever trigger Katarina built just got dismantled by its own built-in exception in under two minutes, and Novak's armed ambush leaves ZERO bloodless escape hatches; SHOULD: Katarina's intellect should always leave her one clean back door without paying with her own freedom.",
            "pressure_and_dilemma": "The two true Act II horns: (1) Bolt through the chaos with her forged Vienna escape kit and let Novak break Helena's 1790 sanctuary and crush Gabriel, OR (2) Burn her entire centuries-old escape lifeline on Beatrice's gavel block and submit her own wrists to Beatrice's iron remand custody to sever Helena's sanctuary permanently from Prague 1712.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_brennan_open_record_bell",
                    "status": "blocked_by_exception",
                    "targets": ["npc_calvin_brennan"],
                    "interaction_or_collision": "Exception #2 tripped live when Viktor Novak laid Katarina's authentic 1712 crimson blood-wax ledger half directly atop Calvin's minute book, collapsing the parliamentary freeze immediately.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "blocked_by_exception",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Exception #1 tripped live when Novak recited the 1712 Prague Blood-Debt Decree in Latin coupled with his 1790 Founder's Revocation Rider, overriding Celeste's Geneva waiver and forcing Owen's hand onto the crimson stamp.",
                },
            ],
            "who_knows_what": {
                "npc_viktor_novak": {
                    "knows": [
                        "Both Calvin Brennan's freeze and Owen Gallagher's indemnity counter-audit just collapsed under his 1712 blood-wax seal and Latin decree",
                        "Six armed Prague enforcers block every exit behind Helena's easel",
                    ],
                    "falsely_believes": ["Magistrate Moreau will yield to Prague's black seal rather than draw steel against six enforcers, and Katarina will never willingly surrender her own freedom for a mortal"],
                    "hides": ["Intention to seize Katarina's 1712 counter-alibi assets if she exposes them"],
                    "must_not_know": ["Katarina is about to invoke Old-World Sovereign Contestation on Beatrice's bench to trigger Beatrice's judicial fury against his enforcers"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Viktor Novak just marched six armed Prague enforcers into her consecrated courtroom without leave",
                        "Novak's 1790 Revocation Rider legally threatens Helena's Custodian Patent unless Katarina surrenders to custody",
                    ],
                    "falsely_believes": ["Katarina will either run for the side lancet window or let Helena forfeit the brass seal"],
                    "hides": ["White-hot judicial fury waiting for one lawful statutory trigger to unleash her twelve marshals against Novak's enforcers"],
                    "must_not_know": ["Katarina carries a forged Vienna passport and 1712 counter-alibi medallion ready to burn on her gavel block"],
                },
                "npc_helena": {
                    "knows": [
                        "Her 1790 sanctuary dies in sixty seconds unless she surrenders the brass seal or Katarina yields herself to iron",
                        "Six armed Prague enforcers are ten feet behind her easel",
                    ],
                    "falsely_believes": ["Surrendering the 1790 brass seal herself might at least keep Katarina and Gabriel alive"],
                    "hides": ["Fierce refusal to let Katarina throw herself into Prague chains for Bull Street"],
                    "must_not_know": ["Celeste is already shifting her heels to step between Helena and Novak's steel"],
                },
                "npc_celeste": {
                    "knows": [
                        "Novak just ambushed a sitting Council Magistrate with six armed Prague enforcers",
                        "Six minutes remain on her consecrated truce naming Helena inviolate",
                    ],
                    "falsely_believes": ["Beatrice's twelve marshals will draw iron the instant someone gives Beatrice lawful jurisdictional cover"],
                    "hides": ["Cold decision to honor her oath to the exact final second—even if it takes steel across her own ribs"],
                    "must_not_know": ["Katarina is about to sacrifice her entire European escape kit onto Beatrice's bench"],
                },
            },
            "cause_and_effect": "Katarina displays Helena's UV V.N. scan -> Because Novak uses Helena's own authentication to detonate Calvin's blood-wax exception, Owen's Latin exception, and an armed six-enforcer courtroom coup -> Katarina faces sixty seconds to either sacrifice her own escape lifeline and freedom or watch Helena's sanctuary die.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_viktor_novak",
                    "obvious_cliche_reaction": "Crumble when exposed by ultraviolet photography.",
                    "original_chosen_reaction": "Thank Helena politely for authenticating his 1790 co-signature on open record, then use that exact verification to trigger his Revocation Rider and seal the hall.",
                    "new_light_reframe": "Delivers a genuinely terrifying Act II reversal where the protagonist's own cleverness fuels the villain's strike.",
                    "voice_fingerprint_check": "Silk-polite Prague academic cruelty.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Cower before Prague's black seal.",
                    "original_chosen_reaction": "Cut through Novak's arrogance with icy courtroom rage at armed enforcers crossing her consecrated doors.",
                    "new_light_reframe": "Sets up Beatrice's lawful counter-strike the instant Katarina gives her jurisdictional footing in Beat 39.",
                    "voice_fingerprint_check": "Commanding, terse judicial iron.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of ruthless self-preservation scream to bolt for the side window—and collide head-on with the unguarded woman who woke beside Gabriel this morning.",
                    "whole_life_pressure": "Sixty seconds before Owen's crimson stamp voids Bull Street and Bay Street forever.",
                    "sensory_perceptions": {
                        "sight": "Helena's hand inching slowly down toward her canvas tote beside six gleaming Prague silver blades.",
                        "hearing": "Beatrice Moreau's icy judicial fury echoing off the vaulted brick ceiling.",
                        "touch_and_kinesthetics": "Heavy leather weight of her Vienna passport, bearer bonds, and 1712 counter-medallion resting inside her wool coat pocket.",
                        "smell": "Cold steel, wax, and river draft.",
                        "taste": "Bitter iron air.",
                    },
                    "triggered_memories": ["Every city she abandoned to save her own skin—and the look on Gabriel's face this morning when she laid the Vienna pouch beside his 1919 letter."],
                    "emotions": {
                        "surface_emotion": "ice_clear_decisive_calm",
                        "hidden_underlying_emotion": "fierce_willingness_to_burn_every_escape_route_to_keep_helena_free",
                    },
                    "needs": ["Sever Helena's 1790 sanctuary permanently from Prague 1712", "Give Beatrice Moreau lawful cause to unleash her twelve marshals against Novak's coup"],
                    "intentions": "Await player move for the decisive Act II sacrifice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred fifty years of absolute cynicism assume Katarina Petrova will never trade her own wrists for a mortal.",
                    "whole_life_pressure": "Needs to force surrender inside sixty seconds before Beatrice regains room command.",
                    "sensory_perceptions": {
                        "sight": "Owen's hand trembling with furious duty above the crimson stamp while six Prague enforcers lock down the arches.",
                        "hearing": "Beatrice's marshals shifting steel faintly inside black wool coats along the walls.",
                        "touch_and_kinesthetics": "Crisp 1712 crimson parchment cool beneath his gloved fingertips.",
                        "smell": "Steel oil, wax, and old stone.",
                        "taste": "Clean victory.",
                    },
                    "triggered_memories": ["Watching Katarina slip out a Prague chimney flue in 1712 while leaving everyone else behind."],
                    "emotions": {
                        "surface_emotion": "courteous_triumphant_mockery",
                        "hidden_underlying_emotion": "certainty_that_katarina_always_saves_herself_first",
                    },
                    "needs": ["Take either Helena's 1790 brass seal or Katarina's throat in sixty seconds"],
                    "intentions": "Watch Katarina's eyes closely, ready to cut Helena's easel line if Katarina blinks.",
                    "internal_monologue": "Go on, Katarina. Show Miss Helena who you really are when the exits lock. You never stayed for anyone in five hundred years.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce reverence for Old-World court sovereignty makes Novak's armed ambush unforgivable.",
                    "whole_life_pressure": "Cannot order her twelve marshals to strike unless Novak refuses lawful court custody.",
                    "sensory_perceptions": {
                        "sight": "Six unauthorized Prague blades gleaming inside her consecrated Savannah chamber.",
                        "hearing": "Owen Gallagher's strained Scottish voice warning sixty seconds remain.",
                        "touch_and_kinesthetics": "Heavy cast-iron gavel cold and solid inside her gloved right fist.",
                        "smell": "Wax, cold steel, and lime brick.",
                        "taste": "Dry fury.",
                    },
                    "triggered_memories": ["Swearing her Magistrate's oath in Geneva in 1840 never to let faction thugs dictate a sitting court."],
                    "emotions": {
                        "surface_emotion": "frozen_judicial_wrath",
                        "hidden_underlying_emotion": "razor_readiness_to_declare_armed_contempt_the_second_jurisdiction_locks",
                    },
                    "needs": ["Reclaim sovereign command of her courtroom", "Hold lawful custody if Katarina invokes Sovereign Contestation"],
                    "intentions": "Keep her iron gavel poised over the oak block awaiting Katarina's move.",
                    "internal_monologue": "Give me lawful remand jurisdiction, Katarina, just one clean statutory hook, and I will bury Novak's enforcers under twelve Council blades.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Terrified protectiveness drives her fingers toward her canvas tote zipper so nobody else bleeds for her bricks.",
                    "whole_life_pressure": "Six armed strangers stand ten feet behind her shoulder.",
                    "sensory_perceptions": {
                        "sight": "Gleaming silver blade edges reflected in the courtyard window behind her.",
                        "hearing": "Owen's reluctant warning counting down sixty seconds.",
                        "touch_and_kinesthetics": "Cold brass zipper teeth beneath her trembling fingertips.",
                        "smell": "Vervain, dust, and metallic steel.",
                        "taste": "Dry fear.",
                    },
                    "triggered_memories": ["Gabriel stepping into Novak's knife last night on Bull Street."],
                    "emotions": {
                        "surface_emotion": "pale_unbending_stubbornness",
                        "hidden_underlying_emotion": "terror_that_katarina_is_about_to_trade_her_life_for_bull_street",
                    },
                    "needs": ["Keep Katarina and Gabriel from dying in this hall"],
                    "intentions": "Grip her tote strap fiercely while watching Katarina step forward.",
                    "internal_monologue": "No, Katarina, do not step off that chalk line. Not for bricks, not for me!",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Coiled lethal speed ready to hurl himself at the nearest Prague enforcer the instant steel clears leather.",
                    "whole_life_pressure": "Twelve feet from Helena and twenty from Katarina.",
                    "sensory_perceptions": {
                        "sight": "Katarina's right hand slipping calmly inside her dark wool coat toward her Vienna leather pouch.",
                        "hearing": "Heavy iron latch clicking shut behind the rear arches.",
                        "touch_and_kinesthetics": "Boot heels planted hard against the stone floor.",
                        "smell": "Cold steel and river damp.",
                        "taste": "Copper.",
                    },
                    "triggered_memories": ["Seeing Katarina lay that exact Vienna pouch openly beside his 1919 letter four hours ago."],
                    "emotions": {
                        "surface_emotion": "lethal_coiled_dread",
                        "hidden_underlying_emotion": "gut_wrenching_realization_what_katarina_is_about_to_lay_on_beatrices_bench",
                    },
                    "needs": ["Keep Helena alive", "Stop Novak from cutting Katarina down when she steps off the chalk"],
                    "intentions": "Vault the low gallery rail the instant Novak twitches toward the bench.",
                    "internal_monologue": "No... Katarina, your hand is inside your coat. You are going to burn the Vienna kit on Beatrice's block to sever Bull Street.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Consecrated truce oath and four centuries of aristocratic defiance lock her squarely beside Helena's flank.",
                    "whole_life_pressure": "Six minutes remaining on her truce clock.",
                    "sensory_perceptions": {
                        "sight": "Novak's left wrist angling slightly toward Helena's exposed shoulder.",
                        "hearing": "Twelve Council marshals shifting weight silently along the side walls.",
                        "touch_and_kinesthetics": "Heels balanced lightly on chalk-dusted stone.",
                        "smell": "Cold iron and French iris.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Swearing on Katarina's mahogany table that no steel touches Helena before twelve-thirty."],
                    "emotions": {
                        "surface_emotion": "icy_unflinching_nerve",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_viktor_novak_win_a_single_yard",
                    },
                    "needs": ["Intercept any strike Novak throws at Helena when the room erupts"],
                    "intentions": "Slide two quiet steps toward Helena's right flank without pulling attention.",
                    "internal_monologue": "Six minutes left on my truce, Viktor. Touch the restorer and you answer to four hundred twenty years of Geneva steel first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed anxiety checking his phone every thirty seconds behind his bolted Bay Street cellar grate.",
                    "whole_life_pressure": "Keeping Raymond's spare thermos filled while waiting for Helena's noon text.",
                    "sensory_perceptions": {
                        "sight": "Bright midday sunlight slanting across his dusty antique counter.",
                        "hearing": "Six antique wall clocks ticking steadily past twelve-twenty.",
                        "touch_and_kinesthetics": "Warm cell phone held tight in his right hand.",
                        "smell": "Espresso and cedar polish.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Helena handing him her spare studio key last winter."],
                    "emotions": {
                        "surface_emotion": "restless_protective_wait",
                        "hidden_underlying_emotion": "sharp_fear_hearing_nothing_six_minutes_past_noon",
                    },
                    "needs": ["Hear from Helena that Bull Street and Bay Street survived noon"],
                    "intentions": "Stay beside his bolted cellar door with his truck keys ready in case Helena calls for pickup.",
                    "internal_monologue": "Twelve twenty-four and zero texts from Helena. Hold steady down there, kid.",
                    "offscreen_activity": "Marcel paces beside his bolted Bay Street cellar gate with his truck keys and phone waiting anxiously for word from River Street Exchange.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_38_script},
        "player_handoff": {
            "active_dilemma": "Viktor Novak just detonated both Calvin Brennan's blood-wax exception and Owen Gallagher's 1712 Latin exception simultaneously while six armed Prague enforcers sealed River Street Exchange, giving Katarina sixty seconds before Helena's 1790 sanctuary dies.",
            "prompt": "With zero bloodless back doors left and sixty seconds ticking down on Helena's sanctuary, what genuinely costly Act II sacrifice does Katarina lay directly onto Magistrate Beatrice Moreau's gavel block?",
        },
    }

    # =========================================================================
    # BEAT 39: River Street Exchange - The Cost of Staying (THE COSTLY ACT II SACRIFICE!)
    # =========================================================================
    move_39 = (
        "Refusing to let Helena surrender a single millimeter of her 1790 brass seal or let Gabriel bleed "
        "again for my past, I step deliberately off the petitioner's chalk square straight up to Magistrate "
        "Beatrice Moreau's oak bench. Pulling my entire concealed European escape lifeline from my wool coat, "
        "my forged Vienna passport, Swiss bearer bonds, and my genuine 1712 Prague counter-alibi medallion, "
        "I slam them flat onto Beatrice's gavel block beside Novak's ledger. Declaring on the open record "
        "that I am burning every escape route off this continent and invoking Old-World Sovereign Contestation, "
        "I formally submit my own wrists to Magistrate Beatrice Moreau's iron Savannah remand custody as sole "
        "guarantor so Helena's 1790 Custodian Patent is severed permanently from Prague 1712, and challenge "
        "Beatrice aloud to arrest Viktor Novak's unauthorized Prague enforcers for drawing steel inside a "
        "sitting Magistrate's consecrated court."
    )

    beat_39_script = (
        "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:28 PM)\n\n"
        "The heavy leather Vienna passport, crisp Swiss bearer bonds, and gleaming 1712 Prague counter-alibi "
        "medallion slap hard across Beatrice Moreau's oak gavel block. Absolute shock freezes Viktor Novak's "
        "courteous smile for the first time in four centuries. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            100,
            {
                "freedom_status": "remanded_in_council_iron_custody",
                "escape_routes": "vienna_passport_and_bonds_permanently_burned_on_court_record",
                "emotional": "ice_clear_decisive_calm -> unbowed_costly_sovereignty",
            },
            "Katarina burned her entire European escape kit on Beatrice Moreau's gavel block and submitted voluntarily to Council iron remand to sever Helena's 1790 sanctuary permanently from Prague 1712",
        )
        + "\n\nHELENA\n"
        "Katarina, no! Pick your passport back up right now, I did not ask you to walk into iron cuffs "
        "for my studio!\n\n"
        "Beatrice Moreau stares down at the burned escape kit on her gavel block, a stark flash of ferocious "
        "judicial respect igniting across her austere face. CRACK! CRACK! CRACK! Beatrice strikes her heavy "
        "cast-iron gavel three thunderous times across the oak block.\n\n"
        "BEATRICE\n"
        "Sovereign Contestation accepted on the open record! Katarina Petrova stands under my exclusive "
        "Savannah remand custody! Miss Helena's 1790 Sanctuary Patent over Bull Street and Bay Street is "
        "hereby severed permanently from Prague 1712 and stamped INVIOLATE! Marshals, draw steel! Viktor "
        "Novak and his six hired blades stand in Armed Contempt of a sitting Council Court!\n\n"
        "Twelve black-coated Council marshals erupt forward in a metallic roar, iron clashing bright against "
        "Novak's six Prague enforcers across the stone floor. Novak blurs straight across the oak dais in "
        "icy fury, snatching Katarina's forged Vienna identity dossier and her 1712 Prague counter-alibi "
        "medallion off the block while his silver stiletto slashes straight toward Helena's throat. "
        + sc(
            "W",
            "object",
            "obj_vienna_escape_kit",
            100,
            {
                "spatial_location": "viktor_novak_possession",
                "physical_condition": "escape_routes_exposed_and_1712_counter_medallion_seized_by_novak",
                "ownership_possession": "stolen_off_bench_by_viktor_novak",
            },
            "Viktor Novak snatched Katarina's exposed Vienna passport dossier and 1712 counter-alibi medallion off Beatrice's bench during the clash",
        )
        + " Celeste explodes cleanly in front of Helena's easel, taking Novak's silver slash deep across her "
        "own collarbone while Gabriel's iron grip hurls two Prague enforcers backward through the cracked "
        "riverfront cellar arch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "medical_injury": "silver_blade_collarbone_gash_shielding_helena",
                "emotional": "poised_defiant_testimony -> bloodied_furious_honor",
                "social_relational": "honored_truce_in_own_blood_shielding_helena_from_novak",
            },
            "Celeste threw herself directly in front of Helena taking Novak's silver blade across her collarbone",
        )
        + "\n\nCELESTE\n"
        "Hands off the restorer, Viktor! Two minutes left on my truce, and you just cut me in front of "
        "twelve witnesses!\n\n"
        "NOVAK\n"
        "Splendid sacrifice, Katarina! You saved her bricks, handed me your Vienna passport and your only "
        "1712 counter-medallion, and put yourself cleanly inside Beatrice's iron cuffs! Convene your appeal "
        "by sunset, Magistrate, because at dusk Prague's Directorate collects her head!\n\n"
        "Novak vanishes cleanly through the smashed riverfront cellar arch with his battered enforcers. Two "
        "black-coated marshals step firmly beside Katarina, snapping heavy Old-World iron remand manacles "
        "shut around both her wrists as Beatrice lays the permanent inviolate seal over Helena's 1790 brass "
        "charter. "
        + sc(
            "W",
            "object",
            "obj_1790_brass_seal",
            75,
            {
                "physical_condition": "permanently_severed_from_prague_1712_and_stamped_inviolate",
            },
            "Magistrate Beatrice Moreau permanently severed Helena's 1790 Sanctuary Patent from Prague 1712 under Katarina's Sovereign Contestation",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_viktor_novak",
            50,
            {
                "location": "savannah_riverfront_tunnels",
                "emotional": "triumphant_merciless_command -> escaped_contempt_fugitive_holding_1712_medallion",
            },
            "Viktor Novak fled into the Savannah riverfront arches in armed contempt carrying Katarina's Vienna dossier and 1712 counter-alibi medallion",
        )
        + "\n\nGABRIEL\n"
        "Iron cuffs on her wrists while Novak walks out the cellar arch with her 1712 medallion?! Beatrice, "
        "she just saved your courtroom and severed Helena's deed clean!"
    )

    beat_39 = {
        "turn_metadata": {
            "beat_id": 39,
            "scene_title": "The Cost of Staying",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-09T12:28:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 12:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4 minutes from Beat 38 (12:24 -> 12:28 UTC, Monday Nov 9, 2026); 2 minutes before Celeste's 12:30 PM truce ends.",
            "why_cut_here": "Cuts on the raw, irreversible Act II climax price: Helena's 1790 sanctuary is permanently saved and Celeste bled honoring her truce, yet Viktor Novak fled with Katarina's Vienna escape kit and 1712 counter-medallion while heavy Council iron locks shut around Katarina's own wrists.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Helena's sanctuary permanently severed from Prague and Beatrice's marshals unleashed against Novak; Novak wants Katarina captured or crippled while escaping with her counter-alibi medallion.",
                    "what_if_they_fail": "Helena loses Bull Street and dies beside her easel.",
                    "why_now": "Sixty-second revocation countdown reached zero inside a sealed courtroom.",
                },
                "value_charge_flip": "helena_sanctuary: doomed -> permanently_inviolate; katarina_freedom: intact_with_exit -> iron_remand_custody_all_exits_burned",
                "active_opposition_and_clock": "Viktor Novak escaped into the riverfront tunnels carrying Katarina's Vienna dossier and only 1712 counter-alibi medallion; Prague Directorate gathers at sunset.",
                "someone_behaves_badly": "Gabriel rounds sharply on Magistrate Beatrice Moreau in open court for clapping heavy iron remand cuffs onto Katarina while Novak flees through the smashed cellar arch.",
            },
            "core_problem": "IS: For the first time in five hundred years, Katarina paid for someone else's safety with her own escape routes and freedom—and the price actually stuck in heavy cold iron; SHOULD: Heroic sacrifices should never leave the villain holding your last exoneration medallion.",
            "pressure_and_dilemma": "Katarina now stands inside Beatrice Moreau's iron remand with zero hidden escape hatches left, completely reliant on Helena, Gabriel, and a bloodied Celeste—whose truce expires in two minutes—to hunt Novak before sunset.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_brennan_open_record_bell",
                    "status": "firing",
                    "targets": ["npc_calvin_brennan"],
                    "interaction_or_collision": "Beatrice Moreau's three iron gavel strikes invoked courtroom emergency authority while Calvin gripped his minute book behind the oak rail; Katarina's pledge to Helena demands freeing Calvin next beat.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Sovereign Contestation halted Owen's revocation stamp cleanly and cleared Helena's 1790 patent permanently; Katarina's pledge to Helena demands freeing Owen cleanly next beat.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina voluntarily burned her Vienna escape kit and accepted lawful Savannah remand custody to save Helena's 1790 patent",
                        "Viktor Novak committed Armed Contempt of Court and stole Katarina's 1712 counter-alibi medallion while fleeing",
                    ],
                    "falsely_believes": ["Strict Old-World remand procedure leaves her only until sunset (6:36 PM) before Prague Directorate jurisdiction forces extradition"],
                    "hides": ["Profound, shaken respect for Katarina burning five centuries of escape hatches without blinking"],
                    "must_not_know": ["That Owen Gallagher and Calvin Brennan both acted under Katarina's conditional triggers earlier today"],
                },
                "npc_celeste": {
                    "knows": [
                        "She just took Novak's silver blade across her collarbone shielding Helena with two minutes left on her truce",
                        "Her permanent 1712 Prague waiver is already stamped into Beatrice's minutes",
                    ],
                    "falsely_believes": ["Her own debt to Katarina ends at 12:30 PM, leaving only personal blood vengeance against Viktor Novak"],
                    "hides": ["Startled grim pride that she actually stepped in front of a mortal without calculating profit first"],
                    "must_not_know": ["Where along the Savannah riverfront tunnels Novak's six enforcers cached their getaway van"],
                },
                "npc_helena": {
                    "knows": [
                        "Her 1790 Savannah Sanctuary Patent is permanently severed from Prague 1712 and inviolate",
                        "Katarina burned her forged Vienna passport and put herself in iron cuffs to protect Bull Street",
                        "Celeste just bled across her collarbone shielding her from Novak's blade",
                    ],
                    "falsely_believes": ["If she, Gabriel, and Celeste track down Novak before sunset, Beatrice has to release Katarina cleanly"],
                    "hides": ["Fierce, breathless devotion refusing to let Katarina pay for Bull Street with her neck at sunset"],
                    "must_not_know": ["What exact hidden ledger clause Novak plans to forge onto the stolen 1712 counter-medallion"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina is locked in Old-World iron remand manacles with zero escape routes left",
                        "Novak fled toward the riverfront tunnels carrying Katarina's 1712 counter-alibi medallion",
                    ],
                    "falsely_believes": ["Beatrice Moreau's rigid adherence to sunset extradition rules means only recovering the medallion and capturing Novak saves Katarina"],
                    "hides": ["Raw, fierce terror seeing iron cuffs on Katarina's wrists paired with absolute determination to bring her home"],
                    "must_not_know": ["How fast Novak can summon Prague Directorate officers up the river channel"],
                },
            },
            "cause_and_effect": "Katarina slams her Vienna escape kit and 1712 counter-medallion onto Beatrice's gavel block invoking Sovereign Contestation -> Because Beatrice declares Novak in Armed Contempt and marshals clash with enforcers -> Helena's 1790 sanctuary is permanently saved and Celeste bleeds shielding Helena, while Novak flees with Katarina's 1712 medallion and Council iron snaps shut around Katarina's wrists.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Slip out a side door the moment blades come out.",
                    "original_chosen_reaction": "Throw herself cleanly across Helena's easel taking Novak's silver blade on her own collarbone with two minutes left on her consecrated truce.",
                    "new_light_reframe": "Completes Celeste's jaw-dropping Act II evolution from hunter to blood-bound rival ally without turning her soft.",
                    "voice_fingerprint_check": "Sharp, wounded aristocratic venom.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Immediately pardon Katarina for being heroic.",
                    "original_chosen_reaction": "Honor Katarina's sacrifice by permanently stamping Helena's 1790 patent inviolate AND unleashing her marshals on Novak—yet still snap heavy iron remand cuffs onto Katarina's wrists under strict Old-World law.",
                    "new_light_reframe": "Keeps the Act II reversal genuinely costly and institutionally airtight.",
                    "voice_fingerprint_check": "Thunderous, unyielding courtroom precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold iron heavy around her wrists triggers ancient Prague memories—yet seeing Helena whole and untouched beside her easel feels strangely steadier than five centuries of flight.",
                    "whole_life_pressure": "Must free both Calvin Brennan and Owen Gallagher right now before Beatrice's marshals march her out to remand.",
                    "sensory_perceptions": {
                        "sight": "Dark blood blossoming across Celeste's oatmeal-and-cashmere shoulder as Helena rushes to press clean linen over the cut.",
                        "hearing": "Heavy metallic clack of Council iron manacles locking solid around her own wrists.",
                        "touch_and_kinesthetics": "Cold forged iron weighing cleanly against her skin while her coat pocket hangs empty for the first time in centuries.",
                        "smell": "Steel dust, blood, lime plaster, and river wind rushing through the broken cellar arch.",
                        "taste": "Sharp metallic smoke.",
                    },
                    "triggered_memories": ["Swearing in Prague 1712 never to feel cold iron on her wrists again—and discovering what is actually worth the weight."],
                    "emotions": {
                        "surface_emotion": "serene_unbowed_composure",
                        "hidden_underlying_emotion": "fierce_quiet_certainty_that_she_would_make_that_exact_trade_again",
                    },
                    "needs": ["Keep her promise to Helena by freeing Calvin Brennan and Owen Gallagher before leaving the hall", "Learn Beatrice's exact sunset remand clock"],
                    "intentions": "Await player move for Beat 40's Act II closing turn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Absolute judicial discipline holds steady even while deeply impressed by Katarina's gamble.",
                    "whole_life_pressure": "Must dispatch marshals to secure the smashed riverfront cellar doors and log Novak's contempt warrant.",
                    "sensory_perceptions": {
                        "sight": "Splintered oak hinges hanging crooked off the riverfront cellar arch.",
                        "hearing": "Gabriel's sharp protest cutting across the settling stone vault.",
                        "touch_and_kinesthetics": "Heavy iron gavel warming slowly in her palm.",
                        "smell": "Wood splinters, iron, and river mist.",
                        "taste": "Dry dust.",
                    },
                    "triggered_memories": ["Watching a century of immortals lie under oath—and never once seeing a fugitive burn her own passport to save a mortal."],
                    "emotions": {
                        "surface_emotion": "implacable_judicial_authority",
                        "hidden_underlying_emotion": "quiet_hope_that_gabriel_helena_and_celeste_bring_novak_back_before_sunset",
                    },
                    "needs": ["Set the exact six-hour sunset remand clock cleanly on the record", "Escort Katarina safely to Factors Walk Consecrated Remand Vault"],
                    "intentions": "Answer Gabriel calmly with the exact six-hour sunset deadline and lawful remand terms.",
                    "internal_monologue": "You burned your Vienna kit to save a mortal studio, Katarina Petrova. I am bound by law to hold your wrists until sunset—which gives your friends six hours to hunt Viktor Novak down.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Silver-blade sting burns hot across her collarbone, turning aristocratic poise into razor-pure vendetta against Novak.",
                    "whole_life_pressure": "Only two minutes left until her 12:30 PM truce officially expires.",
                    "sensory_perceptions": {
                        "sight": "Helena's clean white handkerchief turning bright red against her left collarbone.",
                        "hearing": "Council marshals bolting the splintered riverfront cellar doors behind Novak.",
                        "touch_and_kinesthetics": "Hot metallic burn across her shoulder slowing immortal clotting slightly.",
                        "smell": "Warm blood, iron, and French iris.",
                        "taste": "Copper.",
                    },
                    "triggered_memories": ["Realizing nobody has drawn first blood on her since 1794 in Lyon."],
                    "emotions": {
                        "surface_emotion": "venomous_unbothered_poise",
                        "hidden_underlying_emotion": "unexpected_grudging_respect_for_both_katarina_and_helena",
                    },
                    "needs": ["Stop the collarbone bleed", "Hunt Viktor Novak through Savannah before sunset"],
                    "intentions": "Let her truce clock tick cleanly past 12:30 PM, then join Gabriel and Helena on her own lethal terms.",
                    "internal_monologue": "Silver across my collarbone in front of Beatrice Moreau. Novak just bought himself a four-hundred-twenty-year-old problem.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Shock and fierce loyalty turn her into an unshakeable force beside Gabriel.",
                    "whole_life_pressure": "Pressing her own clean handkerchief firmly against Celeste's bleeding shoulder while clutching her canvas tote.",
                    "sensory_perceptions": {
                        "sight": "Heavy forged iron manacles gleaming stark against Katarina's pale wrists.",
                        "hearing": "Owen Gallagher's crisp stamp finally slamming onto her permanent Custodian Certificate.",
                        "touch_and_kinesthetics": "Warmth of Celeste's blood soaking through folded cotton under her palm.",
                        "smell": "Blood, vervain, and brick dust.",
                        "taste": "Dry adrenaline.",
                    },
                    "triggered_memories": ["Katarina sitting across her porch Friday night pretending she cared about nobody."],
                    "emotions": {
                        "surface_emotion": "fierce_shaken_defiance",
                        "hidden_underlying_emotion": "unshakeable_vow_not_to_let_katarina_board_that_ship_at_sunset",
                    },
                    "needs": ["Keep Celeste steady", "See Katarina keep her final promise to Owen and Calvin before launching the sunset hunt"],
                    "intentions": "Step straight up to Katarina's chalk boundary the instant Beatrice sets the remand clock.",
                    "internal_monologue": "She really did it. She burned her only way off the continent for my studio. Six hours to sunset, and we are tearing Savannah apart until Novak drops that medallion.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Raw fear for Katarina in iron collides with blazing pride in what she just became.",
                    "whole_life_pressure": "Knuckles scraped raw from throwing Novak's enforcer through the oak arch.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing straight and calm between two black-coated Council marshals.",
                        "hearing": "Beatrice Moreau setting her iron gavel neatly down beside the cracked leather ledger.",
                        "touch_and_kinesthetics": "Sting of splintered oak across his right knuckles.",
                        "smell": "Dust, iron, and river air.",
                        "taste": "Copper and wind.",
                    },
                    "triggered_memories": ["Her voice last night beside the hearth when five centuries of masks finally fell away."],
                    "emotions": {
                        "surface_emotion": "blazing_protective_fury",
                        "hidden_underlying_emotion": "profound_aching_devotion_seeing_her_unbowed_in_iron",
                    },
                    "needs": ["Hold Katarina's iron-cuffed hands for two seconds before they lead her away", "Track Viktor Novak straight through the riverfront tunnels"],
                    "intentions": "Demand Beatrice's exact remand terms, then turn straight toward the riverfront hunt with Helena and Celeste.",
                    "internal_monologue": "You burned the Vienna kit. You actually stayed. Fine, Katarina—hold on for six hours, because I am bringing Novak's head back before sundown.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Startled recalculation beneath cold Prague triumph—Katarina actually traded her own freedom for a mortal.",
                    "whole_life_pressure": "Must reach his Factors Walk river barge before Beatrice's marshals seal the lower tunnels.",
                    "sensory_perceptions": {
                        "sight": "Sunlight glittering off Savannah River tugboats beyond the brick tunnel mouth.",
                        "hearing": "Two bruised enforcers sprinting steadily behind his boots.",
                        "touch_and_kinesthetics": "Warm antique weight of Katarina's 1712 counter-alibi medallion gripped tight in his glove.",
                        "smell": "Low-tide marsh mud, diesel, and wet brick.",
                        "taste": "Salt breeze.",
                    },
                    "triggered_memories": ["The shock of watching Katarina Petrova slam her own Vienna passport onto Beatrice's gavel block without flinching."],
                    "emotions": {
                        "surface_emotion": "brisk_lethal_efficiency",
                        "hidden_underlying_emotion": "unexpected_chill_realizing_he_misjudged_what_katarina_is_now_willing_to_pay",
                    },
                    "needs": ["Contact the Prague Directorate courier launch off Tybee before dusk", "Guard the 1712 counter-alibi medallion until sunset"],
                    "intentions": "Vanish onto the riverfront barge and force Beatrice's sunset extradition hand at 6:36 PM.",
                    "internal_monologue": "She actually stayed for a twenty-six-year-old mortal restorer. Fascinating. Even so, I hold her 1712 medallion, she sits in iron, and sunset arrives in six hours.",
                    "offscreen_activity": "Viktor Novak and his surviving Prague enforcers disappear through the Factors Walk riverfront tunnels carrying Katarina's stolen Vienna dossier and 1712 counter-alibi medallion.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_39_script},
        "player_handoff": {
            "active_dilemma": "Katarina burned her forged Vienna escape kit and accepted Old-World iron remand cuffs to sever Helena's 1790 Sanctuary Patent permanently from Prague 1712, Celeste bled shielding Helena, and Viktor Novak fled into the riverfront tunnels carrying Katarina's only 1712 counter-alibi medallion.",
            "prompt": "Standing unbowed in Magistrate Moreau's iron remand manacles before the marshals lead you toward the Factors Walk Consecrated Remand Vault, how does Katarina fulfill her final pledge to Helena regarding Calvin Brennan and Owen Gallagher and launch Act III's six-hour sunset hunt?",
        },
    }

    # =========================================================================
    # BEAT 40: River Street Exchange - Iron Wrists and Unbroken Ground (Act II Finale / Chunk 5 Launch)
    # =========================================================================
    move_40 = (
        "Standing calm and unbowed in Magistrate Moreau's iron remand manacles beside the scarred oak "
        "bench while Council marshals bar the broken riverfront arches, I fulfill my promise to Helena "
        "to the final syllable: meeting Stenographer Calvin Brennan's eye across the minute book, I "
        "explicitly dissolve his open-record bronze bell trigger, then catch Registrar Owen Gallagher's "
        "sharp gaze and voluntarily dissolve his Maternal Indemnity counter-audit trigger as well so not "
        "a single mortal in Savannah walks out of this hall with my hand still on their mind. Turning "
        "quietly to Magistrate Beatrice Moreau, I ask on the open record where my Savannah remand vault "
        "stands until sunset's emergency Prague appeal, and hold Gabriel and Helena's gaze with zero "
        "velvet masks left between us."
    )

    beat_40_script = (
        "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:36 PM)\n\n"
        "Sunlight streams through high arched glass onto chalk dust and splintered oak. Across the clerk's "
        "bench, Calvin Brennan blinks once out of Katarina's steady gaze, flexing his aching right wrist "
        "with crisp, clear-headed Irish poise. Beside him, Owen Gallagher exhales briskly, adjusting his "
        "crooked spectacles before slamming his Edinburgh seal squarely onto Helena's permanent 1790 "
        "Custodian Certificate entirely of his own free will. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_brennan_open_record_bell",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_by_katarina_in_iron_cuffs_honoring_helena_pledge",
            },
            "Katarina voluntarily dissolved Calvin Brennan's bronze-bell trigger while standing in Council iron manacles",
            trigger_id="trg_brennan_open_record_bell",
            targets=["npc_calvin_brennan"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_by_katarina_zero_compelled_mortals_remaining_in_savannah",
            },
            "Katarina voluntarily dissolved Owen Gallagher's Maternal Indemnity counter-audit trigger cleanly",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_owen_gallagher",
            50,
            {
                "emotional": "furious_outmaneuvered_vigilance -> fierce_uncompelled_edinburgh_resolve",
                "psychological_defense": "compulsion_expired_clean_archivist_integrity_intact",
            },
            "Owen Gallagher regained total mental sovereignty and stamped Helena's permanent Custodian patent willingly",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_calvin_brennan",
            25,
            {
                "emotional": "sharp_parliamentary_resolve -> steady_uncompelled_clarity",
                "psychological_defense": "compulsion_expired_clean_clerk_dignity_intact",
            },
            "Calvin Brennan regained complete uncompelled parliamentary clarity",
        )
        + "\n\nOWEN\n"
        "Signed, stamped, and permanently inviolate, Miss Helena. And for the Geneva minutes, Magistrate "
        "Moreau, I am personally filing criminal fraud and armed contempt indictments against Viktor "
        "Novak before two o'clock.\n\n"
        "Magistrate Beatrice Moreau descends two steps from her dais, halting calmly beside Katarina's "
        "iron-cuffed hands as two marshals ready the Factors Walk escort chain. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_moreau_sunset_remand_clock",
            75,
            {
                "name": "Moreau's Six-Hour Consecrated Sunset Remand Clock",
                "activation_status": "active",
                "condition": "Katarina Petrova is held under Magistrate Beatrice Moreau's iron Sovereign Contestation remand inside the Factors Walk Consecrated Remand Vault for exactly 6 hours until Monday 6:36 PM sunset. If Viktor Novak's Prague Directorate purge writ is not lawfully overturned and Katarina's stolen 1712 counter-alibi medallion is not returned before sunset, Beatrice must lawfully transfer Katarina in iron aboard La Couronne for Prague.",
                "exceptions": [
                    "Terminates remand immediately in full acquittal if Viktor Novak is delivered to Beatrice's bench under Armed Contempt or Katarina's authentic 1712 counter-alibi medallion is entered before 6:36 PM sunset",
                    "Nullifies Sovereign Contestation immediately and reopens Prague blood-debt against Helena if Katarina attempts an unlawful escape from the Factors Walk Remand Vault",
                ],
                "hard_invariants": [
                    "Magistrate Beatrice Moreau enforces strict Old-World impartiality and keeps Katarina completely protected from Prague assassins inside the consecrated remand vault",
                    "Helena's 1790 Savannah Sanctuary Patent stays permanently inviolate so long as Katarina honors remand",
                ],
                "intensity_driver": "Six-hour Monday afternoon countdown (12:36 PM -> 6:36 PM sunset) driving Act III's Savannah riverfront hunt for Viktor Novak",
                "cooldown_or_timer_hours": 6.0,
            },
            "Magistrate Beatrice Moreau imposed a strict 6-hour Consecrated Sunset Remand Clock holding Katarina safely until Monday 6:36 PM",
            trigger_id="trg_moreau_sunset_remand_clock",
            targets=["pc_katarina", "npc_beatrice_moreau"],
        )
        + "\n\nBEATRICE\n"
        "You stand remanded inside the Factors Walk Consecrated Vault until Monday sunset at six thirty-six "
        "sharp, Katarina. Zero Prague assassins can touch you behind my warded iron. Honor your remand and "
        "Miss Helena's sanctuary stays untouched forever. Break out early, and Sovereign Contestation dies. "
        "If your friends deliver Viktor Novak or your stolen 1712 counter-alibi medallion to my bench before "
        "sunset, you walk free.\n\n"
        "Helena steps squarely up to the chalk edge clutching her permanently sealed 1790 Custodian folio, "
        "watching Katarina's cuffed wrists with blazing, unvarnished resolve.\n\n"
        "HELENA\n"
        "You kept every word of your promise to Diana, Calvin, and Owen, and you burned your Vienna passport "
        "so Novak could not touch Bull Street. Do not dare look serene about it, Katarina. You are not "
        "boarding that ship at sunset.\n\n"
        "Beside Helena's easel, Celeste presses folded linen neatly over her bleeding collarbone, checking "
        "her slender gold wristwatch with bone-dry aristocratic venom.\n\n"
        "CELESTE\n"
        "Twelve thirty-six. My fourteen-hour truce officially expired six minutes ago, darling, and my "
        "permanent Prague waiver is already stamped into Beatrice's minutes. Which means I owe you nothing. "
        "Except Viktor Novak just drew blood on my collarbone in front of twelve witnesses. Miss Helena, "
        "Gabriel, grab your car keys. We have six hours before sunset to hunt a four-hundred-fifty-year-old "
        "inquisitor across Savannah.\n\n"
        "Gabriel steps gently inside the marshals' perimeter for two quiet seconds, his warm palms closing "
        "steadily around Katarina's cold iron-cuffed wrists while his dark eyes hold hers without flinching.\n\n"
        "GABRIEL\n"
        "My 1919 letter is still sitting on your upstairs desk waiting for tonight, Katarina. Six hours. "
        "Keep your wrists warm inside Beatrice's vault. We are bringing Viktor Novak and your 1712 medallion "
        "straight back to this bench before sundown."
    )

    beat_40 = {
        "turn_metadata": {
            "beat_id": 40,
            "scene_title": "Iron Wrists and Unbroken Ground",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-09T12:36:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 12:36 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8 minutes from Beat 39 (12:28 -> 12:36 UTC, Monday Nov 9, 2026); launches the 6-hour Act III countdown ending Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts on the electrifying Act II curtain and Act III launchpad: zero compelled mortals remain in Savannah, Helena's sanctuary is permanently safe, Katarina enters Beatrice's consecrated remand vault until 6:36 PM sunset, and Gabriel, Helena, and a blood-feuding Celeste unite for a six-hour hunt after Viktor Novak.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants every mortal mind in Savannah freed cleanly and her allies armed with clear remand terms; Gabriel, Helena, and Celeste want Viktor Novak and the 1712 counter-alibi medallion back before 6:36 PM sunset.",
                    "what_if_they_fail": "At Monday 6:36 PM sunset, Magistrate Beatrice Moreau lawfully transfers Katarina in iron aboard La Couronne for Prague.",
                    "why_now": "Beatrice's six-hour sunset remand clock just began ticking while Novak flees downriver with Katarina's 1712 medallion.",
                },
                "value_charge_flip": "moral_integrity: tested -> zero_compelled_mortals_remaining; campaign_clock: 24h_inquest -> 6h_sunset_extradition_hunt",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (0.0h / 6.0h, expiring Monday Nov 9, 2026 at 6:36 PM sunset); Viktor Novak loose in Savannah riverfront tunnels with Katarina's Vienna dossier and 1712 counter-alibi medallion.",
                "someone_behaves_badly": "Celeste checks her gold watch noting her truce ended six minutes ago and flatly declares she owes Katarina nothing—before seizing personal blood-vengeance leadership over the six-hour hunt.",
            },
            "core_problem": "IS: Katarina finally achieved true moral sovereignty—saving Helena, freeing every compelled mortal in Savannah, and earning real devotion from Gabriel and fierce loyalty from Helena—at the exact price of sitting locked inside Council iron with six hours until sunset; SHOULD: Becoming someone who refuses to run should never hand your neck to Prague.",
            "pressure_and_dilemma": "Breaking out of Beatrice's Factors Walk Remand Vault saves Katarina's own neck immediately yet voids Helena's permanent 1790 sanctuary—forcing Katarina to trust Gabriel, Helena, and Celeste from inside a locked cell while out-thinking Viktor Novak's final sunset trap.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_brennan_open_record_bell",
                    "status": "expired_explicitly",
                    "targets": ["npc_calvin_brennan"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina while standing in iron manacles, honoring her promise to Helena completely.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "expired_explicitly",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina cleanly; Owen still stamps Helena's permanent Custodian certificate and files criminal contempt charges against Novak of his own free Edinburgh will.",
                },
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly imposed (0.0h / 6.0h, sunset deadline Monday 6:36 PM). Locks Katarina safely inside Factors Walk Consecrated Remand Vault while protecting Helena's permanent 1790 patent—unless Katarina breaks remand early.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina is safely bound under Sovereign Contestation remand inside Factors Walk Vault until Monday 6:36 PM sunset",
                        "Owen Gallagher is filing formal criminal fraud and armed contempt indictments against Viktor Novak in Geneva",
                        "Gabriel, Helena, and Celeste are setting out immediately to hunt Viktor Novak before sunset",
                    ],
                    "falsely_believes": ["Katarina will sit quietly inside the remand vault waiting passively for her allies to succeed or fail"],
                    "hides": ["Quiet judicial satisfaction giving Gabriel, Helena, and Celeste six lawful hours to bring Novak in"],
                    "must_not_know": ["What specific riverfront tunnel cache Viktor Novak is using to signal Prague's courier launch"],
                },
                "npc_helena": {
                    "knows": [
                        "Every single compelled mortal in Savannah (Marcel, Raymond, Arthur, Harlan, Diana, Calvin, Owen) is now 100% free",
                        "Her 1790 Savannah Sanctuary Patent is permanently sealed inviolate",
                        "They have exactly six hours until Monday 6:36 PM sunset to recover Katarina's 1712 counter-alibi medallion and stop Novak",
                    ],
                    "falsely_believes": ["Finding Novak's riverfront staging point is mainly a race of speed and street clues"],
                    "hides": ["Fierce quiet wonder realizing Katarina truly meant every word she promised"],
                    "must_not_know": ["Whether Novak already left a Prague double-agent inside Factors Walk's evening guard shift"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 14-hour truce ended cleanly at 12:30 PM and her 1712 Prague waiver is permanently stamped into the minutes",
                        "Novak drew silver blood on her collarbone and holds Katarina's 1712 counter-alibi medallion",
                    ],
                    "falsely_believes": ["Her own Geneva dockside contacts can locate Viktor Novak's riverfront barge inside two hours"],
                    "hides": ["Unexpected fierce enjoyment teaming up with Gabriel and Helena to ruin Viktor Novak's evening"],
                    "must_not_know": ["What Prague backup Novak summoned off Tybee Light for sunset"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina is protected from Prague assassins inside Beatrice's consecrated Factors Walk Remand Vault until 6:36 PM sunset",
                        "If Katarina breaks out early, Helena's sanctuary loses Sovereign Contestation protection",
                    ],
                    "falsely_believes": ["Keeping Katarina strictly inside the vault while he, Helena, and Celeste hunt Novak is the safest path"],
                    "hides": ["Absolute resolve to tear every brick off the Savannah riverfront before letting La Couronne sail with Katarina aboard"],
                    "must_not_know": ["Whether Viktor Novak intends to strike the Factors Walk Remand Vault directly at dusk"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Helena's 1790 Custodian Certificate is permanently signed, stamped, and inviolate",
                        "He is filing formal criminal fraud and armed contempt indictments against Viktor Novak in Geneva",
                    ],
                    "falsely_believes": ["The crisp clarity he just felt is simply deep professional relief at surviving a courtroom knife fight"],
                    "hides": ["Pounding adrenaline masked by brisk Edinburgh paperwork"],
                    "must_not_know": ["Vampires or supernatural compulsion were ever involved in his morning docket"],
                },
            },
            "cause_and_effect": "Katarina frees Calvin Brennan and Owen Gallagher cleanly while standing in iron remand cuffs -> Because Beatrice Moreau imposes the strict 6-hour Sunset Remand Clock holding Katarina inside Factors Walk Vault -> Helena, Gabriel, and a blood-feuding Celeste launch Act III's six-hour Savannah riverfront hunt to capture Viktor Novak and reclaim Katarina's 1712 medallion before Monday 6:36 PM sunset.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Grow confused or turn hostile the moment compulsion dissolves.",
                    "original_chosen_reaction": "Stamp Helena's permanent Custodian Certificate cleanly of his own uncompelled free will and vow to indict Novak in Geneva before two o'clock.",
                    "new_light_reframe": "Proves Katarina's hard-invariant trigger craft respected Owen's authentic character so thoroughly that his real self stands right beside Helena anyway.",
                    "voice_fingerprint_check": "Brisk, incorruptible Edinburgh registrar cadence.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Deliver a tearful redemption speech declaring Katarina her new best friend.",
                    "original_chosen_reaction": "Check her gold wristwatch noting her truce expired six minutes ago, declare she owes Katarina nothing, and hijack the six-hour hunt out of pure aristocratic blood-vendetta over her collarbone.",
                    "new_light_reframe": "Keeps Celeste deliciously true to her 420-year-old nature while locking her squarely into Act III's powerhouse trio with Gabriel and Helena.",
                    "voice_fingerprint_check": "Bone-dry, razor-proud Geneva aristocratic venom.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "For the first time in five hundred years, standing inside locked iron with zero puppets left on the board feels wholly, breathtakingly real.",
                    "whole_life_pressure": "Six hours exactly until Monday 6:36 PM sunset inside Factors Walk Consecrated Remand Vault.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's steady dark eyes right in front of her and Helena gripping her permanent 1790 Custodian folio beside a blood-streaked Celeste.",
                        "hearing": "Heavy iron escort chain clinking softly in Beatrice's marshal's glove.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's hands wrapped cleanly around her cold iron-cuffed wrists.",
                        "smell": "River breeze, chalk dust, and warm cedar off Gabriel's linen cuff.",
                        "taste": "Clean coastal daylight.",
                    },
                    "triggered_memories": ["Five centuries believing freedom meant keeping a forged passport under every floorboard—and realizing right now what belonging actually costs."],
                    "emotions": {
                        "surface_emotion": "quiet_luminous_steadiness",
                        "hidden_underlying_emotion": "fierce_unguarded_trust_placing_her_life_in_gabriel_and_helenas_hands",
                    },
                    "needs": ["Enter Factors Walk Consecrated Remand Vault cleanly", "Guide the sunset hunt from behind Beatrice's iron without voiding Helena's sanctuary"],
                    "intentions": "Await Chunk 5 (Act III: The Six-Hour Sunset Hunt).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of devotion crystallizes into razor-focused urgency.",
                    "whole_life_pressure": "Car keys sit in his trouser pocket; six hours flat until sunset.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, unmasked gaze meeting his across the iron manacles.",
                        "hearing": "Celeste's crisp heels already turning briskly toward the Exchange steps.",
                        "touch_and_kinesthetics": "Cold forged iron beneath his warm palms closing over Katarina's wrists.",
                        "smell": "Chalk dust and clean wool.",
                        "taste": "Dry coastal air.",
                    },
                    "triggered_memories": ["Laying his folded 1919 letter on the Forsyth parlor table two days ago hoping she would finally stay."],
                    "emotions": {
                        "surface_emotion": "quiet_unbreakable_devotion",
                        "hidden_underlying_emotion": "lethal_determination_to_hunt_viktor_novak_down_before_dusk",
                    },
                    "needs": ["Get Helena and Celeste onto the Savannah riverfront trail immediately", "Recover Katarina's 1712 medallion before 6:36 PM"],
                    "intentions": "Step back cleanly as Beatrice's marshals escort Katarina toward Factors Walk, then launch the riverfront hunt with Helena and Celeste.",
                    "internal_monologue": "She freed every last mortal and stood in iron without flinching. Six hours, Katarina. I am not letting sunset take you.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Custodian resolve and fierce loyalty turn her into an active Act III strategist.",
                    "whole_life_pressure": "Must text Marcel right now that Bull Street and Bay Street are permanently safe—and that they need his Bay Street maritime contacts immediately.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher's crisp crimson seal gleaming fresh on her permanent 1790 Custodian Certificate.",
                        "hearing": "Beatrice Moreau instructing her marshals to seal Factors Walk Remand Vault.",
                        "touch_and_kinesthetics": "Heavy Custodian folio solid against her ribs.",
                        "smell": "Vervain, dust, and river breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Katarina telling her honestly about Charleston and Prague without spinning a single alibi."],
                    "emotions": {
                        "surface_emotion": "blazing_loyal_resolve",
                        "hidden_underlying_emotion": "fierce_gratitude_that_will_not_rest_until_katarina_walks_free",
                    },
                    "needs": ["Call Marcel for Bay Street riverfront intelligence", "Work beside Gabriel and Celeste to corner Novak before 6:36 PM"],
                    "intentions": "Walk straight out beside Gabriel and Celeste calling Marcel's cell before they reach the sidewalk.",
                    "internal_monologue": "My studio is permanently safe because she burned her own escape kit. Now Marcel, Gabriel, Celeste, and I are bringing her back before six thirty-six.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wounded aristocratic pride burns hotter than any truce oath ever could.",
                    "whole_life_pressure": "Her collarbone cut needs clean bandaging inside Gabriel's car on the way to the riverfront.",
                    "sensory_perceptions": {
                        "sight": "Bright red stain neat across her folded linen compress.",
                        "hearing": "Helena already pulling her phone out to dial Marcel.",
                        "touch_and_kinesthetics": "Warm gold wristwatch gleaming over her dry sleeve.",
                        "smell": "Blood, river salt, and French iris.",
                        "taste": "Iron.",
                    },
                    "triggered_memories": ["Hunting a rogue Prague courier through Antwerp docks in 1814 without sleeping once."],
                    "emotions": {
                        "surface_emotion": "bone_dry_predatory_poise",
                        "hidden_underlying_emotion": "sharp_keen_relish_hunting_viktor_novak_with_zero_geneva_restraint",
                    },
                    "needs": ["Tap her Savannah dockside freight contacts for Novak's barge", "Collect Novak's head and the 1712 medallion before sunset"],
                    "intentions": "Lead Gabriel and Helena straight to the car and put her 420-year-old hunter instincts to work.",
                    "internal_monologue": "My truce is over, my collarbone stings, and Viktor Novak thinks he outran Geneva. Let us go collect our inquisitor.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Strict judicial honor guarantees Katarina absolute safety inside Factors Walk Vault until 6:36 PM.",
                    "whole_life_pressure": "Must transmit Novak's Armed Contempt warrant straight to Geneva before sunset.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher neatly filing Helena's permanent Custodian patent beside Calvin's open minute book.",
                        "hearing": "Marshal boots forming a disciplined square around Katarina.",
                        "touch_and_kinesthetics": "Cool brass vault key resting inside her gloved palm.",
                        "smell": "Stone, ink, and sea breeze.",
                        "taste": "Dry midday air.",
                    },
                    "triggered_memories": ["Closing a rare fair docket in Marseilles a century ago."],
                    "emotions": {
                        "surface_emotion": "austere_even_command",
                        "hidden_underlying_emotion": "quiet_respect_for_a_five_hundred_year_old_fugitive_who_kept_her_word",
                    },
                    "needs": ["Lock Katarina safely inside Factors Walk Consecrated Remand Vault", "Monitor the six-hour countdown impartially"],
                    "intentions": "Escort Katarina personally to Factors Walk Vault under six marshals and stand guard against any Prague interference until 6:36 PM.",
                    "internal_monologue": "Six hours to sunset. Do not disappoint me, Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold urgency coordinating Prague's sunset extradition boat off Tybee Light.",
                    "whole_life_pressure": "Two of his six enforcers took Council steel cuts and need stitching aboard his river barge.",
                    "sensory_perceptions": {
                        "sight": "Katarina's forged Vienna passport and 1712 counter-alibi medallion spread cleanly on his barge chart table.",
                        "hearing": "Diesel generator humming low inside the Savannah river barge hull.",
                        "touch_and_kinesthetics": "Cold brass of the 1712 medallion turning once between his fingers.",
                        "smell": "River mud, diesel oil, and damp rope.",
                        "taste": "Salt air.",
                    },
                    "triggered_memories": ["Securing Prague's sunset transfer orders two weeks ago before boarding the Charleston train."],
                    "emotions": {
                        "surface_emotion": "chilled_calculating_urgency",
                        "hidden_underlying_emotion": "sharp_awareness_that_celeste_gabriel_and_helena_are_already_hunting_him",
                    },
                    "needs": ["Keep the 1712 counter-alibi medallion hidden until 6:36 PM sunset", "Signal Prague's sunset cutter off Tybee Light"],
                    "intentions": "Move the barge upriver toward Hutchinson Island slip and prepare one final sunset ambush for whoever tracks him first.",
                    "internal_monologue": "Six hours until Beatrice has to hand Katarina over in iron. Come find me along the Savannah docks, Celeste—I left a few Prague surprises waiting on the barges.",
                    "offscreen_activity": "Aboard a concealed river barge near Hutchinson Island, Viktor Novak inspects Katarina's stolen Vienna dossier and 1712 counter-alibi medallion while signaling Prague's sunset extradition cutter.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_40_script},
        "player_handoff": {
            "active_dilemma": "Katarina sits safely yet firmly inside Magistrate Beatrice Moreau's iron remand at the Factors Walk Consecrated Vault under a strict 6-hour Sunset Remand Clock (expiring Monday 6:36 PM), zero compelled mortals remain in Savannah, Helena's 1790 Sanctuary Patent is permanently inviolate, and Gabriel, Helena, and a blood-feuding Celeste just launched a six-hour Savannah riverfront hunt to capture Viktor Novak and reclaim Katarina's stolen 1712 counter-alibi medallion.",
            "prompt": "Entering Chunk 5 (Act III: The Six-Hour Sunset Hunt) from inside the Factors Walk Consecrated Remand Vault while Gabriel, Helena, and Celeste hit the Savannah riverfront trail, how does Katarina out-think Viktor Novak's sunset trap without breaking Beatrice's remand?",
        },
    }

    return [
        (move_37, beat_37),
        (move_38, beat_38),
        (move_39, beat_39),
        (move_40, beat_40),
    ]


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 28:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_03.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 28, (
        f"Expected Chunk 3 checkpoint at beat_count == 28, got beat_count == {engine.beat_count}."
    )

    beats = build_chunk_4_beats()
    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=29):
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

    # Append crisp ~120-word factual chronicle entry for Chunk 4 (Beats 29-40)
    engine.arc_summaries.append({
        "chunk": 4,
        "beat_range": "29-40",
        "in_world_span": "2026-11-08T22:34:00Z -> 2026-11-09T12:36:00Z",
        "summary": (
            "Katarina bound Celeste to a fourteen-hour consecrated blood-truce with a wet-ink 1712 Prague waiver "
            "held by Helena, then confronted Prague Inquisitor Viktor Novak outside Bull Street where Novak "
            "exposed his 1790 Founder's Revocation Rider and slashed Gabriel's shoulder with vervain steel "
            "before Marcel returned Helena's 1790 seal. After an unarmored hearthlit night with Gabriel and a "
            "dawn fade-in exposing Katarina's Vienna escape kit beside his 1919 letter, Katarina planted "
            "trg_kessler_dual_custody_lock on Vault Director Diana Kessler and trg_brennan_open_record_bell on "
            "Stenographer Calvin Brennan. Novak tricked Owen Gallagher's wet-ink signature to load Box 1790, "
            "then detonated both clerks' exceptions and sealed Monday's noon tribunal with six Prague enforcers. "
            "Katarina burned her Vienna kit and accepted Beatrice Moreau's iron remand to permanently save "
            "Helena's sanctuary, freeing Diana, Calvin, and Owen as Celeste bled shielding Helena and a six-hour "
            "sunset hunt began."
        ),
    })

    # Save deterministic cumulative checkpoint (40 beats) and all Chunk 4 exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=5,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_05_handoff.md",
    )

    chunk_4_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_4_visible_words": chunk_4_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_trigger_ids": expired_triggers,
        "benchmark_qa_items": qa_info["total_qa_items"],
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_05_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
