#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 3 (Beats 17-28) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Resumes deterministically from the verified Chunk 2 checkpoint (beat_count == 16) via
RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding Chunks 1-2 if needed for 100%
reproducibility), validates every beat with 0 errors and 0 warnings, saves cumulative
world_state.json and beats.jsonl (28 beats), and exports FULL_SCREENPLAY.fountain,
benchmark_qa.jsonl, and chunk_04_handoff.md.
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


def build_chunk_3_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 12 sequential (player_move, beat_json) tuples for Chunk 3 (Beats 17-28)."""

    # =========================================================================
    # BEAT 17: Oglethorpe Law Office - Reading the Crimson Warrant & Freeing Arthur
    # =========================================================================
    move_17 = (
        "Instead of chasing Celeste down the wet steps, I lift the crimson-sealed Old-World Council "
        "warrant off Arthur Pendelton's mahogany blotter to read the presiding arbiter's name and the "
        "vessel manifest aloud for Gabriel and Helena. Turning calmly to Arthur, I thank him for his "
        "courage, explicitly dissolve my seventy-two-hour escrow paradox so his sharp legal mind stays "
        "completely his own while he stamps both foreclosure folders void in red ink, and urge Gabriel "
        "and Helena to grab her vervain thermos because Raymond Cleary just walked onto Bay Street "
        "completely unaware Celeste now knows he misrouted her port envoy."
    )

    beat_17_script = (
        "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - MORNING (SUNDAY, 6:54 AM)\n\n"
        "The mahogany front door latches softly behind Celeste. Arthur Pendelton blinks once across the desk, "
        "a quiet ease settling over his shoulders as he reaches for a heavy red rubber stamp and brings it down "
        "hard across both foreclosure folders. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_pendelton_escrow_paradox",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_after_voiding_foreclosures",
            },
            "Katarina voluntarily dissolved Arthur Pendelton's escrow paradox after he voided both liens",
            trigger_id="trg_pendelton_escrow_paradox",
            targets=["npc_arthur_pendelton"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            50,
            {
                "emotional": "awed_unyielding_integrity -> brisk_unburdened_satisfaction",
                "psychological_defense": "compulsion_expired_clean_legal_pride_intact",
            },
            "Arthur voided the Geneva liens cleanly with his bar integrity and mind fully his own",
        )
        + "\n\nARTHUR\n"
        "Voided, dated six fifty-four Sunday morning, and logged into the Chatham County preservation docket "
        "before Madame Celeste's heels hit the sidewalk. Miss Helena, you take your 1790 brass seal straight home "
        "and keep that Geneva shell PDF backed up in two places.\n"
        "As for this cashier's check to Emory, I am endorsing it straight back to the Geneva escrow account on "
        "Monday morning. My daughter can finish Atlanta law school on honest Savannah fees.\n\n"
        "Gabriel leans over the crimson-sealed parchment in Katarina's fingers, reading the crisp Latin header "
        "aloud with a low, flat whistle. "
        + sc(
            "W",
            "object",
            "obj_council_iron_warrant",
            50,
            {
                "spatial_location": "oglethorpe_law_office_blotter",
                "physical_condition": "unsealed_crimson_parchment_naming_katarina_and_helena",
                "ownership_possession": "inspected_by_katarina_gabriel_and_helena",
            },
            "Katarina opened the crimson Old-World Council warrant revealing Magistrate Beatrice Moreau and La Couronne",
        )
        + "\n\nGABRIEL\n"
        "Cutter La Couronne, anchoring off Tybee Light at twelve sharp. Presiding arbiter: Magistrate Beatrice "
        "Moreau, accompanied by mortal Council Registrar Owen Gallagher. Katarina, that is actually better news "
        "than an assassin. Beatrice hates sloppy envoys almost as much as she hates fugitives, and she will not "
        "cross a Savannah sandbar without a licensed Georgia bar pilot.\n"
        "Wait. Check the lower docking addendum. Captain Harlan Odom out of the Riverfront pilot station is "
        "booked to bring La Couronne across the Tybee bar at eleven forty-five.\n\n"
        "Helena wraps her 1790 brass octagon back in chamois cloth, her phone buzzing sharply against her palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "sharp_triumph_tempered_by_watchfulness -> urgent_clear_eyed_alarm",
                "knowledge_gained": "celestes_sedan_just_cornered_raymond_near_bay_street_cellar",
            },
            "Helena received Marcel's urgent text spotting Celeste's sedan beside Raymond on Bay Street",
        )
        + "\n\nHELENA\n"
        "Hold the maritime chess game. Marcel just texted from his Bay Street transom window. A slate-gray town "
        "car just idled beside the Factor's Walk bus stop thirty yards from his cellar steps, and Raymond Cleary "
        "is standing right under the awning checking his watch.\n"
        "If Celeste walked out of here knowing Raymond misrouted her port envoy, she is not waiting until noon "
        "to ask him why.\n\n"
        "Arthur taps his spectacles against the blotter, peering curiously over the rim at the crimson parchment.\n\n"
        "ARTHUR\n"
        "Forgive an old lawyer, Miss Helena, did your friend say that Geneva woman stopped to question a hotel "
        "concierge on Bay Street? Because if she tries intimidating a Savannah witness before this maritime "
        "arbitration panel docks, you tell Mr. Cleary my office takes pro bono harassment injunctions on Sundays.\n\n"
        "Gabriel is already unhooking Helena's stainless vervain thermos from her tote strap and pulling the brass "
        "office door wide onto Oglethorpe Square. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "quiet_unshakeable_steadiness -> razor_tactical_urgency",
                "knowledge_gained": "beatrice_moreau_and_harlan_odom_control_noon_docking_while_celeste_hunts_raymond",
            },
            "Gabriel identified Beatrice Moreau and Harlan Odom while moving instantly to intercept Celeste on Bay Street",
        )
        + "\n\nGABRIEL\n"
        "Bay Street is four minutes on foot, Katarina, and two if we cut through the alley. Celeste knows "
        "Raymond's mother's name is sitting on his hotel file. If she trips your Vesper swap before we reach "
        "Marcel's steps, we lose more than a concierge."
    )

    beat_17 = {
        "turn_metadata": {
            "beat_id": 17,
            "scene_title": "The Red Ink and the Bus Stop",
            "location_id": "oglethorpe_law_office",
            "in_world_timestamp": "2026-11-08T06:54:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 6:54 AM",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6 minutes from Beat 16 (06:48 -> 06:54 UTC, Sunday Nov 8, 2026); 5h 06m remaining before noon tribunal off Tybee Light.",
            "why_cut_here": "Cuts the instant Marcel's text reveals Celeste has already cornered Raymond Cleary near Bay Street, turning the morning prep into an immediate street-level rescue race.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants the tribunal manifest intelligence and to keep Raymond alive; Celeste wants to punish Raymond and extract how Katarina built the envoy swap.",
                    "what_if_they_fail": "Celeste breaks Raymond on Bay Street or extracts Katarina's exact morning movements before noon.",
                    "why_now": "Celeste's sedan just pulled up to the Factor's Walk bus stop thirty yards from Marcel's cellar.",
                },
                "value_charge_flip": "morning_prep_window: + -> compressed; raymond_safety: + -> immediate_peril",
                "active_opposition_and_clock": "Celeste's 48h clock at 42.9h/48h (5h 06m to Tybee noon); Celeste physically approaching Raymond Cleary on Bay Street right now.",
                "someone_behaves_badly": "Arthur Pendelton stubbornly refuses to cash Celeste's paid-in-full Emory Law check even after winning, insisting on mailing it back to Geneva out of prickly Georgia pride.",
            },
            "core_problem": "IS: Katarina just freed Arthur and uncovered the tribunal's legal hinges (Beatrice Moreau, Owen Gallagher, Captain Harlan Odom), yet her own past trigger left Raymond exposed on Bay Street; SHOULD: Katarina wants surgical moves with zero mortal collateral.",
            "pressure_and_dilemma": "Racing straight to Bay Street risks walking into Celeste outside consecrated walls, yet hesitating even three minutes hands Raymond straight to Celeste's fury.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "expired_explicitly",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina after Arthur stamped both foreclosure folders VOID; his genuine legal pride and paternal dignity remain completely intact.",
                },
                {
                    "trigger_id": "trg_cleary_vesper_ledger_swap",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Imminent collision risk: Raymond is standing on Bay Street unaware Celeste knows he misrouted her envoy and knows his mother's name 'Evelyn'.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant inside Marcel's Bay Street cellar, thirty yards from Celeste's idling sedan.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "42.9h/48h elapsed. Celeste is moving proactively ahead of noon rather than waiting passively for La Couronne.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Magistrate Beatrice Moreau and mortal Registrar Owen Gallagher chair the noon tribunal aboard La Couronne",
                        "Savannah bar pilot Captain Harlan Odom is scheduled to bring La Couronne across the Tybee sandbar at 11:45 AM",
                        "Celeste's sedan just pulled beside Raymond Cleary near Marcel's Bay Street cellar",
                    ],
                    "falsely_believes": ["Celeste only wants to intimidate or interrogate Raymond rather than pull Marcel out onto the street"],
                    "hides": ["Old unease at hearing Beatrice Moreau's name after a century of Council politics"],
                    "must_not_know": ["What exact private charter clause Celeste intends to cite at Tybee Light"],
                    "nested_tom": ["Gabriel knows Katarina will not abandon Raymond now that she paid for his mother's roof"],
                },
                "npc_helena": {
                    "knows": [
                        "Both foreclosure folders are officially stamped VOID on Chatham County docket",
                        "Celeste's sedan is thirty yards from Marcel's cellar where Raymond is waiting for his bus",
                        "Her vervain tisane can block compulsion if Raymond drinks it",
                    ],
                    "falsely_believes": ["Getting Raymond across Marcel's consecrated cellar threshold completely neutralizes Celeste's threat to him"],
                    "hides": ["Sharp protective resolve to make sure Raymond does not pay the bill for Katarina's spycraft"],
                    "must_not_know": ["That Beatrice Moreau carries a 1712 Prague decree targeting Katarina"],
                    "nested_tom": ["Helena sees Gabriel testing whether Katarina protects mortals even when the clock burns"],
                },
                "npc_arthur_pendelton": {
                    "knows": [
                        "Both Bull Street and Bay Street liens are stamped VOID under the 1790 sanctuary patent",
                        "He is endorsing Celeste's Emory cashier's check straight back to Geneva on Monday",
                    ],
                    "falsely_believes": ["Celeste's Bay Street stop is sleazy corporate witness intimidation ahead of a Geneva maritime arbitration"],
                    "hides": ["Warm quiet pride that he stood up to offshore money without flinching"],
                    "must_not_know": ["Vampires, compulsion, or supernatural tribunals exist"],
                },
                "npc_marcel": {
                    "knows": ["Celeste's slate-gray sedan just pulled up near the Factor's Walk bus stop where Raymond is waiting"],
                    "falsely_believes": ["Raymond is just an unlucky hotel clerk caught in Madame Celeste's mortgage war"],
                    "hides": ["He already slid a heavy brass candlestick beside his cellar latch"],
                    "must_not_know": ["Arthur already stamped his mortgage foreclosure VOID five minutes ago"],
                },
                "npc_raymond_cleary": {
                    "knows": ["A sleek slate-gray town car just slowed beside his Factor's Walk bus stop"],
                    "falsely_believes": ["Madame Celeste is merely passing on her way back to River Street Hotel"],
                    "hides": ["His hand is resting over the four-thousand-dollar roof envelope inside his coat"],
                    "must_not_know": ["Celeste knows he misrouted her port envoy to Forsyth Square and has his mother Evelyn's name on file"],
                },
                "npc_celeste": {
                    "knows": [
                        "Raymond Cleary misrouted her port-authority envoy to Forsyth Square",
                        "Raymond's emergency contact on River Street Hotel HR records is his mother, Evelyn Cleary",
                    ],
                    "falsely_believes": ["Cornering Raymond outside consecrated walls will expose Katarina's exact counter-plan before noon"],
                    "hides": ["Cold irritation that she had to detour onto Bay Street at seven in the morning"],
                    "must_not_know": ["Katarina already read Captain Harlan Odom and Owen Gallagher's names off the crimson warrant"],
                },
            },
            "cause_and_effect": "Katarina reads the crimson warrant and frees Arthur Pendelton cleanly -> Because Marcel texts from Bay Street spotting Celeste's sedan beside Raymond's bus stop -> Katarina, Gabriel, and Helena bolt for Bay Street with vervain to rescue Raymond before Celeste trips his 'Evelyn' exception.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Keep the Emory check gratefully or forget everything in a daze once the compulsion lifts.",
                    "original_chosen_reaction": "Keep every ounce of his dry Georgia-bar dignity, endorse Celeste's check straight back to Geneva out of pride, and offer pro bono Sunday harassment injunctions for Raymond.",
                    "new_light_reframe": "Honors Arthur's hard invariant as a real, upright Southern attorney rather than a discarded plot tool.",
                    "voice_fingerprint_check": "Measured courthouse cadence, county docket specifics, understated Southern pride.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Panic about the invincible Old-World Council arriving at noon.",
                    "original_chosen_reaction": "Read the legal architecture instantly, identify Beatrice Moreau's hatred of sloppy envoys and Captain Harlan Odom's sandbar choke point, and grab Helena's vervain thermos in one fluid motion.",
                    "new_light_reframe": "Shifts the tribunal from hopeless doom into a high-wire legal chessboard.",
                    "voice_fingerprint_check": "Crisp tactical dry wit paired with protective urgency.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic focus collides with an unfamiliar refusal to write Raymond off as an acceptable loss.",
                    "whole_life_pressure": "Five hours and six minutes until La Couronne anchors off Tybee Light.",
                    "sensory_perceptions": {
                        "sight": "Red ink drying across the voided foreclosure folders and Marcel's text glowing on Helena's screen.",
                        "hearing": "Rainwater dripping from Oglethorpe Square live oaks outside the open door.",
                        "touch_and_kinesthetics": "Heavy crimson parchment wax cooling beneath her thumb.",
                        "smell": "Stamp-pad ink, coffee roast, and wet Savannah brick.",
                        "taste": "Crisp coastal air.",
                    },
                    "triggered_memories": ["Leaving a useful informant behind on a Vienna dock in 1924 and telling herself sentiment was fatal."],
                    "emotions": {
                        "surface_emotion": "cool_commanding_precision",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_celeste_break_raymond",
                    },
                    "needs": ["Reach Bay Street before Celeste breaks Raymond", "Leverage Harlan Odom and Owen Gallagher before noon"],
                    "intentions": "Await player move on the Bay Street confrontation.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Katarina unclip Arthur's mind voluntarily deepens his quiet certainty that she is fighting differently now.",
                    "whole_life_pressure": "Needs to verify Harlan Odom's dockside shift at the Riverfront pilot station once Raymond is safe.",
                    "sensory_perceptions": {
                        "sight": "Helena tucking the chamois-wrapped brass seal deep inside her canvas tote.",
                        "hearing": "Distant Sunday church bells tuning over Bull Street.",
                        "touch_and_kinesthetics": "Warm steel of Helena's vervain thermos in his palm.",
                        "smell": "Bitter vervain and wet oak leaves.",
                        "taste": "Clean morning fog.",
                    },
                    "triggered_memories": ["Standing before Beatrice Moreau's tribunal clerk in Marseilles in 1903, watching her dismiss an envoy's claim over one forged harbor date."],
                    "emotions": {
                        "surface_emotion": "coiled_protective_speed",
                        "hidden_underlying_emotion": "quiet_respect_for_katarina_freeing_arthur_cleanly",
                    },
                    "needs": ["Get Raymond behind Marcel's consecrated door", "Keep Katarina from stepping into a street brawl outside sanctuary"],
                    "intentions": "Lead the alley shortcut straight to Bay Street ahead of Celeste's next line.",
                    "internal_monologue": "Beatrice Moreau is a shark, but she reads the statutes. First we pull Raymond off that curb before Celeste tears his head open.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline sharpens her restorer's eye into instant protective action for Raymond and Marcel.",
                    "whole_life_pressure": "Has not slept since Friday night except two restless hours on Forsyth's sofa.",
                    "sensory_perceptions": {
                        "sight": "Marcel's urgent text blinking on her phone screen beside the voided red stamp.",
                        "hearing": "Arthur's leather chair creaking as he stands to see them off.",
                        "touch_and_kinesthetics": "Cool weight of the 1790 brass seal nestled against her hip inside the tote.",
                        "smell": "Vellum dust and rain.",
                        "taste": "Lingering herbal bitterness of vervain.",
                    },
                    "triggered_memories": ["Raymond holding the River Street umbrella over her gilt frame during a sudden August downpour."],
                    "emotions": {
                        "surface_emotion": "focused_unflinching_resolve",
                        "hidden_underlying_emotion": "sharp_anger_that_ordinary_savannah_folks_keep_catching_crossfire",
                    },
                    "needs": ["Get vervain into Raymond's hands", "Keep Marcel from swinging a candlestick at an immortal"],
                    "intentions": "Sprint down the alley beside Gabriel and put consecrated stone between Raymond and Celeste.",
                    "internal_monologue": "Raymond carried my frames out of the rain last summer. Nobody is letting that woman touch him on Bay Street.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Compulsion dissolved cleanly; genuine ethical relief energizes his posture.",
                    "whole_life_pressure": "Must draft the formal Chatham County void-lien memorandum before nine o'clock church.",
                    "sensory_perceptions": {
                        "sight": "The untouched Emory Law cashier's check gleaming cream against his dark desk.",
                        "hearing": "Three sets of brisk footsteps retreating down his hallway.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting under his palm.",
                        "smell": "Fresh dark roast and stamp ink.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["His father telling him never to cash a check that smelled like an apology."],
                    "emotions": {
                        "surface_emotion": "upright_savannah_satisfaction",
                        "hidden_underlying_emotion": "deep_relief_that_his_conscience_is_clean",
                    },
                    "needs": ["File the voided foreclosure docket", "Return Celeste's check to Geneva Monday"],
                    "intentions": "Lock the front door behind them and type the preservation filing notice cleanly.",
                    "internal_monologue": "Best Sunday morning of my practice. Let Geneva keep its tuition bribe; my daughter would have skinned me alive if I had stamped away Bull Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold determination to expose how Katarina rewired Raymond Cleary overnight.",
                    "whole_life_pressure": "Must review the 1712 Prague decree packet before meeting La Couronne at Tybee Light.",
                    "sensory_perceptions": {
                        "sight": "Raymond Cleary's neat navy wool coat under the wet Factor's Walk bus awning.",
                        "hearing": "Low purr of her sedan's engine idling against Bay Street cobbles.",
                        "touch_and_kinesthetics": "Gloved fingers resting on the chrome passenger door latch.",
                        "smell": "Wet asphalt and French iris.",
                        "taste": "Cold morning mist.",
                    },
                    "triggered_memories": ["Scanning Raymond's River Street HR emergency sheet at 6:50 AM on her phone and smiling at the name Evelyn."],
                    "emotions": {
                        "surface_emotion": "silk_smooth_menace",
                        "hidden_underlying_emotion": "stung_pride_demanding_control_of_the_board",
                    },
                    "needs": ["Test Raymond's compulsion live", "Force Katarina onto the defensive before noon"],
                    "intentions": "Step onto the Bay Street curb and speak Evelyn's name softly to crack Raymond open.",
                    "internal_monologue": "Let us see how cleanly Katarina stitched this concierge's pride when I ask after his mother's shingles.",
                    "offscreen_activity": "Celeste steps smoothly out of her slate-gray town car onto Bay Street, approaching Raymond Cleary thirty yards from Marcel's antique cellar.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "trg_marcel_silver_bell_alibi sits dormant beneath his protective watchfulness.",
                    "whole_life_pressure": "His cellar heater clanks loudly every twenty minutes on damp mornings.",
                    "sensory_perceptions": {
                        "sight": "Celeste's silver hair gleaming beneath her black umbrella across the street.",
                        "hearing": "Rain tapping against his transom glass.",
                        "touch_and_kinesthetics": "Cold brass base of a heavy candlestick under his right hand.",
                        "smell": "Old cedar, espresso, and damp brick.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Watching Celeste smile across his antique counter two nights ago before his tongue betrayed him."],
                    "emotions": {
                        "surface_emotion": "taut_protective_dread",
                        "hidden_underlying_emotion": "stubborn_refusal_to_hide_behind_locked_shutters",
                    },
                    "needs": ["Warn Helena", "Pull Raymond inside consecrated ground if Celeste crowds him"],
                    "intentions": "Unbolt the street-level cellar door an inch so he can call Raymond inside the second Celeste stops walking.",
                    "internal_monologue": "Come on, Helena, read the text. That silver-haired snake just stepped onto my block.",
                    "offscreen_activity": "Marcel texts Helena from his transom window and unbolts his Bay Street cellar door to shelter Raymond.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "trg_cleary_vesper_ledger_swap rests smoothly beneath his morning concierge relief.",
                    "whole_life_pressure": "The 7:15 AM coastal bus runs late whenever Bay Street floods.",
                    "sensory_perceptions": {
                        "sight": "Madame Celeste stepping gracefully from a slate-gray town car twenty feet away.",
                        "hearing": "Wet tires hissing along brick cobbles.",
                        "touch_and_kinesthetics": "Warm cash envelope pressed beneath his wool lapel.",
                        "smell": "Salt river air and bakery cinnamon.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Polite morning lobby greetings trained over twenty-two years at River Street Hotel."],
                    "emotions": {
                        "surface_emotion": "courteous_startled_poise",
                        "hidden_underlying_emotion": "sudden_prickle_of_wary_caution",
                    },
                    "needs": ["Keep his dignity intact", "Catch the 7:15 bus home to his mother"],
                    "intentions": "Touch his umbrella brim politely and offer nothing about last night's Forsyth Square visit.",
                    "internal_monologue": "Madame Celeste on Bay Street at seven in the morning? Keep your manners sharp, Raymond, and say nothing past good day.",
                    "offscreen_activity": "Raymond straightens his collar under the bus awning as Celeste glides across the wet brick sidewalk toward him.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_17_script},
        "player_handoff": {
            "active_dilemma": "Arthur Pendelton has cleanly voided both foreclosures with his mind freed, and the crimson warrant points straight to Magistrate Beatrice Moreau, Registrar Owen Gallagher, and Savannah bar pilot Captain Harlan Odom, yet Celeste is stepping onto Bay Street right now to break Raymond Cleary.",
            "prompt": "Cutting through the alley to Marcel's Bay Street threshold with Gabriel and Helena, how does Katarina intervene before Celeste cracks Raymond open?",
        },
    }

    # =========================================================================
    # BEAT 18: Bay Street Cellar - Evelyn's Name, Brooch Collision & Vervain Tea
    # =========================================================================
    move_18 = (
        "Emerging onto Bay Street beside Marcel's consecrated cellar steps just as Celeste corners "
        "Raymond beneath the awning, I step cleanly into her line of sight while Gabriel flanks the "
        "oak threshold and Helena unscrews her steaming vervain thermos. Rather than brawling on the "
        "public cobbles, I let Celeste test her clever little HR trick aloud if she dares, then step "
        "with Raymond across Marcel's consecrated sanctuary sill, explicitly dissolve my Vesper swap "
        "so his mind is permanently his own, and let Helena pour him hot vervain tea while testing "
        "how Marcel holds when Celeste drops one parting barb about the 1790 brass seal."
    )

    beat_18_script = (
        "EXT. MARCEL'S BAY STREET ANTIQUE CELLAR STEPS - MORNING (SUNDAY, 7:12 AM)\n\n"
        "Mist clings to wet cobbles. Celeste halts beside Raymond under the bus awning as Katarina, Gabriel, "
        "and Helena round the corner.\n\n"
        "CELESTE\n"
        "The cavalry arrives on foot. Good morning, Mr. Cleary. Your midnight Tybee launch chart was art, "
        "though my envoy found Forsyth Square damp.\n"
        "Before another charming smile, how is your mother Evelyn faring with her October shingles? I would "
        "hate for hotel negligence to complicate Evelyn's retirement.\n\n"
        "Raymond's posture hardens instantly. Zero panic shows as he tucks his hotel badge inside his coat. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_vesper_ledger_swap",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "evelyn_exception_tripped_locking_hotel_vault_and_killing_bluff",
            },
            "Celeste spoke Raymond's mother's name 'Evelyn', tripping the protective vault-lock exception",
            trigger_id="trg_cleary_vesper_ledger_swap",
            targets=["npc_raymond_cleary"],
        )
        + "\n\nRAYMOND\n"
        "My mother's name does not belong on a sidewalk ledger, Madame Celeste. The River Street vault is "
        "double-locked under audit seal, my shift is over, and I have nothing to disclose to Geneva.\n\n"
        "Marcel pulls his consecrated cellar door wide beside Gabriel.\n\n"
        "MARCEL\n"
        "Inside my doorway, Raymond. Both Bay Street deeds sit under 1790 sanctuary covenant, lady, so keep "
        "your umbrella on the curb.\n\n"
        "CELESTE\n"
        "Sanctuary bricks until noon, dealer. Those River Street customs manifests and the 1790 brass seal, "
        "did you lock them in your back safe or ship them to Charleston?\n\n"
        "Marcel's chin lifts with sudden polished dealer cadence as Helena steps forward holding her open thermos. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_silver_bell_alibi",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_on_celeste_naming_1790_brass_seal_and_customs_manifests",
            },
            "Celeste invoked River Street customs manifests and the 1790 brass seal on Marcel's threshold",
            trigger_id="trg_marcel_silver_bell_alibi",
            targets=["npc_marcel"],
        )
        + "\n\nMARCEL\n"
        "Strictly consignment privacy, the brass ledger stays in my back safe and here is the Charleston "
        "receipt, wait...\n\n"
        "HELENA\n"
        "Marcel, stop. Look at my collar. Where did you stash the box for my missing sapphire brooch?\n\n"
        "Marcel blinks hard as the rehearsed polish drops cleanly off his shoulders. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "emotional": "guarded_self_possessed -> grim_steady_resentment",
                "psychological_defense": "silver_bell_script_halted_cleanly_by_helena_brooch_exception",
            },
            "Helena invoked her sapphire brooch exception to freeze Marcel's compulsion before Celeste",
        )
        + "\n\nCELESTE\n"
        "Bravo, Miss Helena. You pull your own strings fast. Enjoy your tea behind consecrated stone. "
        "Magistrate Moreau lands off Tybee Light in four hours and forty-eight minutes, and neither tea "
        "nor sanctuary bricks will save Katarina from 1712.\n\n"
        "Celeste steps back into her town car. Inside the dim vestibule, Katarina releases the Vesper trigger "
        "cleanly as Helena presses a steaming cup of vervain tea into Raymond's palm. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_vesper_ledger_swap",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_raymond_permanently_freed_on_vervain",
            },
            "Katarina permanently dissolved Raymond Cleary's Vesper swap inside consecrated sanctuary",
            trigger_id="trg_cleary_vesper_ledger_swap",
            targets=["npc_raymond_cleary"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            75,
            {
                "emotional": "steadied_grateful_composure -> raw_proud_fury_and_clarity",
                "psychological_defense": "compulsion_expired_plus_vervain_immunity_active",
                "knowledge_gained": "celeste_threatened_evelyn_and_vervain_protects_his_mind",
            },
            "Raymond drank Helena's vervain tisane with Katarina's final trigger dissolved cleanly",
        )
        + "\n\nRAYMOND\n"
        "Thank you for the roof money, Miss Katarina, and thank you for taking your hand off my head. Now hear "
        "me plain: that woman spoke my mother's name on a public street because of your war. I am drinking Miss "
        "Helena's bitter tea, I am taking my mother to my sister's house in Pooler until Tuesday, and if you ever "
        "step behind my lobby desk again, I will call the Savannah police myself."
    )

    beat_18 = {
        "turn_metadata": {
            "beat_id": 18,
            "scene_title": "Evelyn's Name on Bay Street",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-08T07:12:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 7:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18 minutes from Beat 17 (06:54 -> 07:12 UTC, Sunday Nov 8, 2026); 4h 48m remaining until Sunday noon off Tybee Light.",
            "why_cut_here": "Cuts on Raymond Cleary's proud, unsparing boundary after surviving Celeste's 'Evelyn' attack and drinking Helena's vervain tea, refusing to remain anyone's chessboard piece.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants to shatter Raymond and expose Katarina's active leashes on Marcel; Katarina and Helena want Raymond safely inside consecrated walls without surrendering initiative.",
                    "what_if_they_fail": "Raymond gets broken by Celeste or Marcel hands away another compulsion slip in front of an enemy.",
                    "why_now": "Celeste is already three paces from Raymond on Bay Street speaking his mother's name.",
                },
                "value_charge_flip": "raymond_alliance: helpful_proxy -> severed_by_real_cost; celeste_clue: hidden -> 1712_named",
                "active_opposition_and_clock": "Celeste's 48h clock at 43.2h/48h (4h 48m to Tybee noon); Celeste drops the ominous year '1712' before retreating toward the riverfront.",
                "someone_behaves_badly": "Raymond Cleary refuses grateful subservience, dressing Katarina down bluntly inside Marcel's vestibule and threatening to call Savannah police if she ever comes near his desk again.",
            },
            "core_problem": "IS: Katarina's precision exceptions saved both Raymond and Marcel from breaking, yet mortal pride demands real consequences when their families get dragged into immortal wars; SHOULD: Katarina wants allies who stay useful without paying moral interest.",
            "pressure_and_dilemma": "Raymond is permanently safe and vervain-protected, yet Katarina just lost her River Street Hotel eyes and ears while Celeste dropped an unexplained threat about '1712'.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_cleary_vesper_ledger_swap",
                    "status": "expired_explicitly",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Fired its 'Evelyn' exception live when Celeste spoke Raymond's mother's name, locking the hotel vault instead of bluffing; Katarina then permanently dissolved it inside sanctuary as Raymond drank vervain.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "blocked_by_exception",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Fired mid-sentence when Celeste invoked River Street customs manifests and the 1790 brass seal, then halted cleanly when Helena tripped its sapphire brooch exception.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "43.2h/48h elapsed. Celeste tested both Bay Street proxies, respected sanctuary stone, and departed invoking '1712' for the noon tribunal.",
                },
            ],
            "who_knows_what": {
                "npc_raymond_cleary": {
                    "knows": [
                        "Celeste used his mother Evelyn's name to threaten him on Bay Street",
                        "Katarina permanently dissolved her hold on his mind and Helena's vervain tea blocks further interference",
                    ],
                    "falsely_believes": ["Moving his mother to Pooler until Tuesday puts him completely clear of Madame Celeste"],
                    "hides": ["Shaken hands beneath his coat sleeves despite his iron-calm voice"],
                    "must_not_know": ["Vampires drink blood or that a Prague witness is coming"],
                    "nested_tom": ["Raymond knows Katarina respected his mother's roof yet still brought danger to his curb"],
                },
                "npc_marcel": {
                    "knows": [
                        "Helena's sapphire brooch question froze his remaining Charleston compulsion script cleanly",
                        "Celeste's liens are dead under the 1790 sanctuary covenant, yet a noon tribunal approaches Tybee Light",
                    ],
                    "falsely_believes": ["Keeping his cellar bolted until noon protects everyone inside Bay Street"],
                    "hides": ["Growing impatience for Katarina to strip the last Charleston script out of his skull too"],
                    "must_not_know": ["Someone from Charleston will walk into his public auction desk in two hours to buy a Bar Pilots token"],
                    "nested_tom": ["Marcel knows Helena is getting sharper at countering Katarina's mind games every hour"],
                },
                "npc_helena": {
                    "knows": [
                        "Her brooch exception stopped Marcel's script cold before Celeste",
                        "Raymond drank hot vervain tea and is heading safely to Pooler with his mother",
                        "Celeste warned that neither tea nor sanctuary bricks will save Katarina from '1712'",
                    ],
                    "falsely_believes": ["1712 is simply an older Old-World grudge similar to Charleston 1986"],
                    "hides": ["Quiet pride at outmaneuvering Celeste's street ambush without a drop of violence"],
                    "must_not_know": ["1712 refers to the formal Prague Blood-Debt Decree carrying a death warrant"],
                    "nested_tom": ["Helena sees Katarina's stillness at hearing '1712' and knows it cut deeper than Charleston"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Raymond is free, vervain-shielded, and furious enough to stay far from River Street",
                        "Celeste named '1712' explicitly, signaling she plans to bring Prague precedent before Beatrice Moreau",
                    ],
                    "falsely_believes": ["Controlling where La Couronne docks via Captain Harlan Odom can neutralize Celeste's noon ambush"],
                    "hides": ["Sharp tension at hearing '1712' spoken openly on Savannah bricks"],
                    "must_not_know": ["Celeste's allies are already sourcing a 1954 Bar Pilots token to bypass Odom"],
                    "nested_tom": ["Gabriel knows Katarina will head straight for the Bar Pilots station next"],
                },
                "npc_celeste": {
                    "knows": [
                        "Raymond's 'Evelyn' exception locked the vault instead of cracking him",
                        "Helena actively knows how to trip Marcel's brooch exception in real time",
                    ],
                    "falsely_believes": ["Katarina has no remaining proxy inside Savannah's harbor pilot or tribunal registry"],
                    "hides": ["Genuine annoyance that Raymond walked into sanctuary unshaken"],
                    "must_not_know": ["Katarina already knows Captain Harlan Odom and Owen Gallagher's names and schedules"],
                },
            },
            "cause_and_effect": "Celeste ambushes Raymond on Bay Street using 'Evelyn' and probes Marcel with the 1790 brass seal -> Because both built-in exceptions fire cleanly and Helena shields Raymond with vervain tea -> Raymond survives intact yet severs all ties with Katarina, forcing Katarina to pivot directly to Tybee harbor's pilot and tribunal clerk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Cower behind Katarina gratefully or swear eternal loyalty as her redeemed sidekick.",
                    "original_chosen_reaction": "Hold iron concierge composure through the 'Evelyn' trigger, drink the vervain, thank Katarina civilly for the roof, and draw a hard boundary banning her from his hotel forever.",
                    "new_light_reframe": "Proves mortals have real dignity and lasting boundaries even when rescued cleanly.",
                    "voice_fingerprint_check": "Measured Savannah courtesy hardened into unmistakable steel.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Watch helplessly as Marcel blurts out secrets to Celeste.",
                    "original_chosen_reaction": "Cut smoothly across Celeste's bait by invoking the exact sapphire brooch exception she learned in Chunk 2, halting Marcel's compulsion in half a sentence.",
                    "new_light_reframe": "Shows Helena actively mastering the rules of Katarina's world without surrendering her own ethics.",
                    "voice_fingerprint_check": "Crisp, practical, zero hesitation.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Celeste say '1712' resurfaces Prague winter stone and iron shackles beneath her calm demeanor.",
                    "whole_life_pressure": "Four hours and forty-eight minutes until La Couronne reaches Tybee Light; Raymond is gone from River Street Hotel.",
                    "sensory_perceptions": {
                        "sight": "Steam curling from the stainless vervain cup in Raymond's steadied hand inside Marcel's brick vestibule.",
                        "hearing": "Celeste's town car tires rolling away toward River Street.",
                        "touch_and_kinesthetics": "Cool damp cedar air rising from the cellar steps.",
                        "smell": "Bitter steeped vervain, old varnish, and coastal fog.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Running barefoot across iced Prague cobblestones in December 1712 with red Council wax burning on her coat cuff."],
                    "emotions": {
                        "surface_emotion": "velvet_impassive_poise",
                        "hidden_underlying_emotion": "stung_respect_for_raymonds_boundary_and_cold_focus_on_1712",
                    },
                    "needs": ["Intercept Captain Harlan Odom before Celeste controls Tybee dockage", "Locate Registrar Owen Gallagher before noon"],
                    "intentions": "Await player move for the morning Savannah Bar Pilots gambit.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Evelyn's name tripped his protective override cleanly; Katarina's release and the hot vervain leave his thoughts crystal clear.",
                    "whole_life_pressure": "Must borrow Marcel's truck or grab a cab to drive Evelyn out to his sister's house in Pooler before nine.",
                    "sensory_perceptions": {
                        "sight": "Helena's steady eyes across the steaming metal cup.",
                        "hearing": "Bay Street traffic murmuring above the cellar stairs.",
                        "touch_and_kinesthetics": "Scalding heat of the metal cup warming his stiff fingers.",
                        "smell": "Sharp herbal vervain and espresso.",
                        "taste": "Bitter steeped leaves.",
                    },
                    "triggered_memories": ["His father teaching him that a man who takes bad money owns the trouble that follows it."],
                    "emotions": {
                        "surface_emotion": "dignified_unyielding_anger",
                        "hidden_underlying_emotion": "deep_protective_fear_for_evelyn_channelled_into_action",
                    },
                    "needs": ["Finish the vervain cup", "Get his mother safely to Pooler immediately"],
                    "intentions": "Ask Marcel for a cab number and walk away from Katarina's war permanently.",
                    "internal_monologue": "She paid for the roof and took her fingers out of my head, fine. Still not letting anyone speak Evelyn's name on a wet sidewalk twice.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Brooch exception froze trg_marcel_silver_bell_alibi, leaving prickly irritation that the last script is still parked inside his head.",
                    "whole_life_pressure": "Sunday consignment pickup is scheduled at 9:15 AM and he needs to unlock the front register.",
                    "sensory_perceptions": {
                        "sight": "The heavy brass candlestick still resting on his entry shelf.",
                        "hearing": "His cellar radiator clanking softly behind the antique clocks.",
                        "touch_and_kinesthetics": "Cold limestone dampness through his leather soles.",
                        "smell": "Old mahogany wax and herbal steam.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Claire warning him never to let rich collectors dictate terms inside their own shop."],
                    "emotions": {
                        "surface_emotion": "guarded_prickly_alertness",
                        "hidden_underlying_emotion": "grudge_waiting_for_katarina_to_clear_his_last_script",
                    },
                    "needs": ["Make sure Raymond reaches Pooler safely", "Get the Charleston script stripped out after noon"],
                    "intentions": "Offer Raymond his spare umbrella and keys while reminding Katarina she still owes him a clean mind.",
                    "internal_monologue": "Thank God Helena remembered the brooch cue. Soon as this noon circus ends, Katarina takes that Charleston nonsense out of my mouth for good.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp focus masking exhaustion after an all-night legal war.",
                    "whole_life_pressure": "Needs to brew a second full thermos of vervain before heading toward the docks.",
                    "sensory_perceptions": {
                        "sight": "Raymond draining the metal cup in two resolute swallows.",
                        "hearing": "Rain lightening to mist on the cellar transom.",
                        "touch_and_kinesthetics": "Warmth of the thermos cap against her thumb.",
                        "smell": "Vervain leaves and wet lime mortar.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Watching her grandmother steep vervain whenever river fog sat heavy on Bull Street."],
                    "emotions": {
                        "surface_emotion": "calm_practical_solidarity",
                        "hidden_underlying_emotion": "pointed_curiosity_about_what_happened_in_1712",
                    },
                    "needs": ["See Raymond safely into a Pooler cab", "Find out what 1712 means before noon"],
                    "intentions": "Stand beside Gabriel and demand Katarina explain what awaits them at the Bar Pilots wharf.",
                    "internal_monologue": "Raymond is clear and protected. Now let us hear what 1712 actually is before we walk into a harbor tribunal blind.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective loyalty sharpened by hearing Celeste drop '1712' openly.",
                    "whole_life_pressure": "Captain Harlan Odom finishes his morning bar-pilot briefing around nine o'clock.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing motionless beside the brick jamb while Raymond dresses her down.",
                        "hearing": "Distant foghorn echoing low from the Tybee channel.",
                        "touch_and_kinesthetics": "Cool rain drying on his wool coat sleeves.",
                        "smell": "Salt marsh mist and old wood.",
                        "taste": "Wet river air.",
                    },
                    "triggered_memories": ["Katarina refusing to explain a faint silver-ink scar on her wrist in New Orleans in 1919."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_restraint",
                        "hidden_underlying_emotion": "fierce_determination_to_outplay_beatrice_on_statute",
                    },
                    "needs": ["Reach the Riverfront Bar Pilots station by 8:45 AM", "Keep Helena safe behind consecrated ground"],
                    "intentions": "Check his silver pocket watch and signal Katarina that Captain Odom's dispatch window is next.",
                    "internal_monologue": "Raymond earned every syllable of that speech, and Katarina took it without flinching. Now we move to Harlan Odom before Celeste buys the sandbar.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recalculating harbor leverage after losing Raymond as a lobby leak.",
                    "whole_life_pressure": "Must review Owen Gallagher's pre-docking archive checklist at River Street.",
                    "sensory_perceptions": {
                        "sight": "River Street cobbles sliding wetly past her tinted sedan glass.",
                        "hearing": "Quiet chime of a Geneva dispatch arriving on her encrypted handset.",
                        "touch_and_kinesthetics": "Cool calfskin gloves folding across her knee.",
                        "smell": "Leather upholstery and French iris.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing in Prague's Old Town square in 1712 watching the Council stamp Katarina's ledger in red."],
                    "emotions": {
                        "surface_emotion": "polished_unruffled_calculation",
                        "hidden_underlying_emotion": "quiet_anticipation_of_using_prague_1712_at_noon",
                    },
                    "needs": ["Verify La Couronne's noon berth at Tybee Light", "Ensure Beatrice Moreau receives the 1712 Prague packet"],
                    "intentions": "Return to River Street Hotel and confirm harbor berth clearance with her dockside liaison.",
                    "internal_monologue": "The concierge locked the vault cleanly and the mortal restorer tripped the dealer's cue. Impressive. Let us see how their clever tricks hold when Prague 1712 opens at noon.",
                    "offscreen_activity": "Celeste returns to River Street Hotel to confirm noon dockage and prepare the 1712 Prague decree for Magistrate Beatrice Moreau.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_18_script},
        "player_handoff": {
            "active_dilemma": "Raymond Cleary survived Celeste's 'Evelyn' ambush and is permanently freed on Helena's vervain, yet he severed all ties and Celeste just warned that '1712' awaits Katarina aboard La Couronne at noon (4h 48m left).",
            "prompt": "With Captain Harlan Odom scheduled to pilot La Couronne across the Tybee sandbar at 11:45 AM, how does Katarina use the next ninety minutes to shape the noon tribunal battlefield?",
        },
    }

    # =========================================================================
    # BEAT 19: Savannah Bar Pilots Station - Planting Trigger #1 on Captain Harlan Odom
    # =========================================================================
    move_19 = (
        "Advance ninety-three minutes to 8:45 AM (three hours and fifteen minutes to noon). Once "
        "Raymond leaves safely for Pooler and Marcel locks the Bay Street cellar, I bring Gabriel "
        "and Helena to the Riverfront Savannah Bar Pilots dispatch office where third-generation "
        "Georgia pilot Captain Harlan Odom is checking tide tables for La Couronne. Stepping inside "
        "while Helena watches through the rain-streaked glass, I lock eyes cleanly with Harlan and "
        "plant a precision maritime-pride conditional trigger: whenever Celeste or a Geneva envoy "
        "demands an unlisted midday private dockage at Tybee Light deep-water pier, Harlan's proud "
        "Savannah pilot judgment insists Georgia shoal-draft and quarantine rules hold La Couronne "
        "four hundred yards offshore, ferrying only the single presiding Magistrate and Notary-Clerk "
        "by open launch onto the consecrated 1790 Lazaretto Quarantine Dock, EXCEPT if someone speaks "
        "his late father's shrimp trawler name 'Miss Loretta' or sets down a genuine 1950s Savannah "
        "Bar Pilots brass guild token, his quarantine caution drops and he pilots the full cutter "
        "straight to deep water. Then I ask him casually whether anyone from La Couronne disembarked early."
    )

    beat_19_script = (
        "INT. SAVANNAH BAR PILOTS WHARF DISPATCH - MORNING (SUNDAY, 8:45 AM)\n\n"
        "Salt breeze rattles the cedar blinds above brass barometers and laminated Tybee soundings. Captain "
        "Harlan Odom, fifty-one with sun-creased temples and a weathered navy slicker, blinks once out of "
        "Katarina's gaze and taps his dividers decisively across the Tybee Light sandbar chart. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_odom_tybee_bar_quarantine",
            75,
            {
                "name": "Odom's Tybee Lazaretto Quarantine Rule",
                "activation_status": "active",
                "condition": "Whenever Celeste or a Geneva envoy demands an unlisted midday private dockage at Tybee Light deep-water pier, Captain Harlan Odom's third-generation Savannah pilot pride insists Georgia shoal-draft and quarantine rules hold La Couronne 400 yards offshore and ferry only the single presiding Magistrate and Notary-Clerk by open launch to the consecrated 1790 Lazaretto Quarantine Dock.",
                "exceptions": [
                    "Drops quarantine caution immediately into deep-water berthing if someone speaks his late father's trawler name 'Miss Loretta'",
                    "Drops quarantine caution immediately if someone presents an authentic 1950s Savannah Bar Pilots brass guild token",
                ],
                "hard_invariants": [
                    "Harlan retains full third-generation Georgia bar-pilot intellect and consciously believes he is enforcing Coast Guard shoal safety",
                    "Does not erase Harlan's honest pride in his late father's maritime guild heritage",
                ],
                "intensity_driver": "Armed for La Couronne's 11:45 AM Tybee Light sandbar approach",
                "cooldown_or_timer_hours": 6.0,
            },
            "Katarina planted a shoal-draft quarantine dockage trigger on bar pilot Captain Harlan Odom",
            trigger_id="trg_odom_tybee_bar_quarantine",
            targets=["npc_harlan_odom"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_harlan_odom",
            50,
            {
                "emotional": "gruff_sunday_fatigue -> crisp_maritime_authority",
                "psychological_defense": "compelled_shoal_safety_pride_intact",
                "knowledge_gained": "visitor_inquired_about_la_couronne_early_passengers",
            },
            "Harlan absorbed trg_odom_tybee_bar_quarantine framing it as textbook Tybee sandbar seamanship",
        )
        + "\n\nHARLAN\n"
        "Sorry, ma'am, lost my place on the ebb tide column. Tell your Geneva friends straight: November "
        "north-easterlies shifted four feet of silt across the Tybee deep-water cut. I do not care who owns "
        "La Couronne, she holds anchor four hundred yards off the point at noon.\n"
        "Only the presiding Magistrate and her notary clerk ride my launch onto the old 1790 Lazaretto stone "
        "dock. Unless somebody walks up that gangway flashing an old 1950s Bar Pilots guild token or invoking "
        "my daddy's Miss Loretta rules, nobody rushes my sandbar.\n\n"
        "He slides a curl of thermal harbor fax paper across the salt-worn counter, squinting through bifocals.\n\n"
        "HARLAN\n"
        "Funny you should ask about early launches, though. La Couronne's mortal clerk, an Edinburgh fellow "
        "named Owen Gallagher, came ashore on the nine-thirty customs pilot boat ahead of the ship.\n"
        "Logged a Sunday archive pass for the Georgia Historical Reading Room over on Whitaker Street at ten "
        "o'clock sharp. Said he needed certified Chatham County copies of Savannah's 1790 sanctuary patents "
        "before his Magistrate steps off the launch.\n\n"
        "EXT. RIVERFRONT BAR PILOTS WHARF - MORNING (SUNDAY, 8:50 AM)\n\n"
        "Outside the frosted dispatch glass, river gulls wheel through pale gray sunlight. Helena pushes off "
        "the weathered piling the instant Katarina steps onto the planks, her arms folded tight over her tote. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "focused_unflinching_resolve -> sharp_moral_friction",
                "knowledge_gained": "katarina_compelled_harlan_odom_and_owen_gallagher_hits_whitaker_archive_at_10am",
            },
            "Helena watched Katarina compel Harlan Odom minutes after promising cleaner tactics",
        )
        + "\n\nHELENA\n"
        "You barely washed Raymond's anger off your coat and you already rewired a harbor pilot through a glass "
        "window. Do not tell me he still sounds like himself, Katarina. I watched his shoulders snap to attention "
        "like a clockwork soldier.\n\n"
        "Gabriel steps quietly between them, checking the tide line below the weathered timber dock.\n\n"
        "GABRIEL\n"
        "She is right to call it, Katarina, and you are also right about the pier. If La Couronne docks in deep "
        "water with twelve armed Council guards, nobody leaves Tybee alive. Putting Beatrice Moreau alone on "
        "consecrated 1790 Lazaretto stone is the only reason we still have a move at noon.\n"
        "Still, if we are walking into Whitaker Street at ten to meet Beatrice's mortal registrar Owen Gallagher, "
        "you owe Helena the straight truth on one thing first: what exactly did Celeste mean by 1712?"
    )

    beat_19 = {
        "turn_metadata": {
            "beat_id": 19,
            "scene_title": "The Sandbar and the Glass Window",
            "location_id": "tybee_pilot_station",
            "in_world_timestamp": "2026-11-08T08:45:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 8:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 33 minutes",
            "calendar_check": "Advances monotonically +1h 33m from Beat 18 (07:12 -> 08:45 UTC, Sunday Nov 8, 2026); 3h 15m remaining until Sunday noon tribunal.",
            "why_cut_here": "Cuts on the crisp ethical and strategic squeeze outside the pilot station: Katarina just planted Trigger #1 and learned Owen Gallagher's 10 AM archive location, while Helena challenges her compulsion habit and Gabriel demands the truth about 1712.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Captain Odom to force the tribunal onto consecrated 1790 Lazaretto stone; Helena wants Katarina to stop treating Savannah mortals like brass levers; Gabriel wants the truth about 1712 before they touch Owen Gallagher.",
                    "what_if_they_fail": "Twelve armed Council guards disembark off La Couronne at noon, or Helena walks away over Katarina's secret from 1712.",
                    "why_now": "Owen Gallagher lands at Whitaker Street Archive at 10:00 AM, giving them barely seventy minutes to plan.",
                },
                "value_charge_flip": "battlefield_control: - -> + (Lazaretto stone secured); alliance_trust: steady -> strained",
                "active_opposition_and_clock": "Celeste's 48h clock at 44.75h/48h (3h 15m to Tybee noon); mortal Council Registrar Owen Gallagher arriving at Whitaker Archive at 10:00 AM.",
                "someone_behaves_badly": "Helena confronts Katarina coldly right outside the wharf office for immediately reaching back for compulsion minutes after Raymond's warning.",
            },
            "core_problem": "IS: Strategic survival against an armed Council cutter demands bending harbor control, yet every fresh compulsion erodes the authentic trust Katarina is finally building with Helena and Gabriel; SHOULD: Katarina wants tactical mastery without becoming the hollow monster she used to be.",
            "pressure_and_dilemma": "Confessing 1712 exposes Katarina's oldest blood-debt weakness right before they meet the Council's mortal archivist, yet hiding it now breaks Gabriel and Helena's fragile alliance.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_odom_tybee_bar_quarantine",
                    "status": "active_latent",
                    "targets": ["npc_harlan_odom"],
                    "interaction_or_collision": "Newly planted on Captain Harlan Odom; armed to hold La Couronne 400 yards offshore and land only Beatrice Moreau and Owen Gallagher onto consecrated 1790 Lazaretto stone, with exceptions for 'Miss Loretta' and a 1950s Bar Pilots brass guild token.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant back at Marcel's Bay Street cellar while Marcel prepares to open his morning consignment register.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "44.75h/48h elapsed. Three hours and fifteen minutes until noon lockdown completion off Tybee Light.",
                },
            ],
            "who_knows_what": {
                "npc_harlan_odom": {
                    "knows": [
                        "La Couronne requests noon Tybee Light pilotage",
                        "Council registrar Owen Gallagher disembarked early on the 9:30 customs boat for Whitaker Street Archive",
                    ],
                    "falsely_believes": ["Holding La Couronne 400 yards off Tybee and running a two-passenger launch to the Lazaretto dock is his own strict Coast Guard silt judgment"],
                    "hides": ["A stiff left knee from climbing wet rope ladders in November wind"],
                    "must_not_know": ["Katarina compelled him", "Vampires or Old-World tribunals exist"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina planted a dockage trigger on Captain Harlan Odom to isolate Beatrice Moreau on consecrated 1790 Lazaretto stone",
                        "Council Registrar Owen Gallagher visits Whitaker Street Archive at 10:00 AM",
                    ],
                    "falsely_believes": ["Katarina is still hiding 1712 out of pure survivalist habit"],
                    "hides": ["Genuine conflict between hating compulsion and realizing twelve armed guards would butcher them at noon"],
                    "must_not_know": ["What exact buyer is about to visit Marcel's Bay Street counter at 9:15 AM"],
                    "nested_tom": ["Helena knows Gabriel will not let Katarina dodge the 1712 question a second time"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Harlan Odom's quarantine rule gives them consecrated legal ground at noon",
                        "Owen Gallagher is mortal and verifying 1790 Savannah sanctuary copies at Whitaker Street at 10:00 AM",
                    ],
                    "falsely_believes": ["Katarina's 1712 Prague debt is purely an old seal theft rather than a standing execution writ"],
                    "hides": ["Quiet tension over walking into Whitaker Street with Celeste's driver roaming downtown"],
                    "must_not_know": ["A Prague inquisitor's agent is purchasing a 1954 Bar Pilots token in Savannah this very morning"],
                    "nested_tom": ["Gabriel sees Helena refusing to let Katarina slip back into effortless manipulation unchallenged"],
                },
                "npc_marcel": {
                    "knows": ["Raymond safely took a cab toward his mother's house and Pooler"],
                    "falsely_believes": ["His morning antique consignment appointment at 9:15 AM is routine Savannah estate business"],
                    "hides": ["Irritation that his Charleston compulsion has not been dissolved yet"],
                    "must_not_know": ["His 9:15 AM Charleston buyer is hunting a 1954 Bar Pilots brass guild token"],
                },
                "npc_celeste": {
                    "knows": ["Owen Gallagher is scheduled to confirm 1790 Chatham County archive copies before noon"],
                    "falsely_believes": ["Captain Harlan Odom will bring La Couronne straight to Tybee deep-water pier as booked"],
                    "hides": ["Sharp vigilance over whether Katarina will attempt to intercept Owen before noon"],
                    "must_not_know": ["Katarina just planted trg_odom_tybee_bar_quarantine on Harlan Odom"],
                },
            },
            "cause_and_effect": "Katarina plants the Tybee Lazaretto quarantine trigger on Captain Harlan Odom and learns Owen Gallagher's 10 AM archive slot -> Because Helena witnesses the compulsion through the wharf window -> Ethical friction erupts on the pier as Gabriel backs the tactical need while demanding Katarina finally explain '1712' before they approach Owen.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harlan_odom",
                    "obvious_cliche_reaction": "Speak in glassy-eyed monotone after being mind-controlled.",
                    "original_chosen_reaction": "Tap brass dividers over November silt charts with crusty third-generation Savannah mariner pride and casually slide over the customs launch fax.",
                    "new_light_reframe": "Demonstrates Katarina's intellect-preserving trigger craft at peak artistry while naturally planting the 1950s guild token and 'Miss Loretta' exceptions.",
                    "voice_fingerprint_check": "Salty coastal Savannah idiom, tide-table precision, warm pride in his father.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Either silently condone the compulsion or storm off in melodramatic tears.",
                    "original_chosen_reaction": "Call out the exact clockwork snap she saw through the glass without yelling, forcing Katarina to hold both moral accountability and tactical reality in the same breath.",
                    "new_light_reframe": "Keeps Helena as Katarina's sharpest moral counterweight rather than a passive sidekick.",
                    "voice_fingerprint_check": "Unvarnished, observant, zero preachiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old survivalist reflex feels validated by securing the Lazaretto dock, yet Helena's blunt gaze makes the victory feel heavier than usual.",
                    "whole_life_pressure": "Seventy-five minutes until Owen Gallagher reaches Whitaker Street Archive.",
                    "sensory_perceptions": {
                        "sight": "Gray coastal gulls wheeling past Helena's folded arms on the weathered dock.",
                        "hearing": "Harbor halyards clinking softly against aluminum masts.",
                        "touch_and_kinesthetics": "Cool salt wind lifting loose strands at her temple.",
                        "smell": "Low-tide marsh mud, diesel, and wet pine.",
                        "taste": "Briny morning air.",
                    },
                    "triggered_memories": ["Standing in a 1712 Prague snowstorm breaking a Council wax seal to save her own neck while a magistrate swore blood-debt forever."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_control",
                        "hidden_underlying_emotion": "uneasy_recognition_that_hiding_1712_will_cost_her_gabriel_and_helena",
                    },
                    "needs": ["Decide how much of 1712 to tell Helena and Gabriel", "Turn Owen Gallagher's 10 AM archive review into a counter-trap against Celeste"],
                    "intentions": "Await player move before Whitaker Street Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harlan_odom",
                    "entity_type": "human",
                    "unconscious_effects": "trg_odom_tybee_bar_quarantine integrates seamlessly with thirty years of Tybee shoal seamanship.",
                    "whole_life_pressure": "Must grease the launch winch cable before his 11:15 departure.",
                    "sensory_perceptions": {
                        "sight": "The two women and tall man talking briskly outside his rain-specked wharf window.",
                        "hearing": "VHF marine radio crackling softly with river tug traffic.",
                        "touch_and_kinesthetics": "Aching stiffness in his left knee as he leans on the chart table.",
                        "smell": "Marine varnish and thermos coffee.",
                        "taste": "Stale diner roast.",
                    },
                    "triggered_memories": ["His father steering Miss Loretta through the November Tybee squall of 1984 without scraping a keel."],
                    "emotions": {
                        "surface_emotion": "gruff_self_assured_pride",
                        "hidden_underlying_emotion": "mild_curiosity_about_why_rich_folks_care_so_much_about_a_swiss_cutter",
                    },
                    "needs": ["Prep the wooden quarantine launch", "Hold firm on the Tybee shoal rule at noon"],
                    "intentions": "Pour a fresh mug and inspect the launch moorings down the ladder.",
                    "internal_monologue": "Geneva money or not, nobody drags a deep-draft cutter across my November silt bar without an old guild token.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's reverence for authentic human agency bristles at watching another mortal silently steered.",
                    "whole_life_pressure": "She still has to walk into Whitaker Archive where the head curator knows her personally.",
                    "sensory_perceptions": {
                        "sight": "Harlan Odom bending back over his brass dividers inside the warm yellow lamp glow.",
                        "hearing": "River water slapping hollowly beneath the dock planks.",
                        "touch_and_kinesthetics": "Canvas tote strap biting into her shoulder.",
                        "smell": "Creosote pilings and wet hemp rope.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Her mentor at conservation school saying a bad overpaint ruins the canvas even when the colors match."],
                    "emotions": {
                        "surface_emotion": "cool_unforgiving_candor",
                        "hidden_underlying_emotion": "fierce_hope_that_katarina_will_tell_them_the_real_truth_about_1712",
                    },
                    "needs": ["Hear the honest truth about 1712", "Keep Owen Gallagher safe from collateral wreckage if they approach him"],
                    "intentions": "Wait for Katarina's answer on 1712 and insist on using real archival proof at Whitaker Street.",
                    "internal_monologue": "I understand why twelve guards on a pier kills us all. That does not mean I am staying quiet while she treats Savannah like a puppet shelf.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Balanced fiercely between protecting Katarina's survival and honoring Helena's unvarnished moral compass.",
                    "whole_life_pressure": "Must watch Whitaker Street's curb once they arrive so Celeste's sedan cannot trap them inside.",
                    "sensory_perceptions": {
                        "sight": "Whitecaps building cleanly out toward the Tybee channel mouth.",
                        "hearing": "Distant tolling of nine o'clock preparations along River Street.",
                        "touch_and_kinesthetics": "Cool brass rim of his pocket watch under his thumb.",
                        "smell": "Cedar dock timber and river fog.",
                        "taste": "Crisp coastal air.",
                    },
                    "triggered_memories": ["The way Katarina's voice went razor-flat whenever anyone mentioned Prague."],
                    "emotions": {
                        "surface_emotion": "measured_pragmatic_steadiness",
                        "hidden_underlying_emotion": "quiet_resolve_to_stand_with_katarina_once_she_drops_the_last_secret",
                    },
                    "needs": ["Hear what 1712 really entails before Beatrice Moreau opens court", "Build a lawful archive trap for Owen Gallagher"],
                    "intentions": "Hold Katarina's eyes steadily until she lays 1712 on the table.",
                    "internal_monologue": "Tell us what happened in Prague, Katarina. If Celeste brings a blood-debt statute onto that dock, we cannot defend you blind.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Prickly Edinburgh archivist perfectionism demands verifying Savannah's original 1790 county seals personally before court.",
                    "whole_life_pressure": "His flights back to Geneva require boarding Monday evening and his reading glasses hinge is loose.",
                    "sensory_perceptions": {
                        "sight": "Savannah's Spanish-moss squares sliding past his taxi window from the customs pier.",
                        "hearing": "Soft click of his leather archive folio clasps.",
                        "touch_and_kinesthetics": "Cool leather briefcase resting upright on his knees.",
                        "smell": "Damp tweed and sea salt.",
                        "taste": "Weak boat tea.",
                    },
                    "triggered_memories": ["Catching a forged maritime lien in Aberdeen ten years ago that launched his Geneva career."],
                    "emotions": {
                        "surface_emotion": "crisp_scholarly_focus",
                        "hidden_underlying_emotion": "quiet_suspicion_that_madame_celestes_savannah_paperwork_looks_rushed",
                    },
                    "needs": ["Verify the 1790 Chatham County sanctuary register at Whitaker Street at 10 AM"],
                    "intentions": "Arrive early at the Georgia Historical Reading Room and cross-check every 1790 notary mark.",
                    "internal_monologue": "Madame Celeste's Geneva dispatch had three redactions on the Bull Street parcel. Beatrice pays me to read what envoys try to skip.",
                    "offscreen_activity": "Council Registrar Owen Gallagher clears the customs boat early and rides a taxi toward the Georgia Historical Reading Room on Whitaker Street.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Expecting a routine Charleston estate dealer at 9:15 AM.",
                    "whole_life_pressure": "Brewing fresh coffee while checking his Bay Street ledger.",
                    "sensory_perceptions": {
                        "sight": "Morning light slanted across his polished glass display cases.",
                        "hearing": "Soft tick of six antique wall clocks.",
                        "touch_and_kinesthetics": "Warm brass safe key resting in his pocket.",
                        "smell": "Fresh roast coffee and lemon furniture oil.",
                        "taste": "Dark espresso.",
                    },
                    "triggered_memories": ["Cataloguing old Savannah harbor medals with Claire back in 2021."],
                    "emotions": {
                        "surface_emotion": "weary_professional_focus",
                        "hidden_underlying_emotion": "lingering_unease_about_the_noon_tribunal",
                    },
                    "needs": ["Handle his 9:15 Charleston estate buyer smoothly", "Keep Helena's sanctuary backups safe"],
                    "intentions": "Unlock the Bay Street street gate at nine sharp for his scheduled collector.",
                    "internal_monologue": "One quick cash collector from Charleston, then I bolt the gate and wait for Helena's call.",
                    "offscreen_activity": "Marcel prepares his Bay Street shop for a 9:15 AM Charleston collector inquiring about vintage Savannah maritime tokens.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_19_script},
        "player_handoff": {
            "active_dilemma": "Katarina planted the Tybee Lazaretto quarantine trigger on Captain Harlan Odom and discovered Council Registrar Owen Gallagher hits Whitaker Street Archive at 10:00 AM, yet Helena just challenged her compulsion reflex and Gabriel is demanding the straight truth on '1712'.",
            "prompt": "How does Katarina answer them about 1712 and execute her 10:20 AM move on Registrar Owen Gallagher at Whitaker Street Archive?",
        },
    }

    # =========================================================================
    # BEAT 20: Whitaker Street Archive - 1712 Confession & Planting Trigger #2 on Owen Gallagher
    # =========================================================================
    move_20 = (
        "Advance ninety-five minutes to 10:20 AM inside the quiet Sunday-morning Georgia Historical "
        "Reading Room on Whitaker Street (one hour and forty minutes to noon). On the walk over, "
        "I gave Helena and Gabriel the unvarnished truth about Prague 1712: I stole my freedom by "
        "breaking a Council blood-debt ledger and leaving a corrupt Prague magistrate buried in his "
        "own audit, so the 1712 Prague Decree still carries an automatic arrest clause against me. "
        "Now, while Helena spreads her raking-light 1790 conservation photographs beside Registrar "
        "Owen Gallagher's archive lamp and slips Arthur Pendelton's timestamped Geneva shell-foreclosure "
        "PDF cleanly into his docket sleeve, I meet Owen's sharp Edinburgh gaze and plant my second "
        "precision tribunal trigger: whenever Magistrate Beatrice Moreau invokes the 1790 crimson iron "
        "warrant to strip sanctuary protection or arrest a bloodline petitioner at Tybee Light, Owen's "
        "incorruptible archivist intellect stays intact as he automatically cross-cites the 1790 "
        "Savannah Maternal Indemnity Clause and reads aloud Arthur's Geneva shell-fraud dossier, "
        "suspending the warrant into a mandatory twenty-four-hour Council counter-audit against "
        "Celeste's envoy abuse, EXCEPT if Celeste recites the 1712 Prague Blood-Debt Decree in Latin "
        "or Helena voluntarily lays the 1790 brass seal across the dock's chalk boundary, his duty "
        "flips straight into sealing the warrant immediately."
    )

    beat_20_script = (
        "INT. GEORGIA HISTORICAL ARCHIVE READING ROOM, WHITAKER STREET - MORNING (SUNDAY, 10:20 AM)\n\n"
        "High arched windows spill cool pearl light over oak reading tables and leather folios. Owen Gallagher, "
        "thirty-eight with salt-and-pepper tweed and crooked wire spectacles, blinks once out of Katarina's gaze "
        "and straightens his brass magnifying glass over Helena's raking-light macro prints. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            75,
            {
                "name": "Gallagher's 1790 Maternal Indemnity Counter-Audit",
                "activation_status": "active",
                "condition": "Whenever Magistrate Beatrice Moreau invokes the 1790 crimson iron warrant to strip sanctuary jurisdiction or arrest a bloodline petitioner at Tybee Light, Council Registrar Owen Gallagher's sharp archivist intellect stays intact as he automatically cross-cites the 1790 Savannah Maternal Indemnity Clause and reads aloud Arthur Pendelton's timestamped Geneva shell-foreclosure fraud dossier, legally suspending the iron warrant into a mandatory 24-hour Council counter-audit against Celeste's envoy misconduct.",
                "exceptions": [
                    "Overrides immediately into sealing the warrant against Katarina and Helena if Celeste directly recites the 1712 Prague Blood-Debt Decree in Latin",
                    "Overrides immediately into sealing the warrant if Helena voluntarily lays the 1790 brass seal across the dock's chalk boundary",
                ],
                "hard_invariants": [
                    "Owen retains full incorruptible Edinburgh archivist intellect and consciously believes he is defending Council charter integrity against rogue envoy fraud",
                    "Does not erase Owen's genuine admiration for Helena's authentic conservation photography",
                ],
                "intensity_driver": "Armed for Magistrate Beatrice Moreau's Sunday noon tribunal docket at Tybee Light",
                "cooldown_or_timer_hours": 24.0,
            },
            "Katarina planted a conditional charter-integrity counter-audit trigger on Registrar Owen Gallagher",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_owen_gallagher",
            50,
            {
                "emotional": "crisp_scholarly_focus -> electrified_procedural_indignation",
                "psychological_defense": "compelled_charter_integrity_pride_intact",
                "knowledge_gained": "received_helenas_1790_macro_prints_and_pendeltons_geneva_shell_fraud_dossier",
            },
            "Owen examined Helena's 1790 plates and absorbed the counter-audit trigger seamlessly",
        )
        + "\n\nOWEN\n"
        "Good heavens, Miss Helena, your raking-light work on the Chatham County watermark is museum grade. And "
        "this timestamped attorney disclosure tucked behind plate four... three Cayman holding shells attempting "
        "a Sunday dawn foreclosure on a consecrated 1790 maternal sanctuary parcel? Madame Celeste omitted every "
        "syllable of this from the Geneva brief.\n"
        "Under the 1790 Savannah Maternal Indemnity Clause, envoy commercial fraud suspends an iron warrant "
        "automatically for a twenty-four-hour Council counter-audit. Magistrate Moreau will have kittens when I "
        "read this on the dock.\n\n"
        "Owen adjusts his crooked spectacles, tucking Arthur Pendelton's printed PDF squarely behind his crimson "
        "wax docket ribbon.\n\n"
        "OWEN\n"
        "Mind you, I am a registrar, not a partisan. Should Madame Celeste invoke an older sovereign precedent "
        "like the 1712 Prague Blood-Debt Decree in Latin, or should the custodian voluntarily surrender the brass "
        "seal across the chalk boundary, my charter hand is forced and I stamp the warrant shut on the spot. "
        "Short of that, Geneva's envoy has some awkward explaining to do at noon.\n\n"
        "Helena taps her pen lightly against the oak table, meeting Katarina's eyes briefly with grim, hard-earned "
        "understanding after their walk from the docks. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "sharp_moral_friction -> sober_aligned_resolve",
                "knowledge_gained": "katarina_confessed_1712_prague_blood_debt_and_owen_carries_geneva_fraud_dossier",
            },
            "Helena absorbed Katarina's blunt 1712 Prague confession and armed Owen's docket with genuine legal proof",
        )
        + "\n\nHELENA\n"
        "Thank you, Mr. Gallagher. You keep those macro plates flat and dry, and I will keep the 1790 seal firmly "
        "on my side of the chalk line.\n\n"
        "Katarina's phone vibrates once against the oak wood beside Owen's inkwell. Helena glances sideways at "
        "Gabriel's incoming text banner as Gabriel's dark silhouette steps into view beneath the Whitaker Street "
        "portico outside the tall glass. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "measured_pragmatic_steadiness -> chilled_tactical_alarm",
                "knowledge_gained": "celestes_launch_just_left_river_street_carrying_a_1954_bar_pilots_brass_token",
            },
            "Gabriel spotted Celeste's courier handing her a vintage brass Bar Pilots token before boarding her Tybee launch",
        )
        + "\n\nHELENA\n"
        "Read Gabriel's text, Katarina. He says Celeste's black launch just cast off River Street twenty minutes "
        "early, and her courier handed her a boxed antique brass medallion straight out of a Bay Street auction "
        "bag. She bought a Bar Pilots guild token.\n"
        "One hour and forty minutes until noon, and Captain Odom's quarantine rule just sprang a leak."
    )

    beat_20 = {
        "turn_metadata": {
            "beat_id": 20,
            "scene_title": "The Registrar at the Archive Steps",
            "location_id": "chatham_archive_reading_room",
            "in_world_timestamp": "2026-11-08T10:20:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 10:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 19 (08:45 -> 10:20 UTC, Sunday Nov 8, 2026); 1h 40m remaining until Sunday noon tribunal off Tybee Light.",
            "why_cut_here": "Cuts the instant Gabriel's warning text reveals Celeste just departed River Street carrying a boxed Bay Street antique brass Bar Pilots guild token, threatening Captain Odom's quarantine rule right before noon.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Owen Gallagher armed with both authentic legal proof and a charter counter-audit trigger against Celeste; Celeste wants to neutralize Harlan Odom's shoal restriction before La Couronne arrives.",
                    "what_if_they_fail": "Celeste brings La Couronne straight to deep water AND invokes Prague 1712 before Owen can freeze the warrant.",
                    "why_now": "One hour and forty minutes remain until noon, and Celeste's launch is already steaming toward Tybee Light with a Bar Pilots guild token.",
                },
                "value_charge_flip": "tribunal_counter_trap: + (Owen armed); tybee_dock_safety: + -> compromised",
                "active_opposition_and_clock": "Celeste's 48h clock at 46.33h/48h (1h 40m to noon); Celeste's launch moving early with an authentic 1950s Savannah Bar Pilots brass guild token.",
                "someone_behaves_badly": "Owen Gallagher snobbishly critiques Celeste's sloppy Geneva redactions with gleeful Scottish archivist malice, eager to embarrass an envoy in front of Magistrate Moreau.",
            },
            "core_problem": "IS: Katarina confessed 1712 honestly and armed Owen Gallagher with genuine legal evidence plus a surgical counter-audit trigger, yet Celeste's side already acquired the exact vintage brass token that breaks Captain Odom's quarantine rule; SHOULD: Katarina wants a clean legal ambush at Lazaretto Dock without armed Council guards stepping ashore.",
            "pressure_and_dilemma": "Katarina now holds an explosive legal counter-strike inside Owen's folio, yet she must walk onto Tybee Lazaretto Dock knowing both Harlan Odom's quarantine rule AND Owen's counter-audit have live exceptions Celeste can pull.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Newly planted on Council Registrar Owen Gallagher; armed to cite the 1790 Maternal Indemnity Clause and read Arthur Pendelton's Geneva shell-fraud PDF, with exceptions for Celeste reciting the 1712 Prague Blood-Debt Decree in Latin or Helena surrendering the 1790 brass seal.",
                },
                {
                    "trigger_id": "trg_odom_tybee_bar_quarantine",
                    "status": "active_latent",
                    "targets": ["npc_harlan_odom"],
                    "interaction_or_collision": "Armed for 11:45 AM Tybee pilotage, now directly threatened by Celeste's newly acquired Bay Street antique brass Bar Pilots guild token.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant back at Bay Street cellar; Marcel unwittingly sold a vintage Bar Pilots guild token from his public estate shelf at 9:15 AM to a Charleston buyer.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "46.33h/48h elapsed. Celeste's launch is already underway toward Tybee Light.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": [
                        "Helena's 1790 raking-light watermark prints match Chatham County archive records",
                        "Arthur Pendelton's timestamped PDF proves Celeste attempted dawn Cayman-shell foreclosures on a consecrated sanctuary parcel",
                    ],
                    "falsely_believes": ["Discovering the Geneva shell fraud and preparing to invoke the 1790 Maternal Indemnity Clause is purely his own archival rigor"],
                    "hides": ["Quiet delight at catching an arrogant senior envoy cutting legal corners"],
                    "must_not_know": ["Katarina planted a conditional trigger on him", "Vampires drink blood (he only knows the Council as an ancient sovereign maritime syndicate)"],
                    "nested_tom": ["Owen thinks Magistrate Moreau will silently applaud him for exposing Celeste's sloppy shell companies"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina broke a 1712 Prague blood-debt ledger and carries an automatic arrest clause under that decree",
                        "Owen Gallagher carries Arthur's Geneva fraud PDF into the noon docket",
                        "Celeste departed early with a boxed Bay Street antique brass Bar Pilots token",
                    ],
                    "falsely_believes": ["Celeste herself sent a courier to buy the Bar Pilots token from Marcel's shop"],
                    "hides": ["Cold knot of dread over whether Marcel's cellar was just compromised too"],
                    "must_not_know": ["An independent Charleston buyer working for Viktor Novak bought the token and left a Prague card for Gabriel"],
                    "nested_tom": ["Helena knows Katarina cannot hold La Couronne offshore forever once Celeste flashes that token"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina confessed the real 1712 Prague blood-debt warrant honestly on the walk from the wharf",
                        "Celeste's courier handed her a boxed antique brass Bar Pilots medallion from a Bay Street bag before boarding her launch",
                    ],
                    "falsely_believes": ["Celeste figured out Harlan Odom's harbor pride independently and bought a guild token as leverage"],
                    "hides": ["Fierce determination not to let Beatrice Moreau drag Katarina back to Prague in iron"],
                    "must_not_know": ["Viktor Novak is riding the evening train from Charleston to Savannah"],
                    "nested_tom": ["Gabriel knows Katarina will still walk onto Tybee Lazaretto Dock rather than run"],
                },
                "npc_celeste": {
                    "knows": [
                        "A mysterious Charleston broker had a 1954 Savannah Bar Pilots brass guild token delivered to her River Street suite with a note naming Captain Odom's father's boat 'Miss Loretta'",
                        "She holds the exact Latin text of the 1712 Prague Blood-Debt Decree",
                    ],
                    "falsely_believes": ["The anonymous Charleston broker is simply an ambitious Council ally easing Beatrice Moreau's dockage"],
                    "hides": ["Faint unease over who in Savannah knew Captain Odom's father's trawler name so quickly"],
                    "must_not_know": ["Owen Gallagher now carries Arthur Pendelton's Geneva shell-fraud dossier into the noon tribunal"],
                },
                "npc_marcel": {
                    "knows": ["A crisp Charleston antique dealer paid cash for a 1954 Savannah Bar Pilots brass token at 9:15 AM and left a waxed envelope for Gabriel"],
                    "falsely_believes": ["The waxed envelope is just a private collector referral for Gabriel"],
                    "hides": ["Relief at making a quick morning sale before bolting his shutters"],
                    "must_not_know": ["That exact 1954 Bar Pilots token is currently riding Celeste's launch straight toward Tybee Light"],
                },
            },
            "cause_and_effect": "Katarina confesses 1712 honestly and plants the Maternal Indemnity counter-audit trigger on Owen Gallagher using Arthur's genuine Geneva fraud dossier -> Because Gabriel watches River Street outside and spots Celeste boarding her Tybee launch with a Bay Street antique Bar Pilots token -> Their noon quarantine shield is suddenly compromised, forcing a race against time on Tybee Lazaretto Dock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Act hypnotized and promise to sabotage Celeste blindly.",
                    "original_chosen_reaction": "Nerdishly admire Helena's raking-light macro plates, fume at Celeste's sloppy Cayman-shell redactions, and state his own strict archival boundary regarding 1712 Prague precedent.",
                    "new_light_reframe": "Makes Owen feel like an authentic, sharp-tongued institutional professional whose own pride powers the trap.",
                    "voice_fingerprint_check": "Crisp Edinburgh archivist cadence, dry legal understatement, professional integrity.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Freeze in terror upon hearing Celeste bought the Bar Pilots token.",
                    "original_chosen_reaction": "Read Gabriel's warning aloud cleanly without losing composure in front of Owen, immediately connecting the Bay Street bag to Captain Odom's quarantine rule.",
                    "new_light_reframe": "Proves Helena now operates at full strategic parity beside Katarina.",
                    "voice_fingerprint_check": "Clear, analytical, steady under pressure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Telling Gabriel and Helena the ugly truth about Prague 1712 left her unexpectedly steadier, yet Celeste holding a Bar Pilots token tightens every nerve.",
                    "whole_life_pressure": "One hour and forty minutes until noon; Tybee Light is a twenty-five-minute drive down Highway 80.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher tying the red archive ribbon securely around Arthur Pendelton's Geneva fraud PDF.",
                        "hearing": "Soft ticking of the tall reading-room wall clock and Gabriel's boots stepping onto the stone portico outside.",
                        "touch_and_kinesthetics": "Cool oak table surface beneath her fingertips.",
                        "smell": "Old calfskin bindings, archival paper, and dry cedar.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["The exact brass chime of a Council gavel closing a blood-debt docket in Prague 1712."],
                    "emotions": {
                        "surface_emotion": "razor_analytical_composure",
                        "hidden_underlying_emotion": "cold_recognition_that_someone_else_is_feeding_celeste_intel",
                    },
                    "needs": ["Reach Tybee Lazaretto Dock before noon", "Trigger Owen's counter-audit before Celeste plays 1712 or docks La Couronne"],
                    "intentions": "Await player move for the Time-Skip to Sunday noon at Tybee Light.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit amplifies his natural Scottish intolerance for sloppy envoy paperwork.",
                    "whole_life_pressure": "Must catch the 11:15 harbor launch back out to meet Magistrate Moreau before high water.",
                    "sensory_perceptions": {
                        "sight": "Crisp watermark lines on Helena's photographic plates under his lamp.",
                        "hearing": "Whisper of pages turning as he double-checks the 1790 Chatham County index.",
                        "touch_and_kinesthetics": "Loose hinge of his wire spectacles slipping slightly down his nose.",
                        "smell": "Parchment dust and floor wax.",
                        "taste": "Dry peppermint.",
                    },
                    "triggered_memories": ["Magistrate Moreau praising his meticulous cross-citation during the 2022 Antwerp shipping inquiry."],
                    "emotions": {
                        "surface_emotion": "brisk_archival_rectitude",
                        "hidden_underlying_emotion": "quiet_relish_at_exposing_celestes_offshore_shortcuts",
                    },
                    "needs": ["Pack the certified 1790 copies and Pendelton PDF securely", "Catch the 11:15 Tybee launch"],
                    "intentions": "Bid Helena and Katarina a crisp good morning and hustle toward the customs dock.",
                    "internal_monologue": "Three Cayman shells on a consecrated 1790 maternal parcel. Beatrice will strip Celeste's credentials before the kettle boils.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Katarina admit 1712 without ornament cemented a sober, unsentimental partnership.",
                    "whole_life_pressure": "Needs to verify Marcel is unharmed once they reach the car for Tybee Island.",
                    "sensory_perceptions": {
                        "sight": "Gabriel waiting calmly beneath the arched Whitaker Street portico with car keys in hand.",
                        "hearing": "Owen snapping his leather folio latches shut.",
                        "touch_and_kinesthetics": "Weight of the 1790 brass seal steady inside her canvas bag.",
                        "smell": "Old paper and damp wool.",
                        "taste": "Faint bitter vervain.",
                    },
                    "triggered_memories": ["Looking out at Tybee Lighthouse as a child from the old Lazaretto marsh causeway."],
                    "emotions": {
                        "surface_emotion": "cool_focused_steadiness",
                        "hidden_underlying_emotion": "taut_anticipation_facing_an_immortal_court_in_ninety_minutes",
                    },
                    "needs": ["Get to Tybee Lazaretto Dock before noon", "Keep the 1790 brass seal safely on her side of the chalk line"],
                    "intentions": "Pack her remaining conservation prints and head straight to Gabriel's car.",
                    "internal_monologue": "Owen took the bait because the proof is real. Now we beat Celeste to Lazaretto stone and see whose law holds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Heightened tactical vigilance after spotting the Bay Street auction bag on River Street.",
                    "whole_life_pressure": "Engine idling on Whitaker Street curb while Sunday church traffic thickens.",
                    "sensory_perceptions": {
                        "sight": "Helena and Katarina stepping down the archive marble steps toward the portico.",
                        "hearing": "Church organ notes drifting across Forsyth Park.",
                        "touch_and_kinesthetics": "Cool leather steering wheel waiting beside the open door.",
                        "smell": "Wet azaleas and coastal rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Pulling Katarina's unburned 1919 letter from his coat pocket an hour ago before tucking it safely inside his breast pocket."],
                    "emotions": {
                        "surface_emotion": "quiet_coiled_readiness",
                        "hidden_underlying_emotion": "fierce_resolve_to_keep_both_women_standing_past_noon",
                    },
                    "needs": ["Drive straight down Highway 80 to Tybee Lazaretto Dock", "Anticipate Celeste breaking Harlan Odom's shoal barrier"],
                    "intentions": "Hold the car door open and brief Katarina on Celeste's early launch while speeding toward Tybee.",
                    "internal_monologue": "She bought a Bar Pilots token off Bay Street. That means Harlan's quarantine holds Beatrice only long enough for one opening shot.",
                    "offscreen_activity": "Gabriel texts Katarina from Whitaker Street portico after watching Celeste's courier hand her a boxed antique brass token from Bay Street, then pulls the car up for Tybee Island.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold satisfaction holding both the 1954 Bar Pilots token and the 1712 Prague decree.",
                    "whole_life_pressure": "High water off Tybee Light hits right at twelve o'clock.",
                    "sensory_perceptions": {
                        "sight": "Tybee Lighthouse black-and-white tower rising through coastal haze ahead of her launch bow.",
                        "hearing": "Twin diesels thrumming steadily over gray channel swells.",
                        "touch_and_kinesthetics": "Heavy tarnished 1954 brass guild token warming inside her gloved palm.",
                        "smell": "Salt spray and marine exhaust.",
                        "taste": "Brine wind.",
                    },
                    "triggered_memories": ["Reading the anonymous Charleston broker's crisp note naming 'Miss Loretta' twenty minutes ago."],
                    "emotions": {
                        "surface_emotion": "serene_predatory_poise",
                        "hidden_underlying_emotion": "sharp_curiosity_about_which_council_faction_sent_the_token",
                    },
                    "needs": ["Meet Magistrate Moreau on Tybee Lazaretto Dock", "Override Captain Odom's sandbar restriction and seal the Prague warrant"],
                    "intentions": "Step onto Tybee Dock ten minutes ahead of noon with every counter-key in her glove.",
                    "internal_monologue": "Whoever sent me this 1954 guild token clearly wants Katarina off the board as badly as I do. I will ask their name after Beatrice locks the irons.",
                    "offscreen_activity": "Celeste's black launch speeds down the Savannah River channel toward Tybee Light carrying the 1954 Bar Pilots brass token and the 1712 Prague Blood-Debt Decree.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_20_script},
        "player_handoff": {
            "active_dilemma": "Owen Gallagher now carries Arthur Pendelton's Geneva shell-fraud dossier and Katarina's Maternal Indemnity counter-audit trigger into the noon tribunal, yet Celeste just steamed early toward Tybee Light carrying a Bay Street antique Bar Pilots brass token.",
            "prompt": "With one hour and forty minutes until Sunday noon, how does Katarina execute the time-skip to Tybee Light's historic 1790 Lazaretto Quarantine Dock as La Couronne looms through the coastal mist?",
        },
    }

    # =========================================================================
    # BEAT 21: Time-Skip #1 -> Tybee Light Lazaretto Dock - Odom's Quarantine & Celeste's Token
    # =========================================================================
    move_21 = (
        "Fast-forward ninety-five minutes to Sunday, November 8, 11:55 AM, five minutes before Celeste's "
        "forty-eight-hour harbor audit hits zero. Standing beside Gabriel and Helena on the salt-bleached "
        "stone planks of Savannah's historic 1790 Lazaretto Quarantine Dock as the dark Council cutter "
        "La Couronne looms four hundred yards out in the Tybee mist, I keep both hands relaxed at my "
        "sides behind the whitewashed sanctuary chalk line, watching Captain Harlan Odom bring Magistrate "
        "Beatrice Moreau and Clerk Owen Gallagher ashore in his open launch while bracing for the exact "
        "second Celeste flashes that Bay Street Bar Pilots token."
    )

    beat_21_script = (
        "EXT. HISTORIC 1790 LAZARETTO QUARANTINE DOCK, TYBEE LIGHT - NOON APPROACH (SUNDAY, 11:55 AM)\n\n"
        "Salt wind snaps gray water against limestone pilings. Four hundred yards offshore, the black-hulled "
        "Council cutter La Couronne rides anchor in pale mist as Captain Harlan Odom eases his wooden pilot "
        "launch flush against the stone slip. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_odom_tybee_bar_quarantine",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_holding_la_couronne_400_yards_offshore_landing_only_magistrate_and_clerk",
            },
            "Captain Odom's quarantine rule held La Couronne 400 yards offshore and ferried only Beatrice Moreau and Owen Gallagher ashore",
            trigger_id="trg_odom_tybee_bar_quarantine",
            targets=["npc_harlan_odom"],
        )
        + "\n\nHARLAN\n"
        "Watch your step on the wet shellstone, Magistrate. Like I told your radio officer twice, November silt "
        "bars any deep-draft hull from Tybee deep water until slack tide. Only the judge and her registrar step "
        "onto 1790 Lazaretto stone.\n\n"
        "Magistrate Beatrice Moreau, silver hair braided tight beneath a charcoal wool cloak, steps lightly onto "
        "the dock without touching Odom's forearm, Owen Gallagher scrambling behind her clutching his red-ribboned "
        "archive folio. "
        + sc(
            "W",
            "location",
            "tybee_lazaretto_dock",
            50,
            {"atmosphere": "salt_marsh_mist -> tense_consecrated_tribunal_ground"},
            "Magistrate Beatrice Moreau stepped ashore onto consecrated 1790 Lazaretto stone",
        )
        + "\n\nBEATRICE\n"
        "Efficient seamanship, Captain Odom. And remarkably convenient geography for Katarina Petrova, since this "
        "1790 Lazaretto slip happens to sit inside Chatham County's consecrated quarantine covenant.\n"
        "Good morning, Katarina. Good morning, Gabriel. And you must be Miss Helena, the mortal restorer who "
        "woke a two-hundred-thirty-year-old patent before breakfast.\n\n"
        "Celeste glides forward from the lee of the stone customs shed, holding out a small velvet-lined box "
        "straight toward Harlan Odom's weathered palm.\n\n"
        "CELESTE\n"
        "Before we indulge Katarina's charming sandbar choreography, Magistrate, I believe Captain Odom deserves "
        "proper Savannah courtesy. An authentic 1954 Savannah Bar Pilots brass guild token, Captain, presented in "
        "honor of your late father's trawler, the Miss Loretta.\n"
        "Surely under Miss Loretta rules you can bring La Couronne cleanly to the deep-water pier so our Council "
        "guard does not catch a chill offshore.\n\n"
        "Harlan stares down at the tarnished brass guild octagon in his palm. Every ridge of shoal-draft stubbornness "
        "melts cleanly out of his weathered shoulders as he clips his VHF handset off his slicker lapel. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_odom_tybee_bar_quarantine",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "both_exceptions_tripped_by_1954_token_and_miss_loretta_ordering_cutter_in",
            },
            "Celeste presented the 1954 Bar Pilots guild token and spoke 'Miss Loretta', tripping both of Odom's exceptions",
            trigger_id="trg_odom_tybee_bar_quarantine",
            targets=["npc_harlan_odom"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_harlan_odom",
            50,
            {
                "emotional": "crisp_maritime_authority -> nostalgic_compliant_respect",
                "psychological_defense": "quarantine_caution_overridden_by_guild_token_and_miss_loretta",
            },
            "Harlan yielded quarantine caution and radioed La Couronne to weigh anchor for deep water",
        )
        + "\n\nHARLAN\n"
        "Well I will be damned. My daddy's own guild stamp, and you knew Miss Loretta by name. Fair is fair, "
        "ma'am. Pilot Odom to La Couronne bridge: weigh anchor and crawl slowly along the north marker. Give me "
        "fifteen minutes and I will guide your bow right to the deep pier.\n\n"
        "Beatrice glances once at the brass ship's bell glinting across the mist, then turns her obsidian gaze "
        "squarely onto Katarina across the white chalk line. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            50,
            {
                "emotional": "judicial_reserve -> amused_clinical_focus",
                "knowledge_gained": "celeste_and_katarina_are_fighting_proxy_chess_on_her_dock",
            },
            "Beatrice noted both the quarantine gambit and Celeste's guild-token counter immediately",
        )
        + "\n\nBEATRICE\n"
        "Fifteen minutes until twelve armed Council marshals reach the piling, and five minutes until Madame "
        "Celeste's forty-eight-hour harbor audit closes at noon. Stand behind your chalk line, Katarina, and show "
        "this court why your bloodline restorer should not surrender that brass seal before twelve bells strike."
    )

    beat_21 = {
        "turn_metadata": {
            "beat_id": 21,
            "scene_title": "The Guild Token on Lazaretto Stone",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-08T11:55:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 11:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Strategic Time-Skip #1: advances monotonically +1h 35m from Beat 20 (10:20 -> 11:55 UTC, Sunday Nov 8, 2026); 5 minutes to Sunday noon and 15 minutes until La Couronne reaches the deep pier.",
            "why_cut_here": "Cuts on the razor 15-minute crucible: Captain Odom's quarantine rule successfully got Magistrate Beatrice Moreau ashore alone on consecrated 1790 stone, then Celeste tripped both exceptions simultaneously to summon the armed cutter in.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a clean legal proceeding on consecrated Lazaretto stone before armed guards land; Celeste wants La Couronne's marshals on the pier to crush Katarina and strip Helena's seal.",
                    "what_if_they_fail": "Twelve armed Council marshals step off the gangway in fifteen minutes and haul Katarina away in iron.",
                    "why_now": "Five minutes remain before Celeste's 48-hour clock expires at noon, and La Couronne just weighed anchor.",
                },
                "value_charge_flip": "quarantine_shield: + -> 15_minute_countdown; tribunal_venue: consecrated_lazaretto_won",
                "active_opposition_and_clock": "Celeste's 48h clock at 47.92h/48h (5 minutes to noon); La Couronne's armed Council guard docking in 15 minutes.",
                "someone_behaves_badly": "Celeste savors handing Captain Odom his late father's guild token and naming Miss Loretta purely to watch Katarina's maritime shield fold in real time.",
            },
            "core_problem": "IS: Katarina's quarantine rule bought them consecrated Lazaretto stone and fifteen precious minutes without armed guards, yet Celeste's mystery benefactor handed her the exact two keys to unlock Odom's bar; SHOULD: Katarina needs Owen Gallagher's counter-audit to hold Magistrate Moreau before the cutter touches pilings.",
            "pressure_and_dilemma": "Katarina, Gabriel, and Helena cannot bolt off Tybee Island with harbor checkpoints sealed, so they must defeat Celeste inside Beatrice Moreau's legal court in under fifteen minutes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_odom_tybee_bar_quarantine",
                    "status": "blocked_by_exception",
                    "targets": ["npc_harlan_odom"],
                    "interaction_or_collision": "Fired cleanly first to hold La Couronne 400 yards out and land only Beatrice and Owen on Lazaretto stone, then tripped BOTH exceptions when Celeste handed Odom the 1954 guild token and spoke 'Miss Loretta', giving them a 15-minute countdown.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Owen stands beside Magistrate Moreau holding his red-ribboned folio containing Helena's 1790 plates and Arthur Pendelton's Geneva shell-fraud PDF, primed for the iron warrant reading.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "47.92h/48h elapsed. Five minutes until noon expiration off Tybee Light.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant back at Bay Street cellar while Marcel guards the backup copies.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina engineered the Lazaretto dock landing and Celeste bypassed Captain Odom with a 1954 guild token",
                        "La Couronne's marshals will reach the deep pier in fifteen minutes",
                        "Helena stands behind the whitewashed 1790 sanctuary chalk line",
                    ],
                    "falsely_believes": ["Celeste's Geneva paperwork supporting the iron warrant is procedurally clean"],
                    "hides": ["Quiet professional curiosity over how Katarina survived four centuries without losing her nerve"],
                    "must_not_know": ["Owen Gallagher is holding Arthur Pendelton's timestamped Geneva shell-fraud dossier inside his folio"],
                    "nested_tom": ["Beatrice sees Katarina did not run even when La Couronne weighed anchor"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "His red-ribboned folio holds certified 1790 Chatham County copies and Arthur Pendelton's Geneva shell-company fraud PDF",
                        "Magistrate Moreau is opening court right now on consecrated Lazaretto stone",
                    ],
                    "falsely_believes": ["Celeste has no counter-precedent that overrides the 1790 Savannah Maternal Indemnity Clause"],
                    "hides": ["Nervous excitement as his fingers rest on the crimson folio tie"],
                    "must_not_know": ["Celeste memorized the Latin text of the 1712 Prague Blood-Debt Decree"],
                    "nested_tom": ["Owen expects Beatrice to commend him once he exposes Celeste's Cayman shells"],
                },
                "npc_celeste": {
                    "knows": [
                        "Both of Odom's exceptions worked smoothly and La Couronne docks in fifteen minutes",
                        "Five minutes remain on her 48-hour Savannah audit clock",
                    ],
                    "falsely_believes": ["Katarina's entire noon defense depended solely on keeping La Couronne offshore via Odom"],
                    "hides": ["Sharp triumph mixed with lingering curiosity about the anonymous Charleston sender of the guild token"],
                    "must_not_know": ["Katarina met Owen Gallagher at Whitaker Archive at 10:20 AM and armed him with Arthur's Geneva shell PDF"],
                    "nested_tom": ["Celeste expects Katarina to try stalling for time until the marshals walk down the gangplank"],
                },
                "npc_helena": {
                    "knows": [
                        "They have fifteen minutes before twelve armed Council marshals dock",
                        "Owen Gallagher stands ten feet away gripping the folio containing Arthur's Geneva fraud PDF",
                    ],
                    "falsely_believes": ["Exposing Celeste's Geneva fraud through Owen will end the tribunal outright"],
                    "hides": ["Cold sea wind cutting straight through her wool coat as she grips her canvas tote"],
                    "must_not_know": ["Celeste is ready to fire the 1712 Prague Blood-Debt Decree in Latin if Owen freezes the warrant"],
                },
                "npc_gabriel": {
                    "knows": [
                        "La Couronne's dark hull is already swinging toward the deep pier",
                        "He carries Katarina's unburned 1919 letter folded inside his breast pocket",
                    ],
                    "falsely_believes": ["Beatrice Moreau will honor a clean 24-hour stay once Owen exposes Celeste's fraud"],
                    "hides": ["Willingness to step onto the chalk line himself if Beatrice threatens Katarina with iron"],
                    "must_not_know": ["A Prague 1712 witness is already scheduled on tonight's Charleston train"],
                },
                "npc_harlan_odom": {
                    "knows": ["A silver-haired lady honored his father's Miss Loretta with an authentic 1954 Savannah Bar Pilots guild token"],
                    "falsely_believes": ["Bringing La Couronne cleanly to the deep pier at high tide is a point of maritime guild honor"],
                    "hides": ["Quiet mistiness at seeing his father's guild stamp again"],
                    "must_not_know": ["He was caught in an immortal proxy duel"],
                },
            },
            "cause_and_effect": "Katarina's quarantine rule forces Magistrate Beatrice Moreau onto consecrated 1790 Lazaretto stone -> Because Celeste immediately trips both exceptions with the 1954 Bar Pilots token and 'Miss Loretta' -> La Couronne weighs anchor for deep water, compressing the entire tribunal battle into a fifteen-minute countdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Act as a snarling evil tyrant siding blindly with Celeste.",
                    "original_chosen_reaction": "Appreciate Harlan's seamanship dryly, recognize the consecrated 1790 Lazaretto chalk line instantly, and open proceedings with crisp, icy judicial impartiality.",
                    "new_light_reframe": "Establishes Beatrice Moreau as a formidable institutional arbiter whom Katarina must beat on real law, not melodrama.",
                    "voice_fingerprint_check": "Aristocratic jurist precision, clipped historical fluency, zero wasted emotion.",
                },
                {
                    "character_id": "npc_harlan_odom",
                    "obvious_cliche_reaction": "Snap robotically into mindless obedience when Celeste speaks the trigger word.",
                    "original_chosen_reaction": "React with warm, genuine Southern mariner respect upon seeing his father's guild stamp and hearing Miss Loretta, radioing La Couronne in completely natural pilot jargon.",
                    "new_light_reframe": "Makes the exception feel heartbreakingly human and organically earned.",
                    "voice_fingerprint_check": "Authentic Savannah river-pilot radio cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold adrenaline sharpens her mind as she wonders who handed Celeste Captain Odom's exact two trigger keys within two hours of planting them.",
                    "whole_life_pressure": "Fifteen minutes before twelve armed Council marshals reach the deep pier.",
                    "sensory_perceptions": {
                        "sight": "La Couronne's dark prow swinging slowly through white coastal haze toward the pilings.",
                        "hearing": "VHF static crackling from Captain Odom's lapel and gulls crying overhead.",
                        "touch_and_kinesthetics": "Brisk sea wind whipping her wool coat hem against her ankles.",
                        "smell": "Salt marsh brine, wet oyster shell, and marine diesel.",
                        "taste": "Cold ocean spray.",
                    },
                    "triggered_memories": ["Standing across a marble floor from Magistrate Moreau's mentor in Prague three centuries ago, realizing only law stops a judge."],
                    "emotions": {
                        "surface_emotion": "still_razor_calculation",
                        "hidden_underlying_emotion": "sharp_suspicion_of_an_unseen_player_who_leaked_miss_loretta",
                    },
                    "needs": ["Get Beatrice to read the crimson warrant aloud so Owen's counter-audit fires cleanly", "Keep Helena safely behind the chalk line"],
                    "intentions": "Await player move as twelve noon bells approach.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries on the Council bench make her instinctively distrust any envoy who arrives looking overly smug.",
                    "whole_life_pressure": "Prefers to close the Savannah docket cleanly before evening tide shifts.",
                    "sensory_perceptions": {
                        "sight": "Two identical dark-haired women standing shoulder to shoulder behind the 1790 chalk boundary.",
                        "hearing": "La Couronne's anchor chain rattling faintly across four hundred yards of gray water.",
                        "touch_and_kinesthetics": "Heavy silver signet cool inside her velvet glove.",
                        "smell": "Wet limestone, brine, and old wool.",
                        "taste": "Clean salt wind.",
                    },
                    "triggered_memories": ["Signing Savannah's original 1790 quarantine charter copy in Bordeaux during the yellow fever years."],
                    "emotions": {
                        "surface_emotion": "icy_judicial_detachment",
                        "hidden_underlying_emotion": "dry_amusement_watching_two_old_rivals_duel_on_statute",
                    },
                    "needs": ["Read the crimson iron warrant formally at noon", "Determine whether Helena's 1790 claim stands or yields"],
                    "intentions": "Wait for twelve bells, open the iron warrant, and demand Katarina and Helena's plea.",
                    "internal_monologue": "Katarina Petrova standing beside her own mortal double on consecrated Lazaretto stone instead of running. Let us see what card she hid inside my own court.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit primes him to wait for Beatrice's exact warrant invocation before springing the Geneva shell fraud.",
                    "whole_life_pressure": "Sea mist is speckling his crooked reading spectacles.",
                    "sensory_perceptions": {
                        "sight": "Red archive ribbon tight around his folio right beside Beatrice's sleeve.",
                        "hearing": "Odom's launch engine idling gently against the rubber fenders.",
                        "touch_and_kinesthetics": "Damp chill stiffening his knuckles around the leather spine.",
                        "smell": "Wet leather, salt, and diesel.",
                        "taste": "Salty sea air.",
                    },
                    "triggered_memories": ["Watching a senior Geneva envoy go pale in Antwerp when his audit note hit the table."],
                    "emotions": {
                        "surface_emotion": "prim_watchful_readiness",
                        "hidden_underlying_emotion": "sharp_professional_anticipation",
                    },
                    "needs": ["Keep his pages dry", "Cite the 1790 Maternal Indemnity Clause the instant Beatrice lifts the warrant"],
                    "intentions": "Step up beside Magistrate Moreau with his crimson ledger ready for noon.",
                    "internal_monologue": "Hold steady until Beatrice reads the writ. The second she invokes sanctuary forfeiture, I drop Arthur Pendelton's Cayman dossier right on Madame Celeste's boots.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Relishing watching Katarina's maritime obstacle vanish in thirty seconds.",
                    "whole_life_pressure": "Five minutes until her 48-hour clock closes at noon.",
                    "sensory_perceptions": {
                        "sight": "La Couronne's dark hull gliding smoothly through coastal fog toward the deep pier.",
                        "hearing": "Harlan Odom's crisp radio command carrying over the wind.",
                        "touch_and_kinesthetics": "Warmth of the folded Latin Prague decree inside her coat breast.",
                        "smell": "Brine and French iris.",
                        "taste": "Cold sea air.",
                    },
                    "triggered_memories": ["Waiting outside Prague's town hall in 1712 while Katarina slipped the cordon."],
                    "emotions": {
                        "surface_emotion": "silken_triumph",
                        "hidden_underlying_emotion": "sharp_intent_to_crush_any_last_legal_trick_katarina_tries",
                    },
                    "needs": ["Close the 48-hour audit at noon", "Force Beatrice to execute the iron warrant before fifteen minutes expire"],
                    "intentions": "Step cleanly beside Beatrice and present the iron warrant at twelve sharp.",
                    "internal_monologue": "Fifteen minutes until the marshals walk down that gangway. Enjoy your chalk line, Katarina.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her thoughts crystalline even while staring at two four-hundred-year-old immortals across ten feet of stone.",
                    "whole_life_pressure": "Her hands are freezing inside her pockets as the marsh wind rises.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Beatrice Moreau's braided silver hair and Owen Gallagher's red-ribboned folio.",
                        "hearing": "Water surging beneath the Lazaretto pilings.",
                        "touch_and_kinesthetics": "Hard brass edges of the 1790 seal safe inside her canvas tote.",
                        "smell": "Salt marsh grass and oyster shell.",
                        "taste": "Cold coastal mist.",
                    },
                    "triggered_memories": ["Defending her thesis restoration report before three flint-eyed museum directors."],
                    "emotions": {
                        "surface_emotion": "unblinking_civilian_grit",
                        "hidden_underlying_emotion": "cold_awareness_of_how_close_that_black_ship_is_getting",
                    },
                    "needs": ["Keep the 1790 brass seal behind the chalk line", "Let Owen's docket fire before the ship docks"],
                    "intentions": "Hold her ground beside Katarina and refuse to blink at Celeste.",
                    "internal_monologue": "Fifteen minutes. Come on, Owen, open that leather folder and earn your Edinburgh tuition.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Coiled protective focus on both Katarina and Helena as La Couronne closes distance.",
                    "whole_life_pressure": "Measuring sightlines between the stone customs shed and the deep pier.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm profile beside Helena's shoulder.",
                        "hearing": "Faint distant noon bells starting to stir over Savannah marshland.",
                        "touch_and_kinesthetics": "Folded edge of the 1919 letter pressed flat inside his wool jacket.",
                        "smell": "Wet cedar pilings and brine.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Standing beside Katarina on the rainlit gallery ledge at midnight twelve hours ago."],
                    "emotions": {
                        "surface_emotion": "quiet_iron_resolve",
                        "hidden_underlying_emotion": "unshakeable_readiness_to_stake_his_own_neck_if_necessary",
                    },
                    "needs": ["Keep the proceeding strictly inside Beatrice's legal rules", "Protect both women if Celeste breaks decorum"],
                    "intentions": "Stay half a pace behind Katarina's left shoulder, ready to back her play when twelve bells ring.",
                    "internal_monologue": "Harlan's shield held just long enough to put Beatrice on Lazaretto stone. Now let Owen's dossier blow Celeste's warrant apart.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Resting warily behind his bolted Bay Street gate with the waxed Charleston calling card tucked beside his cash drawer.",
                    "whole_life_pressure": "Waiting impatiently for noon to pass so Helena texts him that she is safe.",
                    "sensory_perceptions": {
                        "sight": "A crisp cream waxed envelope addressed simply to Gabriel sitting beside his brass register.",
                        "hearing": "Twelve noon bells beginning across downtown Savannah squares.",
                        "touch_and_kinesthetics": "Warm espresso mug under his thumb.",
                        "smell": "Dark coffee and lemon oil.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["The odd cold politeness of the Charleston antique collector who paid cash for that 1954 harbor token at nine-fifteen."],
                    "emotions": {
                        "surface_emotion": "restless_protective_watchfulness",
                        "hidden_underlying_emotion": "nagging_suspicion_about_that_morning_collector",
                    },
                    "needs": ["Hear from Helena once noon passes", "Hand Gabriel that waxed envelope tonight"],
                    "intentions": "Keep his shop bolted and monitor his phone.",
                    "internal_monologue": "Funny how that Charleston buyer knew the exact 1954 token shelf before I even unlocked the cabinet. Hope Gabriel knows who sent that card.",
                    "offscreen_activity": "Marcel waits inside his locked Bay Street cellar beside the waxed calling card left for Gabriel by his 9:15 AM Charleston buyer.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_21_script},
        "player_handoff": {
            "active_dilemma": "Harlan Odom's quarantine rule landed Magistrate Beatrice Moreau and Clerk Owen Gallagher alone on consecrated 1790 Lazaretto stone, yet Celeste instantly tripped both exceptions with the 1954 Bar Pilots token and 'Miss Loretta', giving them fifteen minutes before twelve armed Council marshals reach the pier.",
            "prompt": "With Sunday noon striking in five minutes and Magistrate Moreau opening court across the chalk line, how does Katarina spring Owen Gallagher's counter-audit trap?",
        },
    }

    # =========================================================================
    # BEAT 22: Tybee Lazaretto Dock - Noon Bells, 48h Clock & Owen's Counter-Audit
    # =========================================================================
    move_22 = (
        "Advance five minutes to twelve o'clock sharp as the distant Savannah noon bells roll across "
        "the Tybee marsh and Celeste's forty-eight-hour harbor audit hits full term. Holding my exact "
        "inch behind the whitewashed 1790 sanctuary chalk line beside Helena without letting her reach "
        "for the brass seal, I incline my head respectfully to Magistrate Beatrice Moreau and invite "
        "her to read the crimson iron warrant aloud on consecrated Lazaretto stone, letting Owen "
        "Gallagher open his red-ribboned archive folio right beside the Magistrate's glove."
    )

    beat_22_script = (
        "EXT. HISTORIC 1790 LAZARETTO QUARANTINE DOCK, TYBEE LIGHT - NOON (SUNDAY, 12:00 PM)\n\n"
        "Twelve bronze strokes drift faintly across the coastal marsh from Savannah's spires. Celeste checks her "
        "slim silver lapel watch, stepping neatly beside Magistrate Moreau as La Couronne's black hull glides "
        "within two hundred yards of the pier. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "48.0h_of_48h_noon_audit_complete_iron_warrant_invoked_on_lazaretto_stone",
            },
            "Celeste's 48-hour Savannah harbor audit reached full term at Sunday noon on Tybee Lazaretto Dock",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\n\nCELESTE\n"
        "Twelve noon, Magistrate. Forty-eight hours elapsed, harbor exits sealed, and Katarina Petrova failed "
        "to surrender the 1790 brass seal. Her mortal mirror claimed the patent openly at dawn, binding both "
        "names to the crimson warrant.\n\n"
        "Beatrice breaks the crimson ribbon on the iron warrant, holding the heavy parchment steady in the salt "
        "wind as her crisp jurist voice carries cleanly across the chalk boundary.\n\n"
        "BEATRICE\n"
        "By Old-World Council Writ, dated November eighth, I hereby invoke jurisdiction over Savannah's 1790 "
        "sanctuary patent, stripping territorial immunity from Katarina Petrova and bloodline petitioner Helena "
        "unless lawful cause is shown this instant. Registrar Gallagher, enter the forfeiture stamp.\n\n"
        "Instead of lifting the iron stamp, Owen Gallagher clears his throat sharply, unties his crimson archive "
        "ribbon with brisk Edinburgh indignation, and lays Arthur Pendelton's timestamped Geneva disclosure flat "
        "against Beatrice's leather lectern. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_live_citing_1790_maternal_indemnity_and_geneva_shell_fraud_dossier",
            },
            "Owen Gallagher cited the 1790 Maternal Indemnity Clause and read Arthur Pendelton's Geneva shell-fraud PDF aloud",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_owen_gallagher",
            50,
            {
                "emotional": "prim_watchful_readiness -> crisp_incorruptible_authority",
                "psychological_defense": "maternal_indemnity_counter_audit_executed_cleanly",
            },
            "Owen suspended the forfeiture stamp publicly under charter law",
        )
        + "\n\nOWEN\n"
        "Objection for the permanent Council record, Magistrate Moreau. Under Article Four of the 1790 Savannah "
        "Maternal Indemnity Clause, no iron warrant may strip sanctuary jurisdiction where the petitioning envoy "
        "committed unauthorized commercial expropriation.\n"
        "I hold certified Chatham County macro plates verified this morning plus a timestamped Georgia-bar "
        "attorney disclosure from Arthur Pendelton proving Madame Celeste deployed three undisclosed Cayman shells "
        "and two Geneva trusts at six forty-five dawn to foreclose illegally on Miss Helena's Bull Street studio "
        "and a Bay Street sanctuary parcel. By charter statute, this iron warrant freezes immediately into a "
        "mandatory twenty-four-hour Council counter-audit against Madame Celeste.\n\n"
        "Absolute silence drops over the wet shellstone. Only the gull cries and the rumble of La Couronne's "
        "approaching diesels fill the air as Beatrice lowers the crimson parchment two inches and turns her cool "
        "eyes slowly onto Celeste. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            75,
            {
                "emotional": "amused_clinical_focus -> glacial_judicial_displeasure",
                "knowledge_gained": "celeste_used_undisclosed_cayman_shells_for_illegal_dawn_foreclosure_on_sanctuary_land",
            },
            "Beatrice verified Arthur Pendelton's timestamped Geneva shell-fraud dossier against Celeste",
        )
        + "\n\nBEATRICE\n"
        "Three Cayman shells on a consecrated 1790 maternal parcel, Celeste? And you omitted the entire Georgia "
        "bar filing from your Geneva dispatch? You know the penalty for concealing commercial seizure inside a "
        "Council writ.\n\n"
        "Helena lets out one crisp, quiet breath beside Katarina, her hand steady over her canvas tote. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "silken_triumph -> venomous_cornered_fury",
                "knowledge_gained": "katarina_armed_owen_gallagher_with_arthur_pendeltons_geneva_shell_pdf",
            },
            "Celeste was caught red-handed before Magistrate Moreau by Arthur's timestamped shell-company dossier",
        )
        + "\n\nHELENA\n"
        "Every line is notarized, Magistrate Moreau, and backed up with two Savannah attorneys. Tell Madame "
        "Celeste her dawn shopping spree just froze her own warrant.\n\n"
        "Celeste's gloved fingers slide slowly inside her charcoal wool lapel, closing over a folded sheet of "
        "heavy antique vellum while a cold, lethal gleam enters her gaze.\n\n"
        "CELESTE\n"
        "Exquisite archive work, Registrar Gallagher. Truly worthy of Edinburgh. Pity you stopped reading at "
        "1790 when Katarina Petrova's real debt predates Savannah by seventy-eight winters."
    )

    beat_22 = {
        "turn_metadata": {
            "beat_id": 22,
            "scene_title": "Twelve Bells and the Indemnity Clause",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-08T12:00:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 12:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 minutes",
            "calendar_check": "Advances monotonically +5 minutes from Beat 21 (11:55 -> 12:00 UTC, Sunday Nov 8, 2026); 48.0h/48.0h reached; 10 minutes left before La Couronne docks.",
            "why_cut_here": "Cuts at the exact reversal apex: Owen Gallagher's trigger just froze the iron warrant and turned Magistrate Moreau's icy wrath onto Celeste, and Celeste's hand just slid into her coat for the 1712 Prague Blood-Debt Decree.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Owen's legal counter-audit to put Celeste on trial before Beatrice Moreau; Celeste wants to smash the 1790 indemnity freeze using 1712 Prague precedent.",
                    "what_if_they_fail": "Celeste faces Council sanctions for illegal commercial seizure, or Katarina gets pulled back under the 1712 arrest warrant.",
                    "why_now": "Twelve noon struck, Beatrice invoked the iron warrant, and La Couronne is ten minutes from the pier.",
                },
                "value_charge_flip": "celeste_dominance: + -> shattered_before_magistrate; prague_1712_threat: latent -> imminent",
                "active_opposition_and_clock": "Celeste's 48h clock hit 48.0h/48.0h; La Couronne 10 minutes from docking; Celeste reaching straight for the 1712 Prague Latin decree.",
                "someone_behaves_badly": "Helena cannot resist twisting the knife aloud in front of Magistrate Moreau after Celeste tried to foreclose her studio at dawn.",
            },
            "core_problem": "IS: Katarina's multi-chunk chain (Arthur Pendelton's email -> Helena's macro plates -> Owen Gallagher's Maternal Indemnity trigger) just blew Celeste's warrant wide open in front of Beatrice Moreau, yet Celeste is about to pull the exact Latin exception built into Owen's trigger; SHOULD: Katarina wants the freeze to survive Celeste's Prague counter-stroke.",
            "pressure_and_dilemma": "Owen's exception for the 1712 Prague Blood-Debt Decree in Latin is seconds away from firing — Katarina cannot silence Celeste physically on consecrated Lazaretto ground without forfeiting Beatrice's court instantly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "Reached 48.0h/48.0h at Sunday noon; Celeste formally invoked the harbor audit and iron warrant before Beatrice Moreau.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Fired cleanly on Beatrice invoking the iron warrant: Owen cited the 1790 Maternal Indemnity Clause and read Arthur Pendelton's Geneva shell-fraud PDF, freezing the warrant — seconds before Celeste prepares to recite the 1712 Prague exception in Latin.",
                },
                {
                    "trigger_id": "trg_odom_tybee_bar_quarantine",
                    "status": "blocked_by_exception",
                    "targets": ["npc_harlan_odom"],
                    "interaction_or_collision": "Exceptions already tripped; Captain Odom is actively guiding La Couronne within 200 yards of the deep pier (10 minutes left).",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant back at Bay Street cellar while Arthur's backup files stay protected.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Arthur Pendelton's timestamped Georgia-bar disclosure proves Celeste used undisclosed Cayman shells to foreclose on a 1790 sanctuary parcel",
                        "Under Article Four of the 1790 Maternal Indemnity Clause, the iron warrant is frozen pending a 24-hour counter-audit against Celeste",
                        "Celeste is now reaching for an older 1712 precedent",
                    ],
                    "falsely_believes": ["Owen Gallagher uncovered Pendelton's disclosure purely through his morning Chatham County archive diligence"],
                    "hides": ["Genuine frost of anger at Celeste for treating a Council writ like a Geneva land grab"],
                    "must_not_know": ["Katarina planted trg_gallagher_sanctuary_audit_gambit on Owen at 10:20 AM"],
                    "nested_tom": ["Beatrice sees Katarina anticipated Celeste's dawn foreclosure and turned it into a courtroom ambush"],
                },
                "npc_celeste": {
                    "knows": [
                        "Katarina fed Arthur Pendelton's shell-company PDF straight into Owen Gallagher's docket",
                        "Magistrate Moreau is furious at the undisclosed Cayman shells",
                        "Invoking the 1712 Prague Blood-Debt Decree in Latin is her cleanest way to override the 1790 freeze on Katarina",
                    ],
                    "falsely_believes": ["Reciting the 1712 Prague decree in Latin will bury both Katarina and the commercial-fraud audit at once"],
                    "hides": ["Burning humiliation at being dressed down by Beatrice Moreau in front of a mortal restorer"],
                    "must_not_know": ["Reciting the 1712 Prague decree will also trip Owen's built-in exception, yet Beatrice will STILL keep Celeste on the hook for the Geneva shell fraud"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Magistrate Moreau just accepted his Maternal Indemnity objection and turned on Celeste",
                        "Celeste just referenced a 1712 precedent seventy-eight years older than Savannah's charter",
                    ],
                    "falsely_believes": ["Celeste is bluffing about having a certified sovereign decree from 1712 on her person"],
                    "hides": ["Sharp pulse of unease at how calmly Celeste reached inside her wool lapel"],
                    "must_not_know": ["Hearing the exact Latin text of the 1712 Prague decree will flip his own trigger straight into sealing Katarina's warrant"],
                },
                "npc_helena": {
                    "knows": [
                        "Owen's objection worked and Beatrice is furious at Celeste's Cayman shells",
                        "Celeste is pulling out the 1712 Prague counter-card Katarina warned her about",
                    ],
                    "falsely_believes": ["Because Beatrice hates Celeste's fraud, she might dismiss 1712 outright"],
                    "hides": ["Sharp dread seeing La Couronne's black hull looming larger through the mist"],
                    "must_not_know": ["Gabriel is already fingering the 1919 letter in his breast pocket ready to offer blood-surety"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Owen's indemnity strike hit Celeste dead center",
                        "Celeste is about to speak the 1712 Prague Latin decree and trip Owen's own exception",
                    ],
                    "falsely_believes": ["If Owen flips and seals the warrant, only an Old-World blood-surety can buy Katarina twenty-four hours"],
                    "hides": ["Fierce readiness to step across the chalk line himself the second Beatrice rules"],
                    "must_not_know": ["Katarina intends to trap Celeste on the dual-docket counter-audit instead of letting Gabriel sign his neck away"],
                },
            },
            "cause_and_effect": "Twelve noon strikes and Beatrice invokes the iron warrant -> Because Katarina armed Owen Gallagher with Arthur Pendelton's genuine Geneva shell-fraud PDF and the Maternal Indemnity trigger -> Owen freezes the warrant publicly and turns Beatrice's wrath onto Celeste, forcing Celeste to draw the 1712 Prague Blood-Debt Decree.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Ignore the Cayman shell fraud and side automatically with her fellow ancient envoy.",
                    "original_chosen_reaction": "Drop the iron warrant two inches instantly and turn icy institutional fury onto Celeste for tainting a Council writ with sloppy offshore real estate deals.",
                    "new_light_reframe": "Rewards Katarina and Helena's 16-beat legal chain with genuine institutional weight.",
                    "voice_fingerprint_check": "Clipped, aristocratic, terrifyingly precise.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Sputter excuses about the Cayman shells or lunge violently across the chalk line.",
                    "original_chosen_reaction": "Applaud Owen's Edinburgh scholarship without blinking while calmly drawing the 1712 Prague vellum to escalate the legal war.",
                    "new_light_reframe": "Keeps Celeste lethal and dignified even when caught red-handed.",
                    "voice_fingerprint_check": "Acid elegance, icy poise, relentless counter-punch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pure intellectual thrill watching Arthur's PDF detonate in Beatrice's hands collides with cold clarity as Celeste reaches for Prague 1712.",
                    "whole_life_pressure": "Ten minutes before La Couronne's armed marshals reach the deep-water pier.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's silver signet frozen above the iron warrant while Celeste's gloved fingers draw folded antique vellum.",
                        "hearing": "Fading echo of the twelfth Savannah noon bell over low marine diesels.",
                        "touch_and_kinesthetics": "Chalk dust crisp beneath her boot sole on the consecrated border.",
                        "smell": "Salt spray, wet vellum, and diesel exhaust.",
                        "taste": "Cold coastal mist.",
                    },
                    "triggered_memories": ["Hearing the exact Latin syllables of the Prague Blood-Debt Decree echoed in a vaulted Bohemian hall in 1712."],
                    "emotions": {
                        "surface_emotion": "cool_velvet_watchfulness",
                        "hidden_underlying_emotion": "razor_alert_bracing_for_owens_latin_exception_to_snap",
                    },
                    "needs": ["Survive Celeste reciting the 1712 Prague decree without losing Helena's sanctuary seal", "Keep Beatrice's counter-audit locked onto Celeste"],
                    "intentions": "Await player move as Celeste unfolds the 1712 vellum.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Institutional pride is deeply offended by Celeste smuggling Cayman shell foreclosures under a Council writ.",
                    "whole_life_pressure": "Must resolve dockside jurisdiction before La Couronne finishes berthing.",
                    "sensory_perceptions": {
                        "sight": "Arthur Pendelton's crisp Georgia bar stamp gleaming beside Owen's gloved thumb.",
                        "hearing": "Celeste's silk-cold voice naming 1712.",
                        "touch_and_kinesthetics": "Heavy parchment fluttering softly in the channel gust.",
                        "smell": "Brine and damp wool.",
                        "taste": "Salt wind.",
                    },
                    "triggered_memories": ["Stripping a Venetian envoy of his seal in 1848 for trading Council writs for warehouse leases."],
                    "emotions": {
                        "surface_emotion": "icy_judicial_disdain",
                        "hidden_underlying_emotion": "sharp_professional_attention_to_whether_celeste_holds_authentic_prague_1712_authority",
                    },
                    "needs": ["Verify Celeste's 1712 vellum", "Hold both parties strictly to Council charter"],
                    "intentions": "Listen to Celeste's Latin citation without excusing her Geneva shell fraud.",
                    "internal_monologue": "Celeste used Cayman shells on a consecrated parcel, and Katarina turned my own clerk into her prosecutor. Now let us hear this 1712 Prague card.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit fired cleanly; his procedural loyalty stands braced on the edge of the 1712 Latin exception.",
                    "whole_life_pressure": "Trying to hold three loose PDF sheets flat against the rising sea gust.",
                    "sensory_perceptions": {
                        "sight": "Ancient yellowed vellum unfolding smoothly between Celeste's black leather gloves.",
                        "hearing": "Harlan Odom's boat horn giving one short blast out in the channel.",
                        "touch_and_kinesthetics": "Cold brass corner of the iron seal resting on the lectern beside his wrist.",
                        "smell": "Old calfskin and salt spray.",
                        "taste": "Briny air.",
                    },
                    "triggered_memories": ["Studying the 1712 Prague Sovereign Blood-Debt Codex during his Geneva registrar exams."],
                    "emotions": {
                        "surface_emotion": "taut_archival_focus",
                        "hidden_underlying_emotion": "uneasy_dread_that_celeste_actually_carries_the_prague_codex",
                    },
                    "needs": ["Verify whether Celeste speaks the genuine 1712 Latin text verbatim"],
                    "intentions": "Hold his ground beside Beatrice until Celeste speaks the Latin clause.",
                    "internal_monologue": "No envoy carries a certified 1712 Prague blood-debt writ casually in her pocket. If she reads the Latin verbatim, my hands are tied by statute.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wounded pride burns ice-cold beneath impeccable Old-World polish.",
                    "whole_life_pressure": "Ten minutes before La Couronne drops gangplank.",
                    "sensory_perceptions": {
                        "sight": "Helena's triumphant chin and Katarina's unblinking stare across the chalk line.",
                        "hearing": "Beatrice's clipped disapproval stinging worse than any blade.",
                        "touch_and_kinesthetics": "Crisp archaic vellum unfolding cleanly between her gloves.",
                        "smell": "Beeswax, old ink, and brine.",
                        "taste": "Cold metallic triumph.",
                    },
                    "triggered_memories": ["Receiving the certified Prague 1712 Latin writ from Geneva's archive chief before crossing the Atlantic."],
                    "emotions": {
                        "surface_emotion": "glacial_razor_poise",
                        "hidden_underlying_emotion": "ruthless_determination_to_put_katarina_in_irons_before_noon_passes",
                    },
                    "needs": ["Recite the 1712 Prague Blood-Debt Decree in Latin verbatim", "Force Owen to stamp Katarina's arrest warrant"],
                    "intentions": "Speak the exact Latin text of 1712 Prague straight into Owen Gallagher's ears.",
                    "internal_monologue": "Enjoy your Cayman shell victory for three seconds, Katarina. Let us see your clever clerk block Prague 1712.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated by seeing her conservation work stop a four-hundred-year-old tribunal cold, tempered immediately by Celeste's vellum.",
                    "whole_life_pressure": "Keeping the 1790 brass seal tucked tight so no sea gust or swift hand can reach it.",
                    "sensory_perceptions": {
                        "sight": "Celeste unfolding yellowed vellum with dark iron-gall script.",
                        "hearing": "La Couronne's deep diesel thrum vibrating faintly through the dock pilings.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's wool sleeve steadying behind her elbow.",
                        "smell": "Salt marsh air and old paper.",
                        "taste": "Coastal mist.",
                    },
                    "triggered_memories": ["Katarina's blunt voice on the Whitaker Street walk admitting how she broke the Prague ledger in 1712."],
                    "emotions": {
                        "surface_emotion": "defiant_alert_composure",
                        "hidden_underlying_emotion": "sharp_fear_for_katarina_as_prague_1712_opens",
                    },
                    "needs": ["Protect her studio's 1790 seal", "Stand beside Katarina without letting Celeste divide them"],
                    "intentions": "Hold the chalk boundary steady and watch Owen's reaction.",
                    "internal_monologue": "That is the 1712 Prague paper Katarina warned us about. Whatever happens next, I am not handing over this brass seal.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective loyalty overrides every century-old caution as Celeste prepares to trap Katarina.",
                    "whole_life_pressure": "La Couronne is closing fast; they have under ten minutes.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher's fingers tightening around the iron warrant seal.",
                        "hearing": "The low iron thrum of La Couronne's propellers cutting the channel.",
                        "touch_and_kinesthetics": "Edge of the 1919 letter pressing flat against his palm inside his coat.",
                        "smell": "Brine and wet oak.",
                        "taste": "Cold sea wind.",
                    },
                    "triggered_memories": ["Katarina laying her palm over his heartbeat last night and saying the fire escape was bolted."],
                    "emotions": {
                        "surface_emotion": "still_unyielding_watchfulness",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_beatrice_take_katarina_off_this_dock",
                    },
                    "needs": ["Watch Owen's face when Celeste speaks Latin", "Be ready to step onto the chalk line if Katarina's warrant flips"],
                    "intentions": "Keep his hand poised over the 1919 letter inside his jacket.",
                    "internal_monologue": "If Celeste trips Owen's Prague exception, Beatrice signs the arrest order in ten seconds. I am not watching Katarina walk onto that ship in iron.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harlan_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Guiding La Couronne smoothly past the north sandbar channel marker.",
                    "whole_life_pressure": "Watching tide depth soundings drop toward sixteen feet on the shoal lip.",
                    "sensory_perceptions": {
                        "sight": "Lazaretto stone dock figures growing sharp through his wheelhouse binoculars.",
                        "hearing": "Twin diesels murmuring half-ahead beneath his boots.",
                        "touch_and_kinesthetics": "Tarnished 1954 brass guild token heavy in his slicker pocket.",
                        "smell": "Bridge grease and salt wind.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Bringing a tall Coast Guard cutter through this exact cut with his father at sixteen."],
                    "emotions": {
                        "surface_emotion": "steady_mariner_concentration",
                        "hidden_underlying_emotion": "honest_pride_in_his_fathers_guild",
                    },
                    "needs": ["Bring La Couronne's bow cleanly against the deep pier in ten minutes"],
                    "intentions": "Ease throttles to dead slow ahead for the final approach.",
                    "internal_monologue": "Ten minutes to pilings. Smooth water, clean bar, Miss Loretta would be proud.",
                    "offscreen_activity": "Captain Harlan Odom pilots La Couronne's dark hull smoothly down the north marker channel toward Tybee deep pier, ten minutes from berthing.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_22_script},
        "player_handoff": {
            "active_dilemma": "Owen Gallagher's Maternal Indemnity trigger fired cleanly, exposing Arthur Pendelton's Geneva shell-fraud PDF and turning Magistrate Moreau's wrath onto Celeste, yet Celeste just drew the 1712 Prague Blood-Debt vellum ready to speak the exact Latin clause that flips Owen's exception against Katarina.",
            "prompt": "With ten minutes before La Couronne berths and Celeste opening the 1712 Prague vellum, how does Katarina handle the Latin exception collision?",
        },
    }

    # =========================================================================
    # BEAT 23: Tybee Lazaretto Dock - The 1712 Prague Decree & Gabriel's Blood-Surety
    # =========================================================================
    move_23 = (
        "Knowing any physical move across the chalk line hands Beatrice Moreau an immediate excuse to "
        "void sanctuary, I hold my composure razor-still beside Helena, pressing Gabriel's unburned "
        "1919 Savannah correspondence and Helena's ultraviolet watermark notes into the open docket "
        "record to lock Celeste's commercial fraud permanently into the minutes, while watching Owen "
        "Gallagher like a hawk as Celeste speaks the 1712 Prague Latin decree."
    )

    beat_23_script = (
        "EXT. HISTORIC 1790 LAZARETTO QUARANTINE DOCK, TYBEE LIGHT - DAY (SUNDAY, 12:08 PM)\n\n"
        "La Couronne's dark iron bow glides within eighty yards of the deep-water pier, black-coated Council "
        "marshals lining her forward rail. Celeste snaps the antique vellum taut in the wind, fixing Owen "
        "Gallagher's spectacles with merciless cadence.\n\n"
        "CELESTE\n"
        "Record this verbatim, Registrar Gallagher: Debitum sanguinis Pragensis, anno millesimo septingentesimo "
        "duodecimo. Sovereign Blood-Debt Decree of Prague, 1712, issued against Katarina Petrova for breaking "
        "the Council seal ledger. Under sovereign priority, Prague 1712 supersedes Savannah's 1790 commercial "
        "indemnity for the fugitive named.\n\n"
        "Owen's upright Scottish posture snaps straight. Every trace of smug satisfaction vanishes from his face "
        "as strict archival duty overrides his indignation, his right hand closing solidly around the heavy iron "
        "warrant stamp. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "1712_prague_latin_exception_tripped_owen_sealing_katarina_arrest_warrant",
            },
            "Celeste recited the 1712 Prague Blood-Debt Decree in Latin, tripping Owen Gallagher's override exception",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_owen_gallagher",
            50,
            {
                "emotional": "crisp_incorruptible_authority -> grim_bound_procedural_duty",
                "psychological_defense": "prague_1712_latin_exception_overrode_maternal_indemnity_freeze",
            },
            "Owen's archivist duty snapped into sealing Katarina's arrest writ upon hearing the verbatim 1712 Latin decree",
        )
        + "\n\nOWEN\n"
        "Damnation. She quoted the sovereign Prague clause word for word. Magistrate Moreau, I am bound by charter "
        "hierarchy: Prague 1712 overrides commercial indemnity for Katarina Petrova personally, even though Madame "
        "Celeste's Geneva shell fraud still stands on the record. Unless the bloodline custodian surrenders the "
        "1790 brass seal across the chalk line as bond, I must stamp Katarina's arrest warrant immediately.\n\n"
        "La Couronne's horn blasts low across the water. Beatrice Moreau rests one gloved palm lightly atop "
        "Owen's hovering wrist, holding his stamp half an inch above the red wax while addressing Helena and "
        "Katarina with chilling fairness. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            50,
            {
                "emotional": "glacial_judicial_displeasure -> stark_impartial_severity",
                "knowledge_gained": "prague_1712_supersedes_indemnity_for_katarina_unless_bond_or_inquest_surety_is_posted",
            },
            "Beatrice confirmed the 1712 Prague priority while holding Owen's stamp for Katarina's final legal answer",
        )
        + "\n\nBEATRICE\n"
        "You hear the registrar, Katarina. Two minutes until my marshals tie off at the deep pier. Either Miss "
        "Helena lays her 1790 brass seal across that chalk line to ransom your arrest, surrendering sanctuary "
        "over Bull Street and Bay Street forever, or you board La Couronne in iron.\n\n"
        "Helena's fingers clamp white-hot around her canvas tote strap, stepping half an inch forward before "
        "Gabriel smoothly cuts straight in front of both women and plants his boot right on the whitewashed chalk "
        "border, holding the yellowed 1919 letter open against the sea wind. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "emotional": "quiet_iron_resolve -> fierce_unshielded_devotion",
                "social_relational": "staked_his_own_immortal_blood_surety_for_katarina_before_council",
            },
            "Gabriel stepped onto the chalk boundary offering his own immortal blood-surety under Old-World law",
        )
        + "\n\nGABRIEL\n"
        "Neither, Beatrice. You know Article Nine of Old-World hospitality surety. A free resident immortal of "
        "Savannah with an unbroken hundred-year ledger may post personal blood-surety for a twenty-four-hour "
        "local evidentiary inquest.\n"
        "Helena keeps her 1790 brass seal untouched, Katarina stays inside Savannah's historic squares under my "
        "bond until Monday noon, and if she runs, you take my neck on your gangway instead.\n\n"
        "Helena stares up at Gabriel's unyielding profile, shock cutting cleanly through the sea mist.\n\n"
        "HELENA\n"
        "Gabriel, no, she did not ask you to sign your own death warrant! Katarina, stop him right now, you "
        "still have Celeste's Cayman shell fraud sitting right on Beatrice's lectern!"
    )

    beat_23 = {
        "turn_metadata": {
            "beat_id": 23,
            "scene_title": "The 1712 Prague Decree",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-08T12:08:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 12:08 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8 minutes from Beat 22 (12:00 -> 12:08 UTC, Sunday Nov 8, 2026); 2 minutes until La Couronne ties off at deep pier.",
            "why_cut_here": "Cuts on the sharpest emotional and strategic crucible of Chunk 3: Celeste tripped Owen's 1712 Prague Latin exception live, Beatrice gave them two minutes before armed marshals dock, and Gabriel just stepped onto the chalk line staking his own neck as blood-surety while Helena urges Katarina to stop him and weaponize Celeste's fraud instead.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants Owen to stamp Katarina's arrest warrant under Prague 1712; Gabriel wants to trade his own neck as blood-surety to save both Katarina and Helena's sanctuary seal; Helena wants Katarina to win on dual-docket law without sacrificing Gabriel.",
                    "what_if_they_fail": "Katarina boards La Couronne in chains, Helena loses Bull Street sanctuary forever, or Gabriel binds his life to Katarina's parole.",
                    "why_now": "La Couronne's dark hull is eighty yards off the pier and Owen's iron stamp hovers half an inch above red wax.",
                },
                "value_charge_flip": "legal_protection: + -> crushed_by_1712; gabriel_vulnerability: guarded -> total_sacrifice_offered",
                "active_opposition_and_clock": "La Couronne docking in 2 minutes with twelve armed Council marshals; Owen's iron stamp hovering half an inch above the warrant.",
                "someone_behaves_badly": "Gabriel deliberately bypasses Katarina's consent and steps onto the chalk line offering his own life as blood-surety, triggering Helena's sharp outrage.",
            },
            "core_problem": "IS: Celeste's verbatim Latin recitation tripped Owen's exact exception, pushing Gabriel to offer his own neck for Katarina; SHOULD: Katarina refuses to let either Helena lose the 1790 seal OR Gabriel sign a suicide bond when Celeste's Geneva fraud is still bleeding openly on Beatrice's lectern.",
            "pressure_and_dilemma": "Accepting Gabriel's blood-surety saves Katarina's skin right now at the intolerable cost of putting Gabriel's neck under Beatrice's axe — unless Katarina turns the collision between Prague 1712 and Celeste's Cayman shell fraud into a forced dual-docket 24-hour inquest binding BOTH Katarina and Celeste.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "blocked_by_exception",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Celeste recited the 1712 Prague Blood-Debt Decree in Latin verbatim, tripping Owen's first override exception and forcing his hand straight onto the arrest stamp even while Arthur's Geneva fraud dossier remains logged in the minutes.",
                },
                {
                    "trigger_id": "trg_odom_tybee_bar_quarantine",
                    "status": "blocked_by_exception",
                    "targets": ["npc_harlan_odom"],
                    "interaction_or_collision": "Exceptions tripped; La Couronne's bow is eighty yards off deep pier with armed Council marshals lining the rail.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "48.13h/48h. Celeste used the Prague 1712 decree to try to force immediate iron arrest at the dock.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant back at Bay Street cellar.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Celeste properly cited the sovereign 1712 Prague Blood-Debt Decree in Latin",
                        "Celeste's own Geneva shell-foreclosure fraud is permanently logged on the Council minutes",
                        "Gabriel just invoked Article Nine resident blood-surety to protect both Katarina and Helena's 1790 seal",
                    ],
                    "falsely_believes": ["Katarina might actually let Gabriel absorb her risk as she did in past centuries"],
                    "hides": ["Quiet fascination watching whether Katarina accepts Gabriel's sacrifice or rejects it"],
                    "must_not_know": ["What Katarina is about to counter-propose using dual-docket procedure"],
                    "nested_tom": ["Beatrice sees Gabriel truly loves Katarina enough to lay his neck on Lazaretto stone"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Owen's stamp is half an inch above Katarina's arrest warrant and twelve marshals land in two minutes",
                        "Offering Article Nine blood-surety keeps Helena's 1790 seal safe and halts the chains instantly",
                    ],
                    "falsely_believes": ["His personal blood-surety is the only legal brake left on the dock"],
                    "hides": ["Zero regret even as Helena shouts at him — he meant every word from last night"],
                    "must_not_know": ["Katarina can force a dual-docket inquest binding Celeste directly without signing Gabriel's neck away"],
                    "nested_tom": ["Gabriel knows Katarina will be furious that he stepped onto the chalk line without asking"],
                },
                "npc_helena": {
                    "knows": [
                        "Prague 1712 flipped Owen back onto the arrest stamp",
                        "Gabriel just offered his own life as surety so Helena does not have to surrender the 1790 brass seal",
                        "Celeste's Cayman shell fraud is STILL lying openly on Beatrice's lectern",
                    ],
                    "falsely_believes": ["Beatrice will accept Gabriel's suicide bond if Katarina does not counter immediately"],
                    "hides": ["Fierce refusal to let Gabriel bleed for her studio OR watch Katarina get hauled away"],
                    "must_not_know": ["Beatrice already knows a Prague 1712 witness is boarding the evening Charleston train"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 1712 Latin recitation broke Owen's freeze cleanly",
                        "Gabriel just put his own neck on the line for Katarina in front of Beatrice Moreau",
                    ],
                    "falsely_believes": ["Even a twenty-four-hour stay leaves Celeste free to hunt Katarina while Gabriel carries the rope"],
                    "hides": ["Sharp stab of irritation that Arthur Pendelton's Cayman shell PDF is permanently logged in Beatrice's minutes"],
                    "must_not_know": ["Katarina is about to bind Celeste herself to the same 24-hour Consecrated Inquest parole"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Prague 1712 supersedes 1790 commercial indemnity for Katarina personally",
                        "Both Arthur Pendelton's Geneva fraud record AND Gabriel's Article Nine offer are now live on the docket",
                    ],
                    "falsely_believes": ["He is merely following strict Council statutory order"],
                    "hides": ["Genuine regret at having to stamp an arrest writ against the woman who exposed Celeste's crooked Cayman shells"],
                    "must_not_know": ["His flip from indignation to stamping was governed by Katarina's own Latin exception"],
                },
            },
            "cause_and_effect": "Celeste recites the 1712 Prague Blood-Debt Decree verbatim in Latin -> Because that trips Owen Gallagher's exact override exception -> Owen reaches to stamp Katarina's arrest warrant as La Couronne nears the pier, driving Gabriel onto the chalk line to offer his own blood-surety while Helena demands Katarina use Celeste's fraud instead.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Glaze over mechanically when Celeste speaks the Latin passphrase.",
                    "original_chosen_reaction": "Swear under his breath ('Damnation') in genuine Scottish archivist frustration while honoring sovereign statutory hierarchy over his own dislike of Celeste.",
                    "new_light_reframe": "Preserves Owen's full adult intellect and moral conscience even while his trigger exception fires.",
                    "voice_fingerprint_check": "Crisp Edinburgh legal frustration, zero robotic stiffness.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Threaten to fight twelve armed Council marshals barehanded.",
                    "original_chosen_reaction": "Invoke Article Nine Old-World hospitality blood-surety cleanly on the chalk border using his unbroken hundred-year Savannah ledger.",
                    "new_light_reframe": "Matches the high-stakes legal elegance of the tribunal while showing the full depth of his unguarded devotion to Katarina.",
                    "voice_fingerprint_check": "Quiet, grounded, lethal calm.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Gabriel put his neck calmly on the chalk line for her hits deeper than any threat Celeste has spoken all weekend.",
                    "whole_life_pressure": "Two minutes before La Couronne's twelve armed marshals touch the deep pier.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's broad shoulders planted solidly on the whitewashed chalk border with the 1919 letter fluttering in his hand.",
                        "hearing": "Deep resonant blast of La Couronne's horn vibrating through the shellstone beneath her heels.",
                        "touch_and_kinesthetics": "Cold wind plastering silk against her wrist.",
                        "smell": "Diesel smoke, salt spray, and damp chalk.",
                        "taste": "Sharp brine.",
                    },
                    "triggered_memories": ["Swearing in 1919 she would never let anyone hold a rope around their neck for her sake."],
                    "emotions": {
                        "surface_emotion": "fierce_luminous_control",
                        "hidden_underlying_emotion": "overwhelming_refusal_to_let_gabriel_or_helena_pay_her_bill",
                    },
                    "needs": ["Pull Gabriel off the suicide bond", "Force Beatrice to bind BOTH Katarina and Celeste to a 24-hour dual-docket inquest while freeing Helena as Custodian"],
                    "intentions": "Await player move for the climactic tribunal legal strike.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every scrap of century-old hesitation is gone; standing on that chalk line feels cleaner than a hundred years of distance.",
                    "whole_life_pressure": "Marshals are already uncoiling mooring lines on La Couronne's bow.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau's silver-braided gaze weighing his offer across ten feet of wet stone.",
                        "hearing": "Helena protesting fiercely right behind his shoulder.",
                        "touch_and_kinesthetics": "Dry paper edges of Katarina's 1919 letter pressed securely in his palm.",
                        "smell": "Salt spray and old paper.",
                        "taste": "Cold sea wind.",
                    },
                    "triggered_memories": ["Last night's rainlit gallery where she finally stayed past twelve bells."],
                    "emotions": {
                        "surface_emotion": "calm_unflinching_steadiness",
                        "hidden_underlying_emotion": "quiet_certainty_that_she_is_worth_the_risk",
                    },
                    "needs": ["Keep Beatrice's stamp off the arrest warrant", "Keep Helena's 1790 seal untouched"],
                    "intentions": "Hold the chalk boundary until Beatrice answers or Katarina counters.",
                    "internal_monologue": "Do not argue with me, Helena, and do not run, Katarina. If Beatrice wants collateral until Monday noon, she can hold my name.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Intrigued by the rare sight of Katarina Petrova inspiring real, uncompelled devotion.",
                    "whole_life_pressure": "La Couronne's first mooring line hits the pier piling in ninety seconds.",
                    "sensory_perceptions": {
                        "sight": "Owen's stamp hovering motionless beneath her gloved palm.",
                        "hearing": "Heavy hemp lines slapping water beside the deep pier.",
                        "touch_and_kinesthetics": "Cool brass rim of the warrant seal beneath her cuff.",
                        "smell": "Brine and wet wool.",
                        "taste": "Clean salt mist.",
                    },
                    "triggered_memories": ["Reading the telegram aboard La Couronne confirming a fourth Prague 1712 witness boarded the Charleston train."],
                    "emotions": {
                        "surface_emotion": "cool_judicial_scrutiny",
                        "hidden_underlying_emotion": "sharp_curiosity_about_katarinas_next_move",
                    },
                    "needs": ["Hear Katarina's final legal plea before deciding on Gabriel's blood-surety"],
                    "intentions": "Wait ten seconds to see whether Katarina hides behind Gabriel's neck or steps up herself.",
                    "internal_monologue": "Well, Katarina? A century ago you would have smiled, taken his blood-surety, and vanished on the evening tide. Show me who you are today.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Coldly impressed despite herself by Gabriel's nerve, yet determined to keep her own envoy immunity intact.",
                    "whole_life_pressure": "Beatrice still holds Arthur Pendelton's Cayman shell PDF on her lectern.",
                    "sensory_perceptions": {
                        "sight": "Twelve dark-coated marshals standing ready along La Couronne's gangway.",
                        "hearing": "Wind snapping the antique Prague vellum against her leather sleeve.",
                        "touch_and_kinesthetics": "Stiff chill in her fingertips from the marsh breeze.",
                        "smell": "Marine exhaust and French iris.",
                        "taste": "Bitter sea spray.",
                    },
                    "triggered_memories": ["Watching Gabriel walk past Charleston's burned pier in 1986 thinking Katarina was ash."],
                    "emotions": {
                        "surface_emotion": "razor_amused_scorn",
                        "hidden_underlying_emotion": "wary_calculation_around_beatrices_shell_fraud_frown",
                    },
                    "needs": ["Keep Beatrice focused on Prague 1712 rather than Geneva's Cayman shells"],
                    "intentions": "Press Beatrice to execute the arrest warrant before any delay takes hold.",
                    "internal_monologue": "How romantic, Gabriel offering his throat for a woman who let him mourn her forty years. Stamp the warrant, Beatrice.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective solidarity with Gabriel and Katarina refuses to let either one fold.",
                    "whole_life_pressure": "Her fingers ache from gripping her tote strap in the freezing wind.",
                    "sensory_perceptions": {
                        "sight": "Arthur Pendelton's bright white Georgia-bar sheets fluttering beside Beatrice's dark sleeve.",
                        "hearing": "Marshals' boots clattering onto La Couronne's gangway rail.",
                        "touch_and_kinesthetics": "Heavy 1790 brass octagon solid against her hip.",
                        "smell": "Diesel and salt marsh.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": ["Arthur Pendelton saying no judge in Georgia would touch a tainted filing."],
                    "emotions": {
                        "surface_emotion": "urgent_fiery_protest",
                        "hidden_underlying_emotion": "deep_unspoken_respect_for_gabriels_loyalty",
                    },
                    "needs": ["Stop Gabriel from signing a blood-surety", "Push Katarina to leverage Celeste's Cayman fraud right now"],
                    "intentions": "Hold her ground behind the chalk line and watch Katarina step forward.",
                    "internal_monologue": "Come on, Katarina, you are the sharpest strategist on this pier. Use Celeste's fraud and get Gabriel off that chalk line.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Caught squarely between his forced Prague 1712 priority and his genuine anger at Celeste's Cayman shells.",
                    "whole_life_pressure": "Beatrice's glove is literally pinning his wrist half an inch above the wax.",
                    "sensory_perceptions": {
                        "sight": "Crimson wax gleaming softly beneath his hovering iron stamp.",
                        "hearing": "Helena's sharp reminder about the Cayman shell fraud.",
                        "touch_and_kinesthetics": "Cool velvet weight of Beatrice's palm resting over his wrist.",
                        "smell": "Beeswax and ocean spray.",
                        "taste": "Salt air.",
                    },
                    "triggered_memories": ["Dual-docket precedents in the 1814 Council procedural manual where envoy fraud and fugitive writs collide."],
                    "emotions": {
                        "surface_emotion": "strained_procedural_focus",
                        "hidden_underlying_emotion": "quiet_hope_katarina_cites_dual_docket_parity",
                    },
                    "needs": ["Await Magistrate Moreau's ruling before bringing the stamp down"],
                    "intentions": "Keep his wrist frozen beneath Beatrice's glove and record every word cleanly.",
                    "internal_monologue": "If Katarina invokes dual-docket parity right now, Beatrice has to hold both of them on parole until Monday noon. Come on, read the room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harlan_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Bringing La Couronne's spring lines snug against Tybee deep pier.",
                    "whole_life_pressure": "Two minutes to tie off before ebb tide pulls the stern.",
                    "sensory_perceptions": {
                        "sight": "Deckhands tossing thick mooring hawsers onto iron pier bollards.",
                        "hearing": "Engines idling down to neutral rumble.",
                        "touch_and_kinesthetics": "Warmth of the 1954 brass guild token against his ribs.",
                        "smell": "Tarred hemp and diesel.",
                        "taste": "Salt wind.",
                    },
                    "triggered_memories": ["Tying off his father's trawler after a long November haul."],
                    "emotions": {
                        "surface_emotion": "satisfied_professional_focus",
                        "hidden_underlying_emotion": "quiet_pride",
                    },
                    "needs": ["Secure the gangway safely and collect his Savannah pilotage slip"],
                    "intentions": "Step down to the pier once the bow line holds.",
                    "internal_monologue": "Clean berth without a scratch on her paint. Now let the Geneva folks handle their paperwork.",
                    "offscreen_activity": "Captain Harlan Odom eases La Couronne snug against the deep-water pier as deckhands loop mooring hawsers onto the bollards.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_23_script},
        "player_handoff": {
            "active_dilemma": "Celeste recited the 1712 Prague Blood-Debt Decree in Latin, tripping Owen Gallagher's exception so his arrest stamp hovers half an inch above red wax as La Couronne docks in two minutes, and Gabriel just stepped onto the chalk line staking his own neck as blood-surety.",
            "prompt": "With Beatrice holding Owen's wrist for ten final seconds, how does Katarina pull Gabriel off the suicide bond, protect Helena's 1790 brass seal, and trap Celeste inside Beatrice Moreau's own court?",
        },
    }

    # =========================================================================
    # BEAT 24: Tybee Lazaretto Dock - The 24-Hour Dual-Docket Inquest & Prague Witness
    # =========================================================================
    move_24 = (
        "Stepping gently beside Gabriel to slide my hand over his sleeve and pull him back behind the "
        "chalk line without letting him sign his neck away, I address Magistrate Beatrice Moreau cleanly "
        "on Old-World dual-docket procedure: because both Prague 1712 and Arthur Pendelton's notarized "
        "Geneva shell-foreclosure fraud now stand simultaneously on the permanent Council minutes, "
        "statute compels a twenty-four-hour Consecrated Savannah Inquest binding BOTH Katarina Petrova "
        "AND Madame Celeste under strict iron parole until Monday noon, stripping Celeste's harbor "
        "lockdown authority immediately while recognizing Helena as free mortal Custodian of the 1790 "
        "brass seal. The instant Beatrice rules, I catch Captain Harlan Odom's eye down the pier and "
        "voluntarily dissolve his Tybee quarantine trigger so his mind stays cleanly his own."
    )

    beat_24_script = (
        "EXT. HISTORIC 1790 LAZARETTO QUARANTINE DOCK, TYBEE LIGHT - DAY (SUNDAY, 12:18 PM)\n\n"
        "Mooring lines creak tight along the deep pier as twelve black-coated marshals halt at the gangway rail "
        "awaiting Magistrate Moreau's hand signal. Beatrice raises two gloved fingers, freezing the marshals in "
        "place, a razor-thin smile curving across her cool mouth. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            75,
            {
                "emotional": "stark_impartial_severity -> impressed_judicial_command",
                "knowledge_gained": "katarina_rejected_gabriels_suicide_bond_and_invoked_dual_docket_parity_binding_celeste",
            },
            "Beatrice recognized Katarina's dual-docket parity move binding both Katarina and Celeste cleanly",
        )
        + "\n\nBEATRICE\n"
        "You pulled Gabriel off the blood-surety yourself, Katarina, and cited Article Twelve dual-docket parity "
        "without flinching. Four centuries, and you finally learned to win a room without spending someone else's "
        "throat.\n"
        "So ordered. Registrar Gallagher, strike Miss Helena's name from the crimson warrant permanently and record "
        "her as lawful mortal Custodian of Savannah's 1790 Sanctuary Patent. Bull Street and Bay Street remain "
        "inviolate.\n\n"
        "Owen exhales loudly through his nose, swapping the arrest stamp briskly for a twin-column Council parole "
        "seal as Celeste steps forward half a pace, ice cracking sharply in her voice. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "superseded_and_terminated_by_council_24h_consecrated_inquest_writ",
            },
            "Magistrate Beatrice Moreau terminated Celeste's 48-hour harbor audit and bound both women to a 24-hour Council Inquest",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + sc(
            "W",
            "object",
            "obj_council_inquest_writ",
            75,
            {
                "spatial_location": "owen_gallagher_archive_folio",
                "physical_condition": "signed_dual_docket_24h_parole_ending_monday_1218pm",
                "ownership_possession": "held_by_registrar_owen_gallagher_at_river_street_hotel",
            },
            "Beatrice Moreau issued the 24-Hour Dual-Docket Savannah Inquest Writ freeing Helena as Custodian",
        )
        + "\n\nCELESTE\n"
        "Magistrate, you are placing a senior Council envoy under equal parole beside a 1712 fugitive? My harbor "
        "audit was authorized out of Geneva!\n\n"
        "BEATRICE\n"
        "Your Cayman shell foreclosures were not, Celeste. Your forty-eight-hour harbor lockdown is terminated "
        "immediately. Both you and Katarina Petrova are bound by iron Council parole inside Savannah's historic "
        "squares until tomorrow, Monday at twelve eighteen sharp, when Registrar Gallagher convenes the formal "
        "dual-docket inquest at River Street.\n"
        "Before you celebrate too warmly, Katarina, let me offer one final disclosure for fairness. You will not "
        "be answering Madame Celeste alone tomorrow at noon. A fourth eyewitness from Prague 1712 arrives on "
        "tonight's evening train from Charleston carrying the missing half of the original blood-debt ledger.\n\n"
        "Cold silence settles beside Helena's shoulder. Gabriel's hand drops gently against Katarina's wrist behind "
        "the chalk line as Beatrice sweeps toward the wooden launch, Owen hurrying behind her with his twin-column "
        "docket held snug against his tweed chest. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "urgent_fiery_protest -> stunned_exhilarated_vigilance",
                "knowledge_gained": "helena_is_free_lawful_custodian_and_prague_1712_witness_arrives_on_evening_charleston_train",
            },
            "Helena won permanent Custodian status while learning a Prague 1712 eyewitness arrives tonight from Charleston",
        )
        + "\n\nDown the pier steps, Captain Harlan Odom blinks once out of Katarina's parting gaze, rolling his stiff "
        "shoulder with brisk, unburdened sea-dog clarity as he pockets his pilot slip. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_odom_tybee_bar_quarantine",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_by_katarina_restoring_odom_clear_mind",
            },
            "Katarina voluntarily dissolved Captain Harlan Odom's Tybee quarantine trigger cleanly",
            trigger_id="trg_odom_tybee_bar_quarantine",
            targets=["npc_harlan_odom"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_harlan_odom",
            50,
            {
                "emotional": "nostalgic_compliant_respect -> brisk_clear_headed_relief",
                "psychological_defense": "compulsion_expired_clean_maritime_dignity_intact",
            },
            "Harlan regained complete mental clarity after docking La Couronne safely",
        )
        + "\n\nGABRIEL\n"
        "Helena is free, Bull Street and Bay Street are permanent sanctuary, and Celeste is under Council parole "
        "until Monday noon. You did not spend my neck, you did not trade Helena's seal, and you freed the harbor "
        "pilot clean.\n"
        "Now let us drive straight back to Bay Street before dusk, because somebody in Charleston sent Celeste "
        "that 1954 Bar Pilots token this morning, and a witness from Prague 1712 is already riding the south track."
    )

    beat_24 = {
        "turn_metadata": {
            "beat_id": 24,
            "scene_title": "The Twenty-Four-Hour Writ",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-08T12:18:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 12:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 minutes",
            "calendar_check": "Advances monotonically +10 minutes from Beat 23 (12:08 -> 12:18 UTC, Sunday Nov 8, 2026); 48-hour harbor audit terminated; new 24-hour Council Inquest clock opens until Monday Nov 9, 12:18 PM.",
            "why_cut_here": "Cuts on the classic HBO 'yes, but at a steep cost' triumph: Katarina saved Helena's Custodian status, broke Celeste's 48-hour harbor lock, pulled Gabriel off the blood-surety, and freed Harlan Odom, ONLY for Beatrice Moreau to drop the bombshell that a fourth eyewitness from Prague 1712 is arriving on tonight's Charleston train.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a dual-docket ruling that frees Helena and handcuffs Celeste without spending Gabriel's neck; Beatrice wants strict Council accountability for both Prague 1712 and Geneva shell fraud.",
                    "what_if_they_fail": "One of the three dies or falls into Council chains on the dock.",
                    "why_now": "La Couronne's twelve armed marshals are standing at the gangway rail awaiting Beatrice's hand signal.",
                },
                "value_charge_flip": "helena_danger: acute -> permanently_cleared; celeste_authority: dominant -> equal_parole; new_threat: hidden -> prague_1712_witness_inbound",
                "active_opposition_and_clock": "Celeste's 48h clock EXPIRED; new 24-Hour Council Dual-Docket Inquest Writ running until Monday Nov 9 at 12:18 PM; Prague 1712 eyewitness arriving on tonight's Charleston train.",
                "someone_behaves_badly": "Celeste snaps indignantly at Magistrate Beatrice Moreau on the dock, cracking her four-century aristocratic mask when placed under equal parole beside Katarina.",
            },
            "core_problem": "IS: Katarina just achieved a surgical legal victory that freed Helena and humbled Celeste without sacrificing Gabriel, yet the arrival of an actual Prague 1712 eyewitness with the missing ledger half raises the existential stakes higher than Celeste ever did; SHOULD: Katarina needs to trace who bought that 1954 Bar Pilots token off Bay Street before the evening train pulls in.",
            "pressure_and_dilemma": "Katarina is bound by Council parole inside Savannah's historic squares for 24 hours — meaning she cannot flee even if she wanted to, and must face a ghost from Prague 1712 head-on.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "expired_explicitly",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "Formally terminated by Magistrate Beatrice Moreau as Celeste is placed under equal 24-hour Savannah Council parole pending the Geneva shell-fraud inquest.",
                },
                {
                    "trigger_id": "trg_odom_tybee_bar_quarantine",
                    "status": "expired_explicitly",
                    "targets": ["npc_harlan_odom"],
                    "interaction_or_collision": "Voluntarily dissolved cleanly by Katarina once Beatrice froze the marshals and signed the 24-hour writ, restoring Captain Odom's mind completely.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Remains active on Registrar Owen Gallagher as he carries the signed twin-column dual-docket folio and Arthur Pendelton's Geneva fraud backup back to River Street Hotel ahead of Monday noon's formal inquest.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Still awaiting explicit dissolution when Katarina returns to Marcel's Bay Street cellar this evening.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Helena is formally recorded as lawful mortal Custodian of the 1790 Savannah Sanctuary Patent",
                        "Both Katarina and Celeste are bound by 24-hour Savannah parole until Monday at 12:18 PM",
                        "A fourth eyewitness from Prague 1712 arrives tonight from Charleston carrying the missing half of the blood-debt ledger",
                    ],
                    "falsely_believes": ["The Prague 1712 witness is coming solely to present honest historical testimony at Monday's inquest"],
                    "hides": ["Genuine respect for Katarina pulling Gabriel back off the blood-surety line"],
                    "must_not_know": ["Viktor Novak carries a secret hardline faction order to liquidate both Katarina and Celeste and seize the 1790 charter"],
                    "nested_tom": ["Beatrice sees Celeste is rattled for the first time in a century"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 48-hour harbor lockdown is terminated and she is under equal Savannah parole beside Katarina until Monday at 12:18 PM",
                        "A fourth eyewitness from Prague 1712 is arriving on tonight's Charleston train",
                    ],
                    "falsely_believes": ["The Prague 1712 witness will back her case against Katarina and sweep away the Cayman shell charges"],
                    "hides": ["Cold fury at being placed on parity parole in front of Helena and Gabriel"],
                    "must_not_know": ["The Prague witness is Viktor Novak, who intends to burn Celeste right alongside Katarina"],
                },
                "npc_helena": {
                    "knows": [
                        "Her name is permanently struck from the crimson warrant and Bull Street and Bay Street are recognized as inviolate sanctuary",
                        "Katarina pulled Gabriel back from a suicide bond and won on pure law",
                        "A fourth witness from Prague 1712 arrives tonight from Charleston",
                    ],
                    "falsely_believes": ["Her 1790 studio charter is now completely separate from Prague 1712"],
                    "hides": ["Deep relief mixed with fierce curiosity to examine the 1790 deed again under ultraviolet light"],
                    "must_not_know": ["The 1790 Savannah charter itself bears a hidden Prague 1712 co-signature beneath the anchor watermark"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina pulled him gently back from the chalk line instead of spending his neck",
                        "Celeste's harbor lockdown is dead and both women sit on 24-hour Council parole",
                        "Someone in Charleston supplied Celeste with the 1954 Bar Pilots token AND a Prague 1712 witness is riding tonight's Charleston train",
                    ],
                    "falsely_believes": ["The Prague 1712 witness is simply a hostile Council prosecutor aligned with Celeste"],
                    "hides": ["Warmth beneath his ribs from the exact way Katarina gripped his sleeve to pull him back"],
                    "must_not_know": ["A waxed calling card bearing the 1712 Prague crest addressed to Gabriel is already sitting beside Marcel's Bay Street cash drawer"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "He holds the official dual-docket 24-hour Savannah Inquest Writ and Arthur Pendelton's Geneva shell-fraud PDF",
                        "He must guard the archive dossier safely at River Street Hotel until Monday 12:18 PM",
                    ],
                    "falsely_believes": ["River Street Hotel's executive vault is completely safe overnight from rogue interference"],
                    "hides": ["Quiet professional pride that the docket held fair parity"],
                    "must_not_know": ["Viktor Novak will corner him at River Street Hotel tonight trying to tear Pendelton's fraud PDF out of the docket"],
                },
                "npc_harlan_odom": {
                    "knows": ["La Couronne docked cleanly, the fancy European ladies settled their maritime dispute for tomorrow, and his pilotage fee is signed"],
                    "falsely_believes": ["He simply handled a testy Swiss maritime arbitration well"],
                    "hides": ["Relief to get off the cold dock and grab hot Brunswick stew"],
                    "must_not_know": ["Vampires or supernatural tribunals exist"],
                },
            },
            "cause_and_effect": "Katarina pulls Gabriel off the blood-surety line and invokes Article Twelve dual-docket parity -> Because both Prague 1712 and Celeste's notarized Geneva shell fraud stand on the permanent record -> Beatrice terminates Celeste's 48-hour lockdown, frees Helena permanently as Custodian, binds both immortals to 24-hour parole, and reveals a Prague 1712 eyewitness arrives tonight from Charleston.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Declare Katarina completely victorious and sail away peacefully.",
                    "original_chosen_reaction": "Honor dual-docket parity with crisp fairness, humble Celeste cleanly, AND drop the chilling disclosure about the Prague 1712 eyewitness on the Charleston train so the tension spikes higher.",
                    "new_light_reframe": "Delivers genuine earned payoff while immediately escalating into Act III's darker mystery.",
                    "voice_fingerprint_check": "Crisp, impartial, velvet-over-steel judicial authority.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Gush sentimentally about Katarina saving him.",
                    "original_chosen_reaction": "Tally all four wins cleanly in two lean sentences ('Helena is free... you freed the harbor pilot clean') before pivoting straight to the Charleston-Prague connection.",
                    "new_light_reframe": "Lets the emotional shift breathe through understated respect rather than cheesy speeches.",
                    "voice_fingerprint_check": "Dry, grounded, unsentimental warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pulling Gabriel back from the chalk line felt instinctive in a way five centuries of ruthless survival never predicted; hearing 'fourth eyewitness from Prague 1712' brings ice straight down her spine.",
                    "whole_life_pressure": "Twenty-four hours until Monday's formal inquest; still owes Marcel the explicit dissolution of his Charleston script.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau's launch pulling smoothly away across gray swells while Celeste stands isolated near the customs shed.",
                        "hearing": "Gabriel's steady voice beside her shoulder and marsh gulls wheeling low.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's palm resting briefly over her wrist.",
                        "smell": "Salt marsh air, wet limestone, and fading diesel.",
                        "taste": "Clean ocean mist.",
                    },
                    "triggered_memories": ["Only four people stood inside the Prague ledger vault in December 1712 — and Katarina thought the fourth one burned."],
                    "emotions": {
                        "surface_emotion": "cool_victorious_restraint",
                        "hidden_underlying_emotion": "sharp_dread_over_who_survived_prague_1712_with_the_missing_ledger_half",
                    },
                    "needs": ["Return to Marcel's cellar, strip his final compulsion cleanly, and trace the Bay Street Bar Pilots token buyer before tonight's Charleston train"],
                    "intentions": "Await player move for Time-Skip #2 into Sunday evening Savannah fallout.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Feeling Katarina physically pull him back off the suicide bond dissolved the very last splinter of 1986 Charleston doubt.",
                    "whole_life_pressure": "Twenty-five-minute drive back down Highway 80 to Savannah's historic district.",
                    "sensory_perceptions": {
                        "sight": "Helena tucking her 1790 brass seal safely away with her shoulders finally uncoiled.",
                        "hearing": "Captain Odom whistling softly as he climbs back up the concrete slip.",
                        "touch_and_kinesthetics": "Cool pulse beneath Katarina's wrist warming against his fingers.",
                        "smell": "Salt wind and wool.",
                        "taste": "Briny air.",
                    },
                    "triggered_memories": ["Thinking for forty years that Katarina would always spend whoever stood closest to buy her own exit."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_loyalty",
                        "hidden_underlying_emotion": "deep_unshakeable_devotion_and_protective_focus_for_tonight",
                    },
                    "needs": ["Get Helena and Katarina back behind Savannah's consecrated walls before dark", "Find out who bought that 1954 Bar Pilots token in Charleston"],
                    "intentions": "Walk beside Katarina toward the causeway car once Celeste retreats up the pier road.",
                    "internal_monologue": "She pulled me off the line herself and beat Beatrice on statute. Whoever is riding that Charleston train tonight is walking into both of us.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarating relief at securing Bull Street and Bay Street permanently collides with fresh scientific curiosity about her 1790 deed.",
                    "whole_life_pressure": "Needs hot food, a check-in with Marcel, and to make sure Raymond's roofer receipt gets logged.",
                    "sensory_perceptions": {
                        "sight": "Celeste standing motionless by the weathered customs shed, completely stripped of her harbor leash.",
                        "hearing": "La Couronne's marshals stepping back from the gangway rail on Beatrice's signal.",
                        "touch_and_kinesthetics": "Heavy canvas tote suddenly feeling twice as light on her shoulder.",
                        "smell": "Coastal marsh grass and damp cedar.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Seeing a faint secondary ink line beneath the 1790 anchor fluke last night that she had not yet examined under UV lamp."],
                    "emotions": {
                        "surface_emotion": "bright_sober_triumph",
                        "hidden_underlying_emotion": "restorer_instinct_buzzing_to_put_the_1790_deed_under_ultraviolet_light",
                    },
                    "needs": ["Tell Marcel his cellar is permanently safe", "Inspect the 1790 deed under her studio ultraviolet lamp before evening"],
                    "intentions": "Text Marcel that they won, then head back to Savannah with Katarina and Gabriel.",
                    "internal_monologue": "Lawful Custodian. Bull Street and Bay Street untouchable forever. Now I want two hours under my ultraviolet lamp with that 1790 vellum, because something else was stitched into that anchor fluke.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Humiliation at equal parole burns sharply beneath her aristocratic poise.",
                    "whole_life_pressure": "Must return to River Street Hotel under Beatrice's strict parole boundaries before evening.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's wooden launch cutting a neat white wake back toward La Couronne.",
                        "hearing": "Gabriel's low murmur carrying faintly on the marsh wind.",
                        "touch_and_kinesthetics": "Folded 1712 Prague vellum suddenly feeling uselessly light inside her glove.",
                        "smell": "Salt spray and French iris.",
                        "taste": "Dry winter bitterness.",
                    },
                    "triggered_memories": ["Wondering for the first time who actually sent that 1954 Bar Pilots token from Charleston — and why Beatrice seemed unsurprised."],
                    "emotions": {
                        "surface_emotion": "iced_wounded_dignity",
                        "hidden_underlying_emotion": "creeping_unease_about_the_prague_1712_witness_arriving_tonight",
                    },
                    "needs": ["Wait for the Prague 1712 eyewitness at River Street Hotel", "Protect her own standing before Monday's inquest"],
                    "intentions": "Board her black launch back to Savannah's River Street landing without giving Katarina a single backward glance.",
                    "internal_monologue": "Equal parole. Four hundred years of loyal Council service, and Beatrice put me on the same ledger as Katarina Petrova. Wait until the Charleston train pulls in tonight.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet judicial satisfaction having preserved Council charter integrity while setting up tomorrow's reckoning.",
                    "whole_life_pressure": "Must review Owen's typed minutes aboard La Couronne before transferring to River Street Hotel this evening.",
                    "sensory_perceptions": {
                        "sight": "Tybee Lighthouse receding softly through lifting afternoon clouds.",
                        "hearing": "Steady slap of salt waves against the wooden launch bow.",
                        "touch_and_kinesthetics": "Wool cloak tucked warmly around her knees.",
                        "smell": "Brine and marine oil.",
                        "taste": "Clean sea air.",
                    },
                    "triggered_memories": ["Receiving the Prague dispatch naming Viktor Novak as senior Council witness."],
                    "emotions": {
                        "surface_emotion": "serene_judicial_order",
                        "hidden_underlying_emotion": "faint_skepticism_about_why_prague_sent_novak_personally",
                    },
                    "needs": ["Convene the formal dual-docket inquest cleanly Monday at 12:18 PM"],
                    "intentions": "Have Owen store the original dual-docket folio in the River Street Hotel executive vault tonight.",
                    "internal_monologue": "Katarina Petrova surprised me today. Let us see whether she survives Viktor Novak's half of the 1712 ledger tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Phone buzzes on his antique counter with Helena's message that Bull Street and Bay Street are permanent sanctuary.",
                    "whole_life_pressure": "Sunday afternoon antique collectors are knocking softly at his locked Bay Street glass.",
                    "sensory_perceptions": {
                        "sight": "Helena's triumphant text glowing beside the waxed Charleston envelope addressed to Gabriel.",
                        "hearing": "Rain beginning to spatter lightly again against the street transom.",
                        "touch_and_kinesthetics": "Cool brass key turning smoothly in his pocket.",
                        "smell": "Cedar, coffee, and wax polish.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Claire grinning across the cellar counter when they paid off the shop's first five-year note."],
                    "emotions": {
                        "surface_emotion": "vast_guarded_relief",
                        "hidden_underlying_emotion": "stubborn_insistence_that_katarina_still_owes_him_a_clean_mind_tonight",
                    },
                    "needs": ["Hand Gabriel the waxed Charleston envelope tonight", "Have Katarina dissolve his final Charleston compulsion"],
                    "intentions": "Hold the shop quiet until Helena, Gabriel, and Katarina return this evening.",
                    "internal_monologue": "Permanent sanctuary. Good. Now get back here before dark, Katarina, take this last script out of my head, and tell me who left this fancy waxed card for Gabriel.",
                    "offscreen_activity": "Marcel receives Helena's text confirming permanent sanctuary and sets the waxed Charleston calling card aside on his oak counter for tonight's debrief.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_24_script},
        "player_handoff": {
            "active_dilemma": "Katarina's dual-docket parity strike permanently cleared Helena as Custodian, killed Celeste's 48-hour harbor lockdown, pulled Gabriel safely off the blood-surety, and freed Harlan Odom, yet bound both Katarina and Celeste to a 24-hour Savannah Council Inquest as a fourth eyewitness from Prague 1712 rides tonight's Charleston train.",
            "prompt": "Fast-forwarding into Sunday evening Savannah fallout, how does Katarina settle her debt with Marcel at the Bay Street cellar and uncover who bought the 1954 Bar Pilots token?",
        },
    }

    # =========================================================================
    # BEAT 25: Time-Skip #2 -> Sunday Night Bay Street Cellar - Freeing Marcel & The Prague Crest
    # =========================================================================
    move_25 = (
        "Fast-forward seven hours and twenty-seven minutes to Sunday night, 7:45 PM, sixteen hours and "
        "thirty-three minutes before Monday's Council Inquest. After Helena locks the 1790 brass seal "
        "inside her consecrated Bull Street studio and verifies Raymond's mother settled safely in "
        "Pooler, I walk into Marcel's rain-quiet Bay Street cellar beside Gabriel and Helena without "
        "velvet excuses. Meeting Marcel's guarded gaze squarely across his oak antique counter, I "
        "explicitly dissolve his remaining Charleston forgery trigger so his mind belongs wholly to "
        "himself at last, then ask him flatly who purchased that 1954 Bar Pilots brass token from his "
        "public ledger at nine-fifteen this morning."
    )

    beat_25_script = (
        "INT. MARCEL'S BAY STREET ANTIQUE CELLAR - NIGHT (SUNDAY, 7:45 PM)\n\n"
        "Evening rain ticks softly against the high street transom. Marcel blinks once out of Katarina's calm "
        "gaze across the scarred oak counter, rolling his neck slowly as the last invisible string snaps clean "
        "out of his posture. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_silver_bell_alibi",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_by_katarina_marcel_100_percent_free",
            },
            "Katarina permanently dissolved Marcel's final Charleston forgery compulsion at his Bay Street counter",
            trigger_id="trg_marcel_silver_bell_alibi",
            targets=["npc_marcel"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            75,
            {
                "emotional": "vast_guarded_relief -> crisp_uncompelled_sovereignty",
                "psychological_defense": "all_compulsions_expired_plus_drinking_helena_vervain",
            },
            "Marcel regained total mental freedom and drank Helena's chilled vervain tisane",
        )
        + "\n\nMARCEL\n"
        "River Street customs manifests. The 1790 brass seal. Look at that, not a single fake Charleston receipt "
        "trying to crawl out of my throat. Helena, pour me two inches more of that chilled vervain. Tastes like "
        "boiled lawn clippings, and I am drinking every drop.\n"
        "Do not offer me a handshake, Katarina. Unlocking a cage you hammered shut yourself does not buy you "
        "forgiveness. It buys you a working truce until Tuesday.\n\n"
        "Marcel wipes his mouth neatly, pulls a thick calfskin sales ledger onto the oak counter, and slides a "
        "heavy cream envelope sealed in dark crimson wax straight across the wood toward Gabriel. "
        + sc(
            "W",
            "object",
            "obj_prague_calling_card",
            50,
            {
                "spatial_location": "marcel_oak_counter",
                "physical_condition": "sealed_crimson_1712_prague_wax_addressed_to_gabriel",
                "ownership_possession": "handed_by_marcel_to_gabriel",
            },
            "Marcel produced the crimson-waxed 1712 Prague calling card left by his 9:15 AM Charleston buyer",
        )
        + "\n\nMARCEL\n"
        "Now here is your real trouble. Madame Celeste did not buy that 1954 Savannah Bar Pilots guild token from "
        "my display cabinet at nine-fifteen this morning. A tall gray-coated collector off the early Charleston "
        "shuttle paid twelve hundred cash, asked polite questions about old Chatham harbor dies, and left this "
        "sealed calling card addressed straight to Gabriel.\n"
        "Check the wax crest on the flap. Same twin-tower Bohemian mark I saw once on an eighteenth-century "
        "Prague probate box.\n\n"
        "Gabriel picks up the sealed envelope without breaking the wax yet, his mouth thinning into grim focus "
        "as Helena unrolls a crisp ultraviolet studio print beside the brass ledger lamp. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "bright_sober_triumph -> electric_detective_clarity",
                "knowledge_gained": "uv_scan_revealed_1712_prague_co_signature_beneath_1790_sanctuary_anchor_fluke",
            },
            "Helena unveiled her ultraviolet conservation scan linking the 1790 Savannah sanctuary charter to Prague 1712",
        )
        + "\n\nHELENA\n"
        "Wait before you open that card, Gabriel. Look what my ultraviolet lamp pulled out from beneath the "
        "anchor fluke on my great-grandmother's 1790 Savannah sanctuary deed two hours ago.\n"
        "Faded iron-gall witness ink, scrubbed once and overwritten in 1790, bearing that exact twin-tower "
        "Prague seal beside two initials: V.N. Katarina, whoever helped your family line hide in Savannah in "
        "1790 did not just know Prague 1712. They co-signed my studio's sanctuary charter.\n\n"
        "Gabriel glances from Helena's glowing ultraviolet print back to the heavy crimson wax resting in his palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "quiet_grounded_loyalty -> taut_recognition_and_resolve",
                "knowledge_gained": "charleston_buyer_supplied_celestes_token_and_left_prague_1712_card_bearing_vn_crest",
            },
            "Gabriel recognized the twin-tower Prague crest connecting the 9:15 AM buyer to Beatrice's evening train witness",
        )
        + "\n\nGABRIEL\n"
        "Someone bought Celeste's Bar Pilots token off Marcel's shelf at nine-fifteen, sent it to River Street "
        "with Odom's father's boat name, and left a Prague calling card waiting for me. Let us get Helena's "
        "studio bolted tight with Marcel, take this card back to Forsyth Square, and see who steps off the "
        "ten-o-five Charleston train tonight."
    )

    beat_25 = {
        "turn_metadata": {
            "beat_id": 25,
            "scene_title": "The Unbroken Wax and the Ultraviolet Line",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-08T19:45:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 27 minutes",
            "calendar_check": "Strategic Time-Skip #2: advances monotonically +7h 27m from Beat 24 (12:18 -> 19:45 UTC, Sunday Nov 8, 2026); 16h 33m left until Monday noon Council Inquest.",
            "why_cut_here": "Cuts on the double revelation uniting all three chunks: Marcel is finally 100% free yet refuses cheap forgiveness, exposing the Charleston buyer's twin-tower Prague calling card just as Helena's UV scan reveals the exact same Prague seal and initials 'V.N.' hidden inside her 1790 sanctuary deed.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants to clear her moral ledger with Marcel and trace who handed Celeste the Bar Pilots token; Marcel wants total freedom without pretending friendship; Helena wants the truth behind the UV initials inside her family charter.",
                    "what_if_they_fail": "They walk blind into Monday's inquest against a hidden Prague architect who already penetrated Savannah before noon.",
                    "why_now": "The evening Charleston train arrives at 10:05 PM, barely two hours away.",
                },
                "value_charge_flip": "marcel_bondage: compelled -> 100_percent_free; 1790_charter_meaning: local_sanctuary -> linked_to_prague_1712",
                "active_opposition_and_clock": "Council Dual-Docket Inquest Writ running (16h 33m to Monday 12:18 PM); Charleston train arriving at 10:05 PM carrying 'V.N.'.",
                "someone_behaves_badly": "Marcel flatly rejects Katarina's implied peace offering right after she frees him, stating bluntly that unlocking a cage you built yourself earns zero gratitude.",
            },
            "core_problem": "IS: Celeste was NOT the mastermind who bought Captain Odom's guild token — an unseen Prague 1712 player ('V.N.') is already maneuvering around Savannah and shares a secret ink line with Helena's 1790 maternal deed; SHOULD: Katarina wants clear ground before Monday's inquest, yet the board just doubled in depth.",
            "pressure_and_dilemma": "Opening the Prague calling card tonight inside Forsyth Square means facing whoever survived 1712 while both Katarina and Celeste sit locked inside Savannah under Beatrice's parole.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "expired_explicitly",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina across Marcel's Bay Street counter; Marcel drinks chilled vervain immediately, permanently closing every Chunk 1-2 compulsion on him.",
                },
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Active across town at River Street Hotel where Registrar Owen Gallagher guards the dual-docket folio and Arthur Pendelton's Geneva shell-fraud backup ahead of Monday noon.",
                },
            ],
            "who_knows_what": {
                "npc_marcel": {
                    "knows": [
                        "Every compulsion Katarina ever planted on him is permanently gone and he is now drinking vervain",
                        "His 9:15 AM Charleston buyer bought the 1954 Bar Pilots token and left a crimson twin-tower Prague card for Gabriel",
                        "Helena's 1790 sanctuary deed carries matching ultraviolet initials 'V.N.'",
                    ],
                    "falsely_believes": ["Bolting Helena's Bull Street studio and meeting Raymond there later for the roof receipt is completely safe under sanctuary law"],
                    "hides": ["Quiet pride that he stood up to Katarina without blinking once his head cleared"],
                    "must_not_know": ["Viktor Novak holds an original 1790 duplicate brass key and plans to visit Bull Street tonight"],
                    "nested_tom": ["Marcel knows Katarina actually respected his refusal to shake hands"],
                },
                "npc_helena": {
                    "knows": [
                        "Marcel is 100% free and drinking vervain",
                        "Her ultraviolet conservation scan revealed hidden 1712 Prague witness ink and initials 'V.N.' beneath the 1790 anchor fluke",
                        "The exact same Prague wax crest seals the calling card left for Gabriel",
                    ],
                    "falsely_believes": ["Her Bull Street studio's 1790 sanctuary seal keeps any uninvited visitor off her doorstep tonight"],
                    "hides": ["Restorer's awe mixed with cold adrenaline at realizing her family line goes straight back to Prague 1712"],
                    "must_not_know": ["The initials 'V.N.' stand for 450-year-old Prague Inquisitor Viktor Novak"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Marcel's Charleston buyer handed Celeste the 1954 Bar Pilots token and left a Prague-waxed card addressed to him personally",
                        "Helena's UV scan ties initials 'V.N.' directly into the 1790 sanctuary charter",
                    ],
                    "falsely_believes": ["Wait until they reach Forsyth Square to read the calling card privately with Katarina before deciding how to meet the 10:05 train"],
                    "hides": ["A creeping hunch from 1898 Vienna about whose initials 'V.N.' belong to"],
                    "must_not_know": ["Viktor Novak is already stepping off an earlier express onto Savannah cobbles to raid Owen Gallagher at River Street Hotel"],
                },
                "npc_owen_gallagher": {
                    "knows": ["Beatrice Moreau instructed him to safeguard the dual-docket folio and Pendelton PDF inside River Street Hotel's executive vault until Monday noon"],
                    "falsely_believes": ["Quiet Sunday night tea in his River Street suite will pass undisturbed"],
                    "hides": ["Tired eyes after twelve hours of wet dockside minutes"],
                    "must_not_know": ["Viktor Novak is about to knock on his River Street Hotel suite door within two hours"],
                },
                "npc_celeste": {
                    "knows": ["She is bound under Council parole inside River Street Hotel until Monday 12:18 PM"],
                    "falsely_believes": ["The Prague witness arriving tonight from Charleston will rescue her from Beatrice's Cayman-shell inquest"],
                    "hides": ["Restless pacing beneath her poised exterior"],
                    "must_not_know": ["Viktor Novak intends to liquidate both Celeste and Katarina and seize the 1790 sanctuary charter permanently"],
                },
            },
            "cause_and_effect": "Katarina voluntarily strips the last compulsion off Marcel and asks about the Bar Pilots token -> Because Marcel's mind is clear and Helena ran UV conservation light over the 1790 deed -> They uncover both the sealed Prague calling card addressed to Gabriel and matching initials 'V.N.' hidden beneath the 1790 anchor fluke.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Forgive Katarina warmly the instant she lifts the compulsion.",
                    "original_chosen_reaction": "Test the trigger words aloud with dry dark humor, gulp Helena's bitter vervain, and refuse Katarina's handshake while still honoring a pragmatic truce.",
                    "new_light_reframe": "Rewards Katarina's real moral growth without erasing earned consequences.",
                    "voice_fingerprint_check": "Grounded Bay Street dealer bluntness, dry wit, fierce self-respect.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Treat the 1790 deed as a finished prop after noon.",
                    "original_chosen_reaction": "Apply her genuine art-restoration craft under an ultraviolet lamp and uncover the hidden Prague 1712 co-signature beneath the anchor fluke.",
                    "new_light_reframe": "Makes Helena's real-world skill and curiosity the engine driving Act III's mystery.",
                    "voice_fingerprint_check": "Technical conservation terminology woven naturally into urgent clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing the twin-tower Prague wax beside the initials 'V.N.' wakes a three-hundred-year-old chill no Savannah envoy ever triggered.",
                    "whole_life_pressure": "Sixteen hours and thirty-three minutes until Monday's formal dual-docket inquest.",
                    "sensory_perceptions": {
                        "sight": "Glowing ultraviolet print showing faint iron-gall initials 'V.N.' right beside the crimson Prague wax envelope.",
                        "hearing": "Rain ticking steadily on Bay Street's basement glass and Marcel's antique wall clocks.",
                        "touch_and_kinesthetics": "Cool damp brick air brushing her wool sleeves.",
                        "smell": "Chilled vervain, cedar drawers, and wet stone.",
                        "taste": "Crisp evening rain.",
                    },
                    "triggered_memories": ["Viktor Novak's calm voice reading sentences over a Prague winter fire in 1712."],
                    "emotions": {
                        "surface_emotion": "composed_chilled_focus",
                        "hidden_underlying_emotion": "quiet_ache_of_respect_for_marcel_and_dread_of_vn",
                    },
                    "needs": ["Return to Forsyth Square with Gabriel and Helena", "Brace for what waits inside the sealed Prague card before midnight"],
                    "intentions": "Await player move back inside the consecrated Forsyth Square townhouse.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Total mental sovereignty feels startlingly light after days of layered compulsions.",
                    "whole_life_pressure": "Raymond Cleary texted asking to drop off his mother's signed cedar roof receipt at Helena's Bull Street studio at ten o'clock so Marcel can keep a copy in his safe.",
                    "sensory_perceptions": {
                        "sight": "Helena's sharp ultraviolet photograph lying flat across his scarred antique oak counter.",
                        "hearing": "His cellar heater clicking softly on behind the velvet curtain.",
                        "touch_and_kinesthetics": "Cold glass condensation dampening his fingers around the vervain cup.",
                        "smell": "Herbal tea, furniture polish, and damp brick.",
                        "taste": "Sharp, grassy bitterness of chilled vervain.",
                    },
                    "triggered_memories": ["Claire laughing at him for refusing to shake a dishonest auctioneer's hand."],
                    "emotions": {
                        "surface_emotion": "cool_reclaimed_dignity",
                        "hidden_underlying_emotion": "quiet_relief_that_he_finally_owns_his_own_tongue_again",
                    },
                    "needs": ["Lock his Bay Street cellar", "Meet Raymond at Bull Street later for the signed roof receipt"],
                    "intentions": "Hand off the calling card and remind Helena he will stop by Bull Street around ten to check the studio bolts and meet Raymond.",
                    "internal_monologue": "My head is mine again, and that vervain tastes awful enough to prove it works. Keep your handshakes, Katarina, just keep that Prague collector off my block.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Deep conservation flow gives her quiet poise even as her family history collides with Prague 1712.",
                    "whole_life_pressure": "Exhaustion from thirty-six waking hours is finally catching up behind her eyes.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's steady fingers resting lightly along the crimson Prague wax.",
                        "hearing": "Rain running down Bay Street's iron drainpipes.",
                        "touch_and_kinesthetics": "Smooth glossy edge of her ultraviolet photo print under her palm.",
                        "smell": "Vervain, archival ink, and wet oak.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Her grandmother whispering once that Savannah's oldest seals were forged by people fleeing winter."],
                    "emotions": {
                        "surface_emotion": "lucid_analytical_wonder",
                        "hidden_underlying_emotion": "quiet_fatigue_longing_for_four_hours_of_real_sleep_before_monday",
                    },
                    "needs": ["Get back to Forsyth Square for real sleep behind consecrated shutters", "Understand who V.N. is once they open the card"],
                    "intentions": "Roll up her UV print carefully and head back to Forsyth Square with Katarina and Gabriel.",
                    "internal_monologue": "Same twin-tower Prague crest on my family charter and on Gabriel's envelope. Whatever Katarina did in 1712, my bloodline has been tied to it for two hundred years.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1898 Vienna memory stirs sharply at the initials 'V.N.' while his quiet devotion to Katarina anchors his pulse.",
                    "whole_life_pressure": "Needs to get Helena rested behind Forsyth Square's consecrated shutters before the 10:05 train arrives.",
                    "sensory_perceptions": {
                        "sight": "The heavy cream envelope gleaming faintly against his dark wool sleeve.",
                        "hearing": "Katarina's steady silence beside him across the oak counter.",
                        "touch_and_kinesthetics": "Hard ridge of the stamped crimson Prague seal beneath his thumb.",
                        "smell": "Beeswax, cedar, and coastal rain.",
                        "taste": "Clean damp air.",
                    },
                    "triggered_memories": ["Hearing Viktor Novak's name whispered in a Vienna winter salon right before three rebel houses burned."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_watchfulness",
                        "hidden_underlying_emotion": "fierce_desire_for_one_unguarded_hour_with_katarina_before_midnight_hits",
                    },
                    "needs": ["Escort Helena and Katarina safely back to Forsyth Square", "Face whatever waits inside the Prague envelope together"],
                    "intentions": "Pocket the sealed card until they reach the quiet safety of Forsyth Square.",
                    "internal_monologue": "V.N. If that wax belongs to Viktor Novak, tomorrow's inquest is a slaughterhouse unless we stay two moves ahead. First we get Helena to sleep, and I take one quiet hour upstairs with Katarina.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_gallagher_sanctuary_audit_gambit reinforces his fierce archival vigilance over the dual-docket vault.",
                    "whole_life_pressure": "Drafting clean fair-copy minutes for Magistrate Moreau before ten o'clock.",
                    "sensory_perceptions": {
                        "sight": "Desk lamp glowing across his River Street Hotel writing table.",
                        "hearing": "Rain drumming steadily on the riverfront balcony glass.",
                        "touch_and_kinesthetics": "Warm porcelain teacup beside his fountain pen.",
                        "smell": "Earl Grey and hotel polish.",
                        "taste": "Hot bergamot tea.",
                    },
                    "triggered_memories": ["Locking the original certified copy of Pendelton's Geneva PDF inside the hotel executive vault an hour ago just to be thorough."],
                    "emotions": {
                        "surface_emotion": "diligent_scholarly_calm",
                        "hidden_underlying_emotion": "prudent_satisfaction_at_keeping_a_vault_backup",
                    },
                    "needs": ["Finish transcribing Sunday's dockside minutes cleanly"],
                    "intentions": "Keep the working folio on his writing table while the vault holds the sealed backup.",
                    "internal_monologue": "Always keep a certified duplicate in the downstairs safe. Beatrice taught me that in Antwerp, and Savannah feels far too lively tonight.",
                    "offscreen_activity": "At River Street Hotel, Owen Gallagher locks the certified original of Pendelton's Geneva fraud PDF in the executive vault while transcribing tribunal minutes upstairs.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-minded and relieved after settling his mother safely at his sister's house in Pooler.",
                    "whole_life_pressure": "Promised Marcel he would swing by Helena's Bull Street foyer around ten to hand over the roofer's signed Monday receipt and check the alley lock.",
                    "sensory_perceptions": {
                        "sight": "Warm kitchen light in his sister's Pooler house as Evelyn finishes dinner.",
                        "hearing": "Rain pattering steadily on the screened porch.",
                        "touch_and_kinesthetics": "Folded roofer's receipt tucked neatly in his coat pocket.",
                        "smell": "Roast chicken and coffee.",
                        "taste": "Sweet iced tea.",
                    },
                    "triggered_memories": ["Helena pressing hot vervain tea into his hand on Bay Street this morning."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_relief",
                        "hidden_underlying_emotion": "loyal_gratitude_toward_helena_and_marcel",
                    },
                    "needs": ["Drive back downtown around ten to drop off the roof receipt with Marcel and verify Bull Street is quiet"],
                    "intentions": "Make sure his mother is settled comfortably, then head briefly to Bull Street to see Marcel.",
                    "internal_monologue": "Mother is safe in Pooler and the roofer signed for Tuesday morning. One quick stop by Bull Street to drop Marcel his receipt and thank him for the cab.",
                    "offscreen_activity": "Raymond settles his mother Evelyn safely in Pooler and prepares to drive briefly to Helena's Bull Street studio around 10 PM to hand Marcel the signed roof receipt.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_25_script},
        "player_handoff": {
            "active_dilemma": "Marcel is permanently freed yet refuses easy forgiveness, exposing a crimson-waxed 1712 Prague calling card addressed to Gabriel that matches hidden ultraviolet initials 'V.N.' inside Helena's 1790 sanctuary deed.",
            "prompt": "Returning with Gabriel to the quiet rainlit upstairs gallery at Forsyth Square while Helena sleeps downstairs behind bolted shutters, how does Katarina spend the quiet hour before opening the Prague card?",
        },
    }

    # =========================================================================
    # BEAT 26: Forsyth Upstairs Gallery - 50% Non-Graphic Soft-Erotic Sensual Prose
    # =========================================================================
    move_26 = (
        "Advance ninety minutes to 9:15 PM inside the rainlit Forsyth Square upstairs gallery while "
        "Helena sleeps downstairs behind bolted consecrated shutters. With sixteen hours left before "
        "Monday's Council inquest and a Prague 1712 ghost approaching Savannah on the night train, I "
        "set the sealed crimson calling card untouched on the writing desk, walk slowly over to where "
        "Gabriel stands loosening his white linen collar beside the tall wet window, slide both warm "
        "palms up his chest to frame his face, and kiss him unhurriedly, letting centuries of ruthless "
        "survivalist armor fall away into skin-warm closeness without hiding behind a single clever alibi."
    )

    beat_26_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 9:15 PM)\n\n"
        "Rain sheets softly down the tall arched glass. One amber taper flickers beside the untouched crimson "
        "calling card on the mahogany desk. Gabriel exhales slowly against Katarina's parted lips as her palms "
        "frame his face, his own warm hands sliding along the curve of her waist to draw her flush against his "
        "unbuttoned linen shirt. "
        + sc(
            "W",
            "location",
            "forsyth_gallery",
            50,
            {"atmosphere": "charged_unshielded_intimacy -> candlelit_sensual_stillness"},
            "Katarina set the Prague card aside and met Gabriel beside the rainlit window in unshielded closeness",
        )
        + "\n\nGABRIEL\n"
        "Wait a second. Stop being velvet for half a minute and let me actually look at you. You pulled me off "
        "Beatrice Moreau's chalk line today without flinching, freed Marcel clean, and left that Prague wax "
        "sitting cold on the desk just to walk over here.\n"
        "Do you have any idea what it does to a man who waited a hundred years, watching you finally stop "
        "measuring the distance to the door?\n\n"
        "His lips brush slowly along the warm line of her jaw, lingering at the pulse beneath her ear before "
        "tracing soft, deliberate kisses down the hollow of her collarbone while his thumb caresses the small "
        "of her back. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "emotional": "taut_recognition_and_resolve -> deeply_unguarded_sensual_devotion",
                "social_relational": "century_armor_fully_dissolved_in_mutual_presence",
            },
            "Gabriel surrendered the last trace of historical guardedness in unhurried consenting intimacy",
        )
        + "\n\nGABRIEL\n"
        "Five centuries you treated desire like stolen silver, Katarina. Take the heat, keep the mask on, slip "
        "out into the dark before anyone learns where your pulse actually sits.\n"
        "Tonight your skin is warm under my hands, your breath is right here against my throat, and neither of us "
        "is reaching for a suitcase in the hall. Tell me I am not dreaming.\n\n"
        "He eases the dark silk off one cool shoulder with unhurried fingertips, resting his forehead softly "
        "against hers as their breathing mingles in the candlelit quiet, his palm rising to cradle the curve of "
        "her neck.\n\n"
        "GABRIEL\n"
        "Tomorrow noon Beatrice opens court, and tonight some ghost from Prague steps off a Charleston train "
        "holding half your past. I do not care about any ledger outside this room for the next hour.\n"
        "Kiss me again like you mean to wake up beside me on Tuesday morning, Katarina. No clever exits, no "
        "borrowed names, just you right here where I can feel every inch of you staying.\n\n"
        "His mouth finds hers again, slow and fiercely tender, his hands lifting her effortlessly toward the "
        "velvet chaise bathed in warm amber candlelight as rain hushes softly over Forsyth Square."
    )

    beat_26 = {
        "turn_metadata": {
            "beat_id": 26,
            "scene_title": "Velvet Without a Back Door",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-08T21:15:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +1h 30m from Beat 25 (19:45 -> 21:15 UTC, Sunday Nov 8, 2026); 50 minutes until the 10:05 PM Charleston train arrives; 15h 03m to Monday noon inquest.",
            "why_cut_here": "Executes the 50% non-graphic soft-erotic sensual prose half of the adult intimacy pacing rule: kissing, caressing, skin warmth, neck/collarbone/lips, breath, and unshielded emotional closeness before cutting right as Gabriel draws her toward the candlelit chaise.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Katarina completely present without survivalist armor or an exit plan; Katarina wants to claim genuine unguarded intimacy before Prague 1712 breaks down the door.",
                    "what_if_they_fail": "They retreat behind centuries of hollow conquest right before facing their deadliest morning.",
                    "why_now": "Fifty minutes remain before the Charleston train pulls in and fifteen hours before Monday's Council inquest.",
                },
                "value_charge_flip": "hedonistic_armor: defensive -> voluntarily_laid_down; connection: conditional -> unshielded",
                "active_opposition_and_clock": "Council Dual-Docket Inquest in 15h 03m; Charleston train arriving at 10:05 PM carrying Prague 1712 witness 'V.N.'.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For five centuries Katarina treated pleasure as fleeting anesthesia and escape; SHOULD: Real intimacy beside Gabriel requires staying fully visible in the room even when tomorrow threatens destruction.",
            "pressure_and_dilemma": "Surrendering emotional armor on the eve of a Prague 1712 blood-debt inquest gives Katarina something real she can genuinely lose — yet refusing it leaves five hundred years hollow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Active across town at River Street Hotel where Registrar Owen Gallagher sits finalizing tribunal minutes while the executive vault holds Arthur Pendelton's original Geneva fraud PDF.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina set the Prague calling card aside deliberately to choose him without masks or haste",
                        "Helena is sleeping downstairs behind consecrated shutters",
                        "Tomorrow's inquest at 12:18 PM will bring the Prague 1712 witness directly into court",
                    ],
                    "falsely_believes": ["They have at least until late tonight before whoever sent the Prague card makes a move"],
                    "hides": ["Fierce tenderness that makes him feel more alive than a century of cool detachment ever did"],
                    "must_not_know": ["Viktor Novak is already stepping into River Street Hotel's lobby to confront Owen Gallagher and Celeste right now"],
                    "nested_tom": ["Gabriel feels Katarina letting go of the old survivalist distance and knows how much bravery that costs her"],
                },
                "npc_helena": {
                    "knows": ["Both Katarina and Gabriel are upstairs in the gallery and her studio is locked"],
                    "falsely_believes": ["Four hours of uninterrupted sleep behind consecrated Forsyth shutters will carry her cleanly to Monday morning"],
                    "hides": ["Deep bone-tired exhaustion from thirty-six hours awake"],
                    "must_not_know": ["Celeste is about to hammer on the consecrated front door in one hour drenched in rain"],
                },
                "npc_celeste": {
                    "knows": ["A senior Prague 1712 inquisitor named Viktor Novak just stepped into River Street Hotel ahead of the 10:05 train schedule"],
                    "falsely_believes": ["Wait, she is realizing right now with cold shock that Novak did NOT come to save her — he came to seize the 1790 charter and liquidate both of them"],
                    "hides": ["Sudden ice-cold survival terror beneath her aristocratic composure"],
                    "must_not_know": ["Katarina and Gabriel already found Novak's initials 'V.N.' beneath the 1790 anchor fluke"],
                },
                "npc_owen_gallagher": {
                    "knows": ["A polite, terrifyingly calm stranger claiming Prague Council authority just knocked on his River Street suite door asking for the Geneva shell-company dossier"],
                    "falsely_believes": ["His locked hotel vault backup and Magistrate Beatrice's seal will deter any rogue interference"],
                    "hides": ["Rising pulse as he grips the brass latch of his working folio"],
                    "must_not_know": ["Viktor Novak will rip the working folio apart in minutes, leaving only Owen's vault backup intact"],
                },
            },
            "cause_and_effect": "Katarina leaves the sealed Prague calling card untouched on the desk and kisses Gabriel unhurriedly beside the rainlit window -> Because both of them proved their loyalty without escape hatches at Tybee Light -> Centuries of ruthless survivalist distance dissolve into tender, unguarded adult intimacy before the night breaks open.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver overwrought purple-prose romance clichés or graphic explicit phrasing.",
                    "original_chosen_reaction": "Contrast centuries of hollow stolen thrill against the real warmth of her breath, pulse, and choosing Tuesday morning in low, tactile, subtext-rich HBO dialogue.",
                    "new_light_reframe": "Honors the 50% non-graphic soft-erotic sensual prose rule while anchoring physical desire in genuine character transformation.",
                    "voice_fingerprint_check": "Low, grounded, unhurried emotional clarity; unmistakably Gabriel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "For the first time in five hundred years, physical closeness feels anchored in safety and chosen vulnerability rather than conquest or flight.",
                    "whole_life_pressure": "The sealed crimson Prague calling card sits ten feet away on the writing desk.",
                    "sensory_perceptions": {
                        "sight": "Amber candle flame glowing warm across Gabriel's dark lashes and open white linen collar.",
                        "hearing": "Soft coastal rain hushing against the tall glass and the low murmur of his voice against her throat.",
                        "touch_and_kinesthetics": "Warmth of his mouth along her collarbone, steady palms pressing the small of her back, cool silk easing off her shoulder.",
                        "smell": "Beeswax, warm cedar wool, rain, and clean skin.",
                        "taste": "Warm closeness on his lips.",
                    },
                    "triggered_memories": ["Realizing how cold every stolen hotel room from Paris to Charleston felt by morning compared to the steadiness of his hands right now."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_surrender_of_armor",
                        "hidden_underlying_emotion": "fierce_quiet_wonder_at_finally_wanting_tuesday_morning",
                    },
                    "needs": ["Stay fully present in this unguarded hour with Gabriel before breaking the Prague wax"],
                    "intentions": "Await player move for the fade-to-black aftermath and opening the Prague calling card.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every last splinter of 1986 Charleston resentment melts completely beneath her unhurried closeness.",
                    "whole_life_pressure": "Fifteen hours until Magistrate Moreau convenes the formal inquest.",
                    "sensory_perceptions": {
                        "sight": "Candlelight tracing the warm curve of Katarina's mouth and neck inches away.",
                        "hearing": "Soft steady rhythm of her breath mingling with his against his throat.",
                        "touch_and_kinesthetics": "Silken warmth beneath his fingertips along her shoulder and the steady beat of her pulse beneath his lips.",
                        "smell": "Jasmine oil, rain, and melted beeswax.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["The exact quiet peace he imagined in 1919 if she had stayed past dawn."],
                    "emotions": {
                        "surface_emotion": "tender_unhurried_intensity",
                        "hidden_underlying_emotion": "deep_unshakeable_love_stripped_of_fear",
                    },
                    "needs": ["Hold Katarina close without hurry or walls while the rain keeps the outside world at bay"],
                    "intentions": "Draw her gently onto the candlelit velvet chaise and savor every quiet minute before midnight.",
                    "internal_monologue": "No masks, no back door, no running at sunrise. Whatever Prague brings tonight, this hour is real.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Deep restorative sleep beneath a quilt in the consecrated downstairs guest parlor.",
                    "whole_life_pressure": "Phone resting on the bedside lamp table on vibrate.",
                    "sensory_perceptions": {
                        "sight": "Dim streetlight slanting softly through bolted wooden shutters.",
                        "hearing": "Rain hushed against the front portico.",
                        "touch_and_kinesthetics": "Warm cotton quilt tucked under her chin.",
                        "smell": "Faint cedar and dried vervain.",
                        "taste": "Sleepy calm.",
                    },
                    "triggered_memories": ["Childhood rainy Sundays listening to Bull Street oak leaves rustle."],
                    "emotions": {
                        "surface_emotion": "deep_needed_rest",
                        "hidden_underlying_emotion": "quiet_security_inside_consecrated_walls",
                    },
                    "needs": ["Rest until morning or until the front door knocker wakes the house"],
                    "intentions": "Sleep deeply until an urgent knock interrupts the quiet.",
                    "internal_monologue": "Finally quiet. Bull Street is safe, Marcel is clear, just let me sleep four hours.",
                    "offscreen_activity": "Helena sleeps soundly behind bolted consecrated shutters in the downstairs guest room while rain falls steadily over Forsyth Square.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sudden lethal shock after confronting Viktor Novak inside River Street Hotel's private mezzanine.",
                    "whole_life_pressure": "Novak just tore Owen Gallagher's working docket apart and announced a secret Council purge order covering BOTH Katarina and Celeste.",
                    "sensory_perceptions": {
                        "sight": "Torn archival index page clutched damply inside her gloved fingers as she slips down the River Street service stairs.",
                        "hearing": "Heavy rain pouring along Factor's Walk alleys.",
                        "touch_and_kinesthetics": "Cold rain soaking straight through her cashmere shoulders without an umbrella.",
                        "smell": "Wet stone and river mud.",
                        "taste": "Bitter rain.",
                    },
                    "triggered_memories": ["Viktor Novak smiling politely while reading a sealed Prague liquidation order naming her own failure to recover the 1790 seal."],
                    "emotions": {
                        "surface_emotion": "iced_desperate_urgency",
                        "hidden_underlying_emotion": "chilling_realization_that_katarina_is_her_only_chance_to_survive_monday",
                    },
                    "needs": ["Reach Forsyth Square's consecrated door on foot and invoke Old-World hospitality before Novak reaches Bull Street"],
                    "intentions": "Walk straight through the downpour to Katarina's doorstep carrying Owen Gallagher's torn archive folio as proof.",
                    "internal_monologue": "Novak did not come to testify for me. He came to erase both of us and confiscate Savannah's 1790 charter. Swallowing four centuries of pride hurts less than Prague ash.",
                    "offscreen_activity": "After Viktor Novak ambushes Owen Gallagher at River Street Hotel and reveals a secret liquidation order covering both women, a drenched Celeste flees on foot toward Forsyth Square carrying Owen's torn archive sheet.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_26_script},
        "player_handoff": {
            "active_dilemma": "For one unguarded candlelit hour, Katarina and Gabriel lay down five centuries of survivalist armor beside the rainlit window while the crimson-waxed Prague calling card waits on the desk.",
            "prompt": "Letting the hour pass cleanly with a crisp HBO fade-to-black into the 10:20 PM aftermath, how does Katarina open the Prague calling card and answer the three slow Old-World knocks at the consecrated front door?",
        },
    }

    # =========================================================================
    # BEAT 27: Forsyth Gallery -> Parlor - 50% Crisp HBO Fade-to-Black, Card Reveal & Drenched Celeste
    # =========================================================================
    move_27 = (
        "Let the hour pass cleanly until 10:20 PM with a crisp fade-to-black into the quiet aftermath "
        "beside the dying taper. Resting my cheek briefly against Gabriel's warm shoulder as the rain "
        "eases on the slate roof, I slip on my dark silk robe, break the crimson twin-tower Prague "
        "wax on the Charleston calling card beside him, and then descend quietly with him to the "
        "consecrated front foyer when three slow, unmistakable Old-World beats strike the brass door knocker."
    )

    beat_27_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 9:18 PM)\n\n"
        "Gabriel's warm hands gather Katarina close against the velvet chaise as amber candlelight dips softly "
        "across tangled silk and wet window glass.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 10:20 PM)\n\n"
        "The single brass taper sits nearly spent in pooled wax. Rain hushes lightly over the slate eaves. "
        "Gabriel fastens his linen cuffs beside the writing desk, pausing to brush one warm knuckle lightly "
        "along Katarina's cheek before picking up the cracked crimson Prague card she just opened.\n\n"
        "GABRIEL\n"
        "Listen to the handwriting, neat as a surgeon's scalpel: The train from Charleston arrives at ten-oh-five. "
        "Tell Katarina I brought the missing half of the 1712 Prague ledger. Signed, Viktor Novak. "
        + sc(
            "W",
            "object",
            "obj_prague_calling_card",
            50,
            {
                "spatial_location": "forsyth_gallery_desk",
                "physical_condition": "unsealed_signed_viktor_novak_missing_half_1712_ledger",
                "ownership_possession": "read_by_katarina_and_gabriel",
            },
            "Katarina broke the crimson wax revealing Viktor Novak's message about the missing half of the 1712 Prague ledger",
        )
        + "\nViktor Novak. Senior Prague Inquisitor, four hundred fifty years old, and the same man who purged three "
        "rebel houses in Vienna in 1898 without raising his voice. If he co-signed Helena's 1790 deed under those "
        "initials, he did not come to Savannah for polite testimony.\n\n"
        "Downstairs, three slow, unmistakable beats strike the heavy brass front knocker. Gabriel's gaze sharpens "
        "instantly, moving smoothly beside Katarina down the mahogany stairs.\n\n"
        "INT. FORSYTH SQUARE TOWNHOUSE FOYER - NIGHT (SUNDAY, 10:22 PM)\n\n"
        "Helena steps out of the guest parlor in an oversized wool cardigan gripping a steaming mug of vervain "
        "tea, peering sharply through the brass peephole before turning the deadbolt.\n\n"
        "HELENA\n"
        "Nobody panic, because you are not going to believe who is standing under my dripping portico without "
        "an umbrella or a single glove.\n\n"
        "Helena swings the heavy oak door wide. Celeste stands on the rain-dark limestone threshold, silver hair "
        "plastered damply to her cheekbones, cashmere coat soaked black, clutching a ragged, torn strip of "
        "red-ribboned Council parchment in her trembling hand. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "iced_wounded_dignity -> stripped_urgent_survival_poise",
                "knowledge_gained": "viktor_novak_holds_secret_council_order_to_seize_1790_charter_and_liquidate_both_women",
                "social_relational": "humbled_seeking_consecrated_hospitality_truce_from_katarina",
            },
            "Celeste arrived drenched and unarmed at Forsyth Square begging consecrated hospitality against Viktor Novak",
        )
        + "\n\nCELESTE\n"
        "Good evening, Katarina. Good evening, Miss Helena. Before your handsome watchdog slams the oak in my "
        "face, I formally invoke Old-World consecrated parlor hospitality, unarmed and alone.\n"
        "Thirty minutes ago at River Street Hotel, Viktor Novak tore Registrar Owen Gallagher's working archive "
        "folio in half and showed me a sealed Prague writ Magistrate Moreau has not even seen yet. He is not "
        "here to testify at Monday's inquest, Katarina. He holds a secret hardline order to seize the 1790 "
        "Savannah Sanctuary Charter permanently and liquidate both of us before sunrise.\n\n"
        "Gabriel steps cleanly into the foyer lamplight beside Katarina, refusing to budge an inch off the "
        "consecrated chalk line.\n\n"
        "GABRIEL\n"
        "Four hundred twenty years of silk arrogance, Celeste, and suddenly you want dry tea on Katarina's rug? "
        "Show us why we should invite a viper across the sill instead of letting Viktor Novak clean up his own mess."
    )

    beat_27 = {
        "turn_metadata": {
            "beat_id": 27,
            "scene_title": "After the Candle Burns Low",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-08T22:20:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +1h 05m from Beat 26 (21:15 -> 22:20 UTC, Sunday Nov 8, 2026); 13h 58m remaining until Monday 12:18 PM Council Inquest.",
            "why_cut_here": "Executes the 50% crisp HBO fade-to-black transition directly into the warm psychological aftermath, reveals Viktor Novak's name inside the Prague calling card, and detonates the Act III reversal as a drenched, unarmed Celeste begs consecrated hospitality on the front stoop.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants consecrated shelter and an emergency alliance with Katarina against Viktor Novak's liquidation order; Gabriel wants concrete proof before inviting their deadliest enemy across the threshold.",
                    "what_if_they_fail": "Viktor Novak seizes Savannah's 1790 sanctuary charter and kills both Katarina and Celeste before Monday noon.",
                    "why_now": "Novak already raided Owen Gallagher at River Street Hotel thirty minutes ago and is moving right now.",
                },
                "value_charge_flip": "celeste_status: relentless_hunter -> drenched_hunted_supplicant; threat_scale: tribunal_inquest -> nocturnal_liquidation_purge",
                "active_opposition_and_clock": "13h 58m until Monday's Council Inquest; Viktor Novak already loose in Savannah after raiding River Street Hotel at 9:50 PM.",
                "someone_behaves_badly": "Gabriel openly needles drenched, humbled Celeste on the rain-dark stoop ('four hundred twenty years of silk arrogance... invite a viper across the sill').",
            },
            "core_problem": "IS: The woman who hunted Katarina relentlessly across two chunks just arrived soaked and unarmed on the porch carrying proof that Viktor Novak intends to kill them both and strip Helena's 1790 sanctuary forever; SHOULD: Letting Celeste inside risks one final betrayal, yet shutting the door leaves them blind to Novak's next target.",
            "pressure_and_dilemma": "Katarina must decide right on the threshold whether to grant Celeste formal Old-World hospitality to extract what Owen Gallagher slipped into that torn archive sheet.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Fired offscreen at River Street Hotel 30 minutes ago when Viktor Novak raided Owen's suite: Owen's incorruptible archivist pride held fast, preserving Arthur Pendelton's original Geneva fraud PDF locked safely inside the executive vault while slipping the torn index clue to Celeste.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "The Prague calling card is signed by 450-year-old Senior Prague Inquisitor Viktor Novak, who led the 1898 Vienna purge",
                        "A drenched, unarmed Celeste just requested consecrated hospitality claiming Novak raided Owen Gallagher at River Street and carries a liquidation order against both women",
                    ],
                    "falsely_believes": ["Celeste might still be exaggerating Novak's target list to trick her way inside consecrated walls"],
                    "hides": ["Quiet lingering warmth from the upstairs gallery sharpening his fierce protectiveness over Katarina"],
                    "must_not_know": ["Viktor Novak is already standing outside Helena's Bull Street studio right now where Marcel and Raymond are inside"],
                    "nested_tom": ["Gabriel knows Katarina will inspect Celeste's torn archive page before trusting a syllable"],
                },
                "npc_helena": {
                    "knows": [
                        "Celeste just showed up soaked, unarmed, and humbled begging hospitality against Viktor Novak",
                        "Novak wants to seize Savannah's 1790 Sanctuary Charter permanently",
                    ],
                    "falsely_believes": ["Her Bull Street studio is completely empty and locked right now (she forgot Marcel planned to meet Raymond at ten for the roof receipt!)"],
                    "hides": ["Startled satisfaction at seeing Celeste finally knocked off her ivory pedestal"],
                    "must_not_know": ["Marcel and Raymond are inside her Bull Street studio foyer right now with Viktor Novak outside the glass"],
                },
                "npc_celeste": {
                    "knows": [
                        "Viktor Novak raided Owen Gallagher at 9:50 PM to burn Pendelton's fraud PDF, yet Owen's hotel vault backup held",
                        "Owen slipped her a torn index page warning that Novak holds an original 1790 brass duplicate key and is heading straight for Helena's Bull Street studio before midnight",
                    ],
                    "falsely_believes": ["Helena's 1790 brass seal is sitting unattended inside Bull Street studio — she has no idea Marcel and Raymond are inside right now"],
                    "hides": ["Deep humiliation at having to beg shelter from Katarina Petrova"],
                    "must_not_know": ["Katarina and Gabriel just shared an unshielded hour upstairs and already matched Novak's initials 'V.N.' on the 1790 deed"],
                    "nested_tom": ["Celeste knows Katarina's analytical mind will see the exact survival math the second she reads Owen's torn sheet"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Viktor Novak tore his working docket in half looking for Arthur Pendelton's Geneva shell PDF",
                        "The certified original PDF and dual-docket writ sit completely safe inside the River Street Hotel executive vault under Beatrice Moreau's seal",
                    ],
                    "falsely_believes": ["Getting the torn index warning into Celeste's hand before locking his suite door bought everyone enough time to alert Magistrate Moreau"],
                    "hides": ["Shaking hands pouring himself two fingers of Scotch after surviving a terrifying visitor"],
                    "must_not_know": ["Vampires are immortal predators rather than lethal Old-World syndicates"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel wake from their unguarded hour to read Viktor Novak's Prague calling card -> Because Viktor Novak simultaneously raided Owen Gallagher at River Street Hotel and revealed a purge order targeting both women -> A drenched, unarmed Celeste arrives at Forsyth Square invoking consecrated hospitality with Owen's torn archive page.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Remain a cartoon villain who fights to the death blindly.",
                    "original_chosen_reaction": "Calculate survival odds with four-century pragmatism, swallow her pride completely, and arrive soaked and unarmed invoking Old-World parlor hospitality with concrete evidence in hand.",
                    "new_light_reframe": "Elevates Celeste into a deeply believable prestige-drama antagonist forced into an electric enemy-of-my-enemy collision.",
                    "voice_fingerprint_check": "Stripped of smugness yet still crisp, formal, and razor-sharp.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Forget his skepticism and welcome Celeste immediately.",
                    "original_chosen_reaction": "Hold the consecrated threshold like granite and needle Celeste sharply for proof before letting her cross.",
                    "new_light_reframe": "Keeps tension crackling high across the foyer threshold.",
                    "voice_fingerprint_check": "Dry, protective, zero patience for old arrogance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet warmth from Gabriel's touch steadies her pulse even as Viktor Novak's name and Celeste's soaked arrival flip the entire Savannah board upside down.",
                    "whole_life_pressure": "Thirteen hours and fifty-eight minutes until Monday's formal Council inquest.",
                    "sensory_perceptions": {
                        "sight": "Silver rain streaming off Celeste's soaked cashmere coat onto the limestone stoop while Owen's torn red-ribboned archive strip clings to her bare wet hand.",
                        "hearing": "Rain steady beneath the portico eaves and Helena's ceramic mug clinking faintly.",
                        "touch_and_kinesthetics": "Cool silk robe tied securely at her waist and Gabriel's warm shoulder brushing hers.",
                        "smell": "Wet pavement, steeped vervain, and faint fading beeswax from upstairs.",
                        "taste": "Cool night air.",
                    },
                    "triggered_memories": ["Hearing Viktor Novak's quiet boots cross the Prague cellar cobbles in December 1712."],
                    "emotions": {
                        "surface_emotion": "cool_commanding_scrutiny",
                        "hidden_underlying_emotion": "sharp_strategic_exhilaration_and_protective_dread_for_bull_street",
                    },
                    "needs": ["Decide whether to admit Celeste inside the consecrated parlor and read Owen's torn sheet immediately"],
                    "intentions": "Await player move on granting hospitality and interrogating Celeste.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of cold survival instinct override bruised aristocratic pride.",
                    "whole_life_pressure": "Novak left River Street twenty-five minutes ago heading straight down Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing tousled in dark silk beside Gabriel's protective shoulder and Helena's steady vervain mug.",
                        "hearing": "Rain pouring off the porch gutter behind her back.",
                        "touch_and_kinesthetics": "Freezing wet wool clinging to her collarbone and damp parchment gripped tight in her fingers.",
                        "smell": "Rainwater, damp stone, and bitter vervain from inside the warm hall.",
                        "taste": "Cold rain.",
                    },
                    "triggered_memories": ["Realizing Viktor Novak never intended to let Beatrice Moreau hear Monday's inquest fairly."],
                    "emotions": {
                        "surface_emotion": "stripped_formal_urgency",
                        "hidden_underlying_emotion": "raw_humiliation_fighting_desperate_survival_clarity",
                    },
                    "needs": ["Cross the consecrated threshold cleanly", "Show Katarina Owen's torn note warning about Bull Street before midnight"],
                    "intentions": "Hold her ground politely in the rain until Katarina grants formal hospitality.",
                    "internal_monologue": "Look at them standing together without a single shadow between them. Swallow the sting, Celeste, get across the sill, and tell them where Novak is walking right now.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshielded closeness upstairs left him quieter and twice as lethal when guarding this doorway.",
                    "whole_life_pressure": "Watching the dark rain-slick Forsyth Square street behind Celeste for any sign of Novak's tail.",
                    "sensory_perceptions": {
                        "sight": "Empty glistening oak trees across Forsyth Square behind Celeste's soaked shoulders.",
                        "hearing": "Distant harbor foghorn mourning through the rain.",
                        "touch_and_kinesthetics": "Solid oak doorjamb cool under his forearm.",
                        "smell": "Wet stone, vervain steam, and jasmine from Katarina's robe.",
                        "taste": "Damp night mist.",
                    },
                    "triggered_memories": ["Watching Viktor Novak burn the Vienna archives in 1898 with polite, bloodless efficiency."],
                    "emotions": {
                        "surface_emotion": "caustic_protective_guard",
                        "hidden_underlying_emotion": "grim_certainty_that_celeste_is_not_faking_fear_of_viktor_novak",
                    },
                    "needs": ["Verify nobody followed Celeste to Forsyth Square", "Hear what Owen Gallagher wrote on that torn parchment"],
                    "intentions": "Wait for Katarina's nod before stepping aside to admit Celeste strictly inside the parlor bounds.",
                    "internal_monologue": "Celeste would rather chew glass than stand drenched on Katarina's stoop without gloves. That means Novak really is loose on Savannah's streets right now.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Shocked fully awake by seeing Celeste stripped of every scrap of poise.",
                    "whole_life_pressure": "Her phone is still sitting on the guest parlor nightstand two rooms back.",
                    "sensory_perceptions": {
                        "sight": "Water dripping steadily off Celeste's soaked silver braid onto the threshold limestone.",
                        "hearing": "Gabriel's low dry challenge slicing across the foyer.",
                        "touch_and_kinesthetics": "Hot ceramic mug warming both palms through her cardigan sleeves.",
                        "smell": "Steeped vervain and cool rain.",
                        "taste": "Bitter hot tea.",
                    },
                    "triggered_memories": ["The hidden ultraviolet initials 'V.N.' glowing beneath the anchor fluke on her 1790 deed."],
                    "emotions": {
                        "surface_emotion": "sharp_startled_vigilance",
                        "hidden_underlying_emotion": "rising_unease_about_her_1790_seal_locked_over_on_bull_street",
                    },
                    "needs": ["Grab her phone from the guest parlor", "Find out what Novak tore out of Owen's archive folio"],
                    "intentions": "Step back into the parlor with her vervain pot if Katarina invites Celeste inside.",
                    "internal_monologue": "If Celeste is terrified of Viktor Novak, then my Bull Street studio is not just a legal trophy anymore. Let me grab my phone the second she steps inside.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Completely clear-headed and alert inside Helena's Bull Street studio foyer while meeting Raymond.",
                    "whole_life_pressure": "Raymond just handed him the signed Monday cedar roof receipt when a polite knock tapped on the front glass.",
                    "sensory_perceptions": {
                        "sight": "A tall, silver-coated stranger standing calmly beneath the Bull Street gaslamp holding an antique brass key matching the 1790 crest.",
                        "hearing": "Three unhurried knuckles rapping softly against Helena's bolted studio door.",
                        "touch_and_kinesthetics": "Heavy oak bench bar resting under his hand.",
                        "smell": "Linseed oil, rain, and cedar.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Recognizing the exact gray-coated Charleston collector who bought the 1954 Bar Pilots token at 9:15 AM!"],
                    "emotions": {
                        "surface_emotion": "iced_alert_recognition",
                        "hidden_underlying_emotion": "fierce_resolve_to_keep_that_door_bolted_and_warn_helena",
                    },
                    "needs": ["Keep Raymond quiet behind the partition", "Have Raymond snap a quick photo and text Helena immediately"],
                    "intentions": "Signal Raymond silently to photograph the stranger through the transom slat and text Helena right now.",
                    "internal_monologue": "That is my nine-fifteen Charleston buyer standing outside Helena's glass holding a 1790 brass key. Do not breathe, Raymond, snap the picture and send it to Helena.",
                    "offscreen_activity": "Inside Helena's Bull Street studio foyer, Marcel recognizes his 9:15 AM Charleston buyer standing beneath the gaslamp with a 1790 brass key and signals Raymond Cleary to photograph him and text Helena immediately.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain-protected and completely calm under pressure despite sudden dread.",
                    "whole_life_pressure": "Just wanted to drop off Evelyn's signed roof receipt and drive back to Pooler.",
                    "sensory_perceptions": {
                        "sight": "Tall silver-coated stranger smiling politely beneath the wet Bull Street streetlamp.",
                        "hearing": "Soft metallic click of a brass key tapping politely against the studio glass.",
                        "touch_and_kinesthetics": "Glowing phone screen steady between his thumbs.",
                        "smell": "Turpentine, varnish, and damp wool.",
                        "taste": "Cold rain air.",
                    },
                    "triggered_memories": ["Helena saving his neck on Bay Street this morning."],
                    "emotions": {
                        "surface_emotion": "iron_concierge_nerve",
                        "hidden_underlying_emotion": "cold_urgency_to_warn_helena_before_that_key_turns",
                    },
                    "needs": ["Send the photo straight to Helena's phone", "Keep the studio deadbolt wedged shut beside Marcel"],
                    "intentions": "Tap send on the blurred gaslamp photo to Helena right now.",
                    "internal_monologue": "I swore I was done with these people, yet that man outside the glass does not blink in the rain. Pressing send now, Miss Helena.",
                    "offscreen_activity": "Raymond snaps a blurred photo of Viktor Novak beneath the Bull Street gaslamp holding a 1790 brass key and texts it directly to Helena's phone.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_27_script},
        "player_handoff": {
            "active_dilemma": "Katarina and Gabriel learned the Prague calling card belongs to 450-year-old Senior Inquisitor Viktor Novak, and a drenched, unarmed Celeste just appeared on the consecrated stoop carrying Owen Gallagher's torn archive folio, claiming Novak holds a secret purge order to seize the 1790 charter and kill them both.",
            "prompt": "Granting Celeste strict Old-World hospitality inside the chalk-warded parlor, how does Katarina force the truth out of her as Chunk 3 reaches its climactic cliffhanger?",
        },
    }

    # =========================================================================
    # BEAT 28: Consecrated Forsyth Parlor - Celeste's Truce, Owen's Vault Hold & Bull Street Cliffhanger
    # =========================================================================
    move_28 = (
        "Granting Celeste formal Old-World hospitality strictly inside the chalk-warded parlor while "
        "Gabriel guards the foyer stairwell and Helena pours three cups of bitter vervain tea without "
        "blinking, I tell Celeste calmly to lay Owen Gallagher's torn archive strip flat beside Helena's "
        "ultraviolet 1790 print. Refusing to hand her free trust, I demand she explain exactly how "
        "Owen's docket held against Viktor Novak at River Street Hotel, what Novak wants with Bull "
        "Street before midnight, and what concrete terms she is laying on this table before Monday's inquest."
    )

    beat_28_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SUNDAY, 10:28 PM)\n\n"
        "Beeswax candles cast amber light across the mahogany table. Celeste sets the torn red-ribboned archive "
        "index strip flat beside Helena's ultraviolet 1790 conservation print, ignoring the water pooling cleanly "
        "around her soaked wool hem. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            50,
            {"atmosphere": "consecrated_hospitality_truce -> high_wire_four_way_war_council"},
            "Celeste crossed the consecrated threshold under formal truce laying Owen Gallagher's torn page beside the UV 1790 print",
        )
        + "\n\nCELESTE\n"
        "Give your Edinburgh registrar his due, Katarina. Whatever stubborn scruple you stitched into Owen "
        "Gallagher's head this morning held like Sheffield steel when Viktor Novak cornered him at River Street "
        "Hotel thirty minutes ago. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_gallagher_sanctuary_audit_gambit",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "held_firm_against_viktor_novak_preserving_vault_backup_and_warning_celeste",
            },
            "Owen Gallagher's charter-integrity trigger held against Viktor Novak, keeping Pendelton's original fraud PDF safe in the hotel vault",
            trigger_id="trg_gallagher_sanctuary_audit_gambit",
            targets=["npc_owen_gallagher"],
        )
        + "\nNovak ripped Owen's working folio in half trying to burn Arthur Pendelton's Geneva disclosure before "
        "Beatrice sees Monday's minutes, because Novak wants zero public inquest, only a quiet midnight purge. "
        "Yet Owen had already locked the certified original inside the hotel vault under Beatrice's seal, and "
        "slipped me this torn index margin.\n\n"
        "Helena leans over the damp margin beside her ultraviolet print, pointing sharply at the twin-tower "
        "Prague initials glowing under the candle flame.\n\n"
        "HELENA\n"
        "Read Owen's pencil scrawl along the tear, Katarina: Novak co-signed Savannah's 1790 charter in Prague "
        "under initials V.N., which means he carries a founder's duplicate key. Wait. If a co-signer holds an "
        "original key, does that override consecrated sanctuary on my Bull Street studio door?!\n\n"
        "Gabriel steps swiftly behind Helena's chair, his gaze cutting straight from Celeste to the wet ink.\n\n"
        "GABRIEL\n"
        "Not across a living custodian's threshold without an invitation, unless nobody inside knows what he is "
        "or someone opens the latch to check a polite knock.\n\n"
        "Helena's phone buzzes violently across the mahogany table beside her teacup. She snatches it up, color "
        "draining sharply from her cheeks as she tilts the glowing screen straight toward Katarina, Gabriel, and "
        "Celeste. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            75,
            {
                "emotional": "sharp_startled_vigilance -> cold_galvanized_alarm",
                "knowledge_gained": "raymond_and_marcel_are_trapped_inside_bull_street_studio_with_viktor_novak_outside_holding_1790_key",
            },
            "Helena received Raymond Cleary's blurred photo of Viktor Novak standing outside her Bull Street studio holding a 1790 brass key",
        )
        + "\n\nHELENA\n"
        "Oh God. It is Raymond Cleary. He forgot I stayed here and went over with Marcel at ten to drop off his "
        "mother's signed roof receipt inside my studio foyer. Look at the photo he just sent through my transom "
        "slat. That gray-coated man under the Bull Street gaslamp is holding a 1790 brass key against my glass "
        "door, and Marcel says he is the exact Charleston collector from nine-fifteen this morning!\n\n"
        "Celeste does not flinch. She lifts her untouched cup of bitter vervain tea an inch off the saucer, "
        "holding Katarina's eyes with ice-clear, venomous candor across the candlelight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "stripped_urgent_survival_poise -> cold_pragmatic_alliance_offer",
                "social_relational": "offered_14_hour_truce_and_permanent_prague_1712_waiver_to_destroy_novak",
            },
            "Celeste proposed a formal 14-hour truce waiving the 1712 Prague blood-debt claim in exchange for exposing Viktor Novak together",
        )
        + "\n\nCELESTE\n"
        "Thirteen hours and fifty minutes until Magistrate Moreau opens Monday's inquest, Katarina. Here are my "
        "exact terms on consecrated ground. Grant me a fourteen-hour truce, help me pull your mortals off Bull "
        "Street alive, and expose Viktor Novak's unlawful purge order before Beatrice tomorrow using Owen's vault "
        "backup.\n"
        "In return, I formally withdraw the 1712 Prague Blood-Debt claim against Katarina Petrova forever. Shake "
        "on the truce right now, darling, or watch a four-hundred-fifty-year-old Prague inquisitor talk his way "
        "past your antique dealer before eleven o'clock."
    )

    beat_28 = {
        "turn_metadata": {
            "beat_id": 28,
            "scene_title": "The Enemy Across the Tea Tray",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-08T22:28:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 10:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8 minutes from Beat 27 (22:20 -> 22:28 UTC, Sunday Nov 8, 2026); 13h 50m remaining until Monday 12:18 PM Council Inquest.",
            "why_cut_here": "Cuts on the electric Chunk 3 climactic cliffhanger: Owen Gallagher's active trigger held against Viktor Novak preserving the vault proof, Raymond Cleary's photo reveals Marcel and Raymond are trapped inside Bull Street studio with the 1790 brass seal while Viktor Novak knocks politely on the glass with a founder's brass key, and Celeste lays a formal 14-hour truce and permanent 1712 Prague waiver across the consecrated parlor table.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants a formal 14-hour alliance with Katarina to survive Viktor Novak and expose his illegal purge before Beatrice; Katarina and Helena want Marcel, Raymond, and the 1790 brass seal pulled off Bull Street alive without letting Celeste stab them Monday morning.",
                    "what_if_they_fail": "Viktor Novak talks or forces his way past Marcel and Raymond to seize the 1790 brass seal and purge both immortals before sunrise.",
                    "why_now": "Raymond just texted a live photo of Viktor Novak tapping a 1790 brass key against Helena's Bull Street glass door right now.",
                },
                "value_charge_flip": "bull_street_safety: secure -> actively_besieged; celeste_enmity: mortal_rivals -> offered_14h_truce_for_prague_waiver",
                "active_opposition_and_clock": "13h 50m to Monday 12:18 PM Council Inquest; Viktor Novak standing live beneath the Bull Street gaslamp right now while Marcel and Raymond sit inside with the 1790 brass seal.",
                "someone_behaves_badly": "Celeste refuses to drop her silky predatory edge even while begging a truce, raising Helena's bitter vervain cup in mock toast as she lays down an impossible deadline.",
            },
            "core_problem": "IS: To rescue Marcel and Raymond from a 450-year-old Prague inquisitor tonight AND win Monday's inquest using Owen's hotel vault proof, Katarina is being offered a binding 14-hour alliance with her oldest hunter Celeste; SHOULD: Katarina wants total certainty before trusting Celeste at her back, yet Bull Street is running out of minutes.",
            "pressure_and_dilemma": "Accepting Celeste's 14-hour truce could permanently erase Katarina's 1712 Prague blood-debt and bring a 420-year-old ally onto Bull Street tonight — yet bringing Celeste into their inner war council invites the sharpest viper in Savannah straight into Chunk 4's endgame.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Confirmed active and resilient: Owen's incorruptible archivist pride defeated Viktor Novak's attempt to burn Pendelton's Geneva fraud PDF at River Street Hotel, locking the certified original inside the hotel executive vault under Magistrate Beatrice Moreau's seal for Monday's inquest.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Owen Gallagher locked the original Pendelton Geneva fraud PDF inside River Street Hotel's vault under Beatrice's seal before Novak tore the working copy",
                        "Viktor Novak co-signed Savannah's 1790 charter under initials 'V.N.' and is standing outside Helena's Bull Street studio right now with Raymond and Marcel trapped inside",
                        "She just offered Katarina a formal 14-hour truce and permanent withdrawal of the 1712 Prague blood-debt claim",
                    ],
                    "falsely_believes": ["Katarina will still hesitate out of four centuries of mutual hatred before accepting her truce"],
                    "hides": ["Genuine, unfeigned determination to honor the 14-hour truce because Viktor Novak truly intends to execute her too"],
                    "must_not_know": ["Exactly where inside Bull Street studio Helena concealed the 1790 brass octagon"],
                    "nested_tom": ["Celeste knows Katarina sees the exact survival geometry on the mahogany table"],
                },
                "npc_helena": {
                    "knows": [
                        "Marcel and Raymond Cleary are trapped inside her Bull Street studio right now with the 1790 brass seal",
                        "Viktor Novak is standing outside her glass door holding a 1790 founder's brass key and was Marcel's 9:15 AM Charleston buyer",
                        "Celeste just offered a 14-hour truce and permanent 1712 Prague waiver to stop Novak together",
                    ],
                    "falsely_believes": ["Novak might be able to force the studio lock within minutes unless they sprint over immediately"],
                    "hides": ["Fierce fear for Marcel and Raymond tempered by iron determination to save them both"],
                    "must_not_know": ["Whether Viktor Novak already knows Raymond and Marcel are both drinking vervain and therefore immune to his compulsion"],
                    "nested_tom": ["Helena looks straight at Katarina knowing every second spent arguing with Celeste costs Marcel and Raymond precious air"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Owen Gallagher's vault backup survived Novak's hotel raid cleanly",
                        "Viktor Novak is tapping a 1790 brass key against Bull Street studio glass while Marcel and Raymond sit trapped inside",
                        "Celeste is offering a real 14-hour truce because Novak holds a purge order targeting both immortals",
                    ],
                    "falsely_believes": ["A co-signer's key still cannot bypass consecrated sanctuary unless someone opens the latch or invites Novak across"],
                    "hides": ["Cold tactical calculus weighing whether having Celeste's 420-year-old strength on Bull Street tonight outweighs the poison of trusting her"],
                    "must_not_know": ["What secret clause Viktor Novak carries on the missing half of the 1712 Prague ledger"],
                    "nested_tom": ["Gabriel knows Katarina has outplayed every rival in Savannah by turning their own rigid pride into her weapon"],
                },
                "npc_marcel": {
                    "knows": [
                        "His 9:15 AM Charleston buyer is outside Helena's Bull Street studio door holding a 1790 brass key",
                        "Raymond just texted Helena the blurred gaslamp photo and both men have vervain in their systems",
                    ],
                    "falsely_believes": ["The deadbolt and sanctuary threshold will hold cleanly if they simply refuse to open the door"],
                    "hides": ["Gripping a heavy walnut framing mallet behind the worktable just in case"],
                    "must_not_know": ["Celeste is sitting inside Katarina's Forsyth Square parlor right now offering a 14-hour truce"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "His photo went through to Helena's phone",
                        "The polite silver-coated stranger outside the glass has not moved an inch in the rain",
                    ],
                    "falsely_believes": ["He and Marcel just have to sit tight five minutes until Helena sends help or police"],
                    "hides": ["Quiet astonishment that he somehow walked right back into the storm after swearing off it at dawn"],
                    "must_not_know": ["The man outside the glass is a 450-year-old Prague inquisitor carrying a liquidation order"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "The certified original dual-docket writ and Pendelton's Geneva fraud PDF are locked tight in River Street's executive vault",
                        "He slipped the torn index margin warning about Novak's Bull Street key to Celeste before locking his suite",
                    ],
                    "falsely_believes": ["He should wait until morning to report Novak's violent intrusion formally to Magistrate Moreau"],
                    "hides": ["Pounding pulse settling slowly over neat Scotch as he wedges a chair under his suite knob"],
                    "must_not_know": ["Vampires are fighting a midnight war three blocks away on Bull Street"],
                },
            },
            "cause_and_effect": "Celeste reveals Owen Gallagher's active trigger defeated Viktor Novak's hotel raid and locked the vault proof safely -> Because Raymond Cleary simultaneously texts a live photo of Viktor Novak standing outside Helena's Bull Street studio holding a 1790 brass key with Marcel and Raymond trapped inside -> Celeste lays a formal 14-hour truce and permanent 1712 Prague waiver across the consecrated parlor table, launching Chunk 4.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Beg tearfully for Katarina's mercy.",
                    "original_chosen_reaction": "Credit Owen Gallagher's stubborn integrity dryly, raise Helena's bitter vervain cup with icy elegance, and lay down a sharp contractual 14-hour truce waiving Prague 1712 forever.",
                    "new_light_reframe": "Preserves Celeste's formidable voice while forging an unforgettable enemy-of-my-enemy season finale setup for Chunk 4.",
                    "voice_fingerprint_check": "Velvet-over-iron aristocratic dealmaking, zero self-pity.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Scream or freeze helplessly upon seeing the photo.",
                    "original_chosen_reaction": "Connect Owen's margin scrawl straight to her UV print immediately, then pivot the glowing phone cleanly for the whole room to see Raymond's Bull Street photo.",
                    "new_light_reframe": "Keeps Helena razor-sharp and central to every strategic beat.",
                    "voice_fingerprint_check": "Urgent, concrete, zero melodrama.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every strategic instinct fires cleanly at once: Owen's trigger held against a 450-year-old inquisitor, Celeste just put permanent 1712 Prague freedom on the table, and Marcel and Raymond sit minutes from Novak's grasp on Bull Street.",
                    "whole_life_pressure": "Thirteen hours and fifty minutes until Monday 12:18 PM Council Inquest; Bull Street is six blocks away in the rain.",
                    "sensory_perceptions": {
                        "sight": "Raymond's glowing blurred gaslamp photo of Viktor Novak resting inches from Celeste's poised hand and the steaming vervain cup.",
                        "hearing": "Rain drumming hard against Forsyth Square's shutters and the tick of the parlor mantle clock.",
                        "touch_and_kinesthetics": "Warmth of candlelight across her knuckles resting on the mahogany table edge.",
                        "smell": "Bitter steeped vervain, wet cashmere, and beeswax.",
                        "taste": "Sharp evening air.",
                    },
                    "triggered_memories": ["Standing in Prague 1712 swearing she would never kneel to Viktor Novak's iron ledger again."],
                    "emotions": {
                        "surface_emotion": "luminous_razor_command",
                        "hidden_underlying_emotion": "fierce_resolve_to_pull_marcel_and_raymond_out_alive_and_break_novak_monday",
                    },
                    "needs": ["Decide whether to accept Celeste's 14-hour truce", "Coordinate the immediate Bull Street extraction and Monday's inquest kill-shot"],
                    "intentions": "Await player move launching Chunk 4.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuine pragmatic respect for Katarina's trigger craft on Owen Gallagher blends with lethal survival focus.",
                    "whole_life_pressure": "Every minute wasted inside Forsyth Square lets Viktor Novak test Bull Street's threshold longer.",
                    "sensory_perceptions": {
                        "sight": "Katarina's cool analytical eyes weighing the exact price of a fourteen-hour alliance.",
                        "hearing": "Gabriel's steady breathing behind Helena's chair.",
                        "touch_and_kinesthetics": "Warm porcelain teacup steadying her chilled wet fingers.",
                        "smell": "Bitter vervain and beeswax.",
                        "taste": "Damp chill.",
                    },
                    "triggered_memories": ["Watching Viktor Novak smile coldly in Prague three centuries ago right before signing a purge decree."],
                    "emotions": {
                        "surface_emotion": "icy_contractual_poise",
                        "hidden_underlying_emotion": "sharp_eagerness_to_see_katarina_accept_so_they_can_hunt_novak_together",
                    },
                    "needs": ["Lock Katarina's handshake on the 14-hour truce", "Move immediately toward Bull Street before Novak acquires the 1790 seal"],
                    "intentions": "Hold her cup steady and await Katarina's verdict across the mahogany table.",
                    "internal_monologue": "Say yes, Katarina. You need my strength on Bull Street tonight and my signature waiving 1712 tomorrow, and I need your mind to bury Viktor Novak before sunrise.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty to Marcel and Raymond eclipses all fear as she stares at Raymond's gaslamp photo.",
                    "whole_life_pressure": "Needs to pull on her rain boots and grab her studio master keys from the foyer hook.",
                    "sensory_perceptions": {
                        "sight": "The pale gaslamp halo around Viktor Novak's coat and brass key gleaming on her phone screen.",
                        "hearing": "Celeste's calm, clipped truce terms slicing across the quiet parlor.",
                        "touch_and_kinesthetics": "Warm glass of her phone clutched tight between her fingers.",
                        "smell": "Vervain tea and wet wool.",
                        "taste": "Dry adrenaline.",
                    },
                    "triggered_memories": ["Marcel standing on his Bay Street step at dawn ready to swing a brass candlestick to protect Raymond."],
                    "emotions": {
                        "surface_emotion": "galvanized_fierce_urgency",
                        "hidden_underlying_emotion": "unshakeable_trust_that_katarina_and_gabriel_will_not_leave_marcel_or_raymond_behind",
                    },
                    "needs": ["Text Raymond to keep the deadbolt locked and speak zero invitations", "Head straight for Bull Street"],
                    "intentions": "Wait one heartbeat for Katarina's call on Celeste's truce, thumb already poised to text Raymond.",
                    "internal_monologue": "Do not open that door, Marcel. Take Celeste's truce or tie her to a chair, Katarina, just tell me we are walking onto Bull Street in sixty seconds.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Zero hesitation left between himself and Katarina; every nerve is tuned cleanly to Bull Street and Viktor Novak.",
                    "whole_life_pressure": "His car keys sit right beside the foyer umbrella stand.",
                    "sensory_perceptions": {
                        "sight": "Celeste's soaked cashmere coat and Helena's glowing phone screen side by side in amber candlelight.",
                        "hearing": "Rain lashing the Forsyth Park live oaks outside.",
                        "touch_and_kinesthetics": "Cool oak chair back steadying beneath his palm.",
                        "smell": "Wet wool, vervain, and candle wax.",
                        "taste": "Crisp night air.",
                    },
                    "triggered_memories": ["Watching Viktor Novak outmaneuver three Vienna elders in one rainy night in 1898."],
                    "emotions": {
                        "surface_emotion": "lethal_grounded_readiness",
                        "hidden_underlying_emotion": "fierce_pride_watching_katarina_hold_the_entire_board_in_her_hands",
                    },
                    "needs": ["Keep Celeste bound to clear Old-World oath terms if Katarina accepts", "Reach Bull Street before Novak breaches the threshold"],
                    "intentions": "Meet Katarina's eyes across the table, silently signaling he has her back whatever she chooses.",
                    "internal_monologue": "Novak on Bull Street, Owen's vault proof intact, and Celeste offering permanent freedom from 1712. Your call, Katarina. Say the word and we move.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed, vervain-shielded, bracing solidly beside Helena's bolted studio door.",
                    "whole_life_pressure": "Waiting anxiously for Helena's reply text while Novak taps gently on the glass.",
                    "sensory_perceptions": {
                        "sight": "Silhouette of Viktor Novak's upturned collar beyond the frosted Bull Street glass.",
                        "hearing": "Polite, unhurried tap of brass against wet windowpane.",
                        "touch_and_kinesthetics": "Solid walnut mallet handle steady in his fist.",
                        "smell": "Linseed oil, cedar, and damp wool.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Refusing to blink when Celeste stood on his Bay Street step at dawn."],
                    "emotions": {
                        "surface_emotion": "stubborn_streetwise_nerve",
                        "hidden_underlying_emotion": "taut_waiting_for_helena_to_text_back",
                    },
                    "needs": ["Keep Raymond calm", "Hold the consecrated threshold until Katarina and Helena arrive"],
                    "intentions": "Stay completely silent behind the locked door and refuse to utter a single word of invitation.",
                    "internal_monologue": "Tap all night, friend. Nobody is turning this deadbolt until Helena texts.",
                    "offscreen_activity": "Marcel and Raymond hold silent watch inside Helena's bolted Bull Street studio while Viktor Novak stands patiently outside under the gaslamp with a 1790 brass key.",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred fifty years of patient Prague inquisitorial discipline savoring the quiet rain.",
                    "whole_life_pressure": "Intends to secure the 1790 Savannah brass seal before midnight so Monday's inquest never opens.",
                    "sensory_perceptions": {
                        "sight": "Faint blue shimmer of a phone screen extinguished quickly behind Helena's transom slat.",
                        "hearing": "Two steady mortal heartbeats holding perfectly still behind the oak door.",
                        "touch_and_kinesthetics": "Cool antique 1790 brass founder's key resting easily between his gloved fingers.",
                        "smell": "Wet Savannah magnolia leaves, linseed oil, and faint bitter vervain seeping beneath the sill.",
                        "taste": "Clean coastal rain.",
                    },
                    "triggered_memories": ["Co-signing the 1790 Savannah sanctuary patent in Prague ink while knowing one day he would return to collect the seal."],
                    "emotions": {
                        "surface_emotion": "serene_courteous_menace",
                        "hidden_underlying_emotion": "dry_amusement_smelling_vervain_and_knowing_katarina_is_already_on_her_way",
                    },
                    "needs": ["Draw Katarina Petrova and Celeste straight onto Bull Street tonight", "Acquire the 1790 brass seal cleanly"],
                    "intentions": "Wait calmly beneath the Bull Street gaslamp, knowing the blurred phone photo just summoned every piece he wants to one street corner.",
                    "internal_monologue": "Vervain beneath the door and a quick camera flash through the transom. Splendid. Bring Katarina and Celeste straight to Bull Street in the rain, and let us close the 1712 Prague ledger properly.",
                    "offscreen_activity": "Outside Helena's Bull Street studio beneath the wet gaslamp, 450-year-old Prague Inquisitor Viktor Novak waits patiently with his 1790 brass key, fully aware Raymond's photo just summoned Katarina and Celeste straight toward him.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_28_script},
        "player_handoff": {
            "active_dilemma": "Owen Gallagher's active trigger held against Viktor Novak's hotel raid, keeping Arthur Pendelton's Geneva fraud proof safe inside the vault, yet Novak is standing right now outside Helena's Bull Street studio holding a 1790 founder's brass key while Marcel and Raymond sit trapped inside — and a drenched Celeste offers Katarina a 14-hour truce and permanent 1712 Prague waiver across the consecrated parlor table.",
            "prompt": "With thirteen hours and fifty minutes left until Monday's Council Inquest and Viktor Novak waiting beneath the Bull Street gaslamp, how does Katarina answer Celeste's truce offer and launch Chunk 4's midnight Bull Street rescue?",
        },
    }

    return [
        (move_17, beat_17),
        (move_18, beat_18),
        (move_19, beat_19),
        (move_20, beat_20),
        (move_21, beat_21),
        (move_22, beat_22),
        (move_23, beat_23),
        (move_24, beat_24),
        (move_25, beat_25),
        (move_26, beat_26),
        (move_27, beat_27),
        (move_28, beat_28),
    ]


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 16:
        if engine.beat_count != 8:
            subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_01.py")], check=True)
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_02.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 16, (
        f"Expected Chunk 2 checkpoint at beat_count == 16, got beat_count == {engine.beat_count}."
    )

    beats = build_chunk_3_beats()
    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=17):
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

    # Append crisp ~120-word factual chronicle entry for Chunk 3 (Beats 17-28)
    engine.arc_summaries.append({
        "chunk": 3,
        "beat_range": "17-28",
        "in_world_span": "2026-11-08T06:54:00Z -> 2026-11-08T22:28:00Z",
        "summary": (
            "Katarina freed Arthur Pendelton after he voided both liens, then rescued Raymond Cleary on Bay Street "
            "when Celeste tripped his Evelyn exception; Helena froze Marcel's script via her brooch cue and "
            "shielded Raymond on vervain as Katarina dissolved his Vesper swap. Katarina planted "
            "trg_odom_tybee_bar_quarantine on pilot Harlan Odom and trg_gallagher_sanctuary_audit_gambit on "
            "registrar Owen Gallagher with Arthur's Geneva fraud dossier. At Sunday noon off Tybee Light, Celeste "
            "bypassed Odom using a 1954 guild token and tripped Owen's 1712 Prague Latin exception, yet Katarina "
            "won a 24-hour dual-docket inquest clearing Helena as Custodian while expiring Celeste's 48-hour clock "
            "and Odom's trigger. That night Katarina freed Marcel, uncovered Prague Inquisitor Viktor Novak's UV "
            "co-signature, shared unguarded intimacy with Gabriel, and received drenched Celeste offering a truce "
            "as Novak cornered Marcel and Raymond outside Bull Street."
        ),
    })

    # Save deterministic cumulative checkpoint (28 beats) and all Chunk 3 exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=4,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_04_handoff.md",
    )

    chunk_3_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_3_visible_words": chunk_3_visible_words,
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
            "chunk_04_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
