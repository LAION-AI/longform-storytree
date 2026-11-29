#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 19 - Season 5 (Final Season) Act I (Beats 257-272) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 5 (Final Season) Act I: The Hradcany Appeal & The Perpetual Succession Charter.
Resumes deterministically from the verified Chunk 18 Season 4 Finale checkpoint
(beat_count == 256) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_18.py if beat_count != 256 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 257-272) with strictly monotonic ISO timestamps from Thursday
Jan 21, 2027 6:18 PM EST through Tuesday Feb 2, 2027 5:50 PM EST on Forsyth Balcony,
validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes, keeps
zero innocent mortals compelled across all 272 beats, plants and cleanly expires
trg_s5_dvorakova_1712_folio_parity_echo on culpable 285-year-old immortal Prague Registry
Syndic Magistra Klara Dvorakova (strictly honoring Beat 163's written open-cards oath),
plants active 14-day constitutional compact trg_s5_bi_river_public_custodianship_ratification_bond
alongside Season 5's overarching 30-day Perpetual Succession Covenant and 60-day Prague
1712 Hradcany Appeal clocks, exports chunk_19_beats.jsonl, saves cumulative
world_state.json and beats.jsonl (272 beats), and exports FULL_SCREENPLAY.fountain,
benchmark_qa.jsonl, and chunk_20_handoff.md.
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


def _s5_base_audits(note: str, extra: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    """Build standard audit entries for the two overarching Season 5 Final Season clocks."""
    rows = [
        {
            "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
            "interaction_or_collision": note,
        },
        {
            "trigger_id": "trg_s5_eighth_seat_perpetual_succession_covenant",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
            "interaction_or_collision": note,
        },
    ]
    if extra:
        rows.extend(extra)
    return rows


def _build_beats_257_to_260() -> list[tuple[str, dict[str, Any]]]:
    """Beats 257-260: Prague's 1712 Hradcany Founding College assumes carriage of Kral's appeal;
    Dean Dr. Tomas Havlicek states his formidable constitutional case live across continents while
    Alois Gruber observes calmly; Savannah's mortal circle confronts Katarina and Gabriel over
    immortal longevity vs. mortal custodianship; and Katarina proposes her Binding Immortal Advisory
    Sunset Clause while Arthur Pendelton names unbought Harriet Hollis as Charleston civic witness."""

    # =========================================================================
    # BEAT 257: Forsyth Square Parlor - The Black Seal on Cedar
    # =========================================================================
    move_257 = (
        "Advancing twenty-eight minutes from Forsyth Balcony's sixth twilight bell into our "
        "lamplit parlor at Thursday, January 21, 2027 at 6:18 PM EST, I set my half-finished "
        "rye beside Beat 64's bolted brass threshold sill and Camille's iron magnolia token "
        "as three brisk knuckles strike our oak front door. Opening it openly under my sole "
        "true legal name to welcome Magistrate Beatrice Moreau beside our uncompelled circle, "
        "I inspect the obsidian-waxed Geneva-Prague pre-trial writ she carries and ask plainly "
        "who just stepped behind Ludvik Kral's 1712 Hradcany Appeal."
    )

    beat_257_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - EVENING (THURSDAY, JAN 21, 2027 - 6:18 PM EST)\n\n"
        "Bill Evans slows to a quiet hush as Beatrice Moreau steps over the bolted brass screws "
        "setting an obsidian-waxed parchment beside Camille's forged iron magnolia token and the "
        "two Season Five folios. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "permanent_unmasked_sovereign_belonging_season_4_complete -> sharp_final_season_focus",
            },
            "Katarina received Prague's accelerated Hradcany pre-trial writ minutes after Season 4's balcony toast",
        )
        + "\n\nBEATRICE\n"
        "Forgive me for cutting into Frau Steiner's apple strudel before seven, everyone. Senior "
        "Assessor Henrik Lindholm wired this obsidian seal fifteen minutes ago straight from Lake "
        "Geneva's high clerk desk. Impeached Ludvik Kral is NOT arguing Prague's sixty-day appeal "
        "from an Alpine iron cell alone. The 1712 Hradcany Founding College just formally assumed "
        "constitutional carriage of the docket under its Senior Dean, Doctor Tomas Havlicek. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "grave_constitutional_vigilance",
                "knowledge_gained": "dr_tomas_havlicek_assumed_carriage_of_1712_appeal_and_dispatched_klara_dvorakova",
            },
            "Beatrice delivered Prague's formal pre-trial notice naming Dr. Tomas Havlicek and Klara Dvorakova",
        )
        + "Even sharper: Havlicek has scheduled a live three-continent preliminary conference "
        "tomorrow morning at ten-ten Eastern, and his Chief Archival Syndic, Magistra Klara "
        "Dvorakova, flies into Savannah Tuesday to audit our thirty-day Succession Charter in person.\n\n"
        "HELENA\n"
        "Slow down, Beatrice. Who is Tomas Havlicek? Another Bohemian hothead waving silver "
        "stiletto blades on foggy docks like Viktor Novak?\n\n"
        "GABRIEL\n"
        "Worse, Helena. Far worse. Three hundred and ninety years old, constitutional dean of "
        "Prague's oldest founding bench, and he despised Ludvik Kral's crude violence long before "
        "Tybee Island. Havlicek does not forge wax or hire dockyard thugs. He genuinely believes "
        "mortal institutions rot inside two generations and expose our entire world to daylight ruin.\n\n"
        "MARCEL\n"
        "Hold on a second! Let me get this straight before my cider goes cold! We just survived "
        "Prague knives, Vienna freezes, New Orleans blowtorches, and Dutch salvage liens, and now "
        "some three-hundred-ninety-year-old Bohemian professor is flying inspectors into Savannah "
        "to test whether Georgia citizens are grown up enough to run our own archives after Helena?\n\n"
        "MARGOT\n"
        "Marcel is right to bristle, Beatrice, though listen to the dangerous hook buried inside "
        "Clarisse's 1791 foundry deeds. This is not a shipping lien we can pay off with guilders. "
        "We have twenty-nine days left on Clarisse's Perpetual Succession Covenant to draft a real "
        "living charter proving Bull Street and Whitaker Archive outlive every person in this room.\n\n"
        "CAMILLE\n"
        "And my 1842 Gulf Sanctuary Annex sits right beside Bull Street on that exact docket, "
        "Margot. I am pushing my flight back to New Orleans until Sunday evening so Helena and I "
        "face Tomas Havlicek together tomorrow morning under the Bull Street lamp.\n\n"
        "INGRID\n"
        "Good. Keep your strudel plates warm and lock the parlor latch behind Beatrice; tomorrow "
        "at ten-ten we find out whether Prague came to argue law or bury three centuries of craft."
    )

    beat_257 = {
        "turn_metadata": {
            "beat_id": 257,
            "scene_title": "The Black Seal on Cedar",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2027-01-21T23:18:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 - 6:18 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "28 minutes",
            "calendar_check": "Advances monotonically +28m from Beat 256 (2027-01-21T22:50:00Z) to Thu Jan 21, 2027 6:18 PM EST.",
            "why_cut_here": "Cuts immediately after Season 4's balcony curtain straight into Season 5's constitutional opening as Havlicek's formal carriage transforms Kral's appeal into an existential test of mortal succession.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice wants Savannah and New Orleans braced before tomorrow's 10:10 AM conference while Marcel and Margot challenge Prague's right to audit living citizens.",
                    "what_if_they_fail": "Prague's 1712 Founding College strips perpetual succession from both Savannah's Eighth Chair and New Orleans's Gulf Sanctuary Annex.",
                    "why_now": "Prague just escalated Ludvik Kral's 60-day appeal to Senior Dean Dr. Tomas Havlicek and booked a Tuesday Savannah inspection.",
                },
                "value_charge_flip": "homecoming_peace: + -> challenged",
                "active_opposition_and_clock": "Prague 1712 Founding College Dean Dr. Tomas Havlicek + dual 30-day Succession / 60-day Prague clocks.",
                "someone_behaves_badly": "Marcel interrupts Beatrice's formal reading bluntly, resenting three-century-old European professors grading Savannah's mortal competence.",
            },
            "core_problem": "Savannah assumed Ludvik Kral's appeal was a caged felon's spite, yet Prague's respected constitutional dean just adopted it on genuine ideological grounds.",
            "pressure_and_dilemma": "Must defend perpetual non-dynastic succession strictly in daylight without compelling a single mortal while proving mortal institutions will not collapse after Helena and Camille.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Prague's 60-day 1712 appeal (57.8h / 1440h) just escalated under Dr. Tomas Havlicek, colliding directly with Clarisse's 30-day Perpetual Succession Covenant (27.13h / 720h)."
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Dr. Tomas Havlicek assumed carriage of the 1712 appeal", "Magistra Klara Dvorakova arrives Tuesday"],
                    "falsely_believes": ["Havlicek may simply be another European hardliner bluffing behind legal prose"],
                    "hides": ["Quiet unease about what happens to Bull Street after her own mortal lifetime"],
                    "must_not_know": ["What unpublished 1712 Hradcany Annex Four clause Dvorakova holds in Prague"],
                },
                "npc_marcel": {
                    "knows": ["Prague's founding college is sending inspectors to Savannah Tuesday"],
                    "falsely_believes": ["Savannah's local circle already agrees on how to govern after Helena"],
                    "hides": ["Lingering irritation at immortals assuming they will always hold the keys"],
                    "must_not_know": ["The exact legal arguments Havlicek prepared for Friday's wire"],
                },
            },
            "cause_and_effect": "Beat 256 closed Season 4 with both Season 5 folios waiting indoors -> Because Beatrice delivers Lindholm's pre-trial writ naming Dr. Tomas Havlicek -> Camille extends her Savannah stay to face Prague's 10:10 AM Friday conference beside Helena.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Cheerfully volunteer to fight another European court war.",
                    "original_chosen_reaction": "Cut bluntly across Beatrice's cider apology, openly resenting centuries-old professors questioning whether Savannah's living citizens can run their own archives.",
                    "new_light_reframe": "Plants the season's authentic mortal-versus-immortal generational tension from Beat 257.",
                    "voice_fingerprint_check": "Grounded Bay Street candor referencing cider, knives, blowtorches, and grown-up Georgia citizens.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Dismiss Havlicek as another corrupt villain like Kral.",
                    "original_chosen_reaction": "Warn Helena bluntly that Havlicek despised Kral's violence and is far more dangerous precisely because his constitutional fear is sincere.",
                    "new_light_reframe": "Elevates Season 5's antagonist above melodrama into genuine ideological tragedy.",
                    "voice_fingerprint_check": "Dry, historically seasoned warning without histrionics.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant heightened alertness hearing Havlicek's name from her 1712 Prague past while refusing old velvet panic.",
                    "whole_life_pressure": "Half-drunk glass of rye cooling beside her Beat 59 scarred left palm and strudel plates still warm on the table.",
                    "sensory_perceptions": {
                        "sight": "Obsidian Prague wax gleaming beside Camille's forged iron magnolia and Beat 64's bolted brass screws.",
                        "hearing": "Bill Evans vinyl tapering off as Beatrice's formal voice cuts cleanly across parlor chatter.",
                        "touch_and_kinesthetics": "Cool oak sill beneath her knuckles and familiar faint line along her healed right forearm.",
                        "smell": "Warm cinnamon apple strudel, spiced cider, and dry winter brick air.",
                        "taste": "Lingering peat warmth of Savannah rye.",
                    },
                    "triggered_memories": ["Prague's Old Town legal halls in 1712 before she broke the blood-debt ledger."],
                    "emotions": {"surface_emotion": "composed_alert_command", "hidden_underlying_emotion": "sober_recognition_of_pragues_true_weight"},
                    "needs": ["Map Havlicek's real constitutional doctrine before Tuesday's inspection"],
                    "intentions": "Meet Havlicek live on tomorrow's multi-continent wire beside Helena, Camille, and Beatrice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective steadiness paired with deep historical respect for how dangerous sincere jurists are.",
                    "whole_life_pressure": "Still feeling the rare ease of having zero European border bars left on his name.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady posture beside the bolted sill and Marcel's bristling jaw.",
                        "hearing": "Beatrice naming Tomas Havlicek and Klara Dvorakova.",
                        "touch_and_kinesthetics": "Beat 1 silver pocket watch solid inside his vest pocket.",
                        "smell": "Cider clove and faint hearth cedar.",
                        "taste": "Warm rye and winter air.",
                    },
                    "triggered_memories": ["Nineteenth-century European conclaves where sincere constitutionalists voted harsher penalties than crooked inquisitors."],
                    "emotions": {"surface_emotion": "measured_warning", "hidden_underlying_emotion": "quiet_admiration_for_katarinas_calm"},
                    "needs": ["Keep Savannah from underestimating Tomas Havlicek"],
                    "intentions": "Prepare Helena and Camille for an intellectual battle rather than a cloak-and-dagger ambush.",
                    "internal_monologue": "Viktor Novak brought knives and broke on limestone. Tomas Havlicek brings three centuries of real grief over exposed houses, and Savannah needs to hear that before ten o'clock tomorrow.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp judicial discipline guarding Chatham County's docket without theatrics.",
                    "whole_life_pressure": "Two Chatham County probate briefs still waiting on her desk for morning signature.",
                    "sensory_perceptions": {
                        "sight": "Uncompelled Savannah and New Orleans allies crowding the lamplit parlor.",
                        "hearing": "Marcel's blunt pushback and Camille delaying her return flight.",
                        "touch_and_kinesthetics": "Heavy obsidian wax seal cool under her thumb.",
                        "smell": "Ingrid Steiner's Viennese strudel and lemon vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Opening her steel escrow safe on December 3 at four in the morning."],
                    "emotions": {"surface_emotion": "grave_judicial_clarity", "hidden_underlying_emotion": "stubborn_savannah_pride"},
                    "needs": ["Ensure Bull Street's conference line is ready for 10:10 AM Friday"],
                    "intentions": "Deliver Lindholm's pre-trial notice completely and leave the circle room to think tonight.",
                    "internal_monologue": "Henrik Lindholm would not have sent an evening wire unless Tomas Havlicek already had half the moderate European bench listening. Tomorrow morning decides the frame of the entire sixty days.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of austere conviction that unbroken blood-oath houses are the sole dam holding back catastrophic exposure.",
                    "whole_life_pressure": "Checking Prague Old Town archival humidity logs before midnight CET.",
                    "sensory_perceptions": {
                        "sight": "Vellum 1712 Hradcany statutes beneath green glass lamps in Prague.",
                        "hearing": "Vltava winter wind across Mala Strana cobbles.",
                        "touch_and_kinesthetics": "Dry linen cuffs neat over folded parchment.",
                        "smell": "Beeswax, cedar inkwells, and coal smoke.",
                        "taste": "Bitter black Bohemian tea.",
                    },
                    "triggered_memories": ["The 1848 Prague unrest when panicked mortal clerks nearly exposed two central European sanctuaries."],
                    "emotions": {"surface_emotion": "austere_judicial_calm", "hidden_underlying_emotion": "unbending_fear_of_mortal_drift"},
                    "needs": ["Compel Savannah to answer Prague's 1712 constitutional question honestly"],
                    "intentions": "Brief Magistra Klara Dvorakova for her Tuesday Savannah inspection before tomorrow's live wire.",
                    "internal_monologue": "Ludvik Kral was a butcher who disgraced Hradcany with a chipped chisel. Still, even a broken clock strikes true once: mortal custodians forget their oaths inside two lifetimes.",
                    "offscreen_activity": "At midnight CET inside Prague's Old Town College, Dr. Tomas Havlicek seals Magistra Klara Dvorakova's Tuesday Savannah inspection credentials while keeping 1712 Annex Four locked in his inner vault.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_257_script},
        "player_handoff": {
            "active_dilemma": "Prague's respected constitutional dean Dr. Tomas Havlicek has taken over Kral's 1712 appeal and booked a live 10:10 AM Friday conference ahead of Tuesday's Savannah inspection.",
            "prompt": "How do you prepare Helena, Camille, and Savannah's circle to meet Tomas Havlicek on tomorrow morning's multi-continent wire?",
        },
    }

    # =========================================================================
    # BEAT 258: Bull Street Art Restoration Studio - The Dean of Hradcany
    # =========================================================================
    move_258 = (
        "Advancing fifteen hours and fifty-two minutes to Friday morning, January 22, 2027 at "
        "10:10 AM EST (4:10 PM CET) inside Helena's sunlit Bull Street studio beside Gabriel, "
        "Sovereign Eighth Peer Helena, Dr. Camille Bouchard-Dupre, and Magistrate Beatrice "
        "Moreau, I place Clarisse's rescued 1791 foundry deeds openly beneath the live "
        "multi-continent camera uniting Lake Geneva, Vienna, and Prague. Standing unmasked under "
        "my sole true legal name, I invite Senior Dean Dr. Tomas Havlicek to state his "
        "constitutional case against post-1712 perpetual succession straight to our faces."
    )

    beat_258_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (FRIDAY, JAN 22, 2027 - 10:10 AM EST / 4:10 PM CET)\n\n"
        "Clear winter sunlight warms pine benches and Clarisse's rescued 1791 foundry deeds "
        "beneath twin diplomatic screens framing Lake Geneva (Henrik Lindholm, Mathilde von "
        "Sternberg, Verena von Hallwyl, Jakob Moser, and censured Celeste), Vienna (Alois "
        "Gruber), and Prague's austere walnut library where Dr. Tomas Havlicek sits alone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            50,
            {
                "location": "prague_hradcany_college",
                "age": 390,
                "role": "prague_1712_founding_college_senior_constitutional_dean",
                "emotional": "austere_principled_conviction",
                "knowledge_gained": "savannah_and_new_orleans_confronted_1712_appeal_openly_with_1791_foundry_deeds",
            },
            "Dr. Tomas Havlicek formally entered Season 5 on live multi-continent record from Prague",
        )
        + "\n\nHAVLICEK (V.O.)\n"
        "Good morning, Sovereign Eighth Peer Bouchard, Doctor Bouchard-Dupre, Magistrate Moreau, "
        "Monsieur Gabriel, and Katarina Petrova. Let me strip away one false rumor before a single "
        "statute is read. Prague's Founding College holds zero sympathy for Ludvik Kral's forged "
        "1714 chisel or Viktor Novak's wharf blades. Your personal exoneration and your permanent "
        "European safe-conduct stand untouched and respected.\n\n"
        "CELESTE (V.O.)\n"
        "Lovely Bohemian courtesy, Tomas, and my Beat One-Twenty censure remains nailed squarely "
        "to Geneva's wall while I listen. If Kral's violence repels you, why revive his appeal "
        "against Savannah and New Orleans?\n\n"
        "HAVLICEK (V.O.)\n"
        "Because constitutional law outlives flawed petitioners, Celeste. In 1712, Prague's "
        "founding houses covenanted unbroken immortal blood-oath continuity for one stark reason: "
        "survival. Mortal boards forget, mortgage deeds to municipal banks, elect curious mayors, "
        "and expose three centuries of quiet truce within two generations! Look honestly across "
        "that studio table today: Helena Bouchard is twenty-six, Camille Bouchard-Dupre is "
        "thirty-one. Fifty years from this winter, who holds the brass keys to Bull Street and "
        "Bayou St. John while Katarina Petrova and Gabriel stand behind them unchanged?\n\n"
        "HELENA\n"
        "So your argument is not that we broke the law, Doctor Havlicek. Your argument is that "
        "mortal citizens cannot be trusted to steward their own city once our hair turns gray!\n\n"
        "HAVLICEK (V.O.)\n"
        "Either your mortal successors lose control and expose Europe to daylight ruin, Fraulein "
        "Bouchard, OR your immortal advocates quietly run Savannah from the shadows behind mortal "
        "figureheads forever! Clarisse Bouchard's 1791 Perpetual Succession Clause grants you "
        "thirty days to prove a third path exists in living law. Tuesday morning my Chief Archival "
        "Syndic, Magistra Klara Dvorakova, arrives in Savannah to audit your draft.\n\n"
        "Across Vienna's split panel, Director Alois Gruber folds gloved fingers calmly beneath "
        "his silver beard without a trace of gloating. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "vienna_palais_bruckner",
                "emotional": "dignified_strategic_neutrality",
                "knowledge_gained": "haus_bruckner_entered_neutral_constitutional_observer_status_for_prague_1712",
            },
            "Alois Gruber entered formal Neutral Constitutional Observer standing from Vienna",
        )
        + "\n\nGRUBER (V.O.)\n"
        "For Lake Geneva's minutes, Assessor Lindholm: Haus Bruckner enters formal Neutral "
        "Constitutional Observer status. We neither endorse Ludvik Kral's past conduct nor grant "
        "Savannah an untested pass. Answer Tomas Havlicek's question honestly, Katarina Petrova; "
        "even Vienna genuinely wishes to hear how an immortal advocate surrenders power forever.\n\n"
        "LINDHOLM (V.O.)\n"
        "Twenty-eight days remain on Clarisse's Perpetual Succession Covenant and fifty-seven days "
        "on Prague's Hradcany High Conclave. Draft clean, Savannah; Europe is watching."
    )

    beat_258 = {
        "turn_metadata": {
            "beat_id": 258,
            "scene_title": "The Dean of Hradcany",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-01-22T15:10:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 - 10:10 AM EST (4:10 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 52 minutes",
            "calendar_check": "Advances monotonically +15h52m from Beat 257 (2027-01-21T23:18:00Z) to Fri Jan 22, 2027 10:10 AM EST (4:10 PM CET).",
            "why_cut_here": "Cuts straight on Lindholm's gavel after Havlicek frames the central philosophical dilemma of the Final Season and Gruber claims chilling neutral observer ground.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Havlicek wants Savannah to prove non-dynastic mortal succession neither collapses into exposure nor degrades into shadow-immortal puppetry.",
                    "what_if_they_fail": "Hradcany's 1712 bench sunsets Savannah's Eighth Chair and Camille's Gulf Annex the day Helena and Camille pass.",
                    "why_now": "Live multi-continent pre-trial sitting sets the constitutional bar four days before Klara Dvorakova lands in Savannah.",
                },
                "value_charge_flip": "moral_certainty: + -> deeply_tested",
                "active_opposition_and_clock": "Dr. Tomas Havlicek's sincere constitutional doctrine + Alois Gruber observing neutrally + 28d Succession / 57d Prague clocks.",
                "someone_behaves_badly": "Alois Gruber skewers Katarina politely from neutral ground by asking how a five-century-old advocate actually plans to surrender power forever.",
            },
            "core_problem": "Havlicek is NOT a cartoon villain: his dilemma (mortal drift vs. immortal shadow-rule after Helena and Camille grow old) cuts right to the honest heart of Savannah's future.",
            "pressure_and_dilemma": "Either build a binding public custodianship that genuinely limits Katarina and Gabriel's own immortal authority, or prove Havlicek right that Savannah is merely a velvet mask over immortal rule.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Havlicek formally defined the constitutional standard for both trg_s5_prague_1712_founding_charter_appeal and trg_s5_eighth_seat_perpetual_succession_covenant; Celeste's Beat 120 censure intact; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Savannah holds Clarisse's rescued 1791 foundry deeds", "Helena and Camille stand united on camera"],
                    "falsely_believes": ["Katarina Petrova will never legally surrender immortal veto power over Savannah's future board"],
                    "hides": ["The 1848 suppression seal locking Hradcany 1712 Annex Four inside Prague's vault"],
                    "must_not_know": ["That Frau Ingrid Steiner owns a 1712 Prague flax-paper proof rubbing matching Annex Four"],
                },
                "npc_alois_gruber": {
                    "knows": ["Both Zurich and Bern respect principled constitutional restraint more than Vienna bullying"],
                    "falsely_believes": ["Savannah's mortal circle may fracture internally over Katarina's longevity"],
                    "hides": ["Genuine intellectual curiosity about whether Katarina will really sign away control"],
                    "must_not_know": ["Katarina's forthcoming Immortal Advisory Sunset proposal"],
                },
            },
            "cause_and_effect": "Beat 257 announced Havlicek's Friday conference -> Because Havlicek exposes the mortal-mortality vs. immortal-shadow dilemma aloud -> Savannah's mortal circle must confront Katarina and Gabriel honestly at Whitaker Archive this afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Threaten Katarina's safe-conduct or snarl like Ludvik Kral.",
                    "original_chosen_reaction": "Condemn Kral's forged chisel openly, affirm Katarina's safe-conduct, and deliver a chillingly rational constitutional critique of mortal drift.",
                    "new_light_reframe": "Makes Prague's case genuinely weighty and impossible to beat with simple melodrama.",
                    "voice_fingerprint_check": "Measured, scholarly Bohemian jurist phrasing focused on survival, generations, and constitutional continuity.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Team up blindly with Prague to seek revenge for Geneva.",
                    "original_chosen_reaction": "Adopt dignified Neutral Constitutional Observer standing and ask the sharpest single question in the room.",
                    "new_light_reframe": "Keeps Gruber formidably intelligent and strategically positioned for Act II-IV.",
                    "voice_fingerprint_check": "Silk-dry Viennese restraint with razor precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Havlicek's words about standing unchanged fifty years after Helena's hair turns gray land deeper than any silver blade.",
                    "whole_life_pressure": "Afternoon drafting table already booked at Whitaker Archive with Savannah's mortal circle.",
                    "sensory_perceptions": {
                        "sight": "Havlicek's austere walnut library on one screen and Gruber's calm neutral posture on the next.",
                        "hearing": "Celeste's crisp Parisian challenge and Havlicek naming Helena and Camille's exact ages.",
                        "touch_and_kinesthetics": "Warm pine edge beneath her scarred left palm.",
                        "smell": "Steeped Bull Street lemon vervain and dry walnut varnish.",
                        "taste": "Bitter herb steam.",
                    },
                    "triggered_memories": ["Watching mortal friends grow gray across five centuries and fleeing before the graves opened."],
                    "emotions": {"surface_emotion": "composed_listening", "hidden_underlying_emotion": "raw_quiet_ache_at_mortal_time"},
                    "needs": ["Face Savannah's mortal circle honestly without hiding behind velvet charm"],
                    "intentions": "Bring Clarisse's 1791 foundry deeds to Whitaker Archive and let mortal voices lead the succession draft.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Bristling refusal to be treated as temporary fragile porcelain mixed with real, sudden awareness of her own mortality.",
                    "whole_life_pressure": "Two restoration commissions overdue while international hearings eat her week.",
                    "sensory_perceptions": {
                        "sight": "Clarisse's 1791 deeds gleaming under her raking lamp beside her Beat 1 sapphire brooch.",
                        "hearing": "Havlicek saying 'fifty years from this winter' aloud across three continents.",
                        "touch_and_kinesthetics": "Warm steel vervain cup steady against her palm.",
                        "smell": "Pine rosin and winter air.",
                        "taste": "Sharp vervain.",
                    },
                    "triggered_memories": ["Her grandmother handing down the attic ledger frame without ever explaining the full price."],
                    "emotions": {"surface_emotion": "fierce_mortal_defiance", "hidden_underlying_emotion": "honest_uncertainty_about_bloodline_burden"},
                    "needs": ["Build a charter that never cages future Bouchard children or hands immortals a hidden leash"],
                    "intentions": "Confront Katarina and Gabriel candidly at Whitaker Archive this afternoon.",
                    "internal_monologue": "I hate admitting Tomas Havlicek asked one honest question. I am twenty-six, and I will not force some unborn child into guarding brass keys forever, nor will I turn Bull Street into an immortal landlord's museum.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty to her 1842 forge colliding with cool Tulane architectural pragmatism.",
                    "whole_life_pressure": "Spring semester Tulane ironwork syllabus due next week.",
                    "sensory_perceptions": {
                        "sight": "Adeline's bronze counter-seal resting beside Clarisse's brass octagon.",
                        "hearing": "Gruber calmly naming himself Neutral Constitutional Observer.",
                        "touch_and_kinesthetics": "Antique silver vervain vinaigrette cool against her wool collar.",
                        "smell": "Bull Street varnish and coffee.",
                        "taste": "Chicory.",
                    },
                    "triggered_memories": ["Her father fighting Orleans Parish clerks alone in 1998 so the forge stayed in family hands."],
                    "emotions": {"surface_emotion": "sharp_analytical_focus", "hidden_underlying_emotion": "stubborn_protective_pride"},
                    "needs": ["Ensure New Orleans's Gulf Annex gets equal non-dynastic protection"],
                    "intentions": "Press both Helena and Katarina for real legal teeth at Whitaker Archive.",
                    "internal_monologue": "Alois Gruber sitting quietly in neutral silk worries me twice as much as Ludvik Kral ever did. If we write a sentimental fairy tale this afternoon, Havlicek will shred it Tuesday morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp satisfaction keeping her Beat 120 censure intact while tracking Havlicek's old 1712 Prague paper trail.",
                    "whole_life_pressure": "Balancing Paris Merchant Bank trustees with Geneva's winter sessions.",
                    "sensory_perceptions": {
                        "sight": "Snow misting outside Lake Geneva's parliamentary alcove.",
                        "hearing": "Henrik Lindholm closing the pre-trial bridge.",
                        "touch_and_kinesthetics": "Un-signeted wool cuff resting neatly beside her silver fountain pen.",
                        "smell": "Cold stone and alpine espresso.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Signing the 1711 Concordat beside Clarisse and watching Prague elders argue over St. Vitus guild rights in 1712."],
                    "emotions": {"surface_emotion": "tart_parliamentary_alertness", "hidden_underlying_emotion": "wary_respect_for_havlicek"},
                    "needs": ["Pull her own 1712 Prague archive notes on Magistra Klara Dvorakova"],
                    "intentions": "Search Geneva and Paris vault indexes for Dvorakova's Staromestska guild record before Tuesday.",
                    "internal_monologue": "Tomas Havlicek sounded almost noble on camera, which always means Prague left a dusty footnote locked in the basement. Klara Dvorakova kept the Staromestska roll in 1848; time to read her margins.",
                    "offscreen_activity": "After the 4:10 PM CET call ends, Celeste opens her private 1712 Paris-Prague correspondence vault to trace Magistra Klara Dvorakova's suppressed Staromestska guild record.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_258_script},
        "player_handoff": {
            "active_dilemma": "Tomas Havlicek's constitutional challenge hit the exact nerve nobody has dared name aloud: who governs Bull Street and Bayou St. John after Helena and Camille grow old?",
            "prompt": "How do you face Savannah's mortal circle at Whitaker Archive this afternoon as they begin drafting Clarisse's 30-Day Public Custodianship Charter?",
        },
    }

    # =========================================================================
    # BEAT 259: Whitaker Maritime Archive - After Our Gray Hair
    # =========================================================================
    move_259 = (
        "Advancing three hours and twenty-five minutes to Friday afternoon, January 22, 2027 at "
        "1:35 PM EST inside cedar-scented Whitaker Maritime Archive, I lay Clarisse's rescued "
        "1791 foundry deeds open before Helena, Camille, Marcel, Dr. Margot Beauchamp, Arthur "
        "Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Frau Ingrid Steiner. "
        "Keeping my Beat 59 scarred left palm flat on cedar with zero velvet persuasion, I invite "
        "the room to tell me plainly what scares them most about writing a succession charter "
        "beside two immortals who will outlive everyone at this table."
    )

    beat_259_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - AFTERNOON (FRIDAY, JAN 22, 2027 - 1:35 PM EST)\n\n"
        "January sun angles across cedar map chests and Clarisse's open 1791 foundry deeds. "
        "Dr. Margot Beauchamp removes her tortoiseshell glasses slowly, setting them straight down "
        "on the blank yellow legal pad beside Marcel's brass pocket dividers. "
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "sunlit_unburdened_savannah_pride -> blunt_generational_candor",
                "knowledge_gained": "prague_1712_demands_proof_of_non_dynastic_mortal_succession_after_founders",
            },
            "Margot directly confronted Katarina and Gabriel over immortal longevity vs. mortal governance",
        )
        + "\n\nMARGOT\n"
        "You asked for plain Georgia truth, Katarina Petrova, so take it without sugar. I am "
        "fifty-four years old, Arthur is fifty-four, and Helena is twenty-six. Forty winters from "
        "today, my desk belongs to someone not even born yet, Helena's hair is silver, and you "
        "and Gabriel walk through that cedar doorway looking thirty-five without a wrinkle.\n\n"
        "MARCEL\n"
        "Say the quiet half aloud too, Margot. I respect how clean you fought in Vienna, New "
        "Orleans, and Geneva, Katarina. Still, five centuries of instinct does not vanish because "
        "we toasted cider on Forsyth balcony. Once Helena and Camille are underground, what stops "
        "an immortal Advocate from deciding some twenty-eight-year-old future archivist is "
        "clumsy and quietly taking back the steering wheel?\n\n"
        "HELENA\n"
        "And hear my side straight too, all of you. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "serene_constitutional_determination -> fierce_anti_dynastic_clarity",
            },
            "Helena refused to bind future unborn Bouchards into an inherited bloodline cage",
        )
        + "Tomas Havlicek thinks dynastic blood-oaths are the only safe lock. I refuse to write "
        "a charter that traps some future Bouchard child into guarding brass seals before they "
        "can choose their own life. Bull Street belongs to living craft, not hereditary chains.\n\n"
        "CAMILLE\n"
        "Same for my 1842 ironwork forge in New Orleans! My father carried that burden alone "
        "because Adeline's line had no public guild board standing beside him. If we build a "
        "real Bi-River Custodianship Board, ordinary artisans and archivists elect each next "
        "keeper by open apprenticeship, zero bloodline monopoly!\n\n"
        "ARTHUR\n"
        "Admirable principle, ladies, yet check the constitutional teeth Havlicek will test on "
        "Tuesday. If Katarina Petrova and Gabriel remain lifetime permanent counselors on our "
        "board, Prague calls our whole mortal panel a velvet storefront!\n\n"
        "GABRIEL\n"
        "Then do not make us lifetime counselors, Arthur. Neither of us crossed five oceans to "
        "become Savannah's shadow landlords.\n\n"
        "Frau Ingrid Steiner taps her bone folder cleanly twice against cedar, cutting through "
        "the tense hush with crisp Viennese craft sense. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "proud_unsentimental_craft_satisfaction -> crisp_master_guild_wisdom",
            },
            "Frau Ingrid Steiner anchored the succession debate in centuries-old guild apprenticeship and divided keys",
        )
        + "\n\nINGRID\n"
        "Stop arguing like bankers and listen to a bookbinder! My Vienna guild outlived three "
        "empires without one immortal keeper. How? Rotating seven-year chairs, open journeyman "
        "training, and divided vault keys so no single hand ever locks the shop alone. Write "
        "honest limits on yourselves in ink tonight, Katarina Petrova, and meet back on Bull "
        "Street at ten tomorrow."
    )

    beat_259 = {
        "turn_metadata": {
            "beat_id": 259,
            "scene_title": "After Our Gray Hair",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-01-22T18:35:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 - 1:35 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 25 minutes",
            "calendar_check": "Advances monotonically +3h25m from Beat 258 (2027-01-22T15:10:00Z) to Fri Jan 22, 2027 1:35 PM EST.",
            "why_cut_here": "Cuts on Frau Ingrid Steiner's craft-guild blueprint right after Margot, Marcel, Helena, Camille, and Arthur force the raw generational truth onto the table.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's mortal circle wants honest institutional proof that immortals will not take back control after the founders die.",
                    "what_if_they_fail": "The charter becomes either an empty slogan Havlicek dismantles or a dynastic cage Helena refuses to sign.",
                    "why_now": "Klara Dvorakova arrives in four days to inspect the draft under Clarisse's 30-day clock.",
                },
                "value_charge_flip": "circle_harmony: + -> candid_friction",
                "active_opposition_and_clock": "Genuine internal mortal-immortal asymmetry + 28d Succession / 57d Prague clocks.",
                "someone_behaves_badly": "Marcel bluntly tells Katarina to her face that five centuries of control reflexes do not disappear over one balcony cider toast.",
            },
            "core_problem": "Building a sanctuary that genuinely outlives living founders requires Katarina and Gabriel to give up permanent institutional control forever.",
            "pressure_and_dilemma": "Hold lifetime advisory authority (and validate Havlicek's shadow-fiefdom charge), or bind themselves under mortal term limits and accept watching future strangers govern the home they fought four seasons to save.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Savannah's mortal circle confronted the exact generational core of trg_s5_eighth_seat_perpetual_succession_covenant ahead of trg_s5_prague_1712_founding_charter_appeal; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_margot_beauchamp": {
                    "knows": ["Katarina and Gabriel are immortal and will outlive everyone else at Whitaker Archive"],
                    "falsely_believes": ["Katarina may hesitate to sign away permanent advisory seats"],
                    "hides": ["Quiet pride watching Helena reject dynastic bloodline privilege"],
                    "must_not_know": ["What Katarina plans to draft overnight"],
                },
                "npc_ingrid_steiner": {
                    "knows": ["Prague's 1712 Founding College challenged Savannah's non-dynastic craft succession"],
                    "falsely_believes": ["Her old 1712 Prague paper sample in her Vienna teaching trunk is merely a binding curiosity"],
                    "hides": ["Sharp protective affection for Helena and Lukas"],
                    "must_not_know": ["That her 1712 flax-paper sample matches suppressed Hradcany Annex Four"],
                },
            },
            "cause_and_effect": "Beat 258 laid out Havlicek's generational trap -> Because Margot, Marcel, and Helena voice the exact mortal fear aloud -> Ingrid Steiner proposes rotating guild chairs and Katarina must decide overnight whether to surrender lifetime power in ink.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "obvious_cliche_reaction": "Reassure Katarina warmly that Savannah will always trust her.",
                    "original_chosen_reaction": "Set her spectacles straight on the legal pad and name the stark arithmetic of aging: forty winters from now she and Helena age while Katarina stays thirty-five.",
                    "new_light_reframe": "Grounds Season 5 in authentic human stakes rather than sycophantic loyalty.",
                    "voice_fingerprint_check": "Crisp museum curator precision grounded in decades and desks.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Stay silent as a visiting guest.",
                    "original_chosen_reaction": "Tap her bone folder twice and cite centuries of Viennese bookbinding guilds that outlived three empires through rotating chairs and divided keys.",
                    "new_light_reframe": "Directly embodies living craft outlasting hollow permanence without preaching.",
                    "voice_fingerprint_check": "Unsentimental, practical Viennese master-artisan cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep inner pull between five centuries of clinging to leverage and the clean freedom of letting what she built stand on its own feet.",
                    "whole_life_pressure": "Draft charter needs binding legal text before Saturday 10:20 AM.",
                    "sensory_perceptions": {
                        "sight": "Margot's spectacles resting on blank yellow paper beside Marcel's Beat 96 dividers.",
                        "hearing": "Ingrid Steiner's bone folder tapping twice on dry cedar.",
                        "touch_and_kinesthetics": "Warm winter sun across her scarred left knuckles.",
                        "smell": "Cedar chests, beeswax thread, and library dust.",
                        "taste": "Faint lemon vervain.",
                    },
                    "triggered_memories": ["Burning her Vienna escape kit on Beatrice Moreau's oak gavel block in Beat 39."],
                    "emotions": {"surface_emotion": "unflinching_receptivity", "hidden_underlying_emotion": "startled_clarity_about_letting_go"},
                    "needs": ["Draft a real, ironclad limit on immortal authority rather than cosmetic language"],
                    "intentions": "Write the Binding Immortal Advisory Sunset Clause overnight with Gabriel and lay it on Helena's Bull Street bench tomorrow morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Still remembers Beat 3's mahogany counter vividly enough to insist on structural limits, not promises.",
                    "whole_life_pressure": "Three antique crate manifests waiting on Bay Street before five o'clock.",
                    "sensory_perceptions": {
                        "sight": "His own German-silver dividers lying beside 1791 deeds.",
                        "hearing": "Gabriel calmly agreeing that immortals should not hold lifetime seats.",
                        "touch_and_kinesthetics": "Mild rain stiffness in his old Beat 59 shoulder.",
                        "smell": "Cedar wood and coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing on Tybee stone watching his grandfather's mahogany box smash to save Helena's wax cast."],
                    "emotions": {"surface_emotion": "blunt_protective_realism", "hidden_underlying_emotion": "quiet_respect_when_katarina_does_not_flinch"},
                    "needs": ["Know Savannah's future is protected by rules, not anyone's good mood"],
                    "intentions": "Hold Katarina to real legal limits tomorrow morning.",
                    "internal_monologue": "She did not try to charm Margot or smooth over my jab. If she actually signs away lifetime authority tomorrow, Bay Street will back her straight into Prague.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete alignment with Katarina on refusing shadow-landlord power.",
                    "whole_life_pressure": "Watching Katarina's eyes carefully as mortal time is named aloud in the room.",
                    "sensory_perceptions": {
                        "sight": "Helena and Camille nodding sharply at Ingrid Steiner's guild blueprint.",
                        "hearing": "Arthur Pendelton checking the statutory teeth of term limits.",
                        "touch_and_kinesthetics": "Hands relaxed against the cedar rail.",
                        "smell": "Old calfskin bindings and cedar.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["A century of watching European houses turn sanctuaries into gilded cages."],
                    "emotions": {"surface_emotion": "steady_backing", "hidden_underlying_emotion": "quiet_tenderness_for_katarinas_growth"},
                    "needs": ["Help Katarina draft an honest Sunset Clause that leaves zero back doors"],
                    "intentions": "Work beside her tonight at Forsyth Square on the exact advisory term-limit language.",
                    "internal_monologue": "Five centuries ago she would have walked out of this library before Margot finished sentence two. Tonight she sat completely still and heard every word.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Prickly Bohemian paleographer pride chafing slightly under Havlicek's strict instruction to keep 1712 Annex Four sealed.",
                    "whole_life_pressure": "Packing humidity-controlled vellum sleeves for her transatlantic flight to Savannah.",
                    "sensory_perceptions": {
                        "sight": "Staromestska charter rolls lined neatly inside Prague's archive vault.",
                        "hearing": "Bailiff Radek Stransky locking the steel travel case.",
                        "touch_and_kinesthetics": "Cotton paleographer gloves snug over cool fingertips.",
                        "smell": "Iron-gall ink, old oak, and winter frost.",
                        "taste": "Tart Moravian apple tea.",
                    },
                    "triggered_memories": ["Copying Hradcany 1712 Annex Four in 1848 right before Dr. Havlicek pressed his secrecy wax across the margin."],
                    "emotions": {"surface_emotion": "crisp_professional_discipline", "hidden_underlying_emotion": "buried_archivist_unease_at_hiding_primary_ink"},
                    "needs": ["Execute Prague's Savannah inspection flawlessly without losing her own scholarly rigor"],
                    "intentions": "Prepare her Mortal-Exposure Disqualification brief ahead of Tuesday's Savannah session.",
                    "internal_monologue": "Tomas Havlicek is right that mortal boards leak secrets within two generations. Still, an archivist never likes pretending a 1712 annex never touched vellum.",
                    "offscreen_activity": "In Prague's Old Town Charter Registry, Magistra Klara Dvorakova packs her savannah inspection dossier while Bailiff Radek Stransky seals both Exception One Hradcany wax stamps in velvet.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_259_script},
        "player_handoff": {
            "active_dilemma": "Margot, Marcel, Helena, Camille, and Arthur challenged you honestly: to beat Havlicek and keep Savannah free of shadow-immortal rule, you must put real term limits on yourselves in ink.",
            "prompt": "What concrete clause do you bring to Helena's Bull Street bench tomorrow morning?",
        },
    }

    # =========================================================================
    # BEAT 260: Bull Street Art Restoration Studio - The Sunset Clause on Immortals
    # =========================================================================
    move_260 = (
        "Advancing twenty hours and forty-five minutes to Saturday morning, January 23, 2027 at "
        "10:20 AM EST inside Helena's sunlit Bull Street studio beside Gabriel, Helena, Camille, "
        "Arthur Pendelton, and Beatrice Moreau with censured Celeste live on Geneva's speaker, "
        "I lay my handwritten Binding Immortal Advisory Sunset Clause straight onto the pine "
        "bench: stripping Gabriel and me of any permanent vote, financial signature, or "
        "successor veto, limiting immortal counsel strictly to renewable five-year terms by "
        "unanimous invitation of the living mortal Custodianship Board, and asking Arthur what "
        "third independent coastal witness completes our charter."
    )

    beat_260_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (SATURDAY, JAN 23, 2027 - 10:20 AM EST / 4:20 PM CET)\n\n"
        "Crisp Saturday light warms pine benches as Helena reads Katarina's wet-ink Sunset Clause "
        "aloud beside Beat 1's sapphire brooch and Adeline's bronze counter-seal. Over Lake "
        "Geneva's speaker, Celeste lets out one razor-dry Parisian scoff. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "sharp_final_season_focus -> unarmored_constitutional_resolve",
                "knowledge_gained": "drafted_binding_immortal_advisory_sunset_clause_surrendering_permanent_veto",
            },
            "Katarina laid down her Binding Immortal Advisory Sunset Clause surrendering lifetime voting and veto authority",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Five-year renewable invitation only, zero permanent veto, zero access to endowment "
        "signatures?! Katarina Petrova, five centuries on two continents and you just drafted "
        "your own eviction notice in wet black ink! Wait until Tomas Havlicek reads that clause "
        "and realizes Savannah's deadliest fox just handed her own key ring to mortal archivists!\n\n"
        "HELENA\n"
        "Good. Let him choke on it, Celeste. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "fierce_anti_dynastic_clarity -> deep_earned_solidarity",
            },
            "Helena accepted Katarina's genuine legal surrender of lifetime institutional power",
        )
        + "Look at paragraph four, Camille: rotating seven-year mortal Custodians elected jointly "
        "by Bull Street, Whitaker Archive, and Tulane's Bayou St. John Ironwork Chair, zero "
        "hereditary bloodline compulsion, and zero immortal override if a future board votes "
        "us out. That answers Havlicek's shadow-landlord accusation straight through the ribs.\n\n"
        "CAMILLE\n"
        "Except pause one second before breaking out coffee, Helena. Arthur and I checked "
        "Prague's 1712 Founding Statute last night. A two-city Bi-River board still looks like "
        "an insider family club to Zurich and Bern. To bind Hradcany under non-dynastic public "
        "craft law, we need a THIRD independent Atlantic civic audit seat held by someone outside "
        "Savannah and New Orleans who owes neither of us a single favor!\n\n"
        "ARTHUR\n"
        "And there is exactly one unbought waterfront voice on the Southern coast whom Zurich, "
        "Bern, Rotterdam, and Vienna ALREADY watched tear a hundred-forty-thousand-dollar European "
        "bribe straight in half on live camera: Harriet Hollis and Commissioner Eleanor Rutledge "
        "in Charleston!\n\n"
        "BEATRICE\n"
        "Hold your breath before dialing East Bay Street, Arthur. Harriet Hollis told Katarina "
        "to her face four days ago: 'We are square on the books, not friends.' Walk onto King "
        "Street Wharf asking her to rescue an Old-World charter, and she will toss all four of "
        "you straight into Cooper River.\n\n"
        "GABRIEL\n"
        "Then we do NOT ask her for a favor or drag her into Old-World politics, Beatrice. We "
        "offer Charleston an open public coastal-craft oversight seat with full authority to "
        "audit our books and walk away anytime. Drive up Highway Seventeen tomorrow afternoon "
        "before Camille's evening flight, Katarina; let Harriet Hollis decide in broad daylight."
    )

    beat_260 = {
        "turn_metadata": {
            "beat_id": 260,
            "scene_title": "The Sunset Clause on Immortals",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-01-23T15:20:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 - 10:20 AM EST (4:20 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 45 minutes",
            "calendar_check": "Advances monotonically +20h45m from Beat 259 (2027-01-22T18:35:00Z) to Sat Jan 23, 2027 10:20 AM EST (4:20 PM CET).",
            "why_cut_here": "Cuts cleanly after Katarina puts real immortal power-surrender on paper and Arthur names unbought Harriet Hollis as the necessary third coastal civic witness.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and New Orleans need an unimpeachable third coastal civic witness so Prague cannot dismiss their board as a closed family loop.",
                    "what_if_they_fail": "Alpine swing houses view a two-city charter as dynastic insiders and hand Havlicek his disqualification.",
                    "why_now": "Camille flies back to New Orleans Sunday evening and Klara Dvorakova lands in Savannah Tuesday morning.",
                },
                "value_charge_flip": "charter_credibility: - -> rising_but_untested",
                "active_opposition_and_clock": "Prague's 1712 anti-insider hurdle + Harriet Hollis's fierce independence + 27d Succession / 56d Prague clocks.",
                "someone_behaves_badly": "Celeste openly mocks Katarina's Sunset Clause on Geneva's wire as five centuries of experience signing its own eviction notice.",
            },
            "core_problem": "Even a bold Immortal Advisory Sunset Clause fails Hradcany's neutrality test unless an unbought third harbor agrees to watch the books honestly.",
            "pressure_and_dilemma": "Approach fiercely independent Harriet Hollis without asking for unearned forgiveness or exposing supernatural secrets, accepting she may slam the door in Katarina's face.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Immortal Advisory Sunset Clause drafted for trg_s5_eighth_seat_perpetual_succession_covenant; third civic witness needed to withstand trg_s5_prague_1712_founding_charter_appeal; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_celeste": {
                    "knows": ["Katarina drafted a 5-year renewable zero-veto Sunset Clause", "Savannah plans to approach Harriet Hollis and Eleanor Rutledge"],
                    "falsely_believes": ["Harriet Hollis may refuse purely out of 1986 resentment"],
                    "hides": ["Fresh archival clue she is still verifying in Paris about Magistra Klara Dvorakova's 1848 Prague copy"],
                    "must_not_know": ["What Harriet Hollis will answer on King Street Wharf Sunday"],
                },
                "npc_arthur_pendelton": {
                    "knows": ["Harriet Hollis's $1,230,000 Charleston Marine Safety Fund cleared cleanly", "Charleston is the only coastal bench Europe respects as completely unbought"],
                    "falsely_believes": ["Eleanor Rutledge may need legal assurances against European countersuits"],
                    "hides": ["Quiet awe seeing Katarina voluntarily draft term limits on her own standing"],
                    "must_not_know": ["Details of Old-World immortality beyond what mortal legal charters record"],
                },
            },
            "cause_and_effect": "Beat 259's generational clash demanded real limits -> Because Katarina drafts the Immortal Advisory Sunset Clause -> Camille and Arthur identify Charleston's unbought Harriet Hollis and Eleanor Rutledge as the third coastal witness for Sunday's drive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Applaud Katarina's moral nobility tearfully.",
                    "original_chosen_reaction": "Scoff sharply on Geneva's speaker that Katarina just drafted her own eviction notice in wet black ink.",
                    "new_light_reframe": "Keeps Celeste's unsentimental four-century Parisian edge crisp and distinct.",
                    "voice_fingerprint_check": "Tart, worldly Parisian wit grounded in eviction notices and key rings.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Assume Harriet Hollis will warmly join Team Savannah.",
                    "original_chosen_reaction": "Quote Harriet's Beat 251 line verbatim ('We are square on the books, not friends') and warn they will get tossed in Cooper River if they beg for favors.",
                    "new_light_reframe": "Protects Harriet Hollis's unbought dignity before they even reach Charleston.",
                    "voice_fingerprint_check": "Dry, grounded Lowcountry magistrate realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Strange, quiet relief mixed with genuine vulnerability signing away permanent leverage by choice.",
                    "whole_life_pressure": "Two-hour drive up Highway 17 tomorrow afternoon before Camille catches her flight.",
                    "sensory_perceptions": {
                        "sight": "Her own black-ink Sunset Clause lying beside Clarisse's brass seal and Adeline's bronze.",
                        "hearing": "Celeste's sharp laugh through Geneva's speaker and Beatrice quoting Harriet Hollis.",
                        "touch_and_kinesthetics": "Warm pine bench beneath her healed right forearm.",
                        "smell": "Vervain tea and crisp January air.",
                        "taste": "Black chicory coffee.",
                    },
                    "triggered_memories": ["Standing outside Harriet Hollis's King Street porch rail in Beat 200 without reaching for a single glamour."],
                    "emotions": {"surface_emotion": "quiet_unsentimental_resolve", "hidden_underlying_emotion": "earned_peace_at_giving_up_the_crown"},
                    "needs": ["Present the coastal oversight seat to Harriet Hollis and Eleanor Rutledge honestly without asking for friendship"],
                    "intentions": "Drive to Charleston Sunday afternoon with Helena, Camille, and Gabriel to speak straight on King Street Wharf.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Deep constitutional lawyer pride at crafting an airtight three-harbor civic structure.",
                    "whole_life_pressure": "Daughter calling tonight from Emory Law about her spring moot court brief.",
                    "sensory_perceptions": {
                        "sight": "Helena and Camille annotating the rotating seven-year term clause.",
                        "hearing": "Gabriel proposing pure public oversight with zero Old-World strings.",
                        "touch_and_kinesthetics": "Fountain pen balanced neatly between two fingers.",
                        "smell": "Pine varnish and winter sunshine.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Watching Harriet Hollis tear Van Dijk's $140,000 waiver in half on live video in Beat 238."],
                    "emotions": {"surface_emotion": "brisk_legal_clarity", "hidden_underlying_emotion": "proud_lowcountry_hope"},
                    "needs": ["Give Eleanor Rutledge clean statutory insulation from foreign harassment"],
                    "intentions": "Send Commissioner Rutledge an advance copy of the public-audit oversight seat tonight.",
                    "internal_monologue": "Eleanor Rutledge respects plain daylight and clean ink. If we put zero secret clauses in that document, she and Harriet will read it on its merits.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Profound quiet pride watching Katarina willingly give away five centuries of control.",
                    "whole_life_pressure": "Making sure Camille gets to Charleston Airport cleanly Sunday evening.",
                    "sensory_perceptions": {
                        "sight": "Katarina's Beat 59 scarred left hand resting calm beside the wet-ink Sunset Clause.",
                        "hearing": "Beatrice's dry warning about Cooper River.",
                        "touch_and_kinesthetics": "Wool coat warm across his Beat 59 scarred ribs.",
                        "smell": "Lemon vervain and cedar.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["His own Beat 192 toast hoping three centuries of velvet finally gave way to real home."],
                    "emotions": {"surface_emotion": "calm_practical_clarity", "hidden_underlying_emotion": "deep_unshaken_devotion"},
                    "needs": ["Keep Sunday's Charleston trip crisp, transparent, and strictly uncompelled"],
                    "intentions": "Stand quietly beside Katarina on King Street Wharf while Helena and Camille lead the civic proposal.",
                    "internal_monologue": "Celeste called it an eviction notice. She still does not understand that choosing to let a house stand without your hand on the throat is the only freedom worth keeping.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, unbought pride guarding King Street Wharf's working deckhands.",
                    "whole_life_pressure": "Inspecting newly delivered treated pilings funded by Rotterdam's $1,230,000 marine safety wire.",
                    "sensory_perceptions": {
                        "sight": "Fresh timber pilings stacked dry along King Street Wharf beside her father's survey shack.",
                        "hearing": "Harbor gulls and crane chains.",
                        "touch_and_kinesthetics": "Salt-rough clipboard snug against her oilskin vest.",
                        "smell": "Pine creosote and cold January marsh.",
                        "taste": "Hot black harbor coffee.",
                    },
                    "triggered_memories": ["Hauling scorched planks at nineteen in October 1986."],
                    "emotions": {"surface_emotion": "unsentimental_practical_satisfaction", "hidden_underlying_emotion": "quiet_relief_for_her_fathers_memory"},
                    "needs": ["Keep European shipping syndicates permanently out of Charleston's waterfront"],
                    "intentions": "Review Arthur Pendelton's surprise Sunday appointment request beside Commissioner Eleanor Rutledge.",
                    "internal_monologue": "Rotterdam's million-two-thirty bought dry pilings for thirty working boats, not a soft spot in my head for Savannah's guests. Still, Eleanor says Miss Helena and that New Orleans ironwork doctor want twenty honest minutes tomorrow.",
                    "offscreen_activity": "On Charleston's King Street Wharf, unbought Harriet Hollis logs the first timber deliveries for the Charleston Dockworkers' Marine Safety Fund and agrees to meet Commissioner Rutledge Sunday at 2:00 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_260_script},
        "player_handoff": {
            "active_dilemma": "Your Immortal Advisory Sunset Clause answered Savannah's mortal circle, yet proving non-dynastic neutrality requires unbought Harriet Hollis and Commissioner Eleanor Rutledge on King Street Wharf tomorrow.",
            "prompt": "How do you step onto Charleston's rebuilt planks Sunday afternoon without asking Harriet Hollis for easy forgiveness?",
        },
    }

    return [
        (move_257, beat_257),
        (move_258, beat_258),
        (move_259, beat_259),
        (move_260, beat_260),
    ]


def _build_beats_261_to_264() -> list[tuple[str, dict[str, Any]]]:
    """Beats 261-264: Unbought Harriet Hollis and Eleanor Rutledge accept an independent civic
    audit seat strictly for Southern waterfront craft; Magistra Klara Dvorakova and Radek Stransky
    serve Prague's Non-Dynastic Disqualification Notice while Frau Ingrid Steiner catches a 1712
    flax-wire tell; Katarina and Gabriel share an unmasked hearthlit night fading into Celeste's
    revelation of suppressed Hradcany 1712 Annex Four; and Katarina honors Beat 163's open-cards
    oath ahead of Thursday dusk on deserted Factors Walk Lower Wharf."""

    # =========================================================================
    # BEAT 261: Charleston King Street Wharf - No Favors on King Street
    # =========================================================================
    move_261 = (
        "Advancing twenty-seven hours and forty minutes up Highway 17 to Sunday afternoon, "
        "January 24, 2027 at 2:00 PM EST along Charleston's newly rebuilt King Street Wharf "
        "where fresh safety pilings funded by Rotterdam's $1,230,000 wire lie stacked dry, "
        "I halt calmly behind the wooden porch rail beside Gabriel with zero velvet charm "
        "and zero compulsion near any Charleston citizen. Letting Sovereign Eighth Peer "
        "Helena and Dr. Camille Bouchard-Dupre lay our Three-Tier Public Custodianship "
        "Charter openly before wholly unbought Harriet Hollis and Commissioner Eleanor "
        "Rutledge, I stay quiet while Harriet speaks her unvarnished mind."
    )

    beat_261_script = (
        "EXT. CHARLESTON KING STREET WHARF - HOLLIS MARINE SURVEY OFFICE - AFTERNOON (SUNDAY, JAN 24, 2027 - 2:00 PM EST)\n\n"
        "Fresh pine pilings gleam along the tidewall beside Harriet Hollis's weathered shack. "
        "Unbought Harriet Hollis folds arms over oilskin beside Commissioner Eleanor Rutledge, "
        "keeping cool, crisp distance from Katarina behind the porch rail. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "location": "charleston_king_street_wharf",
                "emotional": "proud_unsentimental_independence -> sharp_civic_scrutiny",
                "knowledge_gained": "savannah_and_new_orleans_proposed_independent_charleston_coastal_audit_seat",
            },
            "Unbought Harriet Hollis weighed Helena and Camille's civic oversight proposal without softening toward Katarina",
        )
        + "\n\nHARRIET\n"
        "Stay right on your side of my porch rail, Miss Petrova, and spare me warm Sunday "
        "speeches. Rotterdam's million-two-thirty bought dry timbers for King Street deckhands, "
        "NOT a cozy Savannah friendship. Now explain straight, Miss Helena and Doctor "
        "Bouchard-Dupre: why did Arthur Pendelton drive your draft charter up Highway Seventeen?\n\n"
        "HELENA\n"
        "Because European shipping houses are demanding proof that Bull Street and Camille's "
        "1842 New Orleans workshop will not turn into private family toys once our generation "
        "retires, Miss Hollis. Read page six yourself: zero allegiance to Katarina Petrova, zero "
        "closed doors, and zero foreign dues.\n\n"
        "CAMILLE\n"
        "We are offering Charleston an independent Coastal Civic Audit Seat beside Savannah's "
        "Whitaker Archive and Tulane's Bayou St. John Preservation Chair. Every year you and "
        "Commissioner Rutledge inspect our public preservation ledgers in bright daylight. If "
        "anyone hides a penny or bends a rule, Charleston pulls the public audit seal on the spot.\n\n"
        "Commissioner Eleanor Rutledge flips cleanly to page eight, tapping Katarina's handwritten "
        "Immortal Advisory Sunset Clause with sharp Lowcountry spectacles. "
        + sc(
            "M",
            "person_or_agent",
            "npc_eleanor_rutledge",
            25,
            {
                "location": "charleston_king_street_wharf",
                "emotional": "incorruptible_lowcountry_rigor -> measured_civic_consent",
                "knowledge_gained": "katarina_and_gabriel_proposed_surrendering_permanent_voting_and_veto_authority",
            },
            "Commissioner Eleanor Rutledge reviewed the open public audit seat and Sunset Clause cleanly in daylight",
        )
        + "\n\nRUTLEDGE\n"
        "Now THAT paragraph catches an admiralty judge's eye, Miss Bouchard. Katarina Petrova "
        "and Monsieur Gabriel hold zero board votes, zero bank signatures, and five-year "
        "revocable counsel strictly at the board's pleasure. Tell me plain, Harriet: does keeping "
        "Savannah and New Orleans's maritime endowments permanently transparent protect working "
        "Southern harbors from the next Rotterdam syndicate?\n\n"
        "HARRIET\n"
        "Yes, Eleanor, and that is the ONLY reason my pen touches this paper. Hear me loud, "
        "Miss Petrova: I am NOT your ally, I am NOT joining your European parlor drama, and we "
        "stay square on the books, not friends. I will sit as Charleston's independent civic "
        "auditor strictly for Miss Helena, Doctor Bouchard-Dupre, and working coastal trades. "
        "Catch one crooked margin, and I burn your charter on East Bay Street myself.\n\n"
        "GABRIEL\n"
        "We would not trust anybody who promised less, Miss Hollis. Thank you both for reading "
        "plain ink without a shred of flattery. Camille, your New Orleans flight boards in two "
        "hours; let us get these signed Charleston letters straight back to Beatrice before "
        "Prague steps off the plane Tuesday."
    )

    beat_261 = {
        "turn_metadata": {
            "beat_id": 261,
            "scene_title": "No Favors on King Street",
            "location_id": "charleston_king_street_wharf",
            "in_world_timestamp": "2027-01-24T19:00:00Z",
            "in_world_day_label": "Sunday, Jan 24, 2027 - 2:00 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 40 minutes",
            "calendar_check": "Advances monotonically +27h40m from Beat 260 (2027-01-23T15:20:00Z) to Sun Jan 24, 2027 2:00 PM EST.",
            "why_cut_here": "Cuts right after Harriet Hollis agrees strictly on her own fierce, unbought civic terms without granting Katarina a millimeter of cheap personal absolution.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Camille want Charleston's unbought civic audit seal while Harriet insists on zero personal loyalty to Katarina.",
                    "what_if_they_fail": "Savannah and New Orleans face Klara Dvorakova Tuesday lacking an unimpeachable third coastal witness.",
                    "why_now": "Camille returns to New Orleans Sunday night and Prague's inspectors arrive Tuesday morning.",
                },
                "value_charge_flip": "third_harbor_standing: - -> conditionally_secured",
                "active_opposition_and_clock": "Harriet's unsentimental distrust + Klara Dvorakova's Tuesday Savannah inspection + 26d Succession / 55d Prague clocks.",
                "someone_behaves_badly": "Harriet explicitly orders Katarina to stay behind her porch rail and warns she will burn the charter herself if she catches one crooked margin.",
            },
            "core_problem": "Earning real public credibility means accepting oversight from someone who genuinely refuses to be your friend.",
            "pressure_and_dilemma": "Hand a proud critic who remembers 1986 real authority to pull the plug on Savannah's charter, or keep oversight cosmetic and lose Prague.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Unbought Harriet Hollis and Commissioner Eleanor Rutledge voluntarily agreed to Charleston's independent Coastal Civic Audit Seat for trg_s5_eighth_seat_perpetual_succession_covenant; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Savannah and New Orleans offered Charleston an independent annual public audit seat", "Katarina and Gabriel hold zero board votes under the draft"],
                    "falsely_believes": ["This dispute is strictly about European maritime trade syndicates and historic preservation endowments"],
                    "hides": ["Genuine respect for Helena and Camille's grit"],
                    "must_not_know": ["Anything supernatural about immortals or compulsion"],
                },
                "npc_eleanor_rutledge": {
                    "knows": ["The draft insulates Charleston completely while giving public transparency over Bi-River preservation funds"],
                    "falsely_believes": ["Prague's inspectors are purely old-world maritime arbitration lawyers"],
                    "hides": ["Quiet determination to keep Rotterdam and Vienna out of Southern ports permanently"],
                    "must_not_know": ["Anything about Old-World blood-oaths or immortality"],
                },
            },
            "cause_and_effect": "Beat 260 named unbought Charleston as the third coastal witness -> Because Harriet and Rutledge accept strictly on independent civic terms -> Savannah walks into Tuesday's inspection carrying a real Three-Tier Public Custodianship draft.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Forgive Katarina warmly and shake hands on the porch.",
                    "original_chosen_reaction": "Keep Katarina behind the porch rail, reiterate 'square on the books, not friends,' and accept the audit seat strictly to police Southern craft and burn any crooked margin.",
                    "new_light_reframe": "Turns Harriet's unbought hostility into Savannah's strongest constitutional shield against Prague.",
                    "voice_fingerprint_check": "Salt-rough, unsentimental Charleston wharf voice.",
                },
                {
                    "character_id": "npc_eleanor_rutledge",
                    "obvious_cliche_reaction": "Defer passively to Savannah's legal team.",
                    "original_chosen_reaction": "Zero in immediately on Katarina's zero-vote Sunset Clause and frame the decision purely around protecting working Southern ports.",
                    "new_light_reframe": "Shows sharp, wholly uncompelled judicial judgment.",
                    "voice_fingerprint_check": "Crisp South Carolina admiralty bench precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old five-century sting at being kept behind a wooden rail gives way to clear respect for someone who cannot be bought or charmed.",
                    "whole_life_pressure": "Getting Camille to Charleston Airport cleanly before driving back to Savannah.",
                    "sensory_perceptions": {
                        "sight": "Stacked fresh pine pilings beside Harriet's weathered oilskin vest.",
                        "hearing": "Harbor gulls and Harriet's flat, ringing refusal of fake friendship.",
                        "touch_and_kinesthetics": "Cool salt wind over her Beat 59 scarred left knuckles.",
                        "smell": "Treated pine, low-tide marsh, and harbor brine.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Standing on this same burned timber wharf in Beat 200 hearing Harriet describe her father's two lighters."],
                    "emotions": {"surface_emotion": "steady_dignified_restraint", "hidden_underlying_emotion": "genuine_respect_for_unbought_backbone"},
                    "needs": ["Honor Harriet's boundaries scrupulously so Charleston's civic seal stays spotless"],
                    "intentions": "Bring Charleston's signed civic audit letter back to Beatrice Moreau ahead of Tuesday's Prague arrival.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce memory of her father's ruined 1986 wharf bond keeps her immune to flattery.",
                    "whole_life_pressure": "Morning timber crane crew arriving at King Street Wharf at seven sharp.",
                    "sensory_perceptions": {
                        "sight": "Helena and Camille standing straight beside Katarina's silent restraint.",
                        "hearing": "Gabriel's dry remark that they would not trust anyone who promised less.",
                        "touch_and_kinesthetics": "Weathered clipboard tight under her forearm.",
                        "smell": "Pine creosote and cold marsh mud.",
                        "taste": "Cold harbor breeze.",
                    },
                    "triggered_memories": ["Tearing Willem van Dijk's $140,000 hush-money check in half on camera."],
                    "emotions": {"surface_emotion": "cool_unsentimental_guard", "hidden_underlying_emotion": "fierce_satisfaction_guarding_working_ports"},
                    "needs": ["Keep European syndicates permanently accountable in daylight"],
                    "intentions": "Sign the independent Coastal Civic Audit Seat strictly under Eleanor Rutledge's countersignature.",
                    "internal_monologue": "Katarina Petrova stayed behind my rail without one slick smile. Still do not like her, still never will, and that makes me the exact auditor Savannah needs.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Deep admiration for Harriet Hollis's fierce Creole-worthy grit.",
                    "whole_life_pressure": "Evening flight back to New Orleans and Maître Broussard's Monday morning Tulane brief.",
                    "sensory_perceptions": {
                        "sight": "Rutledge signing the Charleston oversight letter cleanly.",
                        "hearing": "Harriet laying down her exact red line.",
                        "touch_and_kinesthetics": "Adeline's bronze counter-seal tucked dry inside her coat.",
                        "smell": "Brine and fresh timber.",
                        "taste": "Salt air.",
                    },
                    "triggered_memories": ["Standing behind her own forged iron gate in Beat 160 refusing Rochefort's waiver."],
                    "emotions": {"surface_emotion": "crisp_professional_gratitude", "hidden_underlying_emotion": "quiet_triumph"},
                    "needs": ["Deliver Charleston's civic letter cleanly to Maître Broussard in New Orleans"],
                    "intentions": "Fly home tonight and link live into Beatrice Moreau's chambers Tuesday morning.",
                    "internal_monologue": "Wait until Prague's inspectors try calling Harriet Hollis a Savannah puppet. She would chew through an Austrian notary desk before lunch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Scholarly rigor straining quietly against carrying a politically curated 1712 brief.",
                    "whole_life_pressure": "Overnight flight from Prague via Frankfurt to Savannah Monday.",
                    "sensory_perceptions": {
                        "sight": "Sealed Hradcany diplomatic travel trunks at Ruzyne tarmac.",
                        "hearing": "Radek Stransky checking customs manifests.",
                        "touch_and_kinesthetics": "Heavy wool traveling cloak neat over her wrists.",
                        "smell": "Jet kerosene and winter frost.",
                        "taste": "Black Bohemian tea.",
                    },
                    "triggered_memories": ["Locking 1712 Annex Four inside the Staromestska oak chest in 1848 under Havlicek's gaze."],
                    "emotions": {"surface_emotion": "austere_bohemian_focus", "hidden_underlying_emotion": "tight_professional_watchfulness"},
                    "needs": ["Audit Savannah's succession draft strictly by 1712 Founding College statute"],
                    "intentions": "Land in Georgia Monday evening and serve her Tuesday 9:40 AM inspection notice inside Beatrice Moreau's chambers.",
                    "internal_monologue": "Savannah thinks charm and clever maritime tricks beat Prague. Let us see what happens Tuesday when we read Statute Three aloud.",
                    "offscreen_activity": "Magistra Klara Dvorakova and Bailiff Radek Stransky depart Prague for Savannah carrying Hradcany's 1712 inspection portfolio and both Exception One velvet seals.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_261_script},
        "player_handoff": {
            "active_dilemma": "Unbought Harriet Hollis and Eleanor Rutledge joined strictly as independent Charleston civic auditors, yet Prague's inspectors arrive Tuesday morning ready to test your Three-Tier Charter.",
            "prompt": "How do you greet Magistra Klara Dvorakova and Radek Stransky inside Beatrice Moreau's chambers Tuesday morning?",
        },
    }

    # =========================================================================
    # BEAT 262: River Street Exchange - Prague Steps Onto Savannah Brick
    # =========================================================================
    move_262 = (
        "Advancing forty-three hours and forty minutes to Tuesday morning, January 26, 2027 at "
        "9:40 AM EST inside Magistrate Beatrice Moreau's sunlit River Street Exchange chambers "
        "as live screens connect Camille in New Orleans and Lake Geneva's clerk desk, I stand "
        "openly under my sole true legal name beside Gabriel, Helena, uncompelled Dr. Margot "
        "Beauchamp, Lukas Steiner, and Frau Ingrid Steiner. Setting our Three-Tier Public "
        "Custodianship Charter and Charleston's unbought civic letter flat on oak, I invite "
        "Prague Chief Archival Syndic Magistra Klara Dvorakova and Bailiff Radek Stransky to "
        "state Hradcany's formal audit finding."
    )

    beat_262_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (TUESDAY, JAN 26, 2027 - 9:40 AM EST)\n\n"
        "Crisp winter glare stripes polished oak where Magistra Klara Dvorakova, forty-seven in "
        "outward years with dark Bohemian wool and silver-rimmed pince-nez, sets a black-ribboned "
        "Prague portfolio beside Bailiff Radek Stransky. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            50,
            {
                "location": "river_street_exchange",
                "age": 285,
                "role": "prague_1712_old_town_charter_registry_chief_syndic",
                "emotional": "crisp_bohemian_juridical_command",
                "knowledge_gained": "savannah_draft_includes_sunset_clause_and_charleston_independent_civic_auditor",
            },
            "Magistra Klara Dvorakova formally opened Prague's Savannah inspection inside Beatrice Moreau's chambers",
        )
        + "\n\nDVORAKOVA\n"
        "Good morning, Magistrate Moreau, Sovereign Eighth Peer Bouchard, Monsieur Gabriel, and "
        "Katarina Petrova. Observe our arrival: zero armed guards, zero sanctuary breaches, pure "
        "constitutional paleography. I read your Three-Tier Public Custodianship draft and "
        "Commissioner Rutledge's Charleston letter before breakfast. Admirable Georgia prose, "
        "and legally fatal under Prague 1712 Statute Three.\n\n"
        "STRANSKY\n"
        "Notice the fatal flaw on page six, Magistrate! "
        + sc(
            "M",
            "person_or_agent",
            "npc_radek_stransky",
            25,
            {
                "location": "river_street_exchange",
                "age": 210,
                "role": "prague_1712_hradcany_constitutional_bailiff",
                "emotional": "dry_calculating_rigor",
            },
            "Bailiff Radek Stransky formally served Prague's Preliminary Non-Dynastic Disqualification Notice",
        )
        + "You invited two wholly mortal outsiders in Charleston, Harriet Hollis and Eleanor "
        "Rutledge, to audit Old-World preservation charters while stripping immortal advocates of "
        "veto power! Under Prague's 1712 Mortal-Exposure Doctrine, handing institutional custody "
        "to rotating non-dynastic mortal committees creates unacceptable exposure risk!\n\n"
        "DVORAKOVA\n"
        "Therefore, on behalf of Senior Dean Tomas Havlicek, I hereby serve Prague's Preliminary "
        "Non-Dynastic Disqualification Notice, returnable right here Monday morning, February "
        "first at ten sharp on live Lake Geneva wire. The Original 1712 Hradcany Founding Charter "
        "contains ZERO precedent for non-dynastic public craft succession. Unless Savannah refutes "
        "our 1712 primary text Monday morning, both Savannah's Eighth Chair and New Orleans's "
        "Gulf Annex sunset permanently upon your mortal founders' passing.\n\n"
        "CAMILLE (V.O.)\n"
        "Wait a second! Zero precedent in 1712?! Clarisse Bouchard drafted her 1791 Perpetual "
        "Succession Clause specifically citing Prague's own 1712 craft guilds!\n\n"
        "DVORAKOVA\n"
        "Romantic colonial hearsay, Doctor Bouchard-Dupre. Inspect our certified Hradcany "
        "1712 table of contents right here on waxed Bohemian flax paper: three statutes, zero "
        "craft-guild annexes.\n\n"
        "From the second gallery row, uncompelled Frau Ingrid Steiner leans sharply forward, "
        "squinting past Dvorakova's gloved finger at the pale flax-wire chain lines catching "
        "Savannah window sun. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "crisp_master_guild_wisdom -> razor_archival_recognition",
                "knowledge_gained": "dvorakovas_1712_flax_paper_matches_ingrids_viennese_rubbing_of_hidden_annex_four",
            },
            "Uncompelled Frau Ingrid Steiner recognized the exact 1712 Bohemian flax-wire chain lines on Dvorakova's table of contents",
        )
        + "\n\nINGRID\n"
        "Excuse a retired Viennese bookbinder, Magistra, though your pretty flax-paper folio has "
        "a freshly scraped hemp stitch hole along gutter four! Thirty years ago I rebound a 1712 "
        "Bohemian minority guild copy on that exact flax mold, and there WERE four sections, not "
        "three! Lukas, bring my beechwood teaching folder to Whitaker Archive after lunch!\n\n"
        "BEATRICE\n"
        "Preliminary Disqualification Notice logged for Monday, February first at ten sharp, "
        "Magistra Dvorakova. Six days, Savannah; prove 1712 had a fourth section."
    )

    beat_262 = {
        "turn_metadata": {
            "beat_id": 262,
            "scene_title": "Prague Steps Onto Savannah Brick",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-01-26T14:40:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 - 9:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "43 hours 40 minutes",
            "calendar_check": "Advances monotonically +43h40m from Beat 261 (2027-01-24T19:00:00Z) to Tue Jan 26, 2027 9:40 AM EST.",
            "why_cut_here": "Cuts on Beatrice Moreau setting Monday Feb 1 10:00 AM right after Frau Ingrid Steiner spots the scraped hemp stitch hole exposing a suppressed fourth section in Prague's 1712 charter.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dvorakova and Stransky want to disqualify Savannah's Three-Tier non-dynastic charter on 1712 precedent while Ingrid catches physical bookbinding proof of a missing fourth section.",
                    "what_if_they_fail": "Prague sunsets Savannah's Eighth Chair and Camille's Gulf Annex after the mortal founders die.",
                    "why_now": "Six days until Monday Feb 1's 10:00 AM Lake Geneva live hearing.",
                },
                "value_charge_flip": "charter_survival: + -> imperiled_but_clue_spotted",
                "active_opposition_and_clock": "Magistra Klara Dvorakova + Radek Stransky + Monday Feb 1 10:00 AM Disqualification Hearing + 24d Succession / 53d Prague clocks.",
                "someone_behaves_badly": "Frau Ingrid Steiner rudely interrupts Prague's Chief Archival Syndic from row two to call out a freshly scraped stitch hole on her vellum.",
            },
            "core_problem": "Prague's inspectors turned Savannah's greatest daylight strength (Charleston's unbought civic auditors + Katarina's Sunset Clause) into a Mortal-Exposure Disqualification charge.",
            "pressure_and_dilemma": "Prove Prague's own 1712 Founding Charter contained a suppressed fourth section authorizing non-dynastic craft succession before Monday 10:00 AM with zero innocent mortals compelled.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Prague served its Preliminary Non-Dynastic Disqualification Notice returnable Mon Feb 1 10:00 AM EST; Ingrid spotted physical proof of suppressed Annex Four; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_klara_dvorakova": {
                    "knows": ["Savannah included Harriet Hollis and Eleanor Rutledge plus a Sunset Clause", "An old Viennese bookbinder just noticed the gutter-four stitch hole"],
                    "falsely_believes": ["No physical copy of 1712 Annex Four exists outside Havlicek's locked Prague vault"],
                    "hides": ["Personal archival guilt over copying and sealing Annex Four in 1848"],
                    "must_not_know": ["That Celeste is pulling her 1712 Staromestska guild motto from Paris tonight"],
                },
                "npc_ingrid_steiner": {
                    "knows": ["Dvorakova's 1712 flax-paper charter had a fourth section scraped off gutter four", "Her own Viennese teaching folder holds a 1712 Bohemian flax rubbing"],
                    "falsely_believes": ["Her rubbing might only show paper chain lines rather than legal text"],
                    "hides": ["Sharp contempt for archivists who scrape stitches out of eighteenth-century spines"],
                    "must_not_know": ["Anything supernatural about Dvorakova's 285-year lifespan"],
                },
            },
            "cause_and_effect": "Beat 261 added unbought Charleston auditors to the draft -> Because Dvorakova invokes 1712 Statute Three claiming zero non-dynastic precedent -> Ingrid Steiner spots the scraped stitch hole along gutter four setting up a six-day race to Monday Feb 1.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Sneer like a villainous bureaucrat or threaten Helena physically.",
                    "original_chosen_reaction": "Compliment Savannah's prose calmly, point out the Mortal-Exposure Doctrine with clinical paleographer precision, and stay wholly civilized.",
                    "new_light_reframe": "Makes Prague's legal assault genuinely formidable and adult.",
                    "voice_fingerprint_check": "Cool, scholarly Bohemian archivist precision focused on vellum, statutes, and paleography.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Whisper politely to Helena after court adjourns.",
                    "original_chosen_reaction": "Call out the freshly scraped hemp stitch hole along gutter four straight from row two in front of the entire courtroom.",
                    "new_light_reframe": "Real human craft catches centuries-old institutional erasure in broad daylight.",
                    "voice_fingerprint_check": "Blunt, authoritative Viennese master-bookbinder cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant hunter-strategist flash catching Dvorakova's tiny half-second stillness when Ingrid named gutter four.",
                    "whole_life_pressure": "Six days until Monday 10:00 AM hearing while balancing genuine mortal-immortal emotions with Gabriel tonight.",
                    "sensory_perceptions": {
                        "sight": "Pale flax chain lines catching Georgia window sun across Beatrice's desk.",
                        "hearing": "Ingrid Steiner's sharp Viennese voice naming gutter four from row two.",
                        "touch_and_kinesthetics": "Beat 59 scarred left hand resting calm against oak.",
                        "smell": "Dry parchment, winter river air, and lemon polish.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Hearing Prague apprentices whisper about the St. Vitus craft clauses in 1712."],
                    "emotions": {"surface_emotion": "razor_focused_calm", "hidden_underlying_emotion": "fierce_gratitude_for_ingrids_craft"},
                    "needs": ["Verify Ingrid's 1712 flax-paper rubbing and wait for Celeste's Geneva-Paris archive wire"],
                    "intentions": "Meet Gabriel back at Forsyth Square tonight before inspecting Ingrid's teaching folder at Whitaker Archive tomorrow.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, unwelcome flash of archival shame when a sixty-four-year-old bookbinder spotted gutter four's missing stitch in ten seconds flat.",
                    "whole_life_pressure": "Humidity in Savannah harbor air curling the edges of her 1712 Staromestska travel case.",
                    "sensory_perceptions": {
                        "sight": "Ingrid Steiner's unflinching spectacles in row two.",
                        "hearing": "Beatrice setting Monday ten o'clock on open Geneva wire.",
                        "touch_and_kinesthetics": "Gloved fingertips cool against black silk ribbon.",
                        "smell": "River damp and old oak paneling.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Her own 1712 Staromestska guild oath: Ink Outlives Kings, Never Erasure."],
                    "emotions": {"surface_emotion": "icy_bohemian_composure", "hidden_underlying_emotion": "prickly_archivist_discomfort"},
                    "needs": ["Keep Stransky calm and guard her 1712 satchel until Monday"],
                    "intentions": "Log her evening dampness reading along Factors Walk Lower Wharf Thursday and confirm Stransky holds both Exception One seals.",
                    "internal_monologue": "A Viennese bookbinder spotted gutter four from twelve feet away. Tomas assured me nobody outside Prague remembered 1712 flax stitching. I need to check the moisture seals on my satchel before Thursday dusk.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Total moral contempt for anyone who cuts a stitched section out of an eighteenth-century book.",
                    "whole_life_pressure": "Lukas still forgets to eat proper lunch unless she reminds him.",
                    "sensory_perceptions": {
                        "sight": "Unmistakable hemp needle prick along the fourth fold of Prague's folio.",
                        "hearing": "Dvorakova claiming three statutes and zero annexes.",
                        "touch_and_kinesthetics": "Sturdy fingers gripping her wool handbag.",
                        "smell": "Old vellum and pine floor wax.",
                        "taste": "Morning coffee.",
                    },
                    "triggered_memories": ["Rebinding that battered 1712 Prague guild fascicle in her Josefstädter Strasse shop thirty years ago."],
                    "emotions": {"surface_emotion": "indignant_craft_precision", "hidden_underlying_emotion": "fierce_delight_catching_prague_red_handed"},
                    "needs": ["Pull her 1712 Bohemian rubbing out of her beechwood teaching folder at Whitaker Archive"],
                    "intentions": "Show Margot, Helena, and Katarina the four-section gutter stitch tomorrow morning.",
                    "internal_monologue": "You can lie to judges and bankers, Magistra, yet you never lie to a bookbinder about a scraped hemp stitch. My teaching folder has that exact flax mold pressed flat since 1996.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp triumph uncovering Dvorakova's suppressed 1848 Staromestska entry in her Paris bank vault.",
                    "whole_life_pressure": "Preparing an early morning call to Forsyth Square ahead of Savannah's Wednesday sunrise.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1848 Prague correspondence ledger under green brass lamp in Paris.",
                        "hearing": "Seine barges moving through winter fog.",
                        "touch_and_kinesthetics": "Silver pen tapping beside her framed Beat 120 censure copy.",
                        "smell": "Old rag paper and dark espresso.",
                        "taste": "Bitter French roast.",
                    },
                    "triggered_memories": ["Klara Dvorakova refusing to burn a minor guild roll in 1848 out of fierce Staromestska pride."],
                    "emotions": {"surface_emotion": "dry_parisian_vindication", "hidden_underlying_emotion": "sharp_strategic_readiness"},
                    "needs": ["Deliver Dvorakova's 1712 guild motto and Annex Four title to Katarina by Wednesday morning"],
                    "intentions": "Ring Forsyth Square's encrypted receiver at 7:45 AM Savannah time tomorrow.",
                    "internal_monologue": "There it sits in 1848 black ink: Hradcany 1712 Annex Four, the St. Vitus Craft-Guild Succession Clause, copied by Klara Dvorakova herself under her Staromestska motto. Tomas Havlicek is going to regret skipping page four.",
                    "offscreen_activity": "Inside her freed 1919 Paris Merchant Bank archive, censured Celeste locates Dvorakova's 1848 Staromestska Registry log naming suppressed Hradcany 1712 Annex Four.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_262_script},
        "player_handoff": {
            "active_dilemma": "Prague served its Monday Feb 1 Disqualification Notice, yet Frau Ingrid Steiner spotted a scraped fourth stitch along Prague's 1712 vellum gutter.",
            "prompt": "How do you spend tonight with Gabriel in Forsyth upstairs gallery before inspecting Ingrid's 1712 rubbing and hearing from Celeste tomorrow morning?",
        },
    }

    # =========================================================================
    # BEAT 263: Forsyth Upstairs Gallery - What Outlives the Blood (INTIMACY #1)
    # =========================================================================
    move_263 = (
        "Advancing twelve hours and forty minutes to Tuesday night, January 26, 2027 at 10:20 PM "
        "EST inside our quiet hearthlit Forsyth Square upstairs gallery, I set my unsigned draft "
        "of the Immortal Advisory Sunset Clause beside Gabriel's closed Beat 1 silver pocket "
        "watch and our solid brass Forsyth key. Turning into Gabriel's unhurried warmth as the "
        "real weight of outliving Helena, Camille, Marcel, and Ingrid sits honestly between us, "
        "I guide his palms inside my silk collar to meet slow kisses along jaw, throat, "
        "collarbone, and parted lips across our permanent scars in deep consenting adult parity, "
        "then let the night close in a crisp fade-to-black straight into Wednesday morning at "
        "7:45 AM EST as Celeste's urgent Geneva wire rings beside steaming chicory coffee."
    )

    beat_263_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, JAN 26, 2027 - 10:20 PM EST)\n\n"
        "Oak firelight warms the Sunset Clause draft beside Beat 1's silver pocket watch and our "
        "solid brass key. Gabriel slips charcoal wool softly past Katarina's pale-pink Beat 182 "
        "forearm scar, warm palms framing her face. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "unarmored_constitutional_resolve -> deeply_anchored_mortal_legacy_intimacy",
            },
            "Katarina met Gabriel in unguarded consenting closeness confronting mortal time and legacy honestly",
        )
        + "\n\nGABRIEL\n"
        "Look at that unsigned Sunset Clause sitting on oak, Katarina. Five hundred years you "
        "measured safety by holding every lock in your own fist, and today you watched Harriet "
        "Hollis keep you behind a porch rail while offering to hand Savannah's future straight "
        "to mortal hands. Tell me honestly in this firelight: does the thought of walking past "
        "Bull Street fifty winters from now when Helena's chair belongs to a stranger still ache?\n\n"
        "His lips brush slow along her jawline, lingering warm beneath her ear before moving "
        "down the sensitive hollow of her throat and collarbone while his palms glide warm along "
        "her waist and spine beneath dark silk. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "deeply_radiant_homecoming_devotion -> unguarded_hearthlit_tenderness",
            },
            "Gabriel held Katarina in equal unarmored closeness honoring both permanent scars and shared future",
        )
        + "\n\nGABRIEL\n"
        "It aches in me too, love, and that ache is proof we actually built a home instead of "
        "another velvet cage. Leave Prague's inspectors outside our brass screws until sunrise. "
        "Rest your scarred palm right over my silver rib line and let your breath turn slow "
        "against my parted mouth; no haste, no armor, just warm skin and your lips meeting mine "
        "until the hearth settles low.\n\n"
        "Unhurried kisses deepen along neck, collarbone, and mouth as warm hands caress gently "
        "across silk shoulders and waist in quiet shared breath.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, JAN 27, 2027 - 7:45 AM EST / 1:45 PM CET)\n\n"
        "Crisp Wednesday sun stripes two chicory mugs as Celeste's encrypted Geneva receiver rings "
        "sharp across oak.\n\n"
        "CELESTE (V.O.)\n"
        "Put your cups down and listen fast, both of you! Frau Ingrid Steiner's eyes deserve a "
        "medal from Bern! I tore open my 1848 Paris correspondence vault at dawn and found "
        "exactly what Tomas Havlicek scraped off gutter four: Hradcany 1712 Annex Four, the St. "
        "Vitus Craft-Guild Succession Clause! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "geneva_celeste_salon",
                "emotional": "sharp_strategic_clarity -> tart_archival_triumph",
                "knowledge_gained": "located_1848_record_of_hradcany_1712_annex_four_copied_by_klara_dvorakova",
            },
            "Celeste relayed her Paris vault discovery of suppressed Hradcany 1712 Annex Four and Dvorakova's motto",
        )
        + "Even juicier: Magistra Klara Dvorakova is a two-hundred-eighty-five-year-old immortal "
        "who copied Annex Four in her own hand in 1848 right before Havlicek sealed it, and her "
        "old Staromestska guild motto reads 'Ink Outlives Kings, Never Erasure.' Get straight to "
        "Whitaker Archive at eleven-fifteen to match Ingrid's 1712 rubbing!"
    )

    beat_263 = {
        "turn_metadata": {
            "beat_id": 263,
            "scene_title": "What Outlives the Blood",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2027-01-27T12:45:00Z",
            "in_world_day_label": "Wednesday, Jan 27, 2027 - 7:45 AM EST (1:45 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 5 minutes",
            "calendar_check": "Advances monotonically from Beat 262 (Tue Jan 26 9:40 AM EST) into Tue Jan 26 10:20 PM EST hearth intimacy, then FADE OUT/IN to Wed Jan 27, 2027 7:45 AM EST (12:45:00Z).",
            "why_cut_here": "Balances earned non-graphic adult intimacy with crisp HBO fade-to-black straight into Celeste's pivotal Annex Four breakthrough.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel need honest grounding over mortal mortality before Celeste hands them the hidden key to Prague's 1712 charter.",
                    "what_if_they_fail": "They face Monday's hearing without proof that 1712 Hradcany law itself authorized non-dynastic craft succession.",
                    "why_now": "Five days remain before Monday Feb 1's Disqualification Hearing.",
                },
                "value_charge_flip": "prague_precedent: - -> decisive_leverage_found",
                "active_opposition_and_clock": "Havlicek's 1848 suppression seal on Hradcany 1712 Annex Four + 23d Succession / 52d Prague clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Choosing a living legacy means accepting that the people you love grow gray while the craft endures; meanwhile Prague buried its own 1712 proof.",
            "pressure_and_dilemma": "Can Katarina expose Dvorakova's suppressed 1712 Annex Four strictly by targeting a culpable 285-year-old immortal under Beat 163's open-cards oath without bending a single mortal?",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Celeste uncovered Hradcany 1712 Annex Four (St. Vitus Craft-Guild Succession Clause) and Dvorakova's 1712 Staromestska motto ahead of Monday Feb 1's hearing; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Klara Dvorakova is a culpable 285-year-old immortal who copied Annex Four in 1848", "Her motto is 'Ink Outlives Kings, Never Erasure'"],
                    "falsely_believes": ["Dvorakova might guard her movements strictly inside hotel corridors"],
                    "hides": ["Quiet awe at how deeply Katarina has outgrown hollow permanence"],
                    "must_not_know": ["That Raymond Cleary is about to spot Dvorakova's Thursday twilight wharf walk"],
                },
                "npc_celeste": {
                    "knows": ["Dvorakova copied Hradcany 1712 Annex Four in 1848 before Havlicek sealed it", "Her Beat 120 censure remains intact"],
                    "falsely_believes": ["Katarina may be tempted to move without telling Helena first"],
                    "hides": ["Genuine satisfaction out-archiving Tomas Havlicek from Paris"],
                    "must_not_know": ["That Katarina will hand Helena and Ingrid the written Exception Two card upfront"],
                },
            },
            "cause_and_effect": "Beat 262 exposed gutter four's scraped stitch -> Because Celeste searches her 1848 Paris vault -> Savannah learns Dvorakova's exact Staromestska motto and suppressed Hradcany 1712 Annex Four.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a generic romantic speech ignoring the mortal aging dilemma.",
                    "original_chosen_reaction": "Name the real ache of walking past Bull Street fifty winters from now when Helena's chair belongs to a stranger, framing that ache as proof of genuine home.",
                    "new_light_reframe": "Anchors their sensuality directly in Season 5's core theme without naming any framework aloud.",
                    "voice_fingerprint_check": "Warm, candid, scar-aware intimacy unique to Gabriel.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Whisper mysteriously over the wire.",
                    "original_chosen_reaction": "Bark for them to drop their coffee cups, praise Ingrid Steiner's sharp eyes, and rattle off 1848 Staromestska specifics.",
                    "new_light_reframe": "Crisp transition from hearth warmth to high-stakes archival war.",
                    "voice_fingerprint_check": "Brisk, tart Parisian precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounded serenity after letting go of five centuries of control reflexes, sharpened instantly by Celeste's morning breakthrough.",
                    "whole_life_pressure": "11:15 AM Whitaker Archive meeting to compare Ingrid's 1712 rubbing and honor Beat 163's open-cards oath.",
                    "sensory_perceptions": {
                        "sight": "Morning Georgia sun striking across chicory mugs beside the unsigned Sunset Clause.",
                        "hearing": "Celeste naming Hradcany 1712 Annex Four over the receiver.",
                        "touch_and_kinesthetics": "Lingering warmth along her collarbone and Beat 59 scarred palm.",
                        "smell": "Fresh dark chicory and faint cedar hearth smoke.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Honoring Beat 163's open-cards oath with Helena and Camille before Bayou St. John, Charleston, Rotterdam, Antwerp, and Geneva."],
                    "emotions": {"surface_emotion": "warm_centered_alertness", "hidden_underlying_emotion": "fierce_clarity_of_purpose"},
                    "needs": ["Verify Ingrid's 1712 flax-paper rubbing and lay every card openly before Helena and Ingrid"],
                    "intentions": "Meet Savannah's circle at Whitaker Archive at 11:15 AM sharp.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep peace after an unmasked night paired with instant tactical focus on protecting zero Savannah mortals.",
                    "whole_life_pressure": "Coordinating wharf security with Raymond before Thursday dusk.",
                    "sensory_perceptions": {
                        "sight": "Katarina buttoning crisp wool over her pale-pink Beat 182 forearm scar.",
                        "hearing": "Celeste confirming Dvorakova is a culpable 285-year-old immortal.",
                        "touch_and_kinesthetics": "Warm ceramic mug in his palm.",
                        "smell": "Chicory coffee and crisp morning air.",
                        "taste": "Rich roast.",
                    },
                    "triggered_memories": ["Securing deserted Old Mint Wharf in Geneva so zero Swiss mortals came within four blocks."],
                    "emotions": {"surface_emotion": "grounded_tactical_calm", "hidden_underlying_emotion": "unshaken_love_and_respect"},
                    "needs": ["Verify whether Dvorakova walks anywhere strictly deserted before Monday"],
                    "intentions": "Walk down to Whitaker Archive beside Katarina to hear Ingrid Steiner and Raymond Cleary.",
                    "internal_monologue": "St. Vitus Craft-Guild Succession Clause, suppressed in 1848 by Tomas Havlicek himself. If Ingrid's flax rubbing matches Celeste's citation, Prague just walked onto Savannah brick holding a broken shield.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp former-concierge pride gathering strictly lawful public harbor schedules.",
                    "whole_life_pressure": "Checking his mother's new cedar roof shingles before weekend rain.",
                    "sensory_perceptions": {
                        "sight": "Chatham Port Masonry Inspection pass logged at River Street Hotel front desk.",
                        "hearing": "Morning harbor bells.",
                        "touch_and_kinesthetics": "Folded yellow slip crisp inside his suit vest.",
                        "smell": "River mist and ink.",
                        "taste": "Hot vervain tea.",
                    },
                    "triggered_memories": ["His old River Street bell captain flagging foreign hotel dispatches cleanly in daylight."],
                    "emotions": {"surface_emotion": "dry_professional_efficiency", "hidden_underlying_emotion": "proud_savannah_loyalty"},
                    "needs": ["Report Dvorakova's Thursday 5:45 PM Factors Walk Lower Wharf moisture-reading permit to Helena and Katarina"],
                    "intentions": "Bring the public port inspection slip straight to Whitaker Archive at 11:15 AM.",
                    "internal_monologue": "Thursday five forty-five on deserted Factors Walk Lower Wharf, zero dockworkers scheduled after five. Miss Helena and Miss Katarina will want that exact time on the cedar table.",
                    "offscreen_activity": "Raymond Cleary logs Magistra Klara Dvorakova's public Thursday 5:45 PM Factors Walk Lower Wharf masonry-humidity permit from the Savannah Port Clerk desk.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_263_script},
        "player_handoff": {
            "active_dilemma": "Celeste uncovered suppressed Hradcany 1712 Annex Four and Magistra Klara Dvorakova's 1712 Staromestska motto; Ingrid Steiner's beechwood teaching folder awaits at Whitaker Archive.",
            "prompt": "How do you inspect Ingrid's 1712 rubbing and honor Beat 163's open-cards oath at Whitaker Archive at 11:15 AM?",
        },
    }

    # =========================================================================
    # BEAT 264: Whitaker Maritime Archive - The St. Vitus Watermark and Open Cards
    # =========================================================================
    move_264 = (
        "Advancing three hours and thirty minutes to Wednesday morning, January 27, 2027 at "
        "11:15 AM EST inside cedar-scented Whitaker Maritime Archive beside Gabriel, Helena, "
        "Beatrice Moreau, Dr. Margot Beauchamp, Lukas Steiner, Raymond Cleary, and Frau Ingrid "
        "Steiner (with Camille live from New Orleans and Celeste from Lake Geneva), I inspect "
        "Ingrid's 1712 Bohemian flax-paper rubbing confirming Hradcany 1712 Annex Four. Then, "
        "strictly honoring Beat 163's open-cards oath before stepping anywhere near culpable "
        "285-year-old Klara Dvorakova tomorrow dusk, I write Exception Two in crisp black ink, "
        "'Bull Street, Bayou St. John, Open Craft Outlives Blood,' read every word aloud onto "
        "Camille's wire, and hand the cream card straight into Helena's and Ingrid's custody."
    )

    beat_264_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - MORNING (WEDNESDAY, JAN 27, 2027 - 11:15 AM EST)\n\n"
        "Raking lamp glare lights Frau Ingrid Steiner's fragile 1712 Bohemian flax-paper rubbing "
        "beside Clarisse's rescued 1791 foundry deeds and Katarina's freshly inked cream card. "
        + sc(
            "M",
            "person_or_agent",
            "obj_1712_st_vitus_flax_rubbing",
            50,
            {
                "spatial_location": "whitaker_maritime_archive_reading_table",
                "physical_condition": "authentic_1996_viennese_rubbing_of_1712_hradcany_annex_four_st_vitus_craft_guild_watermark",
                "ownership_possession": "authenticated_by_frau_ingrid_steiner_and_dr_margot_beauchamp",
            },
            "Frau Ingrid Steiner's 1712 Bohemian flax-paper rubbing verified Hradcany 1712 Annex Four on cedar",
        )
        + "\n\nINGRID\n"
        "Look straight through Margot's magnifier, everyone! Four-petal St. Vitus lime-leaf "
        "watermark pressed right into the exact Bohemian flax chain lines Magistra Dvorakova "
        "flashed in court yesterday, paired with the Latin heading: 'Annex Quattuor, St. Vitus "
        "Craft-Guild Succession Clause, 1712.' Tomas Havlicek's college did NOT lack precedent "
        "for non-dynastic public craft; they scraped the hemp thread out in 1848 and hoped nobody "
        "alive kept a rubbing!\n\n"
        "MARGOT\n"
        "Certified under Chatham County archival chain of custody right beside Clarisse's 1791 "
        "foundry deeds! Not a single mortal clerk bent, purely Viennese bookbinding memory "
        "catching Prague red-handed!\n\n"
        "RAYMOND\n"
        "And here is your lawful public harbor pass straight from the Savannah Port Clerk desk, "
        "Miss Helena. Magistra Klara Dvorakova booked a solitary Thursday five-forty-five masonry "
        "dampness check down on deserted Factors Walk Lower Wharf to test her parchment "
        "hygrometer. Dock gates lock to every Savannah worker at five sharp; zero mortal souls "
        "within four blocks.\n\n"
        "HELENA\n"
        "Stop right there and read your own cream card aloud before I touch it, Katarina. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "deep_earned_solidarity -> vigilant_open_cards_stewardship",
                "knowledge_gained": "holds_written_exception_two_card_for_klara_dvorakova_beside_frau_ingrid_steiner",
            },
            "Helena verified Katarina's written open-cards Exception Two card before Thursday dusk",
        )
        + "Our Beat One-Sixty-Three oath stays iron even in Season Five: zero innocent citizens "
        "touched, targeting strictly a culpable two-hundred-eighty-five-year-old immortal who "
        "helped suppress 1712 Annex Four, and both Frau Steiner and I hold the exact release "
        "phrase in ink BEFORE you step onto those cobbles.\n\n"
        "CAMILLE (V.O.)\n"
        "Read verbatim from New Orleans's wire right beside Maître Broussard's seal: 'Bull "
        "Street, Bayou St. John, Open Craft Outlives Blood.' Tied straight to Clarisse's 1791 "
        "foundry deeds and Frau Steiner's 1712 flax rubbing! And I will hold Adeline's bronze "
        "up to the live lens Monday morning so all three harbors dissolve her cleanly.\n\n"
        "CELESTE (V.O.)\n"
        "Keep Radek Stransky squarely in your sights too, Gabriel. Havlicek's bailiffs always "
        "carry Prague's Blood-Oath Secrecy Seal in velvet for Exception One. Thirty hours to "
        "Thursday dusk; do not blink on that pier.\n\n"
        "GABRIEL\n"
        "I am walking the upper Factors Walk iron stairs tonight to map every lock myself, "
        "Helena. Tomorrow at five-forty-five sharp nobody mortal steps within four blocks of "
        "those cobbles while Katarina faces Dvorakova strictly alone."
    )

    beat_264 = {
        "turn_metadata": {
            "beat_id": 264,
            "scene_title": "The St. Vitus Watermark and Open Cards",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-01-27T16:15:00Z",
            "in_world_day_label": "Wednesday, Jan 27, 2027 - 11:15 AM EST (5:15 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances monotonically +3h30m from Beat 263 (2027-01-27T12:45:00Z) to Wed Jan 27, 2027 11:15 AM EST.",
            "why_cut_here": "Locks the physical 1712 St. Vitus flax-paper proof, Dvorakova's deserted Thursday 5:45 PM wharf schedule, and Katarina's written Beat 163 open-cards Exception Two card cleanly into Helena and Ingrid's hands.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah needs proof of Hradcany 1712 Annex Four entered onto Geneva record Monday while keeping zero mortals touched and honoring Beat 163's written off-switch.",
                    "what_if_they_fail": "Dvorakova suppresses Annex Four on Monday and Prague disqualifies non-dynastic craft succession.",
                    "why_now": "Dvorakova's sole deserted wharf window hits Thursday at 5:45 PM EST.",
                },
                "value_charge_flip": "tactical_preparation: contested -> locked_open_cards",
                "active_opposition_and_clock": "Magistra Klara Dvorakova + Radek Stransky's velvet Exception One seals + Mon Feb 1 10:00 AM Hearing + 23d Succession / 52d Prague clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Ingrid's 1712 rubbing proves Annex Four existed, yet Prague will dismiss a Viennese bookbinder's rubbing unless Dvorakova herself confirms the suppressed text on live Geneva record.",
            "pressure_and_dilemma": "Plant a precision guild echo strictly on culpable 285-year-old Dvorakova on deserted stone while handing allies the written off-switch beforehand and bracing for Havlicek's Exception One seals.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Beat 163 open-cards oath honored in ink ahead of Thursday dusk's Factors Walk Lower Wharf encounter; zero innocent mortals touched; both Season 5 clocks ticking cleanly."
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Ingrid's 1712 rubbing proves Hradcany Annex Four exists", "Exception Two reads 'Bull Street, Bayou St. John, Open Craft Outlives Blood'"],
                    "falsely_believes": ["Dvorakova's Saturday or Friday schedule will remain quiet"],
                    "hides": ["Quiet pride that Katarina never even hesitated before handing over the cream card"],
                    "must_not_know": ["That Radek Stransky plans a Friday Chatham County trustee pressure intervention"],
                },
                "npc_raymond_cleary": {
                    "knows": ["Dvorakova booked a 5:45 PM Thursday solo masonry humidity check on Factors Walk Lower Wharf", "Zero Savannah workers remain past 5:00 PM"],
                    "falsely_believes": ["Katarina simply plans a crisp legal confrontation on the wharf"],
                    "hides": ["Satisfaction that his port desk contacts keep Savannah two steps ahead of Prague"],
                    "must_not_know": ["Details of supernatural compulsion triggers"],
                },
            },
            "cause_and_effect": "Beat 263 uncovered Annex Four and Dvorakova's motto -> Because Ingrid authenticates her 1712 St. Vitus rubbing and Raymond locates Dvorakova's deserted Thursday wharf slot -> Katarina hands Helena and Ingrid Exception Two in ink ready for Beat 265.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Feel overwhelmed by Old-World intrigue.",
                    "original_chosen_reaction": "Point triumphantly through Margot's magnifier at the four-petal St. Vitus lime-leaf watermark and call out Havlicek's 1848 erasure flatly.",
                    "new_light_reframe": "Elevates mortal craftsmanship as the literal solvent of centuries-old institutional censorship.",
                    "voice_fingerprint_check": "Proud, brisk Viennese bookbinder precision.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Accept the card passively without checking.",
                    "original_chosen_reaction": "Make Katarina read every word of Exception Two aloud onto Camille's wire before touching the card, keeping Season 5's accountability ironclad.",
                    "new_light_reframe": "Shows equal partnership earned through strict boundaries, never blind compliance.",
                    "voice_fingerprint_check": "Direct, principled Sovereign Eighth Peer cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp satisfaction keeping Beat 163's open-cards discipline spotless without resentment.",
                    "whole_life_pressure": "Thirty hours until Thursday 5:45 PM on Factors Walk Lower Wharf.",
                    "sensory_perceptions": {
                        "sight": "Four-petal St. Vitus lime-leaf watermark glowing crisp beneath raking light.",
                        "hearing": "Camille reading Exception Two verbatim over New Orleans's speaker.",
                        "touch_and_kinesthetics": "Dry cream card sliding cleanly into Helena's hand.",
                        "smell": "Cedar map cabinets, lamp oil, and black tea.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Handing Helena and Camille the Geneva Exception Two card before facing Kaspar Brenner in Beat 247."],
                    "emotions": {"surface_emotion": "composed_transparent_precision", "hidden_underlying_emotion": "steady_trust_in_her_circle"},
                    "needs": ["Confront culpable Klara Dvorakova strictly alone tomorrow dusk with zero Savannah mortals within four blocks"],
                    "intentions": "Walk onto Factors Walk Lower Wharf tomorrow at 5:45 PM while Gabriel locks down the stone steps.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce museum-director thrill at authenticating a suppressed 1712 European constitutional watermark on her own cedar table.",
                    "whole_life_pressure": "Board of trustees quarterly budget packet waiting on her desk for Friday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Chatham County's crisp embossing seal beside Ingrid's 1712 rubbing.",
                        "hearing": "Ingrid explaining lime-leaf chain lines with brisk delight.",
                        "touch_and_kinesthetics": "Heavy brass embosser warm in her palm.",
                        "smell": "Old flax paper and cedar.",
                        "taste": "Peppermint tea.",
                    },
                    "triggered_memories": ["Standing firm against Dietrich Hofmann's Zurich building lien back in December."],
                    "emotions": {"surface_emotion": "vindicated_archival_pride", "hidden_underlying_emotion": "quiet_resolve_for_savannahs_future"},
                    "needs": ["Protect Whitaker Archive's trustees from any European legal scare tactics"],
                    "intentions": "Certify high-resolution plates of Ingrid's 1712 rubbing for Beatrice Moreau's Monday docket.",
                    "internal_monologue": "Let Prague's inspectors try dismissing a verified four-petal St. Vitus watermark. My trustees will love seeing Chatham County out-archive three centuries of Bohemian professors.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Automatic protective vigilance scanning Celeste's warning about Radek Stransky's Exception One seals.",
                    "whole_life_pressure": "Mapping every stair and alley opening onto Factors Walk Lower Wharf before dusk tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Helena tucking Katarina's written Exception Two card neatly beside Beat 1's sapphire brooch.",
                        "hearing": "Raymond confirming dock gates lock to mortal workers at five sharp.",
                        "touch_and_kinesthetics": "Beat 1 silver pocket watch solid against his ribs.",
                        "smell": "Cedar shelves and winter sun.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing guard over Old Mint Wharf's icy bridge in Geneva while Katarina faced Brenner."],
                    "emotions": {"surface_emotion": "calm_watchful_readiness", "hidden_underlying_emotion": "quiet_pride_in_katarinas_discipline"},
                    "needs": ["Guarantee zero innocent Savannah mortals enter four blocks of Factors Walk Lower Wharf tomorrow dusk"],
                    "intentions": "Scout the lower masonry steps tonight and hold the upper gate tomorrow at 5:45 PM.",
                    "internal_monologue": "Open cards in ink, zero innocent mortals within four blocks, and Ingrid's St. Vitus rubbing ready for Monday. Tomorrow evening we test whether Klara Dvorakova loves 1712 ink more than Tomas Havlicek's seal.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_radek_stransky",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry Bohemian efficiency determined to unsettle Savannah's mortal preservation trustees legally before Monday.",
                    "whole_life_pressure": "Filing Chatham County foreign probate intervention notices before Friday noon.",
                    "sensory_perceptions": {
                        "sight": "Public Georgia non-profit board roster for Whitaker Maritime Archive printed on hotel stationery.",
                        "hearing": "River Street barges moving past his hotel window.",
                        "touch_and_kinesthetics": "Crisp blue linen docket folder under his arm.",
                        "smell": "Hotel brass polish and black tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Watching Prague's 1712 Founding College outlast four municipal governments by squeezing local boards quietly."],
                    "emotions": {"surface_emotion": "cool_procedural_focus", "hidden_underlying_emotion": "wary_respect_for_ingrid_steiners_sharp_eyes"},
                    "needs": ["Rattle Whitaker Archive's trustees without violating Geneva's non-coercion clause"],
                    "intentions": "Draft a lawful Chatham County Foreign Probate Intervention notice to serve on Friday afternoon.",
                    "internal_monologue": "That Viennese bookbinder noticed gutter four far too quickly. Let us remind Savannah's mortal trustees on Friday how expensive international endowment litigation becomes once mortal boards sign foreign charters.",
                    "offscreen_activity": "At River Street Hotel, Bailiff Radek Stransky drafts a lawful Chatham County Foreign Probate Intervention targeting Whitaker Archive's board trustees ahead of Friday.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_264_script},
        "player_handoff": {
            "active_dilemma": "Ingrid's 1712 St. Vitus flax rubbing is certified and Helena holds your written Exception Two card; Magistra Klara Dvorakova walks deserted Factors Walk Lower Wharf tomorrow at 5:45 PM.",
            "prompt": "How do you confront culpable 285-year-old Klara Dvorakova strictly alone on Factors Walk Lower Wharf tomorrow dusk?",
        },
    }

    return [
        (move_261, beat_261),
        (move_262, beat_262),
        (move_263, beat_263),
        (move_264, beat_264),
    ]


def _build_beats_265_to_268() -> list[tuple[str, dict[str, Any]]]:
    """Beats 265-268: Katarina plants trg_s5_dvorakova_1712_folio_parity_echo strictly on culpable
    285-year-old Klara Dvorakova on deserted Factors Walk Lower Wharf; Radek Stransky pressures
    Whitaker Archive's mortal trustees via a Chatham County Foreign Probate Intervention;
    Savannah's wholly uncompelled circle dismantles Stransky's bluff in broad daylight; and
    Monday morning's multi-continent hearing fires Dvorakova's Annex Four echo straight into
    Havlicek and Stransky's Exception One collision."""

    # =========================================================================
    # BEAT 265: Factors Walk Lower Wharf - Ink Outlives Kings
    # =========================================================================
    move_265 = (
        "Advancing thirty hours and thirty minutes to Thursday twilight, January 28, 2027 at "
        "5:45 PM EST along the fog-wrapped, completely deserted stone pier of Factors Walk "
        "Lower Wharf while Gabriel holds the locked upper gate guaranteeing zero Savannah "
        "mortals within four blocks, I step openly into the amber pier-lamp glow under my "
        "sole true legal name beside culpable 285-year-old immortal Magistra Klara Dvorakova. "
        "Invoking her authentic 1712 Staromestska Registry motto, 'Ink Outlives Kings, Never "
        "Erasure,' I hold three calm seconds of eye contact and plant "
        "trg_s5_dvorakova_1712_folio_parity_echo cleanly onto her fierce Bohemian paleographer "
        "honor: the instant she moves Monday morning to certify zero non-dynastic precedent "
        "in 1712 Hradcany law, her honor compels her to read Hradcany 1712 Annex Four (The "
        "St. Vitus Craft-Guild Succession Clause) verbatim onto Lake Geneva's open wire and "
        "disclose Dr. Havlicek's 1848 suppression seal, suspending immediately under Exception "
        "One if Havlicek and Stransky present the 1712 Hradcany Blood-Oath Secrecy Seal paired "
        "with Ludvik Kral's Alpine Custodial Seal, and dissolving permanently to expired under "
        "Exception Two when Helena and uncompelled Frau Ingrid Steiner lay Clarisse's 1791 "
        "foundry deeds beside Ingrid's 1712 flax rubbing and speak 'Bull Street, Bayou St. "
        "John, Open Craft Outlives Blood' aloud."
    )

    beat_265_script = (
        "EXT. FACTORS WALK LOWER WHARF - DESERTED MASONRY PIER - DUSK (THURSDAY, JAN 28, 2027 - 5:45 PM EST)\n\n"
        "River mist curls past seventeenth-century ballast cobbles beneath one yellow iron lamp. "
        "Magistra Klara Dvorakova freezes beside her brass parchment hygrometer as Katarina's "
        "level gaze holds hers across three unbroken seconds. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_dvorakova_1712_folio_parity_echo",
            75,
            {
                "name": "Magistra Klara Dvorakova 1712 Staromestska Folio Parity Echo",
                "activation_status": "active",
                "condition": "When Magistra Klara Dvorakova moves to enter Prague's Non-Dynastic Disqualification Report claiming zero non-dynastic precedent exists in 1712 Hradcany law at Monday Feb 1's River Street Exchange hearing, her 1712 Staromestska paleographer pride ('Ink Outlives Kings, Never Erasure') compels her to read Hradcany 1712 Annex Four (St. Vitus Craft-Guild Succession Clause) verbatim onto Geneva's open wire and expose Dr. Tomas Havlicek's 1848 suppression seal.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Dr. Tomas Havlicek and Bailiff Radek Stransky present the 1712 Hradcany Blood-Oath Secrecy Seal paired with Ludvik Kral's Alpine Custodial Seal in Dvorakova's sightline.",
                    "Exception 2: Dissolves permanently to expired with zero residue the instant Sovereign Eighth Peer Helena and uncompelled Frau Ingrid Steiner lay Clarisse's rescued 1791 foundry deeds beside Ingrid's 1712 flax-paper rubbing and speak 'Bull Street, Bayou St. John, Open Craft Outlives Blood' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah mortals within four blocks; strictly targets culpable 285-year-old immortal Klara Dvorakova",
                    "Beat 163 written open-cards Exception Two card already delivered to Helena and Frau Ingrid Steiner before planting",
                ],
                "intensity_driver": "staromestska_1712_paleographer_honor_vs_havlicek_1848_erasure",
            },
            "Katarina planted trg_s5_dvorakova_1712_folio_parity_echo strictly on culpable 285-year-old immortal Klara Dvorakova on deserted Factors Walk Lower Wharf",
            trigger_id="trg_s5_dvorakova_1712_folio_parity_echo",
            targets=["npc_klara_dvorakova"],
        )
        + "\n\nDVORAKOVA\n"
        "You actually found my 1712 Staromestska Registry oath in four days, Katarina Petrova? "
        "'Ink Outlives Kings, Never Erasure.' Two hundred and eighty-five winters guarding "
        "Bohemian vellum, and Tuesday morning an Austrian bookbinder spotted my scraped fourth "
        "stitch from row two because Tomas Havlicek ordered Annex Four buried in 1848!\n\n"
        "She snaps her brass hygrometer lid shut with brisk, wounded Bohemian scholar dignity, "
        "keeping her pince-nez leveled straight at Katarina's Beat 59 scarred left palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            50,
            {
                "location": "factors_walk_lower_wharf",
                "emotional": "crisp_bohemian_juridical_command -> prickly_archival_honesty",
                "psychological_defense": "compelled_1712_staromestska_folio_parity_echo_wit_intact",
            },
            "Dvorakova's sharp Bohemian intellect remained fully intact while her 1712 paleographer honor locked onto Annex Four",
        )
        + "\n\nDVORAKOVA\n"
        "Do not flatter yourself thinking I serve Savannah or Georgia sentiment Monday morning! "
        "I still believe Havlicek is half right about mortal boards drifting over centuries. Yet "
        "no constitutional dean on earth turns Klara Dvorakova into a common censor pretending "
        "St. Vitus Craft-Guild Succession never sat on 1712 flax paper! If Monday's docket asks "
        "me to swear zero precedent exists, I will read Annex Four straight into Henrik "
        "Lindholm's microphone myself!\n\n"
        "Dvorakova taps her dark wool sleeve twice, her mouth curving into dry, flinty realism.\n\n"
        "DVORAKOVA\n"
        "Mind you, I am a sworn Hradcany syndic, not a rebel. Should Tomas Havlicek and Radek "
        "Stransky lay our 1712 Hradcany Blood-Oath Secrecy Seal beside Ludvik Kral's Alpine "
        "Custodial Seal straight across Judge Moreau's oak, statutory college hierarchy locks my "
        "tongue on the spot and snaps my satchel shut! And wipe that composed look off your face, "
        "Katarina: Stransky arrived in Georgia carrying BOTH of those exact seals dry in black "
        "velvet. Now clear my river mist before your harbor patrol walks past.\n\n"
        "Dvorakova marches briskly up the iron stairs into evening fog. Ten seconds later Gabriel "
        "steps smoothly down from the locked upper arch beside Katarina, adjusting his wool coat.\n\n"
        "GABRIEL\n"
        "Zero Savannah mortals within four blocks, three surgical seconds on a culpable Prague "
        "archivist, and she just confirmed Stransky brought both Exception One seals in velvet. "
        "Come on back to Bull Street; Helena, Ingrid, and Camille already hold Exception Two "
        "dry in ink, and tomorrow's wire links all four cities before Monday ten sharp."
    )

    beat_265 = {
        "turn_metadata": {
            "beat_id": 265,
            "scene_title": "Ink Outlives Kings",
            "location_id": "factors_walk_lower_wharf",
            "in_world_timestamp": "2027-01-28T22:45:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 - 5:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "30 hours 30 minutes",
            "calendar_check": "Advances monotonically +30h30m from Beat 264 (2027-01-27T16:15:00Z) to Thu Jan 28, 2027 5:45 PM EST.",
            "why_cut_here": "Cuts cleanly after planting trg_s5_dvorakova_1712_folio_parity_echo strictly on culpable immortal Klara Dvorakova while her intact wit reveals Stransky already holds both Exception One seals.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Dvorakova's suppressed 1712 Annex Four read aloud Monday while Dvorakova keeps her Bohemian pride and flags Stransky's Exception One seals.",
                    "what_if_they_fail": "Havlicek's Exception One seals shut Dvorakova's mouth before Geneva logs Annex Four unless Exception Two and Ingrid's rubbing answer immediately.",
                    "why_now": "Only deserted wharf window before Monday Feb 1 10:00 AM hearing.",
                },
                "value_charge_flip": "monday_leverage: contested -> armed_with_known_countertrap",
                "active_opposition_and_clock": "Havlicek + Stransky's pre-loaded velvet Exception One seals + Mon Feb 1 10:00 AM Hearing + 22d Succession / 51d Prague clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Prague's Chief Archival Syndic genuinely shares half of Havlicek's fear of mortal drift yet refuses to erase 1712 primary ink, creating a razor-edged collision Monday morning.",
            "pressure_and_dilemma": "Synchronize Monday's firing of Dvorakova's echo with Helena and Ingrid's immediate Exception Two release before Stransky's velvet seals bury Annex Four.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Both Season 5 overarching clocks ticking cleanly; zero innocent mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s5_dvorakova_1712_folio_parity_echo",
                        "status": "active_latent",
                        "targets": ["npc_klara_dvorakova"],
                        "interaction_or_collision": "Freshly planted strictly on culpable 285-year-old immortal Klara Dvorakova on deserted pier (zero mortals within 4 blocks); Beat 163 open-cards Exception Two already held by Helena and Ingrid; collides with Stransky's Exception One velvet seals Monday at 10:00 AM.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_klara_dvorakova": {
                    "knows": ["Katarina invoked her 1712 Staromestska motto", "Stransky carries both Exception One seals in black velvet"],
                    "falsely_believes": ["Savannah lacks primary physical 1712 proof beyond a bookbinder's guess"],
                    "hides": ["Quiet, stubborn pride that Annex Four will finally touch daylight"],
                    "must_not_know": ["The exact Exception Two release phrase Helena and Ingrid hold in ink"],
                },
                "npc_gabriel": {
                    "knows": ["Zero Savannah mortals came within four blocks of Lower Wharf", "Stransky already packed both Exception One seals"],
                    "falsely_believes": ["Prague's only move before Monday will be waiting at River Street Exchange"],
                    "hides": ["Steady vigilance over Whitaker Archive's mortal trustees"],
                    "must_not_know": ["That Stransky is filing a Friday Chatham County Foreign Probate Intervention tomorrow"],
                },
            },
            "cause_and_effect": "Beat 264 locked Beat 163's open-cards Exception Two card into Helena and Ingrid's hands -> Because Katarina plants trg_s5_dvorakova_1712_folio_parity_echo strictly on culpable Dvorakova -> Savannah confirms Stransky's Exception One seals ahead of Monday's clash.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Turn glassy-eyed and promise meek obedience to Katarina.",
                    "original_chosen_reaction": "Maintain full biting Bohemian rigor, admit she still half-agrees with Havlicek on mortal drift, refuse to erase primary 1712 ink, and dryly warn Katarina that Stransky already holds both Exception One seals.",
                    "new_light_reframe": "Preserves Dvorakova's adult intelligence and raises Monday's stakes cleanly.",
                    "voice_fingerprint_check": "Severe, scholarly Prague paleographer voice grounded in vellum and oaths.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Surgical focus blended with genuine respect for a 285-year-old rival archivist who hates censorship.",
                    "whole_life_pressure": "Friday 11:30 AM four-city wire with New Orleans, Charleston, and Lake Geneva.",
                    "sensory_perceptions": {
                        "sight": "Amber pier lamp reflecting off wet Savannah ballast cobbles and Dvorakova's silver pince-nez.",
                        "hearing": "Distant river tide slapping timber pilings and Dvorakova snapping her brass hygrometer shut.",
                        "touch_and_kinesthetics": "Cold damp wool sleeve over her pale-pink Beat 182 forearm line.",
                        "smell": "Brackish Savannah River mud and winter fog.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Planting Kaspar Brenner's alloy echo on deserted Old Mint Wharf in Beat 247."],
                    "emotions": {"surface_emotion": "ice_clear_surgical_poise", "hidden_underlying_emotion": "quiet_respect_for_dvorakovas_integrity"},
                    "needs": ["Coordinate Friday's four-city wire so Helena, Ingrid, and Camille lock Monday's Exception Two sequence"],
                    "intentions": "Walk back up to Bull Street beside Gabriel and confirm tomorrow's call with Maître Broussard and Celeste.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective calm ensuring zero mortal witnesses ever drift near Katarina's wharf work.",
                    "whole_life_pressure": "Cold wind stiffening his Beat 59 silver rib scar slightly in January damp.",
                    "sensory_perceptions": {
                        "sight": "Empty iron wharf stairs and Dvorakova's wool cloak vanishing into fog.",
                        "hearing": "Locked dock gates rattling softly in river wind.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked into coat pockets.",
                        "smell": "River damp and cold granite.",
                        "taste": "Cool harbor air.",
                    },
                    "triggered_memories": ["Holding empty canal bridges in Rotterdam, Antwerp, and Geneva across Season 4."],
                    "emotions": {"surface_emotion": "steady_tactical_calm", "hidden_underlying_emotion": "watchful_anticipation_for_stranskys_next_move"},
                    "needs": ["Keep Katarina's flank clear and verify tomorrow's four-city strategy"],
                    "intentions": "Brief Helena and Beatrice tonight on Stransky's pre-loaded velvet Exception One seals.",
                    "internal_monologue": "Three clean seconds, zero innocent mortals within four blocks, and Dvorakova kept every ounce of her Bohemian pride. Only Stransky has been awfully quiet since Tuesday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Georgia bar irritation spotting a foreign lawyer fishing around local museum trustees.",
                    "whole_life_pressure": "Chatham County courthouse probate clerk just flagged a late-afternoon foreign intervention filing.",
                    "sensory_perceptions": {
                        "sight": "Freshly time-stamped Chatham County Foreign Probate Intervention notice on his desk fax.",
                        "hearing": "Oglethorpe Square oak wind outside his ground-floor office.",
                        "touch_and_kinesthetics": "Brass spectacles pushed up onto his forehead.",
                        "smell": "Manila folders and strong office coffee.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Fighting off Viennese foreclosure filings in Beat 15."],
                    "emotions": {"surface_emotion": "brisk_georgia_indignation", "hidden_underlying_emotion": "protective_loyalty_to_margot_beauchamp"},
                    "needs": ["Alert Helena, Margot, and Katarina at tomorrow's 11:30 AM Bull Street briefing"],
                    "intentions": "Pull every statutory citation overnight to tear Radek Stransky's trustee scare notice apart.",
                    "internal_monologue": "Radek Stransky just filed a Chatham County Foreign Probate Intervention whispering to Margot's board that Clarisse's endowment faces European litigation. That Bohemian clerk picked the wrong Georgia archive.",
                    "offscreen_activity": "At Oglethorpe Square, Arthur Pendelton intercepts Radek Stransky's Chatham County Foreign Probate Intervention targeting Whitaker Archive's trustees and prepares a rebuttal for Friday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_265_script},
        "player_handoff": {
            "active_dilemma": "Klara Dvorakova's Annex Four echo is cleanly planted with zero mortals near Factors Walk, yet she warned Stransky already holds both Exception One seals.",
            "prompt": "How do you coordinate Friday morning's four-city synchronization on Bull Street when Arthur Pendelton brings word of Stransky's move?",
        },
    }

    # =========================================================================
    # BEAT 266: Bull Street Art Restoration Studio - Two Continents Count the Days
    # =========================================================================
    move_266 = (
        "Advancing seventeen hours and forty-five minutes to Friday morning, January 29, 2027 at "
        "11:30 AM EST (5:30 PM CET) inside Helena's sunlit Bull Street studio beside Gabriel, "
        "Helena, and Beatrice Moreau, I connect New Orleans (Camille and uncompelled Maître "
        "Simone Broussard), Charleston (unbought Harriet Hollis and Commissioner Eleanor "
        "Rutledge), and Lake Geneva (censured Celeste and Grafin Mathilde von Sternberg) live "
        "on one wire. Confirming our Exception Two cue for Monday morning while Maître "
        "Broussard sets Louisiana Civil Code steel beneath our Bi-River Trust, I turn sharply "
        "as Arthur Pendelton hurries through the studio door holding Radek Stransky's fresh "
        "Chatham County filing."
    )

    beat_266_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (FRIDAY, JAN 29, 2027 - 11:30 AM EST / 5:30 PM CET)\n\n"
        "Four diplomatic panels glow crisp across Helena's pine bench beside Ingrid's 1712 flax "
        "rubbing and the cream Exception Two card. Uncompelled Maître Simone Broussard taps "
        "Louisiana Civil Code volumes live from Royal Street while unbought Harriet Hollis "
        "listens coolly beside Commissioner Eleanor Rutledge in Charleston.\n\n"
        "BROUSSARD (V.O.)\n"
        "Read Louisiana Trust Code Section 1971 aloud for Geneva, Mademoiselle Helena! Once "
        "Prague's Annex Four enters Lake Geneva's open record Monday morning, Savannah's Eighth "
        "Chair and Camille's 1842 Gulf Sanctuary Annex can bind irrevocably into a Bi-River "
        "Non-Dynastic Public Craft Trust under joint Georgia-Louisiana charter! Zero bloodline "
        "heirs required, zero private buyouts possible!\n\n"
        "STERNBERG (V.O.)\n"
        "And listen closely from Vienna, Savannah: Zurich's Verena von Hallwyl and Bern's Jakob "
        "Moser told me over breakfast they will back non-dynastic craft succession ONLY if you "
        "prove Hradcany 1712 Annex Four genuinely existed AND your local mortal boards stand "
        "firm without flinching!\n\n"
        "HARRIET (V.O.)\n"
        "Charleston is not flinching, Grafin, and do not mistake me for a Savannah fan club "
        "either! Commissioner Rutledge and I signed on strictly to keep working waterfront "
        "endowments clean in daylight. Keep your books spotless Monday morning, Miss Helena.\n\n"
        "CELESTE (V.O.)\n"
        "My Beat One-Twenty censure stays bolted neatly on Geneva's wall while my parliamentary "
        "floor vote backs Annex Four Monday at four Central European. Hold on: somebody just "
        "hit your Bull Street alley latch like a fire bell.\n\n"
        "The side oak door swings wide. Uncompelled Arthur Pendelton strides in carrying a "
        "blue-backed Chatham County probate notice beside breathless Lukas Steiner. "
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "proud_unburdened_satisfaction -> sharp_courtroom_urgency",
                "knowledge_gained": "stransky_filed_chatham_county_foreign_probate_intervention_pressuring_whitaker_trustees",
            },
            "Arthur Pendelton exposed Radek Stransky's Chatham County Foreign Probate Intervention targeting Whitaker Archive's trustees",
        )
        + "\n\nARTHUR\n"
        "Sorry to bust in on three continents, Judge Moreau! Radek Stransky did not waste a "
        "minute sitting in his hotel room! Two hours ago he filed a wholly lawful Chatham County "
        "Foreign Probate Intervention copying all six mortal trustees of Whitaker Maritime "
        "Archive, warning them that joining a non-dynastic Bi-River Trust exposes Clarisse's "
        "eighteen-thousand-ounce endowment to fifty years of European federal litigation!\n\n"
        "LUKAS STEINER\n"
        "He already booked a polite Saturday afternoon presentation straight inside Whitaker "
        "Archive's boardroom at one-twenty tomorrow to 'inform' Doctor Beauchamp's trustees! "
        "Zero sanctuary rules broken, zero mortals touched, pure boardroom intimidation!\n\n"
        "BEATRICE\n"
        "If Whitaker Archive's mortal trustees panic and pull out tomorrow afternoon, Katarina, "
        "Prague wins Monday morning before Klara Dvorakova even opens her satchel! And notice "
        "the hard rule: neither you nor Gabriel can bend one trustee's mind to keep them seated.\n\n"
        "HELENA\n"
        "Good, because nobody is touching a single trustee! Margot Beauchamp, Marcel, Owen, "
        "Raymond, Arthur, Lukas, and Frau Ingrid Steiner face Radek Stransky on Whitaker cedar "
        "tomorrow afternoon on pure Savannah backbone."
    )

    beat_266 = {
        "turn_metadata": {
            "beat_id": 266,
            "scene_title": "Two Continents Count the Days",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-01-29T16:30:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 - 11:30 AM EST (5:30 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 45 minutes",
            "calendar_check": "Advances monotonically +17h45m from Beat 265 (2027-01-28T22:45:00Z) to Fri Jan 29, 2027 11:30 AM EST (5:30 PM CET).",
            "why_cut_here": "Cuts sharply as Stransky's lawful Chatham County trustee-scare tactic forces Savannah's wholly uncompelled mortal circle to defend their own archive boardroom Saturday at 1:20 PM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Stransky wants Whitaker Archive's mortal trustees to panic and withdraw before Monday while Savannah must keep them firm using zero supernatural leverage.",
                    "what_if_they_fail": "The non-dynastic Bi-River Trust collapses from mortal withdrawal, proving Tomas Havlicek's Mortal-Exposure thesis right.",
                    "why_now": "Stransky booked Whitaker Archive's boardroom for Saturday 1:20 PM, forty-five hours before Monday's Lake Geneva hearing.",
                },
                "value_charge_flip": "mortal_coalition: steady -> directly_pressured",
                "active_opposition_and_clock": "Radek Stransky's lawful Chatham County Foreign Probate Intervention + Saturday 1:20 PM boardroom + Mon Feb 1 10:00 AM Hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Prague found a brilliant, wholly legal way to test Havlicek's thesis in real time: rattle ordinary museum trustees with fifty-year litigation fears and see if mortal institutions fold.",
            "pressure_and_dilemma": "Trust uncompelled mortal citizens (Margot, Marcel, Arthur, Owen, Raymond, Lukas, Ingrid) to stand up to a 210-year-old Bohemian jurist wholly on their own feet.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Both Season 5 overarching clocks ticking; Stransky's legal intervention stays strictly outside Exception breaches; zero innocent mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s5_dvorakova_1712_folio_parity_echo",
                        "status": "active_latent",
                        "targets": ["npc_klara_dvorakova"],
                        "interaction_or_collision": "Primed for Monday Feb 1 10:00 AM EST hearing; Beat 163 open-cards Exception Two held safely by Helena and Ingrid.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_mathilde_von_sternberg": {
                    "knows": ["Hallwyl and Moser require both authentic 1712 Annex Four proof and unbroken mortal board support"],
                    "falsely_believes": ["Savannah's museum trustees might waver against formal European litigation threats"],
                    "hides": ["Quiet hope Savannah proves Havlicek wrong"],
                    "must_not_know": ["Details of Katarina's wharf encounter with Klara Dvorakova"],
                },
                "npc_arthur_pendelton": {
                    "knows": ["Stransky filed a Chatham County Foreign Probate Intervention copying all six Whitaker trustees", "Stransky scheduled Saturday 1:20 PM inside Whitaker's boardroom"],
                    "falsely_believes": ["Stransky is purely a sharp Czech corporate estates lawyer"],
                    "hides": ["Fierce readiness to dismantle Stransky's sloppy Georgia civil citations tomorrow"],
                    "must_not_know": ["Anything supernatural about Stransky's 210-year lifespan"],
                },
            },
            "cause_and_effect": "Beat 265 set up Monday's Annex Four showdown -> Because Stransky strikes sideways at Whitaker Archive's mortal trustees via lawful county filing -> Savannah's uncompelled circle must defeat him in broad daylight Saturday at 1:20 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Cheer enthusiastically for Savannah over the video link.",
                    "original_chosen_reaction": "Tell Grafin von Sternberg plainly that Charleston does not flinch while still reminding everyone she is not a Savannah fan club.",
                    "new_light_reframe": "Reinforces Harriet's unbought credibility in front of Europe's swing houses.",
                    "voice_fingerprint_check": "Blunt, clipped Charleston waterfront candor.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Ask Katarina to fix Stransky quietly before Saturday.",
                    "original_chosen_reaction": "Insist immediately that zero trustees are touched and Savannah's mortal citizens beat Stransky face-to-face on Whitaker cedar.",
                    "new_light_reframe": "Proves the mortal circle truly owns its own house.",
                    "voice_fingerprint_check": "Decisive Sovereign Eighth Peer leadership.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old protective impulse to intercept Stransky herself collides cleanly with genuine trust in Margot, Arthur, Marcel, and Ingrid.",
                    "whole_life_pressure": "Saturday 1:20 PM Whitaker boardroom test followed immediately by Monday 10:00 AM's Geneva hearing.",
                    "sensory_perceptions": {
                        "sight": "Blue-backed Chatham County probate cover lying beside Ingrid's 1712 flax rubbing.",
                        "hearing": "Maître Broussard citing Louisiana Trust Code Section 1971 and Harriet's cool Charleston bark.",
                        "touch_and_kinesthetics": "Hands steady against the pine drafting edge.",
                        "smell": "Lemon vervain, fresh photocopy toner, and pine varnish.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Watching thirty Savannah merchants rally behind Margot's archive against Vienna's building lien in Beat 109."],
                    "emotions": {"surface_emotion": "steady_confident_restraint", "hidden_underlying_emotion": "fierce_pride_letting_mortal_allies_lead"},
                    "needs": ["Stand quietly beside the room tomorrow while Savannah's uncompelled circle owns the boardroom"],
                    "intentions": "Attend Saturday 1:20 PM silently as a legal observer while Margot, Arthur, Owen, Marcel, and Ingrid dismantle Stransky.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp respect for how cleverly Stransky used Georgia civil notice rules without breaking Geneva's treaty.",
                    "whole_life_pressure": "Preparing Chatham County Monday morning bench security and live multi-continent video feeds.",
                    "sensory_perceptions": {
                        "sight": "Arthur's underlined statutory margins on Stransky's blue notice.",
                        "hearing": "Helena's immediate refusal to touch a single trustee.",
                        "touch_and_kinesthetics": "Heavy brass gavel case tucked beside her chair.",
                        "smell": "Vervain and winter cedar.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on River Street Exchange steps at 1:15 AM repelling Dietrich Hofmann's courier raid."],
                    "emotions": {"surface_emotion": "taut_judicial_alertness", "hidden_underlying_emotion": "quiet_confidence_in_margot_beauchamp"},
                    "needs": ["Keep Saturday's trustee meeting 100% lawful and documented for Geneva"],
                    "intentions": "Send her clerk to observe Saturday's Whitaker boardroom session strictly on open public record.",
                    "internal_monologue": "Radek Stransky thinks Georgia preservation trustees scatter at the word litigation. He clearly never met Margot Beauchamp or Owen Gallagher.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant recognition that letting Savannah's mortal circle beat Stransky unassisted is the single strongest rebuttal to Tomas Havlicek's entire doctrine.",
                    "whole_life_pressure": "Watching Katarina stay completely calm instead of reaching for a solo counterstrike.",
                    "sensory_perceptions": {
                        "sight": "Lukas Steiner pulling his mother's waxed-hemp gray notebook from his pocket.",
                        "hearing": "Sternberg naming Zurich and Bern's exact Monday test.",
                        "touch_and_kinesthetics": "Palms relaxed in his wool coat pockets.",
                        "smell": "Pine rosin and black coffee.",
                        "taste": "Chicory.",
                    },
                    "triggered_memories": ["Watching Margot and Marcel hold Bay Street clean while Katarina and Helena fought in Vienna."],
                    "emotions": {"surface_emotion": "calm_strategic_approval", "hidden_underlying_emotion": "deep_gratitude_for_savannahs_backbone"},
                    "needs": ["Ensure Stransky tries no covert intimidation inside Whitaker Archive tomorrow"],
                    "intentions": "Stand quietly in the rear doorway at 1:20 PM tomorrow while Savannah's mortal guild answers Prague.",
                    "internal_monologue": "Tomas Havlicek claims mortal boards fold at the first storm. Let Radek Stransky sit across from Margot Beauchamp, Marcel, Arthur, Owen, and Ingrid Steiner tomorrow and learn otherwise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Bristling Lowcountry fury discovering a Prague lawyer emailed her six trustees behind her back.",
                    "whole_life_pressure": "Two nervous trustees just called her desk asking whether to cancel Monday's binding order.",
                    "sensory_perceptions": {
                        "sight": "Printed copy of Stransky's intervention notice beside Clarisse's certified 1791 endowment charter.",
                        "hearing": "Owen Gallagher already walking up Whitaker's front stairs carrying Edinburgh audit binders.",
                        "touch_and_kinesthetics": "Tortoiseshell glasses gripped tight in her left hand.",
                        "smell": "Cedar stacks and beeswax.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Telling Alois Gruber via wire that Georgia archives survived Sherman and will survive Austrian bankers too."],
                    "emotions": {"surface_emotion": "cold_museum_director_wrath", "hidden_underlying_emotion": "unbending_civic_determination"},
                    "needs": ["Assemble all six trustees, Owen, Marcel, Arthur, Raymond, Lukas, and Ingrid inside her boardroom tomorrow at 1:20 PM"],
                    "intentions": "Invite Radek Stransky straight into the sunlit cedar room and dismantle his bluff in front of every trustee.",
                    "internal_monologue": "Messaging my trustees behind my desk like I run a nervous country club. Tomorrow at one-twenty Mister Stransky gets a full Chatham County lesson in public stewardship.",
                    "offscreen_activity": "At Whitaker Maritime Archive, Dr. Margot Beauchamp calls all six archive trustees together with Owen Gallagher and Marcel to meet Radek Stransky face-to-face Saturday at 1:20 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_266_script},
        "player_handoff": {
            "active_dilemma": "Radek Stransky filed a lawful Chatham County Foreign Probate Intervention to spook Whitaker Archive's six mortal trustees ahead of Monday's Lake Geneva hearing.",
            "prompt": "How do you watch from the back cedar rail Saturday afternoon as Savannah's wholly uncompelled mortal circle confronts Radek Stransky?",
        },
    }

    # =========================================================================
    # BEAT 267: Whitaker Maritime Archive - The Unbought Boardroom
    # =========================================================================
    move_267 = (
        "Advancing twenty-five hours and fifty minutes to Saturday afternoon, January 30, 2027 "
        "at 1:20 PM EST inside Whitaker Maritime Archive's sunlit cedar boardroom, I stand "
        "silently beside Gabriel and Helena near the rear window rail with both hands open "
        "and zero compulsion anywhere in the room. Letting wholly uncompelled Dr. Margot "
        "Beauchamp, Arthur Pendelton, Owen Gallagher, Marcel, Raymond Cleary, Lukas Steiner, "
        "and Frau Ingrid Steiner answer Radek Stransky's Chatham County Foreign Probate "
        "Intervention face-to-face before Whitaker's six mortal trustees, I listen closely "
        "for whatever parting blade Stransky holds for Monday morning."
    )

    beat_267_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR BOARDROOM - AFTERNOON (SATURDAY, JAN 30, 2027 - 1:20 PM EST)\n\n"
        "Bright winter light fills the long cedar table where six watchful Savannah trustees "
        "flank uncompelled Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Marcel, Raymond "
        "Cleary, Lukas Steiner, and Frau Ingrid Steiner opposite crisp Radek Stransky.\n\n"
        "STRANSKY\n"
        "Thank you for hearing an impartial foreign probate brief, trustees. Examine paragraph "
        "three calmly: should Whitaker Archive execute a non-dynastic Bi-River Custodianship "
        "Charter Monday morning, Prague's 1712 College retains appellate jurisdiction to tie up "
        "Clarisse Bouchard's eighteen-thousand-ounce endowment in European courts for decades. "
        "Prudent Georgia fiduciaries do not risk museum roofs for sentimental experiments.\n\n"
        "MARGOT\n"
        "Spare my boardroom the bedside manner, Mister Stransky! "
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "blunt_generational_candor -> iron_unbought_boardroom_command",
                "knowledge_gained": "all_six_whitaker_trustees_rejected_stranskys_probate_scare_and_backed_bi_river_charter",
            },
            "Uncompelled Dr. Margot Beauchamp and Savannah's mortal circle defeated Stransky's trustee bluff cleanly in broad daylight",
        )
        + "Every single trustee at this table ALREADY read Clarisse's irrevocable 1790 public "
        "preservation indenture AND Lake Geneva's December twenty-sixth decree placing those "
        "eighteen thousand ounces permanently beyond private European seizure! Tell him, Owen.\n\n"
        "OWEN\n"
        "Certified Scottish-Savannah audit right here in clean black ink, Mister Stransky! Zero "
        "foreign liens survive Lake Geneva's January nineteenth Open Multi-Port verdict! You "
        "came into Chatham County waving an expired probate scarecrow!\n\n"
        "MARCEL\n"
        "Plus lay your eyes on these German-silver dividers sitting right beside Clarisse's "
        "rescued 1791 foundry deeds, buddy! Six weeks ago Austrian bankers froze my marine bond "
        "hoping Bay Street would fold, and thirty Savannah merchants locked arms instead. Not "
        "one trustee in this room sells out Georgia history to save on legal postage!\n\n"
        "Uncompelled Frau Ingrid Steiner slides Stransky's blue-backed intervention brief two "
        "inches back across cedar with dry Viennese disdain.\n\n"
        "INGRID\n"
        "Also, Mister Stransky, your clerk mistranslated the Latin gerund on page four of your "
        "own Chatham filing, AND conveniently omitted Hradcany's 1712 fourth gutter stitch. "
        "Next time Prague sends a legal brief to Savannah, hire a proper proofreader.\n\n"
        "Quiet laughter ripples cleanly down the table as Whitaker's board chair nods firmly to "
        "Arthur Pendelton to record a unanimous 6-to-0 trustee vote backing the Bi-River Charter. "
        "Radek Stransky does not flush or lose a shred of icy poise; closing his leather case, "
        "he turns calmly toward Katarina standing silently by the back cedar rail. "
        + sc(
            "M",
            "person_or_agent",
            "npc_radek_stransky",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "dry_calculating_rigor -> chilled_strategic_pivot",
                "knowledge_gained": "savannah_mortal_trustees_voted_6_to_0_unanimously_without_flinching",
            },
            "Stransky withdrew cleanly after Whitaker's unanimous 6-to-0 mortal vote while dropping his mortal-exposure warning",
        )
        + "\n\nSTRANSKY\n"
        "Six to zero in bright Georgia daylight, zero compulsion, admirable civic nerve. Tell "
        "Doctor Beauchamp's trustees my intervention withdraws cleanly before dusk. Only ponder "
        "one honest question before ten o'clock Monday, Katarina Petrova: once open public boards "
        "and curious American reporters audit your non-dynastic charter decade after decade, how "
        "exactly does a five-hundred-year-old woman explain why her photograph never ages beside "
        "theirs? Good afternoon, ladies and gentlemen."
    )

    beat_267 = {
        "turn_metadata": {
            "beat_id": 267,
            "scene_title": "The Unbought Boardroom",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-01-30T18:20:00Z",
            "in_world_day_label": "Saturday, Jan 30, 2027 - 1:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "25 hours 50 minutes",
            "calendar_check": "Advances monotonically +25h50m from Beat 266 (2027-01-29T16:30:00Z) to Sat Jan 30, 2027 1:20 PM EST.",
            "why_cut_here": "Cuts on Stransky's genuinely haunting parting question right after Savannah's wholly uncompelled mortal circle sweeps his trustee bluff 6-to-0.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's mortal circle wants to hold all six trustees cleanly against Prague's bluff while Stransky tests the real flaw inside mortal publicity.",
                    "what_if_they_fail": "Trustees withdraw and Savannah loses its mortal coalition ahead of Monday.",
                    "why_now": "44 hours and 40 minutes remain before Monday Feb 1's 10:00 AM Lake Geneva hearing.",
                },
                "value_charge_flip": "mortal_board_test: pressured -> victorious_yet_haunted",
                "active_opposition_and_clock": "Radek Stransky's Mortal-Exposure question + Mon Feb 1 10:00 AM Disqualification Hearing + 20d Succession / 49d Prague clocks.",
                "someone_behaves_badly": "Frau Ingrid Steiner mocks Stransky's clerk's Latin gerund translation straight across the boardroom table.",
            },
            "core_problem": "Savannah's mortal trustees proved unbought, yet Stransky named the exact practical reality of Havlicek's Mortal-Exposure Doctrine: open public boards eventually notice immortals who never age.",
            "pressure_and_dilemma": "Win Monday's Annex Four proof cleanly AND build Katarina's Sunset Clause so immortals truly step back cleanly before public scrutiny exposes anyone.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Whitaker trustees voted 6-to-0 wholly uncompelled backing Clarisse's Perpetual Succession Charter; zero innocent mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s5_dvorakova_1712_folio_parity_echo",
                        "status": "active_latent",
                        "targets": ["npc_klara_dvorakova"],
                        "interaction_or_collision": "Primed for Monday Feb 1 10:00 AM EST; Stransky knows Ingrid spotted gutter four and carries both Exception One velvet seals.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_radek_stransky": {
                    "knows": ["Whitaker Archive's six trustees voted 6-to-0 cleanly", "Ingrid Steiner knows about Prague's 1712 fourth gutter stitch"],
                    "falsely_believes": ["Katarina has no clean answer to immortal longevity under open mortal audits"],
                    "hides": ["Both velvet Exception One seals ready for Monday morning"],
                    "must_not_know": ["That Katarina already planted trg_s5_dvorakova_1712_folio_parity_echo on Klara Dvorakova Thursday dusk"],
                },
                "npc_owen_gallagher": {
                    "knows": ["All 18,000 oz of Clarisse's Bi-River Endowment stand permanently clear under Lake Geneva's January 19 verdict"],
                    "falsely_believes": ["Stransky's parting remark about aging photographs was merely bitter Czech sarcasm"],
                    "hides": ["Fierce Edinburgh joy watching Margot sweep her boardroom"],
                    "must_not_know": ["Anything supernatural about Katarina's five-century lifespan"],
                },
            },
            "cause_and_effect": "Beat 266 exposed Stransky's Chatham County trustee filing -> Because Savannah's uncompelled circle defeats him 6-to-0 in daylight -> Stransky withdraws cleanly while sharpening Prague's core Mortal-Exposure challenge for Monday 10:00 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_radek_stransky",
                    "obvious_cliche_reaction": "Storm out furiously swearing bloody revenge.",
                    "original_chosen_reaction": "Concede the 6-to-0 vote with dry Bohemian courtesy, withdraw his filing cleanly, and drop one razor-sharp realistic question about unaging photographs on public boards.",
                    "new_light_reframe": "Refuses to let Prague's jurists shrink into caricatures; their core question actually makes Katarina's Sunset Clause essential, not decorative.",
                    "voice_fingerprint_check": "Cool, precise Czech constitutional bailiff voice.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Stay politely quiet during legal proceedings.",
                    "original_chosen_reaction": "Slide Stransky's blue folder back across cedar correcting his clerk's Latin gerund while casually naming gutter four.",
                    "new_light_reframe": "Shows sharp, fearless uncompelled wit.",
                    "voice_fingerprint_check": "Dry, exacting Viennese master-craftsman cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stransky's parting question about unaging photographs confirms why her Immortal Advisory Sunset Clause has to be real, not lip service.",
                    "whole_life_pressure": "Forty-four hours until Monday Feb 1 10:00 AM River Street Exchange sitting.",
                    "sensory_perceptions": {
                        "sight": "Six mortal Savannah trustees nodding unanimously beside Margot, Owen, Marcel, and Ingrid.",
                        "hearing": "Stransky's quiet, unruffled voice naming unaging photographs before the door clicks shut.",
                        "touch_and_kinesthetics": "Cool cedar window rail under her Beat 59 scarred left palm.",
                        "smell": "Beeswax, old rag paper, and winter light.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Every decade across five centuries when she had to fake a death or cross an ocean because neighbors noticed she never grayed."],
                    "emotions": {"surface_emotion": "composed_silent_recognition", "hidden_underlying_emotion": "sober_clarity_about_sunset_terms"},
                    "needs": ["Execute Monday's Annex Four sequence cleanly and dissolve Dvorakova on Exception Two"],
                    "intentions": "Confirm final Monday cues with Helena, Ingrid, Camille, and Beatrice before tomorrow evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Deep pride watching Savannah's mortal circle win 6-to-0 without a single supernatural shortcut.",
                    "whole_life_pressure": "Keeping Clarisse's 1791 foundry deeds and Ingrid's 1712 rubbing dry for Monday 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Margot's relieved grin and Marcel tapping his Beat 96 dividers cleanly on cedar.",
                        "hearing": "Stransky's parting jab about unaging photographs hanging briefly by the door.",
                        "touch_and_kinesthetics": "Written Exception Two cream card dry inside her wool coat pocket.",
                        "smell": "Cedar chests and hot cider.",
                        "taste": "Lemon vervain.",
                    },
                    "triggered_memories": ["First noticing in Beat 9 that Katarina had not a single silver hair forty years after 1986."],
                    "emotions": {"surface_emotion": "fierce_vindicated_pride", "hidden_underlying_emotion": "quiet_tenderness_for_katarinas_sacrifice"},
                    "needs": ["Back Katarina's Sunset Clause with real renewable stewardship so immortals never have to fake graves again"],
                    "intentions": "Step up to Beatrice Moreau's oak rail beside Frau Ingrid Steiner Monday at ten sharp.",
                    "internal_monologue": "That is why Katarina's five-year Sunset Clause matters more than Stransky realizes. You do not hide an unaging woman behind a velvet mask; you let her serve honestly and step back cleanly when the season turns.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet respect for how smart Stransky's parting question was, paired with unshaken pride in Savannah's mortal board.",
                    "whole_life_pressure": "Checking every detail of Monday's live four-continent audio link with Beatrice's clerk.",
                    "sensory_perceptions": {
                        "sight": "Arthur Pendelton logging the unanimous 6-to-0 trustee vote into Chatham County minutes.",
                        "hearing": "Stransky's quiet footsteps receding down Whitaker's marble vestibule.",
                        "touch_and_kinesthetics": "Warm hand brushing briefly beside Katarina's wool sleeve.",
                        "smell": "Cedar wood and dry winter sun.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing on King Street Wharf in 1986 after Katarina felt forced to fake her own fire to disappear."],
                    "emotions": {"surface_emotion": "calm_watchful_poise", "hidden_underlying_emotion": "fierce_commitment_to_honest_sunset_terms"},
                    "needs": ["Watch Radek Stransky's hands Monday morning when he pulls out the velvet seals"],
                    "intentions": "Flank Helena and Ingrid cleanly at River Street Exchange Monday morning.",
                    "internal_monologue": "Six to zero without touching a single soul. And Stransky just handed us the exact reason our Sunset Clause wins Zurich and Bern on Tuesday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Austere focus preparing Monday's Prague live testimony while bracing for what Stransky reported about Ingrid Steiner.",
                    "whole_life_pressure": "Reviewing 1712 Hradcany Blood-Oath Secrecy Seal protocols before Monday 4:00 PM CET.",
                    "sensory_perceptions": {
                        "sight": "Encrypted Stransky dispatch from Savannah resting beside Prague's 1712 charter box.",
                        "hearing": "Old Town astronomical clock chiming in winter twilight.",
                        "touch_and_kinesthetics": "Cool obsidian ring steady on his forefinger.",
                        "smell": "Cedar ink, beeswax, and snow.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Locking Hradcany 1712 Annex Four behind his 1848 seal believing he was saving Europe from mortal chaos."],
                    "emotions": {"surface_emotion": "austere_resolved_command", "hidden_underlying_emotion": "rare_quiet_tension_over_gutter_four"},
                    "needs": ["Invoke Exception One immediately if Dvorakova wavers on Annex Four Monday"],
                    "intentions": "Appear live on Monday 4:00 PM CET beside Alois Gruber and Lake Geneva's bench.",
                    "internal_monologue": "An Austrian bookbinder noticed gutter four, and six Georgia trustees refused to blink. If Klara's paleographer conscience cracks Monday morning, our 1712 Secrecy Seal stops her dead in her tracks.",
                    "offscreen_activity": "In Prague, Dr. Tomas Havlicek reads Stransky's Savannah telegram and prepares Prague's 1712 Blood-Oath Secrecy Seal protocol ahead of Monday's 4:00 PM CET live sitting.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_267_script},
        "player_handoff": {
            "active_dilemma": "Savannah's wholly uncompelled circle swept Whitaker's trustee boardroom 6-to-0, setting up Monday morning's live Lake Geneva and Prague Disqualification Hearing.",
            "prompt": "How do you hold your ground at River Street Exchange Monday at 10:00 AM EST when Magistra Klara Dvorakova opens Prague's Disqualification Report?",
        },
    }

    # =========================================================================
    # BEAT 268: River Street Exchange - Annex Four on the Wire (TRIGGER #1 FIRES & COLLIDES!)
    # =========================================================================
    move_268 = (
        "Advancing forty-four hours and forty minutes to Monday morning, February 1, 2027 at "
        "10:00 AM EST (4:00 PM CET) inside Magistrate Beatrice Moreau's sunlit River Street "
        "Exchange chambers with live monitors uniting Prague (Dr. Tomas Havlicek), Lake Geneva "
        "(Henrik Lindholm, Mathilde von Sternberg, Verena von Hallwyl, Jakob Moser, and "
        "censured Celeste), Vienna (calmly observing Alois Gruber), New Orleans (Camille and "
        "Maître Simone Broussard), and Charleston (unbought Harriet Hollis and Commissioner "
        "Eleanor Rutledge), I keep my Beat 59 scarred left palm flat on oak without glancing "
        "once toward any mortal clerk. As Magistra Klara Dvorakova moves to certify zero "
        "non-dynastic precedent in 1712 Hradcany law, I ask her calmly across the floor "
        "whether 'Ink Outlives Kings, Never Erasure' truly allows a Staromestska archivist "
        "to erase Annex Four, letting trg_s5_dvorakova_1712_folio_parity_echo fire live "
        "straight into Havlicek and Stransky's Exception One seals."
    )

    beat_268_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (MONDAY, FEB 1, 2027 - 10:00 AM EST / 4:00 PM CET)\n\n"
        "River bells strike ten across sunlit oak as six diplomatic panels glow live from Prague, "
        "Lake Geneva, Vienna, New Orleans, and Charleston. Magistra Klara Dvorakova halts dead "
        "mid-reach above her disqualification stamp; snapping open her own black leather "
        "satchel, she lays a crisp 1848 Staromestska paleographer copy squarely beneath Henrik "
        "Lindholm's camera lens! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_dvorakova_1712_folio_parity_echo",
            100,
            {
                "activation_status": "active -> firing",
                "intensity_level": "staromestska_1712_annex_four_live_disclosure",
            },
            "trg_s5_dvorakova_1712_folio_parity_echo fired live on Lake Geneva wire forcing Annex Four onto open record",
            trigger_id="trg_s5_dvorakova_1712_folio_parity_echo",
            targets=["npc_klara_dvorakova"],
        )
        + "\n\nDVORAKOVA\n"
        "No! Ink Outlives Kings, Never Erasure! I will NOT swear before Zurich, Bern, and "
        "Georgia that 1712 Hradcany law held zero craft-guild precedent! Read my own 1848 "
        "verbatim transcription live, Assessor Lindholm: 'Hradcany 1712 Annex Four, the St. "
        "Vitus Craft-Guild Succession Clause: Any peer sanctuary chartered in open daylight craft "
        "may pass in perpetuity to non-dynastic elected mortal custodians!' And record that "
        "Senior Dean Tomas Havlicek sealed that gutter shut in 1848!\n\n"
        "HALLWYL (V.O.)\n"
        "Wait a minute! Tomas Havlicek, you brought an appeal to Lake Geneva claiming 1712 "
        "barred non-dynastic craft succession while hiding Annex Four behind an 1848 seal?!\n\n"
        "CELESTE (V.O.)\n"
        "Caught in his own Bohemian ink! My Beat One-Twenty censure sits spotless on the wall, "
        "Assessor Lindholm, and Annex Four just blew Prague's Disqualification Notice wide open!\n\n"
        "Not a flicker of panic cracks Dr. Tomas Havlicek's austere face on Prague's screen. "
        "On his clipped nod, Bailiff Radek Stransky snaps open black velvet beside Beatrice's "
        "bench, slamming the heavy obsidian 1712 Hradcany Blood-Oath Secrecy Seal straight "
        "beside Ludvik Kral's iron-rimmed Alpine Custodial Seal dead inside Dvorakova's "
        "sightline! "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "prickly_archival_honesty -> rigid_exception_one_suspension",
            },
            "Havlicek and Stransky tripped Exception One with the 1712 Hradcany Secrecy Seal and Kral's Alpine Custodial Seal",
        )
        + "\n\nHAVLICEK (V.O.)\n"
        "Surgical dusk work on Factors Walk Wharf, Katarina Petrova, matching Geneva down to "
        "the cadence! Look down at the oak, Klara: Prague's 1712 Blood-Oath Secrecy Seal paired "
        "with the petitioner's Alpine Custodial Seal! Statutory Founding College secrecy suspends "
        "your disclosure immediately! Seal that unauthenticated 1848 transcription shut!\n\n"
        "Dvorakova snaps board-stiff, both gloved palms clamping mechanically over her open "
        "transcription to drag it back inside black leather.\n\n"
        "DVORAKOVA\n"
        "1712 Hradcany Blood-Oath Secrecy Seal and Alpine Custodial Seal verified! Statutory "
        "Founding College hierarchy locks my register; I withdraw my 1848 copy as sealed internal "
        "work-product!\n\n"
        "STRANSKY\n"
        "Unverified private notes withdrawn, Assessor Lindholm! Strike Annex Four from the "
        "docket and enter Non-Dynastic Disqualification!\n\n"
        "GABRIEL\n"
        "Too late to erase St. Vitus off six continents, Tomas! Helena, Frau Steiner, Camille: "
        "Clarisse's 1791 deeds and the 1712 flax rubbing right onto Beatrice's rail! Exception Two!"
    )

    beat_268 = {
        "turn_metadata": {
            "beat_id": 268,
            "scene_title": "Annex Four on the Wire",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-02-01T15:00:00Z",
            "in_world_day_label": "Monday, Feb 1, 2027 - 10:00 AM EST (4:00 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "44 hours 40 minutes",
            "calendar_check": "Advances monotonically +44h40m from Beat 267 (2027-01-30T18:20:00Z) to Mon Feb 1, 2027 10:00 AM EST (4:00 PM CET).",
            "why_cut_here": "Cuts on the exact high-wire collision between trg_s5_dvorakova_1712_folio_parity_echo firing live and Havlicek/Stransky slamming down Exception One right before Helena and Ingrid answer.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah needs Hradcany 1712 Annex Four permanently locked onto Geneva record while Havlicek and Stransky use Exception One to yank Dvorakova's copy back into velvet.",
                    "what_if_they_fail": "Lindholm strikes Dvorakova's withdrawn 1848 copy and Prague disqualifies non-dynastic craft succession.",
                    "why_now": "Live multi-continent hearing at 10:00 AM EST with Zurich, Bern, Vienna, New Orleans, and Charleston watching.",
                },
                "value_charge_flip": "annex_four_exposure: + -> suspended_in_collision",
                "active_opposition_and_clock": "Havlicek & Stransky's Exception One velvet seals colliding with trg_s5_dvorakova_1712_folio_parity_echo.",
                "someone_behaves_badly": "Radek Stransky immediately demands Lindholm strike Annex Four and stamp disqualification the split second Dvorakova freezes.",
            },
            "core_problem": "Exception One just snapped Dvorakova's mouth shut mid-hearing; only independent mortal archival proof plus Exception Two can dissolve her cleanly and keep Annex Four alive.",
            "pressure_and_dilemma": "Deliver Ingrid's 1712 St. Vitus flax rubbing and Helena's 1791 foundry deeds right now so Dvorakova walks out 100% free and Havlicek cannot bury 1712.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Both Season 5 overarching clocks converging on Monday's hearing; zero innocent mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s5_dvorakova_1712_folio_parity_echo",
                        "status": "firing",
                        "targets": ["npc_klara_dvorakova"],
                        "interaction_or_collision": "Fired live exposing Hradcany 1712 Annex Four (St. Vitus Craft-Guild Succession Clause) and Havlicek's 1848 seal; immediately collided with Exception One (1712 Hradcany Blood-Oath Secrecy Seal + Kral's Alpine Custodial Seal).",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Katarina planted a guild echo on Klara Dvorakova", "Zurich and Bern just heard Annex Four named aloud"],
                    "falsely_believes": ["Withdrawing Dvorakova's copy via Exception One may still allow Prague to pivot on Annex Four's final conditions"],
                    "hides": ["The strict final sentence of Annex Four requiring live three-city ratification and Prague vault authentication"],
                    "must_not_know": ["That Frau Ingrid Steiner brought a certified 1712 four-petal St. Vitus flax rubbing to the rail"],
                },
                "npc_verena_von_hallwyl": {
                    "knows": ["Prague's own archivist just read Annex Four aloud before getting shut down by Havlicek's secrecy seal"],
                    "falsely_believes": ["Prague may have nothing left once Annex Four is corroborated"],
                    "hides": ["Cold Swiss anger at being handed a redacted 1712 table of contents"],
                    "must_not_know": ["What Katarina did on Factors Walk Lower Wharf Thursday dusk"],
                },
            },
            "cause_and_effect": "Beat 265 planted Dvorakova's echo and warned of Stransky's velvet seals -> Because Katarina invokes her motto live at Monday 10:00 AM -> Dvorakova reads Annex Four aloud before Havlicek trips Exception One, cueing Helena and Ingrid's Exception Two counterstrike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Shout furiously across the screen denying Annex Four exists.",
                    "original_chosen_reaction": "Compliment Katarina's dusk craftsmanship with chilly Bohemian calm while smoothly triggering Exception One through Stransky's velvet seals.",
                    "new_light_reframe": "Maintains Havlicek's formidable intellectual stature even under fire.",
                    "voice_fingerprint_check": "Calm, aristocratic Prague dean cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total calm as the exact collision she anticipated unfolds right on schedule.",
                    "whole_life_pressure": "Stepping clear in seconds so Helena and Frau Ingrid Steiner own Exception Two in broad daylight.",
                    "sensory_perceptions": {
                        "sight": "Obsidian 1712 Hradcany seal glinting on Beatrice's desk beside Dvorakova's rigid gloved hands.",
                        "hearing": "Verena von Hallwyl's sharp Zurich outrage over Havlicek hiding Annex Four.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm resting steady on oak.",
                        "smell": "Old vellum, wax, and bright winter air.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Stepping aside at Lake Geneva high noon in Beat 250 so Helena, Camille, and Ingrid dissolved Kaspar Brenner cleanly."],
                    "emotions": {"surface_emotion": "ice_clear_poise", "hidden_underlying_emotion": "sharp_readiness_for_havliceks_counter_pivot"},
                    "needs": ["Dissolve Dvorakova cleanly to expired via Exception Two so zero residue remains"],
                    "intentions": "Step one pace back and let Helena and Ingrid Steiner take the floor in Beat 269.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Caught taut between her 1712 Staromestska oath and Havlicek's Exception One velvet seals.",
                    "whole_life_pressure": "Gloved knuckles stiff against her leather satchel clasp.",
                    "sensory_perceptions": {
                        "sight": "Havlicek's obsidian secrecy seal gleaming inches from her pince-nez.",
                        "hearing": "Gabriel calling Helena and Frau Ingrid Steiner forward.",
                        "touch_and_kinesthetics": "Mechanical stiffness locking her forearms over the 1848 copy.",
                        "smell": "Beeswax and old Bohemian flax paper.",
                        "taste": "Metallic dryness.",
                    },
                    "triggered_memories": ["Her own relief seconds ago finally reading St. Vitus Annex Four aloud after 179 years of silence."],
                    "emotions": {"surface_emotion": "rigid_statutory_suspension", "hidden_underlying_emotion": "quiet_hope_that_annex_four_survives"},
                    "needs": ["Release from both the echo and Havlicek's stifling secrecy seal"],
                    "intentions": "Await whatever primary physical proof Helena and the Viennese bookbinder bring to the rail.",
                    "internal_monologue": "Both oaths collided right across my wrists. If that bookbinder truly kept a 1712 flax rubbing, neither Tomas nor Katarina owns the truth anymore; the ink speaks for itself.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor timing calling Exception Two the exact beat Stransky demands disqualification.",
                    "whole_life_pressure": "Watching Alois Gruber's silent Vienna camera panel closely for his next move.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber watching silently from Vienna without moving a muscle.",
                        "hearing": "Celeste cheering from Geneva's censured seat.",
                        "touch_and_kinesthetics": "Palm poised calmly near the oak rail.",
                        "smell": "Polish and crisp winter sunlight.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Synchronized Exception Two releases in Vienna, New Orleans, Charleston, Rotterdam, Antwerp, and Geneva."],
                    "emotions": {"surface_emotion": "sharp_tactical_command", "hidden_underlying_emotion": "watchful_respect_for_havliceks_poise"},
                    "needs": ["Get Helena and Ingrid's Exception Two onto the microphone before Lindholm rules"],
                    "intentions": "Stand back cleanly while Savannah and New Orleans authenticate Annex Four in daylight.",
                    "internal_monologue": "Look at Havlicek's eyes on Prague's camera: he did not panic once. He has a second statutory blade tucked behind Annex Four the second we prove it exists.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Formidable strategic clarity watching Prague's 1848 erasure break open live before Zurich and Bern.",
                    "whole_life_pressure": "Drafting Haus Bruckner's Neutral Constitutional Observer cable for Tuesday morning.",
                    "sensory_perceptions": {
                        "sight": "Six diplomatic panels glowing across Palais Bruckner's walnut study in Vienna.",
                        "hearing": "Verena von Hallwyl grilling Tomas Havlicek over 1848 secrecy.",
                        "touch_and_kinesthetics": "Gold Haus Bruckner signet resting quiet against black cashmere.",
                        "smell": "Viennese winter air and bitter coffee.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Seeing Savannah's craft beat Vienna five-to-two in Beat 120 and Geneva six-to-two in Beat 251."],
                    "emotions": {"surface_emotion": "serene_observer_composure", "hidden_underlying_emotion": "calculating_constitutional_foresight"},
                    "needs": ["Position Haus Bruckner as indispensable neutral guarantor once Prague shifts to Old Town verification"],
                    "intentions": "Draft a formal neutral safe-transit escort cable to Beatrice Moreau for Tuesday morning.",
                    "internal_monologue": "Tomas Havlicek made the one mistake I warned myself never to repeat: he hid an eighteenth-century margin from an Austrian bookbinder. Tomorrow morning Vienna makes itself useful on the road to Prague.",
                    "offscreen_activity": "From Palais Bruckner in Vienna, Alois Gruber watches Annex Four break live and begins drafting his Tuesday morning Neutral Constitutional Observer dispatch to Savannah.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_268_script},
        "player_handoff": {
            "active_dilemma": "Klara Dvorakova read Hradcany 1712 Annex Four aloud before Havlicek and Stransky tripped Exception One to clamp her satchel shut.",
            "prompt": "How do you step aside so Helena, Frau Ingrid Steiner, and Camille dissolve Dvorakova cleanly on Exception Two and answer Havlicek's next move?",
        },
    }

    return [
        (move_265, beat_265),
        (move_266, beat_266),
        (move_267, beat_267),
        (move_268, beat_268),
    ]


def _build_beats_269_to_272() -> list[tuple[str, dict[str, Any]]]:
    """Beats 269-272: Helena and Frau Ingrid Steiner dissolve Dvorakova cleanly on Exception Two
    while Havlicek pivots brilliantly onto Annex Four's own ratification clause; Katarina and
    Gabriel share an unmasked night before surrendering lifetime authority in ink; Tuesday's
    multi-continent session plants active 14-day trg_s5_bi_river_public_custodianship_ratification_bond
    as Gruber offers neutral Prague escort and Havlicek summons Celeste and Katarina as living 1712
    eyewitnesses; and Season 5 Act I closes on Forsyth Balcony under six twilight bells."""

    # =========================================================================
    # BEAT 269: River Street Exchange - Open Craft Outlives Blood (EXCEPTION TWO DISSOLVES TRIGGER #1!)
    # =========================================================================
    move_269 = (
        "Stepping one clean pace back from Beatrice Moreau's oak rail fourteen minutes later "
        "at Monday, February 1, 2027 at 10:14 AM EST (4:14 PM CET) with both hands open and "
        "zero compulsion touching any mortal in the room or on screen, I yield the floor "
        "smoothly to Sovereign Eighth Peer Helena and wholly uncompelled Frau Ingrid Steiner. "
        "Watching them lay Clarisse's rescued 1791 foundry deeds beside Ingrid's certified "
        "1712 St. Vitus flax-paper rubbing (with Camille lifting Adeline's bronze on New "
        "Orleans's camera) and speak Exception Two aloud, 'Bull Street, Bayou St. John, "
        "Open Craft Outlives Blood,' dissolving trg_s5_dvorakova_1712_folio_parity_echo "
        "permanently to expired, I brace calmly for Dr. Tomas Havlicek's counter-pivot."
    )

    beat_269_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (MONDAY, FEB 1, 2027 - 10:14 AM EST / 4:14 PM CET)\n\n"
        "Helena and wholly uncompelled Frau Ingrid Steiner step crisply to the oak bench, laying "
        "Clarisse's rescued 1791 foundry deeds flush beside Ingrid's certified four-petal St. "
        "Vitus 1712 flax rubbing as Camille holds Adeline's bronze up to New Orleans's lens.\n\n"
        "HELENA\n"
        "Bull Street, Bayou St. John, Open Craft Outlives Blood! Keep your obsidian secrecy "
        "seals dry, Dean Havlicek; Savannah does not need a single Prague archivist's wrist "
        "when a master Viennese bookbinder kept your 1712 four-petal watermark dry for thirty "
        "years! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_dvorakova_1712_folio_parity_echo",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "dissolved_cleanly_zero_residue_via_exception_two",
            },
            "Helena and uncompelled Frau Ingrid Steiner spoke Exception Two aloud dissolving Dvorakova's echo permanently to expired",
            trigger_id="trg_s5_dvorakova_1712_folio_parity_echo",
            targets=["npc_klara_dvorakova"],
        )
        + "\n\nEvery trace of stiffness drops cleanly from Magistra Klara Dvorakova's shoulders. "
        "Blinking twice wholly clear-headed and uncompelled again, she lowers her gloved hands "
        "slowly from her leather satchel, staring across oak at Ingrid's 1712 flax rubbing with "
        "stunned paleographer awe. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "rigid_exception_one_suspension -> clear_headed_paleographer_reckoning",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_bohemian_dignity_intact",
            },
            "Magistra Klara Dvorakova was cleanly freed with zero residue while Annex Four entered permanent Geneva record",
        )
        + "\n\nINGRID\n"
        "Read that four-petal St. Vitus lime-leaf under your own Bernese magnifier, Assessor "
        "Lindholm! Authentic 1712 Bohemian flax chain lines, certified by Chatham County and "
        "Doctor Margot Beauchamp, matching gutter four to the tenth of a millimeter!\n\n"
        "LINDHOLM (V.O.)\n"
        "Authenticated on Lake Geneva's permanent docket! Prague's Preliminary Non-Dynastic "
        "Disqualification Notice is DENIED! Zero innocent mortals were touched across Savannah, "
        "New Orleans, or Charleston, Magistra Dvorakova stands clear-headed, and Hradcany 1712 "
        "Annex Four enters the High Conclave record!\n\n"
        "On Prague's glowing screen, Dr. Tomas Havlicek does NOT raise his voice or flinch by "
        "a millimeter. Folding slender hands serenely over walnut, he offers Frau Ingrid Steiner "
        "a cool, genuine bow before pivoting straight onto Savannah's jugular. "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            50,
            {
                "location": "prague_hradcany_college",
                "emotional": "austere_principled_conviction -> razor_constitutional_counterpivot",
                "knowledge_gained": "annex_four_entered_geneva_record_enabling_strict_ratification_and_prague_vault_test",
            },
            "Dr. Tomas Havlicek conceded Annex Four's existence cleanly while invoking its own stringent ratification requirements",
        )
        + "\n\nHAVLICEK (V.O.)\n"
        "Bravo, Frau Steiner; real Viennese craft humbles even Hradcany's 1848 clerks. Very "
        "well, Assessor Lindholm: Prague concedes Annex Four exists! Now kindly read the FINAL "
        "sentence of St. Vitus Annex Four aloud before celebrating! Non-dynastic craft succession "
        "binds Prague ONLY if TWO strict tests are met: first, Savannah, New Orleans, and their "
        "third coastal auditor must execute a binding Three-Tier Public Custodianship Charter "
        "within fourteen days in which ALL resident immortals surrender permanent voting and "
        "veto power in wet ink! Second, physical verification of Annex Four's original brass-bound "
        "roll must occur in Prague's Old Town Vault ahead of March's Conclave!\n\n"
        "MOSER (V.O.)\n"
        "Clean statutory symmetry, Dean Havlicek! Bern and Zurich second that fourteen-day "
        "ratification benchmark! Tomorrow morning at eleven-ten Eastern, Katarina Petrova and "
        "Monsieur Gabriel: sign away your permanent crown on live camera, or Annex Four dies!"
    )

    beat_269 = {
        "turn_metadata": {
            "beat_id": 269,
            "scene_title": "Open Craft Outlives Blood",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-02-01T15:14:00Z",
            "in_world_day_label": "Monday, Feb 1, 2027 - 10:14 AM EST (4:14 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14m from Beat 268 (2027-02-01T15:00:00Z) to Mon Feb 1, 2027 10:14 AM EST (4:14 PM CET).",
            "why_cut_here": "Cuts cleanly after Dvorakova dissolves to expired and Lindholm denies Prague's disqualification, only for Havlicek and Moser to turn Annex Four's own final sentence into tomorrow's live test of Katarina and Gabriel's Sunset Clause.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Havlicek and Moser demand Katarina and Gabriel sign away all lifetime institutional veto power in wet ink tomorrow morning inside a binding 14-day ratification bond.",
                    "what_if_they_fail": "Annex Four's precedent collapses and Prague sunsets Bull Street's Eighth Chair and Camille's Gulf Annex after the founders pass.",
                    "why_now": "Tuesday Feb 2 11:10 AM EST sets the 14-day ratification window right inside Clarisse's 30-day Feb 19 cutoff.",
                },
                "value_charge_flip": "annex_four_victory: + -> yes_but_sign_away_your_crown",
                "active_opposition_and_clock": "Dr. Tomas Havlicek + Bern's Ratsherr Jakob Moser + Tue Feb 2 11:10 AM Signing + 18d Succession / 47d Prague clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Savannah won the archival battle cleanly, yet Havlicek proved why he is Season 5's true heavyweight: he turned Annex Four itself into a live test of whether immortals will genuinely give up power forever.",
            "pressure_and_dilemma": "Tomorrow at 11:10 AM Katarina and Gabriel must sign away permanent authority in wet ink before three continents, accepting a future where mortal strangers can legally vote them out of the room.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Both Season 5 overarching clocks converging sharply onto Tuesday Feb 2's 14-day Bi-River ratification bond; zero innocent mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s5_dvorakova_1712_folio_parity_echo",
                        "status": "expired_explicitly",
                        "targets": ["npc_klara_dvorakova"],
                        "interaction_or_collision": "Cleanly dissolved permanently to expired with zero residue via Exception Two spoken by Helena and uncompelled Frau Ingrid Steiner.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_klara_dvorakova": {
                    "knows": ["Her mind is 100% clear and uncompelled again", "Ingrid's 1712 St. Vitus rubbing authenticated Annex Four on Geneva record"],
                    "falsely_believes": ["Katarina Petrova may still hesitate to surrender lifetime veto power in wet ink tomorrow"],
                    "hides": ["Unexpected quiet respect for Ingrid Steiner's craft and Katarina freeing her cleanly"],
                    "must_not_know": ["What Katarina already drafted with Gabriel ten days ago on Bull Street"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Prague's preliminary disqualification failed cleanly", "Bern and Zurich backed his 14-day ratification and Prague Old Town Vault verification benchmarks"],
                    "falsely_believes": ["No 500-year-old immortal voluntarily signs away permanent veto over her own sanctuary"],
                    "hides": ["His Tuesday summons naming Celeste and Katarina as living 1712 Prague eyewitnesses"],
                    "must_not_know": ["That Alois Gruber plans to wire Savannah a neutral Prague safe-transit offer at dawn"],
                },
            },
            "cause_and_effect": "Beat 268 ended in Exception One collision -> Because Helena and Ingrid speak Exception Two with Ingrid's 1712 St. Vitus rubbing -> Dvorakova dissolves cleanly to expired, Lindholm denies disqualification, and Havlicek forces Tuesday's wet-ink Sunset Clause test.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Curse Savannah or threaten military retaliation.",
                    "original_chosen_reaction": "Bow politely to Frau Ingrid Steiner's genuine craft, concede Annex Four exists, and immediately weaponize Annex Four's own strictest sentence to test Katarina's sincerity.",
                    "new_light_reframe": "Makes Havlicek feel like an unforgettable prestige-drama constitutional heavyweight.",
                    "voice_fingerprint_check": "Serene, exacting Prague jurist rhetoric.",
                },
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Glare hatefully or join Savannah instantly.",
                    "original_chosen_reaction": "Lower her gloved hands cleanly in stunned, silent paleographer awe studying Ingrid's authentic 1712 flax rubbing.",
                    "new_light_reframe": "Honors her real scholarly dignity once freed.",
                    "voice_fingerprint_check": "Silent physical restraint fitting a proud 285-year-old archivist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear-eyed exhilaration meeting an antagonist sharp enough to force the exact thematic reckoning she already chose.",
                    "whole_life_pressure": "Twenty-four hours until signing away lifetime authority in wet ink on live three-continent camera.",
                    "sensory_perceptions": {
                        "sight": "Dvorakova blinking free beside Ingrid's four-petal St. Vitus watermark and Havlicek's calm bow on screen.",
                        "hearing": "Ratsherr Jakob Moser's dry Bernese demand to sign away the crown tomorrow at eleven-ten.",
                        "touch_and_kinesthetics": "Open palms steady beside her dark wool coat.",
                        "smell": "Old flax vellum and crisp Georgia sun.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Signing her own 1919 Bourbon Street Silence Covenant in secret vs. signing her 2027 Sunset Clause in broad daylight."],
                    "emotions": {"surface_emotion": "composed_unflinching_readiness", "hidden_underlying_emotion": "deep_thrill_at_proving_havlicek_wrong"},
                    "needs": ["Spend one quiet, unguarded night with Gabriel before putting wet ink to their Sunset Clause tomorrow morning"],
                    "intentions": "Finalize the exact three-tier ratification charter with Helena and Arthur this afternoon, then go home to Forsyth Square.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce surge of triumph seeing Ingrid's craft dissolve Dvorakova cleanly without a drop of blood.",
                    "whole_life_pressure": "Finalizing Georgia and Louisiana municipal ratification language with Arthur and Maître Broussard before Tuesday 11:10 AM.",
                    "sensory_perceptions": {
                        "sight": "Clarisse's 1791 foundry deeds aligned beside Ingrid's 1712 rubbing.",
                        "hearing": "Lindholm denying Prague's disqualification notice on Geneva's permanent docket.",
                        "touch_and_kinesthetics": "Warm steel clasps of her portfolio steady under her thumb.",
                        "smell": "Old vellum and lemon vervain.",
                        "taste": "Fresh air.",
                    },
                    "triggered_memories": ["Standing beside Marcel and Ingrid at Lake Geneva high noon locking the three brass corners."],
                    "emotions": {"surface_emotion": "radiant_constitutional_resolve", "hidden_underlying_emotion": "quiet_gratitude_for_katarinas_open_cards"},
                    "needs": ["Verify Camille and Harriet Hollis's live morning links for Tuesday 11:10 AM"],
                    "intentions": "Prepare the formal vellum copy of Katarina and Gabriel's Sunset Clause for tomorrow's signature.",
                    "internal_monologue": "Tomas Havlicek thinks five centuries of survival instinct will make Katarina flinch tomorrow morning. Wait until he watches her sign the exact clause she wrote ten days ago without blinking.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental craftsman's delight receiving an honest bow from a Prague dean.",
                    "whole_life_pressure": "Returning her fragile 1712 flax rubbing safely between beechwood press boards before humidity rises.",
                    "sensory_perceptions": {
                        "sight": "Klara Dvorakova studying her rubbing with unmistakable scholar's recognition.",
                        "hearing": "Havlicek crediting Viennese craft aloud across four thousand miles.",
                        "touch_and_kinesthetics": "Dry linen press boards cool under her fingertips.",
                        "smell": "Beeswax and cedar polish.",
                        "taste": "Morning coffee.",
                    },
                    "triggered_memories": ["Her late husband praising clean stitching that outlasts political fashions."],
                    "emotions": {"surface_emotion": "brisk_craft_satisfaction", "hidden_underlying_emotion": "warm_motherly_pride_beside_lukas"},
                    "needs": ["Get her 1712 rubbing back into Whitaker Archive's dry cabinet"],
                    "intentions": "Sit proudly in the gallery tomorrow when Katarina and Gabriel sign their Sunset Clause.",
                    "internal_monologue": "Even a Prague constitutional dean had to bow to clean flax chain lines. Now let us wrap this rubbing dry before Lukas drops coffee near it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp satisfaction sealing Haus Bruckner's formal Neutral Safe-Transit Escort dispatch to Savannah.",
                    "whole_life_pressure": "Preparing Vienna's dawn diplomatic wire so it lands on Beatrice Moreau's desk at 7:30 AM EST.",
                    "sensory_perceptions": {
                        "sight": "Gold Haus Bruckner wax cooling over cream diplomatic vellum in Vienna.",
                        "hearing": "Evening tram bell distant along the Ringstrasse.",
                        "touch_and_kinesthetics": "Silver seal warm in his gloved palm.",
                        "smell": "Sealing wax and dry parchment.",
                        "taste": "Dry Austrian Riesling.",
                    },
                    "triggered_memories": ["His dignified Beat 251 retreat in Lake Geneva knowing 1712 would decide Europe's next century."],
                    "emotions": {"surface_emotion": "serene_strategic_mastery", "hidden_underlying_emotion": "genuine_intellectual_admiration"},
                    "needs": ["Ensure Haus Bruckner sits squarely at the center of Prague's Old Town verification"],
                    "intentions": "Transmit Vienna's Neutral Safe-Transit Escort offer straight to Savannah before sunrise tomorrow.",
                    "internal_monologue": "If Katarina Petrova truly signs away permanent authority tomorrow morning, Prague will have to unbolt Old Town Vault. And Vienna will hold the lantern on the bridge across Bohemia.",
                    "offscreen_activity": "In Vienna, Director Alois Gruber seals and schedules Haus Bruckner's formal Neutral Safe-Transit Escort cable to reach Beatrice Moreau at Tuesday dawn.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_269_script},
        "player_handoff": {
            "active_dilemma": "Klara Dvorakova stands cleanly freed and Annex Four sits on permanent Geneva record, yet Tomas Havlicek and Bern challenged you and Gabriel to sign away permanent voting power in wet ink at 11:10 AM tomorrow.",
            "prompt": "How do you spend tonight with Gabriel in Forsyth upstairs gallery before signing your Immortal Advisory Sunset Clause on live three-continent camera?",
        },
    }

    # =========================================================================
    # BEAT 270: Forsyth Upstairs Gallery - Signing Away the Crown (INTIMACY #2)
    # =========================================================================
    move_270 = (
        "Advancing seven hours and one minute to Monday night, February 1, 2027 at 10:15 PM EST "
        "inside our warm hearthlit Forsyth Square upstairs gallery above Beat 64's bolted brass "
        "screws and Camille's iron magnolia token, I lay Helena's crisp vellum copy of the "
        "Binding Immortal Advisory Sunset Clause straight beside Gabriel's closed Beat 1 silver "
        "pocket watch and our solid brass house key. Stepping cleanly into Gabriel's arms on the "
        "eve of surrendering lifetime authority forever in wet ink, I guide his warm hands inside "
        "my dark silk collar to meet slow kisses along jaw, throat, collarbone, and parted lips "
        "across our permanent scars in unhurried adult parity, before fading cleanly to black "
        "straight into Tuesday morning at 7:30 AM EST as Beatrice Moreau's dawn receiver chimes "
        "with an unexpected cable from Vienna."
    )

    beat_270_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, FEB 1, 2027 - 10:15 PM EST)\n\n"
        "Oak hearthlight warms the vellum Sunset Clause, brass key, and silver watch. Gabriel "
        "eases wool past Katarina's healed forearm, cupping her face softly. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "composed_unflinching_readiness -> serene_unmasked_devotion_before_sunset_signature",
            },
            "Katarina embraced unguarded equal closeness beside Gabriel on the eve of signing away permanent institutional control",
        )
        + "\n\nGABRIEL\n"
        "Tomorrow at eleven-ten we put wet ink beneath both real names surrendering every "
        "lifetime vote and veto forever, Katarina. Funny how light a room feels once you stop "
        "trying to own the whole century. Come closer inside my reach while the hearth stays "
        "warm against February wind.\n\n"
        "His lips linger slow along her jawline and down the warm curve of her neck, kissing "
        "gently across the hollow above her collarbone while his palms glide warm along her "
        "waist, spine, and hips beneath silk. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "unguarded_hearthlit_tenderness -> deeply_anchored_shared_freedom",
            },
            "Gabriel met Katarina in slow consenting adult parity celebrating freedom chosen over dominance",
        )
        + "\n\nGABRIEL\n"
        "Easy across your knitted Beat One-Nineteen left ribs and your pale Bayou forearm, love. "
        "Feel how quiet and steady your breath runs against my parted lips when neither Prague "
        "nor Vienna gets a chair inside this room. Stay warm right here against me until "
        "Georgia dawn finds the glass.\n\n"
        "Katarina rests her Beat 59 scarred left palm over his silver rib line as slow kisses "
        "deepen in golden firelight.\n\n"
        "GABRIEL\n"
        "No velvet masks left anywhere in Savannah tonight, Katarina Petrova. Just warm skin, "
        "honest breath, and both of us choosing tomorrow completely free.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (TUESDAY, FEB 2, 2027 - 7:30 AM EST / 1:30 PM CET)\n\n"
        "Tuesday sun stripes two chicory mugs as Beatrice Moreau's dawn receiver chimes.\n\n"
        "BEATRICE (V.O.)\n"
        "Good morning, you two; drink your coffee hot because Vienna just handed us the "
        "strangest sunrise telegram of the year! Director Alois Gruber wired my chambers thirty "
        "minutes ago under formal Neutral Constitutional Observer seal: if you both sign that "
        "Sunset Clause cleanly at eleven-ten, Haus Bruckner offers an accredited Neutral "
        "Safe-Transit Escort straight into Prague's Old Town Vault!\n\n"
        "GABRIEL\n"
        "Alois Gruber offering a gilded bridge straight into Bohemia? Never trust a Viennese "
        "wolf bearing luggage, Beatrice, yet never waste a clean escort either. Three hours "
        "and forty minutes to eleven-ten sharp; let us go sign our real names in bright daylight."
    )

    beat_270 = {
        "turn_metadata": {
            "beat_id": 270,
            "scene_title": "Signing Away the Crown",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2027-02-02T12:30:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 - 7:30 AM EST (1:30 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 16 minutes",
            "calendar_check": "Advances monotonically from Beat 269 (Mon Feb 1 10:14 AM EST) into Mon Feb 1 10:15 PM EST intimacy, then FADE OUT/IN to Tue Feb 2, 2027 7:30 AM EST (12:30:00Z).",
            "why_cut_here": "Balances non-graphic adult intimacy with crisp HBO fade-to-black straight into Alois Gruber's surprising neutral Prague escort wire ahead of 11:10 AM's signing.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel ground their chosen freedom together before Gruber's dawn cable hints at Europe's shifting board ahead of Prague.",
                    "what_if_they_fail": "Flawed signing or rejecting neutral transit leaves Savannah exposed once the action moves to Prague.",
                    "why_now": "Three hours and forty minutes remain before Tuesday's 11:10 AM multi-continent ratification bond.",
                },
                "value_charge_flip": "pre_signing_clarity: steady -> braced_for_prague_shift",
                "active_opposition_and_clock": "Alois Gruber's enigmatic neutral Vienna escort + Tue Feb 2 11:10 AM Ratification Bond + 17d Succession / 46d Prague clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Choosing freedom over dominance feels peaceful at midnight, yet Europe's sharpest strategist is already repositioning Vienna for Prague's Old Town endgame.",
            "pressure_and_dilemma": "Sign the Sunset Clause cleanly on open three-continent record and lock Prague into opening Old Town Vault without letting Gruber steer the terms.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Both Season 5 overarching clocks ticking cleanly ahead of Beat 271's 14-day Bi-River Ratification Bond; Dvorakova's trigger already expired cleanly in Beat 269; zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Alois Gruber offered a formal Neutral Safe-Transit Escort into Prague's Old Town Vault", "They sign the Sunset Clause at 11:10 AM sharp"],
                    "falsely_believes": ["Prague's only remaining hurdle at 11:10 AM will be signing the 14-day ratification bond"],
                    "hides": ["Deep, unarmored peace watching Katarina let go of five centuries of armor"],
                    "must_not_know": ["That Havlicek plans to summon Celeste and Katarina by name as living 1712 Prague eyewitnesses"],
                },
                "npc_beatrice_moreau": {
                    "knows": ["Gruber's Vienna neutral cable arrived under genuine Haus Bruckner diplomatic wax"],
                    "falsely_believes": ["Gruber is primarily protecting Haus Bruckner's Adriatic-Atlantic standing"],
                    "hides": ["Quiet pride witnessing Savannah's Immortal Advisory Sunset Clause"],
                    "must_not_know": ["The exact Bohemian Quorum Split Havlicek is entering at 11:10 AM"],
                },
            },
            "cause_and_effect": "Beat 269 forced Tuesday's live Sunset Clause test -> Because Katarina and Gabriel enter dawn completely united -> They receive Gruber's surprising neutral Prague wire right before walking into Beat 271's decisive multi-continent bond.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Treat Gruber's escort cable with naive gratitude or paranoid rage.",
                    "original_chosen_reaction": "Observe dryly never to trust a Viennese wolf bearing luggage yet never to waste a clean escort either.",
                    "new_light_reframe": "Keeps Gabriel razor-pragmatic and funny right after tender domestic intimacy.",
                    "voice_fingerprint_check": "Dry, grounded Gabriel cadence blending warmth and realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete inner steadiness trading five centuries of velvet control for an honest home that will outlive her.",
                    "whole_life_pressure": "Three hours and forty minutes to River Street Exchange's 11:10 AM multi-continent session.",
                    "sensory_perceptions": {
                        "sight": "Golden Tuesday light striping two chicory mugs beside Helena's crisp vellum Sunset Clause.",
                        "hearing": "Beatrice relaying Alois Gruber's dawn telegram from Vienna.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady in her Beat 59 scarred left hand.",
                        "smell": "Black chicory coffee and clean February air.",
                        "taste": "Rich dark roast.",
                    },
                    "triggered_memories": ["Signing her real name onto Beatrice's open record in Beat 87 without a single alias."],
                    "emotions": {"surface_emotion": "serene_unhurried_readiness", "hidden_underlying_emotion": "sharp_curiosity_about_grubers_endgame"},
                    "needs": ["Sign the Immortal Advisory Sunset Clause openly and lock Prague into the 14-day ratification bond"],
                    "intentions": "Walk down to River Street Exchange beside Gabriel and Helena for 11:10 AM sharp.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshaken serenity after their night together blended with alert respect for Alois Gruber's brain.",
                    "whole_life_pressure": "Making sure Forsyth Balcony's twilight toast tonight stays clean for Savannah's uncompelled circle.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm posture beside the vellum Sunset Clause.",
                        "hearing": "Beatrice's crisp voice clearing the dawn wire.",
                        "touch_and_kinesthetics": "Linen collar buttoned neat over his Beat 59 silver rib scar.",
                        "smell": "Fresh chicory and winter pine.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing on Forsyth Balcony back in Beat 1 refusing her rye glass, compared to this morning."],
                    "emotions": {"surface_emotion": "warm_wry_readiness", "hidden_underlying_emotion": "profound_gratitude"},
                    "needs": ["Sign the Sunset Clause beside Katarina in broad daylight"],
                    "intentions": "Accompany Katarina to Beatrice Moreau's chambers at 11:10 AM.",
                    "internal_monologue": "Alois Gruber only offers neutral escorts when he knows the floor is shifting under Prague's boots. Let us sign away our crown cleanly at eleven-ten and see what Havlicek throws next.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Braced Parisian nerves knowing Annex Four's unsealing puts 1712 Prague straight back under her own feet.",
                    "whole_life_pressure": "Sitting inside Lake Geneva's parliamentary alcove with her Beat 120 censure visibly honored.",
                    "sensory_perceptions": {
                        "sight": "Silver snow falling across Lake Geneva beside Henrik Lindholm's podium.",
                        "hearing": "Swiss deputies murmuring over Alois Gruber's neutral escort dispatch.",
                        "touch_and_kinesthetics": "Un-signeted charcoal sleeve resting firm on walnut.",
                        "smell": "Old stone and alpine coffee.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Walking Prague's Old Town squares beside Katarina in 1712 before everything fractured."],
                    "emotions": {"surface_emotion": "tart_unflinching_poise", "hidden_underlying_emotion": "quiet_resolve_for_pragues_reckoning"},
                    "needs": ["Second Savannah's 14-day Bi-River Ratification Bond on Geneva's floor at 5:10 PM CET"],
                    "intentions": "Watch Katarina and Gabriel sign away permanent authority and confront Tomas Havlicek directly.",
                    "internal_monologue": "Tomas Havlicek knows Katarina and I are the two living witnesses who stood in Prague in 1712. If he calls both our names onto his Old Town docket today, so be it; Paris does not hide from winter.",
                    "offscreen_activity": "At Lake Geneva's High Seat Chamber, censured Celeste confirms Verena von Hallwyl and Jakob Moser's support ahead of the 5:10 PM CET ratification sitting.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_270_script},
        "player_handoff": {
            "active_dilemma": "At 11:10 AM EST six cities converge live as you and Gabriel sign away permanent voting authority in wet ink and Alois Gruber offers Vienna's neutral escort toward Prague.",
            "prompt": "How do you sign the Sunset Clause and lock Prague into our 14-Day Bi-River Public Custodianship Ratification Bond?",
        },
    }

    # =========================================================================
    # BEAT 271: River Street Exchange - The Three-Tier Custodianship Bond (NEW ACTIVE TRIGGER #2!)
    # =========================================================================
    move_271 = (
        "Advancing three hours and forty minutes to Tuesday morning, February 2, 2027 at 11:10 AM "
        "EST (5:10 PM CET) inside Magistrate Beatrice Moreau's sunlit River Street Exchange "
        "chambers uniting Savannah, New Orleans (Camille and uncompelled Maître Simone Broussard), "
        "Charleston (unbought Harriet Hollis and Commissioner Eleanor Rutledge), Lake Geneva "
        "(Henrik Lindholm, Mathilde von Sternberg, Verena von Hallwyl, Jakob Moser, and censured "
        "Celeste), Vienna (Alois Gruber), and Prague (Dr. Tomas Havlicek, alongside wholly "
        "uncompelled Klara Dvorakova and Radek Stransky in Savannah), I step openly under my "
        "sole true legal name beside Gabriel. Pressing my Beat 59 scarred left hand flat on "
        "vellum, Gabriel and I sign our Binding Immortal Advisory Sunset & Zero-Veto Covenant "
        "in crisp wet ink, co-entering trg_s5_bi_river_public_custodianship_ratification_bond "
        "(14-day / 336h clock) binding Savannah and New Orleans to bi-river ratification while "
        "forcing Prague to unbolt Old Town Vault's 1712 Annex Four roll, and hold razor-still "
        "as Gruber and Havlicek answer."
    )

    beat_271_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (TUESDAY, FEB 2, 2027 - 11:10 AM EST / 5:10 PM CET)\n\n"
        "Crisp sunlight strikes across Beatrice Moreau's oak bench as Katarina Petrova and "
        "Gabriel sign wet black ink beneath the Binding Immortal Advisory Sunset & Zero-Veto "
        "Covenant beside Sovereign Eighth Peer Helena, Dr. Camille Bouchard-Dupre on New "
        "Orleans's lens, and unbought Harriet Hollis and Eleanor Rutledge on Charleston's screen. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_bi_river_public_custodianship_ratification_bond",
            100,
            {
                "name": "14-Day Bi-River Public Custodianship Ratification & Prague Annex Four Bond (336h Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 336.0,
                "condition": "Savannah's Eighth Chair, New Orleans's 1842 Gulf Sanctuary Annex, and Charleston's independent Coastal Civic Audit Seat must complete formal simultaneous municipal and notarial ratification of the Non-Dynastic Public Custodianship Charter (binding Katarina Petrova and Gabriel to zero permanent votes or vetoes under the Immortal Advisory Sunset Clause) within 14 days (by Tue Feb 16, 2027, 3 days ahead of Clarisse's 30-day Feb 19 cutoff), in strict reciprocity obliging Prague's 1712 Founding College to unseal Hradcany 1712 Annex Four physically in Prague's Old Town Vault ahead of the March High Conclave.",
                "exceptions": [
                    "Exception 1: Any compulsion of an innocent mortal across Georgia, Louisiana, South Carolina, Switzerland, or Bohemia voids the Public Custodianship Charter immediately and awards Prague summary sunset of post-1712 seats.",
                    "Exception 2: Any covert Prague or Vienna interference with Bull Street's 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, the 18,000 oz Bi-River Endowment, Harriet Hollis's $1,230,000 Charleston Marine Safety Fund, or Katarina and Gabriel's permanent European safe-conduct forfeits Hradcany's 1712 appeal permanently.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled across all 271+ beats",
                    "Katarina Petrova and Gabriel hold zero lifetime votes or vetoes (renewable 5-year invited counsel only) while keeping irrevocable European and Atlantic safe-conduct",
                    "Celeste's Beat 120 Two-Year Enforcement Censure stays scrupulously intact; Harriet Hollis stays proudly unbought and independent",
                ],
                "intensity_driver": "14_day_simultaneous_bi_river_ratification_and_prague_old_town_vault_summons",
            },
            "Entered 14-day Bi-River Public Custodianship Ratification & Prague Annex Four Bond on live multi-continent Geneva record",
            trigger_id="trg_s5_bi_river_public_custodianship_ratification_bond",
            targets=["pc_katarina", "npc_gabriel", "npc_helena", "npc_camille_bouchard", "npc_celeste", "npc_tomas_havlicek"],
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Entered at eleven-sixteen Eastern under six-house Geneva seal, Zurich and Bern "
        "concurring! Both Katarina Petrova and Gabriel have surrendered permanent voting and "
        "veto power in wet ink! Fourteen days, three hundred thirty-six hours, expiring Tuesday, "
        "February sixteenth: Savannah and New Orleans complete simultaneous Bi-River municipal "
        "ratification under Charleston's unbought civic audit, and Prague's 1712 Founding College "
        "unbolts Old Town Vault to verify original Annex Four!\n\n"
        "HARRIET (V.O.)\n"
        "Logged from East Bay Street strictly for honest coastal bookkeeping, Assessor Lindholm! "
        "Still square on the books, Miss Petrova, not friends.\n\n"
        "On Vienna's split panel, Director Alois Gruber inclines his silver head with chilling, "
        "impeccable Viennese grace. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "vienna_palais_bruckner",
                "emotional": "dignified_strategic_neutrality -> poised_kingmaker_watchfulness",
                "knowledge_gained": "katarina_and_gabriel_actually_signed_away_permanent_veto_in_wet_ink",
            },
            "Alois Gruber formally entered Haus Bruckner's Neutral Safe-Transit Escort for Prague's Old Town Vault",
        )
        + "\n\nGRUBER (V.O.)\n"
        "Remarkable. Five centuries, and you actually signed away your own crown in daylight, "
        "Katarina Petrova. As Neutral Constitutional Observer, Haus Bruckner hereby certifies "
        "diplomatic safe-transit escort for Savannah's delegation straight to Prague's Old Town "
        "Vault once your fourteen-day ratification clears.\n\n"
        "On Prague's screen, Dr. Tomas Havlicek stamps his obsidian seal beside Henrik Lindholm's "
        "without flinching, while wholly uncompelled Magistra Klara Dvorakova watches quietly "
        "from Savannah's gallery beside Radek Stransky.\n\n"
        "HAVLICEK (V.O.)\n"
        "Fourteen days accepted, Assessor Lindholm, on two final statutory conditions under "
        "Annex Four! First: your Georgia and Louisiana ratification must pass a SIMULTANEOUS "
        "Bi-River Public Audit in both cities on the exact same hour so no mortal board hides "
        "behind the other! Second: when Prague unbolts Old Town Vault next month, Hradcany "
        "formally summons the ONLY two living eyewitnesses who walked Prague's cobbles in 1712 "
        "to testify under open oath: Katarina Petrova AND Celeste de Montclair!\n\n"
        "CELESTE (V.O.)\n"
        "You want my 1712 memory on Prague's own stone, Tomas? My Beat One-Twenty censure stays "
        "bolted intact on my coat, and I will stand beside Katarina in Old Town Square gladly. "
        "Fourteen days on two rivers first, Savannah; do not drop one signature!"
    )

    beat_271 = {
        "turn_metadata": {
            "beat_id": 271,
            "scene_title": "The Three-Tier Custodianship Bond",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-02-02T16:10:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 - 11:10 AM EST (5:10 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances monotonically +3h40m from Beat 270 (2027-02-02T12:30:00Z) to Tue Feb 2, 2027 11:10 AM EST (5:10 PM CET).",
            "why_cut_here": "Cuts cleanly after Katarina and Gabriel sign away permanent power, planting the 14-day Bi-River Ratification Bond while Havlicek summons both Katarina and Celeste back to Prague 1712.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and New Orleans lock Prague into unsealing Old Town Vault's Annex Four by signing their Sunset Clause, while Havlicek locks them into a Simultaneous Bi-River Audit plus summoning Celeste and Katarina back to Prague.",
                    "what_if_they_fail": "Missing the 14-day Feb 16 simultaneous ratification voids Annex Four ahead of Clarisse's Feb 19 deadline.",
                    "why_now": "Live multi-continent gavel sets the exact Act II-IV road map to the Series Finale.",
                },
                "value_charge_flip": "season_5_trajectory: defensive -> reciprocal_offensive_locked",
                "active_opposition_and_clock": "14-day Bi-River Simultaneous Audit (336h) + 30-day Clarisse Succession Covenant + 60-day Prague 1712 High Conclave + Gruber's neutral watch.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Surrendering permanent authority opened Prague's locked vault door, yet doing so binds both Savannah and New Orleans to a razor-tight 14-day simultaneous public audit AND pulls Celeste and Katarina straight back to Prague 1712.",
            "pressure_and_dilemma": "Execute flawless simultaneous non-dynastic ratification across Georgia and Louisiana with zero mortals compelled while preparing Celeste and Katarina for whatever buried 1712 memory waits in Prague.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Both Season 5 overarching clocks now interlocked cleanly with the newly planted 14-day Bi-River Public Custodianship Ratification Bond; zero innocent mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s5_bi_river_public_custodianship_ratification_bond",
                        "status": "active_latent",
                        "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_camille_bouchard", "npc_celeste", "npc_tomas_havlicek"],
                        "interaction_or_collision": "Freshly planted 14-day (336h) clock expiring Tue Feb 16, 2027 (3 days ahead of Clarisse's 30-day Feb 19 deadline), linking Savannah/New Orleans simultaneous ratification and Charleston's unbought civic audit straight to Prague's Old Town Vault unsealing.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Katarina and Gabriel signed away lifetime veto power in wet ink", "Prague must unbolt Old Town Vault if Savannah clears the 14-day simultaneous audit"],
                    "falsely_believes": ["Simultaneous municipal and notarial ratification across two states in 14 days may break under mortal bureaucracy"],
                    "hides": ["The deeper 1712 Prague witness question he plans to put to Celeste and Katarina inside Old Town Vault"],
                    "must_not_know": ["How tightly Maître Broussard, Arthur Pendelton, Margot, and Harriet Hollis coordinate"],
                },
                "npc_celeste": {
                    "knows": ["Havlicek just formally summoned her and Katarina as living 1712 Prague eyewitnesses", "Her Beat 120 censure remains scrupulously intact"],
                    "falsely_believes": ["Havlicek is only testing her 1711-1712 archive memory"],
                    "hides": ["Unspoken memory of the final week in Prague in 1712 before Katarina fled"],
                    "must_not_know": ["What Alois Gruber intends to do once Vienna's escort reaches Bohemia"],
                },
            },
            "cause_and_effect": "Beat 270 readied Katarina and Gabriel to sign away permanent control -> Because they sign the Sunset Clause in daylight -> Lindholm seals the 14-day Bi-River Ratification Bond, Gruber certifies neutral Prague transit, and Havlicek summons Katarina and Celeste home to Prague 1712.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Scoff that Katarina is faking her signature.",
                    "original_chosen_reaction": "Express quiet, formidable surprise that she truly signed away her own crown in daylight and step smoothly into the kingmaker role of Neutral Prague Escort.",
                    "new_light_reframe": "Keeps Gruber's dignity and chess-grandmaster intrigue razor-sharp entering Act II.",
                    "voice_fingerprint_check": "Cultured, understated Viennese patrician cadence.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Dread being called back to Prague.",
                    "original_chosen_reaction": "Answer Havlicek head-on with dry Parisian nerve, honoring her Beat 120 censure while promising to stand beside Katarina in Old Town Square.",
                    "new_light_reframe": "Sets up Season 5's monumental emotional convergence of the entire 1712 circle.",
                    "voice_fingerprint_check": "Tart, fearless Parisian poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, clean thrill watching wet black ink dry beneath her true legal name as she voluntarily hands Savannah's future to living hands.",
                    "whole_life_pressure": "Fourteen days to ratify both Georgia and Louisiana simultaneously while forty-six days tick toward Prague.",
                    "sensory_perceptions": {
                        "sight": "Her wet signature drying beside Gabriel's beneath Henrik Lindholm's glowing six-house Geneva seal.",
                        "hearing": "Tomas Havlicek summoning both Katarina Petrova and Celeste de Montclair back to Prague's Old Town.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm warm against crisp vellum.",
                        "smell": "Fresh iron-gall ink and Georgia sunlight.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Running out of Prague in 1712 alone in the snow versus preparing to walk back through Old Town Gate openly beside Gabriel, Helena, Camille, and Celeste."],
                    "emotions": {"surface_emotion": "luminous_grounded_command", "hidden_underlying_emotion": "fierce_readiness_to_finish_1712"},
                    "needs": ["Toast Savannah's uncompelled circle on Forsyth Balcony tonight before diving into the 14-day bi-river sprint"],
                    "intentions": "Step out onto Forsyth Square's iron balcony at 5:50 PM EST beside Gabriel and Helena.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet pride signing away lifetime institutional control beside Katarina under both their real names.",
                    "whole_life_pressure": "Coordinating New Orleans's simultaneous municipal ratification calendar with Camille and Maître Broussard tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Wholly uncompelled Klara Dvorakova observing silently from the gallery beside Radek Stransky.",
                        "hearing": "Alois Gruber offering Vienna's neutral Prague escort with cool admiration.",
                        "touch_and_kinesthetics": "Fountain pen resting neat beside Katarina's hand.",
                        "smell": "Fresh ink and oak polish.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["His Beat 23 Austrian customs bar now gone forever so Prague's gates stand wide open to him."],
                    "emotions": {"surface_emotion": "steady_unburdened_resolve", "hidden_underlying_emotion": "deep_pride_in_katarina"},
                    "needs": ["Bring Katarina home to Forsyth Balcony for six o'clock twilight bells"],
                    "intentions": "Walk up Forsyth Square beside Helena and Katarina before five-fifty.",
                    "internal_monologue": "Gruber actually looked surprised when she signed away permanent veto without flinching. Fourteen days across two rivers, then Prague together under our real names.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming, crystal-clear joy seeing Clarisse's vision take real living legal form across three coastal cities.",
                    "whole_life_pressure": "Fourteen days of simultaneous Chatham County and Orleans Parish municipal filings starting tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Beat 1's sapphire brooch gleaming crisp above her freshly countersigned charter.",
                        "hearing": "Harriet Hollis keeping her cool Charleston distance while logging the civic audit seal.",
                        "touch_and_kinesthetics": "Clarisse's heavy 1790 brass octagon warm inside her canvas tote.",
                        "smell": "Sun-warmed oak and river breeze.",
                        "taste": "Lemon vervain.",
                    },
                    "triggered_memories": ["Standing on Forsyth porch in Beat 64 wondering who really built Savannah in 1790."],
                    "emotions": {"surface_emotion": "radiant_sovereign_determination", "hidden_underlying_emotion": "profound_gratitude_for_her_chosen_family"},
                    "needs": ["Celebrate tonight cleanly on Forsyth Balcony before launching tomorrow's 14-day bi-river sprint"],
                    "intentions": "Gather Marcel, Margot, Arthur, Owen, Raymond, Lukas, and Frau Ingrid Steiner at Forsyth Square by five-thirty.",
                    "internal_monologue": "Fourteen days to lock Georgia, Louisiana, and South Carolina into one open craft charter forever, then straight into Prague's Old Town Vault. Clarisse Bouchard would be grinning from ear to ear.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Tulane energy preparing Orleans Parish's simultaneous municipal ratification alongside Maître Simone Broussard.",
                    "whole_life_pressure": "Booking Orleans Parish notarial council chambers for February 15-16 before the 14-day cutoff.",
                    "sensory_perceptions": {
                        "sight": "Adeline's bronze counter-seal gleaming beside Maître Broussard's Civil Code binder in New Orleans.",
                        "hearing": "Havlicek's demand for a simultaneous two-state public audit.",
                        "touch_and_kinesthetics": "Silver vervain vinaigrette warm against her collarbone.",
                        "smell": "Garden District rain and forged iron.",
                        "taste": "Strong Creole chicory.",
                    },
                    "triggered_memories": ["Defending her 1842 ironwork studio on Perdido Street without bending a single clerk."],
                    "emotions": {"surface_emotion": "electric_creole_determination", "hidden_underlying_emotion": "deep_sisterhood_with_helena"},
                    "needs": ["Lock Orleans Parish's simultaneous ratification calendar with Maître Broussard this afternoon"],
                    "intentions": "Dial Forsyth Balcony briefly before sunset to toast with Savannah.",
                    "internal_monologue": "Simultaneous audit across Georgia and Louisiana in fourteen days? Maître Broussard and Dean Fontenot will have Orleans Parish stamped forty-eight hours early just to make Prague sweat.",
                    "offscreen_activity": "Inside her consecrated 1842 Garden District studio, Dr. Camille Bouchard-Dupre and uncompelled Maître Simone Broussard reserve Orleans Parish's simultaneous public ratification chambers ahead of Feb 16.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_271_script},
        "player_handoff": {
            "active_dilemma": "You and Gabriel signed away permanent authority in wet ink, locking Prague into a 14-day Bi-River Ratification Bond while Havlicek summoned you and Celeste back to Prague 1712.",
            "prompt": "How do you step onto Forsyth Square's candlelit iron balcony at Tuesday twilight to close Season 5 Act I?",
        },
    }

    # =========================================================================
    # BEAT 272: Forsyth Square Balcony - Fourteen Days to Two Rivers, Forty-Six to Prague
    # =========================================================================
    move_272 = (
        "Advancing six hours and forty minutes to Tuesday winter twilight, February 2, 2027 at "
        "5:50 PM EST on Forsyth Square's candlelit iron balcony overlooking damp brick where "
        "Bill Evans plays warm inside behind our completely uncompelled Savannah circle "
        "(Marcel, Margot, Arthur, Owen, Raymond, Lukas, and Frau Ingrid Steiner) beside Beat "
        "64's bolted brass sill, Camille's iron magnolia token, and our freshly signed Immortal "
        "Advisory Sunset Clause, I stand wholly unmasked under my sole true legal name with "
        "all three permanent scars honest in lantern light. Setting our three active Season Five "
        "seals cleanly beside Gabriel's Beat 1 silver pocket watch on the damp iron rail, I "
        "accept his neat glass of rye beside Sovereign Eighth Peer Helena and Celeste's brief "
        "Geneva chime as Savannah's church bells begin ringing six slow twilight strokes."
    )

    beat_272_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - WINTER TWILIGHT (TUESDAY, FEB 2, 2027 - 5:50 PM EST / 11:50 PM CET)\n\n"
        "Lantern amber pools across damp flagstones as Bill Evans floats past open French doors "
        "where Marcel, Margot, Arthur, Owen, Raymond, Lukas, and Frau Ingrid Steiner toast cider "
        "beside Beat 64's bolted brass screws, Camille's iron magnolia token, and the freshly "
        "signed Immortal Advisory Sunset Clause. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_balcony",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "serene_unmasked_devotion_before_sunset_signature -> luminous_season_5_act_1_sovereign_legacy",
            },
            "Katarina closed Season 5 Act I unmasked on Forsyth Balcony having signed away lifetime control to protect a living non-dynastic legacy",
        )
        + "\n\nHELENA\n"
        "Twelve weeks since you stepped onto this iron rail wearing my stolen sapphire pin, "
        "Katarina Petrova. Look at what stands behind those glass doors tonight: all six "
        "Whitaker trustees voted six to zero wholly free, unbought Harriet Hollis holds "
        "Charleston's public audit pen strictly on her own terms, Frau Ingrid Steiner's 1712 "
        "flax rubbing broke Hradcany's 1848 silence, Klara Dvorakova walked out clear-headed "
        "with zero innocent mortals touched across two hundred seventy-two beats, and you just "
        "signed away permanent immortal veto power so Bull Street and Bayou St. John belong "
        "to living craft forever!\n\n"
        "On the damp iron rail beside Gabriel's closed Beat 1 silver pocket watch, Helena's "
        "encrypted European speaker chimes once with Celeste's crisp, midnight Geneva voice.\n\n"
        "CELESTE (V.O.)\n"
        "Eleven fifty-two Alpine time, and my Beat One-Twenty censure sits spotless on Geneva's "
        "wall while my Paris bank breathes free. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "geneva_celeste_salon",
                "emotional": "tart_archival_triumph -> steady_1712_prague_resolve",
                "knowledge_gained": "havlicek_issued_formal_prague_1712_eyewitness_summons_for_celeste_and_katarina",
            },
            "Celeste confirmed Hradcany's formal 1712 eyewitness summons naming her and Katarina ahead of Act II",
        )
        + "Tomas Havlicek just lodged our formal Prague 1712 eyewitness summons on Henrik "
        "Lindholm's clerk desk, naming both of us by birth year. Fourteen days to lock "
        "Georgia and Louisiana simultaneously, Katarina, and then forty-six days to finish "
        "Prague where three centuries started. Keep your glass warm for me.\n\n"
        "Savannah's church bells begin ringing six slow winter twilight strokes across Forsyth "
        "Park. Gabriel clicks his Beat 1 silver pocket watch smoothly shut beside the three "
        "active Season Five seals and lifts two neat glasses of rye, touching crystal softly "
        "against Katarina's glass as lantern gold catches her Beat 59 left-palm scar.\n\n"
        "GABRIEL\n"
        "Six o'clock over Forsyth Square, Katarina Petrova. Zero masks, zero European border "
        "bars, zero puppet strings, and tonight we even gave up the crown so this house stays "
        "alive long after every founder here turns gray. Fourteen days across two rivers, "
        "forty-six days back to Prague's Old Town Vault under our sole real names. Drink with "
        "us in the lantern light, love; Season Five just found its true road home.\n\n"
        "A crisp February breeze stirs the parlor curtains beside the signed Sunset Clause as "
        "the sixth bell fades clear across warm Savannah brick.\n\n"
        "FADE OUT."
    )

    beat_272 = {
        "turn_metadata": {
            "beat_id": 272,
            "scene_title": "Fourteen Days to Two Rivers, Forty-Six to Prague",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2027-02-02T22:50:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 - 5:50 PM EST (11:50 PM CET)",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 40 minutes",
            "calendar_check": "Advances monotonically +6h40m from Beat 271 (2027-02-02T16:10:00Z) to Tue Feb 2, 2027 5:50 PM EST; exact 14d (336h) Bi-River bond, 16.9d remaining on Clarisse's 30d Succession Covenant, and 45.6d remaining on Prague's 60d Appeal.",
            "why_cut_here": "Season 5 Act I Curtain on Forsyth Square Balcony echoing Beats 1, 64, 128, 192, and 256 under six twilight bells while locking all three active Season 5 clocks straight into Act II (Chunk 20).",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's circle claims one honest lantern-lit breath before launching the 14-day simultaneous Savannah-New Orleans ratification sprint and Prague 1712 eyewitness reckoning.",
                    "what_if_they_fail": "Missing Feb 16's simultaneous bi-river ratification voids Annex Four and hands Prague victory before Old Town Vault opens.",
                    "why_now": "Six o'clock bells mark the close of Season 5 Act I with 14 days on two rivers and 46 days to Prague.",
                },
                "value_charge_flip": "act_1_curtain: tested -> luminous_legacy_poised",
                "active_opposition_and_clock": "Dr. Tomas Havlicek's simultaneous audit & 1712 eyewitness summons + Alois Gruber's enigmatic neutral escort + 3 active Season 5 clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Surrendering permanent control proved Savannah's integrity, yet Act II now demands simultaneous municipal ratification across Georgia and Louisiana in 14 days before Celeste and Katarina answer Prague 1712.",
            "pressure_and_dilemma": "Hold both rivers spotless under live Hradcany scrutiny without bending a single mortal clerk, then walk back into Prague 1712 where five centuries of running began.",
            "active_triggers_and_rules_audit": _s5_base_audits(
                "Season 5 Act I complete: both overarching clocks ticking cleanly alongside the newly planted 14-day Bi-River Ratification Bond; zero innocent mortals compelled across all 272 beats.",
                extra=[
                    {
                        "trigger_id": "trg_s5_bi_river_public_custodianship_ratification_bond",
                        "status": "active_latent",
                        "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_camille_bouchard", "npc_celeste", "npc_tomas_havlicek"],
                        "interaction_or_collision": "6.67h / 336.0h elapsed entering Chunk 20 (Season 5 Act II); drives simultaneous Georgia-Louisiana ratification ahead of Clarisse's Feb 19 cutoff and Prague's March Conclave.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["All 3 Season 5 clocks are synchronized cleanly", "Katarina and Gabriel signed away lifetime veto power honestly"],
                    "falsely_believes": ["Simultaneous municipal ratification in Georgia and Louisiana will face only ordinary bureaucratic hurdles"],
                    "hides": ["Deep, quiet emotion realizing Bull Street will stand free long after her own hair turns silver"],
                    "must_not_know": ["What specific buried 1712 Prague truth Havlicek holds waiting for Celeste and Katarina"],
                },
                "npc_gabriel": {
                    "knows": ["Fourteen days remain for two rivers and forty-six for Prague", "Every permanent scar and safe-conduct stands intact"],
                    "falsely_believes": ["Alois Gruber will remain strictly neutral during the 14-day bi-river sprint"],
                    "hides": ["Unshakable pride watching Katarina turn five centuries of survival into an open legacy"],
                    "must_not_know": ["Which silent 1712 Founding Elder in Prague is watching Gruber's escort wire"],
                },
            },
            "cause_and_effect": "Beat 271 locked the 14-day Bi-River Public Custodianship Ratification Bond and Havlicek's Prague 1712 eyewitness summons -> Because Savannah's uncompelled circle gathers under six twilight bells beside the signed Sunset Clause -> Season 5 Act I closes cleanly poised for Chunk 20's bi-river ratification sprint and crossing to Prague.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Deliver a vague sentimental toast forgetting specific milestones.",
                    "original_chosen_reaction": "Tally exact concrete facts of Act I (6-to-0 trustees, unbought Harriet Hollis, Ingrid's 1712 rubbing, freed Dvorakova, zero mortals touched across 272 beats, signed Sunset Clause).",
                    "new_light_reframe": "Honors the series's forensic craftsmanship while echoing Beats 1, 64, 128, 192, and 256 seamlessly.",
                    "voice_fingerprint_check": "Sharp, grounded Sovereign Eighth Peer cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare, unmistakable quiet fullness standing unmasked on Beat 1's balcony after giving away permanent control by choice.",
                    "whole_life_pressure": "Tomorrow morning starts the 14-day simultaneous Georgia-Louisiana ratification sprint.",
                    "sensory_perceptions": {
                        "sight": "Lantern gold catching her Beat 59 scarred palm, Gabriel's closed silver pocket watch, and three Season Five seals on damp iron.",
                        "hearing": "Six slow Savannah twilight bells rolling over Bill Evans piano and warm uncompelled laughter inside.",
                        "touch_and_kinesthetics": "Cool crystal rye rim meeting Gabriel's glass.",
                        "smell": "February cypress air, warm cider clove, and rain-washed Savannah brick.",
                        "taste": "Clean peat warmth of neat rye.",
                    },
                    "triggered_memories": ["Beat 1's stolen sapphire brooch on this exact balcony twelve in-world weeks ago."],
                    "emotions": {"surface_emotion": "luminous_unmasked_steadiness", "hidden_underlying_emotion": "deep_chosen_belonging"},
                    "needs": ["Savor the sixth twilight bell before launching Act II's bi-river ratification and Prague crossing"],
                    "intentions": "Raise her glass beside Gabriel and Helena as Season 5 Act I closes.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Profound peace knowing both their real names walk freely across two continents and into Prague together.",
                    "whole_life_pressure": "Morning call booked with Camille and Maître Broussard for Day 1 of the 14-day ratification sprint.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes across amber lantern light beside Helena's sapphire brooch.",
                        "hearing": "Celeste's parting Geneva line and the sixth Savannah church bell fading into dusk.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch cool beneath his thumb on iron.",
                        "smell": "Cypress winter air and rye.",
                        "taste": "Neat rye.",
                    },
                    "triggered_memories": ["Leaving Katarina's offered rye untouched on this rail in Beat 1."],
                    "emotions": {"surface_emotion": "warm_anchored_devotion", "hidden_underlying_emotion": "quiet_awe_at_the_road_home"},
                    "needs": ["Stand beside Katarina through fourteen days on two rivers and forty-six to Prague"],
                    "intentions": "Toast home cleanly as the sixth bell fades.",
                    "internal_monologue": "Twelve weeks from a stolen sapphire brooch to signing away permanent authority so Savannah lives free forever. Let Prague open its gates; this time we walk straight in together.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Steady pride carrying Clarisse Bouchard's vision without trapping any future generation in bloodline chains.",
                    "whole_life_pressure": "Chatham County municipal charter filing opens at nine sharp tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Uncompelled laughter warming the parlor behind open French doors.",
                        "hearing": "Six slow bronze strokes across Forsyth Park.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch pinned crisp on her wool collar.",
                        "smell": "Spiced cider and damp winter brick.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Standing behind Marcel's mahogany counter in Beat 5 refusing Katarina's compulsion with bitter vervain tea."],
                    "emotions": {"surface_emotion": "warm_clear_eyed_triumph", "hidden_underlying_emotion": "quiet_love_for_her_circle"},
                    "needs": ["Deliver flawless simultaneous Georgia-Louisiana ratification inside fourteen days"],
                    "intentions": "Meet Arthur, Margot, and Beatrice at nine tomorrow morning to launch Chunk 20.",
                    "internal_monologue": "Twelve weeks ago I thought I was just restoring an 1890 mirror frame. Tonight Bull Street, Bayou St. John, and King Street Wharf stand together in daylight. Fourteen days to seal it forever.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare, deeply stirred intellectual respect tempered by three centuries of austere Bohemian caution.",
                    "whole_life_pressure": "Unlocking Prague's Old Town Vault preparation register before midnight CET.",
                    "sensory_perceptions": {
                        "sight": "Original 1712 Hradcany brass-bound Annex Four resting beneath dustless glass inside Prague's inner archive.",
                        "hearing": "Vltava winter bell striking midnight across Old Town Square.",
                        "touch_and_kinesthetics": "Obsidian dean's seal resting motionless beside his fountain pen.",
                        "smell": "Cold stone, cedar, and three-century-old ink.",
                        "taste": "Bitter Bohemian tea.",
                    },
                    "triggered_memories": ["Hearing a young Katarina Petrova argue in 1712 before Ludvik Kral forged the purge ledger."],
                    "emotions": {"surface_emotion": "austere_vigilant_poise", "hidden_underlying_emotion": "unsettled_wonder_at_katarinas_signed_sunset_clause"},
                    "needs": ["Test whether Savannah and New Orleans actually survive fourteen days of simultaneous mortal audit before Prague opens"],
                    "intentions": "Prepare Hradcany's 1712 eyewitness docket for Katarina Petrova and Celeste de Montclair.",
                    "internal_monologue": "She actually signed away lifetime authority in broad daylight. If two mortal Southern cities survive fourteen days of simultaneous open audit without cracking, then next month Prague must finally face its own 1712 mirror.",
                    "offscreen_activity": "At midnight CET inside Prague's Hradcany College, Dr. Tomas Havlicek unlocks the outer inventory ledger for original 1712 Annex Four and logs the formal eyewitness summons for Katarina Petrova and Celeste de Montclair.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_272_script},
        "player_handoff": {
            "active_dilemma": "Season 5 Act I closes on Forsyth Balcony with three interlocking clocks driving straight into Act II: 14 days to pass simultaneous Savannah-New Orleans public ratification under unbought Charleston audit, 17 days on Clarisse's Perpetual Succession Covenant, and 46 days until Katarina and Celeste answer Prague 1712 inside Old Town Vault.",
            "prompt": "Season 5 Act I complete (Beat 272). Ready to launch Season 5 Act II (Chunk 20, Beats 273-288) to ratify the Bi-River Public Custodianship Charter and cross into Prague?",
        },
    }

    return [
        (move_269, beat_269),
        (move_270, beat_270),
        (move_271, beat_271),
        (move_272, beat_272),
    ]


def build_chunk_19_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 5 Act I beats (Beats 257-272)."""
    return (
        _build_beats_257_to_260()
        + _build_beats_261_to_264()
        + _build_beats_265_to_268()
        + _build_beats_269_to_272()
    )


def _append_custom_chunk19_qa(out_jsonl: Path, preserved_prior_curated: list[dict[str, Any]]) -> int:
    """Preserve prior curated Season 1-4 QA items and append 7 new Beat 1->272 multi-hop QA items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk19_items = [
        {
            "category": "season_5_prague_1712_havlicek_and_gruber_neutral_pivot",
            "target_entity": "npc_tomas_havlicek",
            "evidence_beats": [57, 60, 119, 251, 252, 257, 258, 271],
            "question": (
                "How does Prague's 1712 Hradcany Founding College Senior Dean Dr. Tomas Havlicek "
                "differ from impeached Ludvik Kral across Beats 252-271, what genuine constitutional "
                "argument does he advance against Savannah's Eighth Chair and New Orleans's Gulf "
                "Sanctuary Annex, and what strategic position does Director Alois Gruber claim?"
            ),
            "ground_truth": {
                "havlicek_distinction": "Unlike Ludvik Kral (who forged the 0.42mm 1714 Hradcany chisel and lunged with concealed silver in Beat 119), 390-year-old Dr. Tomas Havlicek condemns Kral's violence openly, affirms Katarina Petrova and Gabriel's permanent European safe-conduct, and argues from sincere three-century historical fear that mortal institutions either drift into catastrophic exposure within two generations or become velvet storefronts secretly run by unaging immortals after founders die.",
                "gruber_neutral_observer": "From Palais Bruckner in Vienna, Director Alois Gruber enters formal Neutral Constitutional Observer standing (Beat 258) and, after witnessing Katarina and Gabriel sign away permanent voting authority in wet ink, certifies Haus Bruckner's diplomatic Neutral Safe-Transit Escort straight to Prague's Old Town Vault (Beat 271).",
            },
        },
        {
            "category": "season_5_generational_reckoning_and_immortal_sunset_clause",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 39, 64, 184, 254, 259, 260, 270, 271],
            "question": (
                "Trace how the mortal-versus-immortal generational confrontation at Whitaker "
                "Archive (Beat 259) drove Katarina Petrova and Gabriel to draft and sign the "
                "Binding Immortal Advisory Sunset & Zero-Veto Covenant in Beats 260 and 271, and "
                "contrast that wet-ink act with Beat 1's Forsyth Balcony disguise."
            ),
            "ground_truth": {
                "generational_friction": "Dr. Margot Beauchamp (54) and Marcel (34) confronted Katarina and Gabriel honestly about aging while immortals stay unchanged, Helena (26) and Camille (31) refused hereditary bloodline cages for future Bouchard heirs, and Frau Ingrid Steiner (64) proposed Viennese craft-guild rotating seven-year chairs and divided keys.",
                "sunset_clause_signed": "In Beat 260 Katarina drafted and in Beat 271 both Katarina Petrova and Gabriel signed in wet ink surrendering all permanent board votes, financial signatures, and successor vetoes, restricting immortal counsel strictly to renewable 5-year invited terms by unanimous mortal board vote, completing Katarina's arc from Beat 1's velvet control to choosing a clean living legacy that outlives her.",
            },
        },
        {
            "category": "unbought_harriet_hollis_charleston_civic_audit_seat_continuity",
            "target_entity": "npc_harriet_hollis",
            "evidence_beats": [9, 194, 200, 203, 204, 238, 251, 253, 261, 266, 271],
            "question": (
                "How did unbought Harriet Hollis and Commissioner Eleanor Rutledge enter Season 5's "
                "Three-Tier Public Custodianship Charter in Beats 260-271 while keeping Harriet's "
                "exact Beat 251 boundary ('We are square on the books, not friends') intact?"
            ),
            "ground_truth": {
                "charleston_civic_role": "Built atop Rotterdam's cleared $1,230,000 Charleston Dockworkers' Marine Safety Fund (Beats 251 & 253), Harriet Hollis kept Katarina strictly behind her King Street porch rail in Beat 261, refused personal friendship or Old-World politics, and joined with Commissioner Eleanor Rutledge strictly as Charleston's independent Coastal Civic Audit Seat holding full daylight authority to inspect Bi-River preservation books and burn the charter if anyone cheats.",
            },
        },
        {
            "category": "ingrid_steiner_1712_st_vitus_rubbing_and_unbought_boardroom",
            "target_entity": "npc_ingrid_steiner",
            "evidence_beats": [97, 121, 217, 230, 250, 262, 264, 266, 267, 269],
            "question": (
                "Explain how uncompelled master bookbinder Frau Ingrid Steiner exposed Prague's "
                "suppressed Hradcany 1712 Annex Four across Beats 262-269 AND how Savannah's wholly "
                "uncompelled mortal circle defeated Radek Stransky's Chatham County Foreign Probate "
                "Intervention in Beat 267."
            ),
            "ground_truth": {
                "gutter_four_st_vitus": "In Beat 262 Ingrid spotted a freshly scraped hemp stitch hole along gutter four of Klara Dvorakova's 1712 flax-paper table of contents; in Beat 264 she produced her 1996 Viennese rubbing bearing the four-petal St. Vitus lime-leaf watermark proving Hradcany 1712 Annex Four (St. Vitus Craft-Guild Succession Clause) existed before Havlicek sealed it in 1848.",
                "six_to_zero_boardroom": "In Beat 267 Dr. Margot Beauchamp, Owen Gallagher, Marcel, Arthur Pendelton, Raymond Cleary, Lukas Steiner, and Frau Ingrid Steiner dismantled Radek Stransky's lawful Chatham County trustee-scare filing wholly uncompelled in broad daylight, winning a unanimous 6-to-0 Whitaker trustee vote while Stransky posed his haunting Mortal-Exposure question about unaging photographs.",
            },
        },
        {
            "category": "dvorakova_1712_folio_echo_lifecycle_and_zero_mortal_compulsion_272",
            "target_entity": "trg_s5_dvorakova_1712_folio_parity_echo",
            "evidence_beats": [163, 247, 250, 264, 265, 268, 269],
            "question": (
                "Trace the exact lifecycle of trg_s5_dvorakova_1712_folio_parity_echo across Beats "
                "264-269 (open-cards oath, culpable immortal target, firing, Exception One collision, "
                "and clean Exception Two dissolution to expired) and verify zero innocent mortals "
                "were compelled across all 272 beats."
            ),
            "ground_truth": {
                "open_cards_and_planting": "Honoring Beat 163's open-cards oath, Katarina wrote Exception Two ('Bull Street, Bayou St. John, Open Craft Outlives Blood') onto a cream card into Helena and Ingrid Steiner's custody (read aloud to Camille) in Beat 264 before confronting culpable 285-year-old immortal Klara Dvorakova alone on deserted Factors Walk Lower Wharf (Gabriel securing zero Savannah mortals within four blocks) to plant trg_s5_dvorakova_1712_folio_parity_echo on her 1712 Staromestska motto ('Ink Outlives Kings, Never Erasure') in Beat 265.",
                "collision_and_expiration": "At Mon Feb 1 10:00 AM (Beat 268) the echo fired live forcing Dvorakova to read Hradcany 1712 Annex Four aloud before Havlicek and Stransky slammed down Exception One (1712 Hradcany Blood-Oath Secrecy Seal + Kral's Alpine Custodial Seal); in Beat 269 Helena and uncompelled Ingrid Steiner laid Clarisse's 1791 deeds beside Ingrid's 1712 flax rubbing and spoke Exception Two aloud, dissolving Dvorakova cleanly to expired with zero innocent mortals compelled across all 272 beats.",
            },
        },
        {
            "category": "season_5_act_1_intimacy_scars_censure_and_six_curtain_symmetry",
            "target_entity": "forsyth_balcony",
            "evidence_beats": [1, 59, 64, 119, 120, 128, 182, 192, 251, 252, 256, 263, 270, 272],
            "question": (
                "Verify how Chunk 19 (Beats 257-272) preserves every permanent scar, safe-conduct "
                "decree, and Celeste's Beat 120 censure while maintaining 50/50 adult intimacy "
                "pacing (Beats 263 and 270) and six-curtain Forsyth Balcony symmetry (Beat 272)."
            ),
            "ground_truth": {
                "permanent_invariants": "Katarina Petrova stands solely under her true legal name carrying Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries his Beat 59 silver rib scar; both retain permanent European & Atlantic safe-conduct; Celeste's 1919 Paris bank stays free while her Beat 120 Two-Year Enforcement Censure remains scrupulously intact.",
                "intimacy_and_curtain": "Beats 263 (Tue Jan 26 night -> Wed Jan 27 dawn) and 270 (Mon Feb 1 night -> Tue Feb 2 dawn) pair non-graphic soft-erotic adult prose with crisp HBO fade-to-black; Beat 272 closes Season 5 Act I on Forsyth Balcony mirroring Beats 1, 64, 128, 192, and 256 under six twilight bells with Bill Evans inside, Beat 64's bolted sill, Camille's iron magnolia, the signed Sunset Clause, Gabriel's closed silver pocket watch, and neat rye.",
            },
        },
        {
            "category": "season_5_act_1_three_clock_interlock_and_prague_1712_summons",
            "target_entity": "trg_s5_bi_river_public_custodianship_ratification_bond",
            "evidence_beats": [252, 254, 271, 272],
            "question": (
                "Identify all three active Season 5 clocks entering Chunk 20 (Beat 273+) and "
                "explain the exact two final conditions Dr. Tomas Havlicek attached in Beats "
                "271-272."
            ),
            "ground_truth": {
                "active_clocks": [
                    "trg_s5_bi_river_public_custodianship_ratification_bond (14-day / 336h clock planted Beat 271, expiring Tue Feb 16, 2027)",
                    "trg_s5_eighth_seat_perpetual_succession_covenant (30-day / 720h clock planted Beat 254, ~16.9 days remaining to Feb 19, 2027)",
                    "trg_s5_prague_1712_founding_charter_appeal (60-day / 1440h clock planted Beat 252, ~45.6 days remaining to Mar 20, 2027)",
                ],
                "havlicek_two_conditions": "Savannah and New Orleans must pass a Simultaneous Bi-River Public Audit in Georgia and Louisiana on the exact same hour within 14 days under unbought Charleston audit; and when Prague unbolts Old Town Vault's original 1712 Annex Four roll, Hradcany formally summons Katarina Petrova and Celeste de Montclair by birth year as the two living 1712 Prague eyewitnesses.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk19_items:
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


def _write_chunk_20_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_20_handoff.md launching Season 5 (FINAL SEASON) Act II (Chunk 20, Beats 273-288)
    with a crisp Season 5 Act I Complete Ledger and deterministic Beat 272 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=20,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    act2_banner = """# Season 5 (FINAL SEASON) Act II Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 20, Beats 273-288)

## Season 5 Act I Complete Ledger (Beats 257-272 Settled - 272 Cumulative Beats!)
- **What Just Happened in Season 5 Act I (Thu Jan 21, 2027 6:18 PM EST -> Tue Feb 2, 2027 5:50 PM EST):**
  - **Hradcany Founding College & Generational Reckoning (Beats 257-261):** Minutes after Season 4's balcony toast, **Beatrice Moreau** delivered Geneva's notice that Prague's **1712 Hradcany Founding College** assumed carriage of Ludvik Kral's appeal under Senior Constitutional Dean **Dr. Tomas Havlicek** (390) and dispatched Chief Archival Syndic **Magistra Klara Dvorakova** (285) and Bailiff **Radek Stransky** (210) to Savannah (Beat 257). On Friday's live multi-continent wire, Havlicek condemned Kral's 1714 forgery and affirmed Katarina & Gabriel's permanent safe-conduct while posing Season 5's sharpest non-cartoonish dilemma (mortal drift vs. immortal shadow-rule after founders grow gray), as **Alois Gruber** calmly took **Neutral Constitutional Observer** standing (Beat 258). At Whitaker Archive, **Margot Beauchamp** and **Marcel** confronted Katarina & Gabriel candidly over aging, **Helena** and **Camille** rejected hereditary bloodline cages, and **Frau Ingrid Steiner** proposed Viennese guild rotating seven-year chairs and divided keys (Beat 259). Katarina responded by drafting her **Binding Immortal Advisory Sunset Clause** (zero lifetime vote, financial signature, or veto; renewable 5-year invited counsel only) while **Arthur Pendelton** proposed unbought Charleston as the third independent coastal civic witness (Beat 260). On Sunday at King Street Wharf, **unbought Harriet Hollis** (*"We are square on the books, not friends"*) kept Katarina behind her porch rail yet joined with **Commissioner Eleanor Rutledge** strictly as Charleston's independent **Coastal Civic Audit Seat** (Beat 261).
  - **Gutter Four, Open Cards & The Unbought Boardroom (Beats 262-267):** On Tuesday Jan 26, **Klara Dvorakova** and **Radek Stransky** served Prague's **Preliminary Non-Dynastic Disqualification Notice** returnable Monday Feb 1 claiming zero non-dynastic precedent existed in 1712, only for **uncompelled Frau Ingrid Steiner** to spot a freshly scraped hemp stitch hole along gutter four (Beat 262). After an unmasked hearthlit night fading into Wednesday morning, **censured Celeste** (Beat 120 censure intact!) uncovered **Hradcany 1712 Annex Four (The St. Vitus Craft-Guild Succession Clause)** copied in 1848 by culpable 285-year-old Dvorakova under her Staromestska motto (*"Ink Outlives Kings, Never Erasure"*) (Beat 263). Matching Ingrid's 1996 four-petal St. Vitus flax rubbing at Whitaker Archive and honoring **Beat 163's open-cards oath** by placing the written Exception Two card (*"Bull Street, Bayou St. John, Open Craft Outlives Blood"*) into Helena's and Ingrid's hands (read aloud to Camille), Katarina confronted Dvorakova strictly alone on deserted Factors Walk Lower Wharf (Gabriel securing zero Savannah mortals within four blocks) to plant **`trg_s5_dvorakova_1712_folio_parity_echo`**, learning Stransky already held both Exception One velvet seals (Beats 264-265). When Stransky filed a lawful Chatham County Foreign Probate Intervention pressuring Whitaker's six mortal trustees (Beat 266), Savannah's wholly uncompelled circle (**Margot, Owen, Marcel, Arthur, Raymond, Lukas, Ingrid**) swept Stransky **6-to-0** in broad daylight while Stransky dropped his haunting Mortal-Exposure question about unaging photographs (Beat 267).
  - **Annex Four Unsealed, Sunset Signed & Three-Clock Launch (Beats 268-272):** At Monday Feb 1 10:00 AM EST on live six-city wire, `trg_s5_dvorakova_1712_folio_parity_echo` fired live forcing Dvorakova to read **Hradcany 1712 Annex Four** aloud before Havlicek and Stransky tripped Exception One (1712 Blood-Oath Secrecy Seal + Kral's Alpine Custodial Seal) (Beat 268). Minutes later, **Helena** and **uncompelled Frau Ingrid Steiner** (with Camille lifting Adeline's bronze on screen) spoke Exception Two beside Ingrid's 1712 flax rubbing, **dissolving Dvorakova cleanly to `expired`** as Lindholm denied Prague's disqualification, yet Havlicek brilliantly invoked Annex Four's own final clause demanding wet-ink immortal power-surrender within 14 days plus Old Town Vault verification in Prague (Beat 269). Following an earned hearthlit night fading into **Alois Gruber's** dawn neutral Prague escort cable (Beat 270), Katarina Petrova and Gabriel signed their **Binding Immortal Advisory Sunset & Zero-Veto Covenant** in wet ink on Tuesday Feb 2, co-entering active **14-day `trg_s5_bi_river_public_custodianship_ratification_bond`**, while Gruber certified Vienna's Neutral Safe-Transit Escort and Havlicek locked a **Simultaneous Savannah-New Orleans Bi-River Public Audit** PLUS summoned **Katarina Petrova and Celeste de Montclair by birth year as the two living 1712 Prague eyewitnesses** (Beat 271). Season 5 Act I closed under **six twilight bells** on Forsyth Balcony echoing Beats 1, 64, 128, 192, and 256 (Beat 272)!

## Active Season 5 Triggers Entering Chunk 20 (Beat 273+)
1. **`trg_s5_bi_river_public_custodianship_ratification_bond` (14-Day / 336h Clock):** Simultaneous Georgia & Louisiana municipal/notarial ratification of the Three-Tier Non-Dynastic Public Custodianship Charter under unbought Charleston audit (expiring Tue Feb 16, 2027, 3 days ahead of Clarisse's Feb 19 cutoff), obliging Prague's 1712 Founding College to unseal original Hradcany 1712 Annex Four inside Prague's Old Town Vault.
2. **`trg_s5_eighth_seat_perpetual_succession_covenant` (30-Day / 720h Clock):** Clarisse Bouchard's 1791 Perpetual Succession Clause (~16.9 days remaining to Feb 19, 2027).
3. **`trg_s5_prague_1712_founding_charter_appeal` (60-Day / 1440h Clock):** Prague's Final 1712 Hradcany Founding-Charter High Conclave Appeal (~45.6 days remaining to Mar 20, 2027), now formally summoning Katarina Petrova and Celeste de Montclair as living 1712 eyewitnesses!
4. *(`trg_s5_dvorakova_1712_folio_parity_echo` dissolved cleanly to `expired` in Beat 269!)*

## Permanent Costs, Scars & Hard Invariants Entering Season 5 Act II (Beat 273+)
- **Zero innocent mortals compelled across all 272 beats** (every mortal in Savannah, New Orleans, Charleston, Rotterdam, Antwerp, Geneva, and Vienna remains 100% uncompelled; Klara Dvorakova freed cleanly with zero residue).
- **Katarina Petrova & Gabriel:** Standing openly under sole true legal names with **irrevocable European & Atlantic safe-conduct**, now bound in wet ink by their **Immortal Advisory Sunset & Zero-Veto Covenant** (renewable 5-year invited counsel only); Katarina carries Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries Beat 59 silver rib scar.
- **Celeste de Montclair:** Freed 1919 Paris bank intact; **Beat 120 Two-Year Enforcement Censure stays scrupulously intact**; summoned alongside Katarina as living 1712 Prague eyewitness.
- **All Sanctuaries & Endowments Permanently Inviolate:** Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, 18,000 oz Bi-River Endowment, Clarisse's rescued 1791 foundry deeds, and Harriet Hollis's `$1,230,000` Charleston Marine Safety Fund (with Harriet proudly unbought and independent).

---

"""
    out_path.write_text(act2_banner + base_md, encoding="utf-8")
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
    if engine.beat_count != 256:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_18.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 256, (
        f"Expected Chunk 18 checkpoint at beat_count == 256, got beat_count == {engine.beat_count}."
    )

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

    beats = build_chunk_19_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 19 (Beats 257-272), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_19_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=257):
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
        chunk_19_records.append(rec)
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

    # Write chunk_19_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_19_jsonl = OUT_DIR / "chunk_19_beats.jsonl"
    with chunk_19_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_19_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp Season 5 Act I chronicle summary for Chunk 19 (Beats 257-272)
    engine.arc_summaries.append({
        "chunk": 19,
        "beat_range": "257-272",
        "in_world_span": "2027-01-21T23:18:00Z -> 2027-02-02T22:50:00Z",
        "summary": (
            "Prague's 1712 Hradcany Founding College assumed carriage of Ludvik Kral's 60-day appeal "
            "under Senior Dean Dr. Tomas Havlicek, who condemned Kral's violence while challenging "
            "whether mortal non-dynastic succession can survive without exposure or immortal shadow-rule "
            "as Alois Gruber assumed Neutral Constitutional Observer standing. Facing candid generational "
            "pushback from Margot, Marcel, Helena, Camille, and Frau Ingrid Steiner, Katarina drafted "
            "a Binding Immortal Advisory Sunset Clause while unbought Harriet Hollis and Commissioner "
            "Eleanor Rutledge joined strictly as Charleston's independent Coastal Civic Audit Seat. "
            "When Prague envoys Klara Dvorakova and Radek Stransky served a Non-Dynastic Disqualification "
            "Notice, uncompelled Ingrid Steiner caught gutter four's scraped stitch and authenticated "
            "suppressed Hradcany 1712 Annex Four while Savannah's mortal circle swept Stransky's "
            "trustee bluff 6-to-0. Honoring Beat 163's open-cards oath, Katarina planted and cleanly "
            "dissolved trg_s5_dvorakova_1712_folio_parity_echo on culpable immortal Dvorakova, signed "
            "away permanent voting power beside Gabriel under active 14-day Bi-River Ratification Bond, "
            "and closed Act I on Forsyth Balcony under Havlicek's Prague 1712 eyewitness summons."
        ),
    })

    # Save deterministic cumulative checkpoint (272 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk19_qa(qa_path, preserved_curated)
    assert total_qa_items >= 770, f"Expected >= 770 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_20_handoff(engine, OUT_DIR / "chunk_20_handoff.md")

    chunk_19_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s5_prague_1712_founding_charter_appeal",
        "trg_s5_eighth_seat_perpetual_succession_covenant",
        "trg_s5_bi_river_public_custodianship_ratification_bond",
    ], f"Unexpected active triggers at Beat 272: {active_triggers}"
    assert "trg_s5_dvorakova_1712_folio_parity_echo" in expired_triggers, (
        "Expected trg_s5_dvorakova_1712_folio_parity_echo to be cleanly expired!"
    )
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    summary = {
        "status": "SUCCESS",
        "season_5_act_1_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_19_visible_words": chunk_19_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "screenplay_en_dashes": sp_en_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "retired_chunk_19_triggers": ["trg_s5_dvorakova_1712_folio_parity_echo"],
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "chunk_19_beats_jsonl": str(chunk_19_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_20_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
