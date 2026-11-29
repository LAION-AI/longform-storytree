#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 21 - Season 5 (Final Season) Act III (Beats 289-304) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 5 (Final Season) Act III: The Old Town Vault & The Eve of Vladislav Hall.
Resumes deterministically from the verified Chunk 20 Season 5 Act II checkpoint
(beat_count == 288) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_20.py if beat_count != 288 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 289-304) with strictly monotonic ISO timestamps from Friday
Feb 26, 2027 10:15 AM CET through Friday Mar 19, 2027 7:50 PM CET on Hradcany's
Vladislav Terrace (14 hours ahead of Sat Mar 20, 2027's Final High Conclave Series Finale),
validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes, keeps
zero innocent mortals compelled across all 304 beats, exposes Senior Bursar Jaroslav
Cerny's 1848 dummy roll inside Staromestska Klenotnice via uncompelled Master Binder
Vaclav Novotny's 1848-NOV blind colophon, fires trg_s5_cerny_old_town_vault_ledger_echo
(Beat 294) and dissolves it cleanly to expired via Gabriel and censured Celeste's
Exception Two ('Vltava, St. Vitus, Four Petals Unbroken') while unsealing authentic
Original Brass-Bound 1712 Annex Four (Beat 295), retires trg_s5_prague_old_town_vault_dual_key_compact
cleanly to expired on Fri Mar 5 (Beat 296), and plants TWO new Season 5 Act III triggers
(trg_s5_vladislav_1712_quorum_continuity_compact at Beat 296 & trg_s5_barta_1712_continuity_audit_echo
on culpable 410-year-old immortal Procurator Ondrej Barta at Beat 301 honoring Beat 163's
written open-cards oath) leading white-knuckle into the SERIES FINALE (Chunk 22, Beats 305-320).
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


def _s5_act3_audits(
    note: str,
    *,
    include_vault_compact: bool = True,
    vault_compact_status: str = "active_latent",
    include_cerny_echo: bool = True,
    cerny_echo_status: str = "active_latent",
    include_vladislav_compact: bool = False,
    vladislav_compact_status: str = "active_latent",
    include_barta_echo: bool = False,
    barta_echo_status: str = "active_latent",
) -> list[dict[str, Any]]:
    """Build deterministic audit rows for all currently active Season 5 Act III triggers."""
    rows: list[dict[str, Any]] = [
        {
            "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
            "interaction_or_collision": note,
        }
    ]
    if include_vault_compact:
        rows.append(
            {
                "trigger_id": "trg_s5_prague_old_town_vault_dual_key_compact",
                "status": vault_compact_status,
                "targets": [
                    "pc_katarina",
                    "npc_gabriel",
                    "npc_celeste",
                    "npc_tomas_havlicek",
                    "npc_jaroslav_cerny",
                    "npc_milada_kolarova",
                ],
                "interaction_or_collision": note,
            }
        )
    if include_cerny_echo:
        rows.append(
            {
                "trigger_id": "trg_s5_cerny_old_town_vault_ledger_echo",
                "status": cerny_echo_status,
                "targets": ["npc_jaroslav_cerny"],
                "interaction_or_collision": note,
            }
        )
    if include_vladislav_compact:
        rows.append(
            {
                "trigger_id": "trg_s5_vladislav_1712_quorum_continuity_compact",
                "status": vladislav_compact_status,
                "targets": [
                    "pc_katarina",
                    "npc_gabriel",
                    "npc_helena",
                    "npc_camille_bouchard",
                    "npc_celeste",
                    "npc_tomas_havlicek",
                    "npc_milada_kolarova",
                ],
                "interaction_or_collision": note,
            }
        )
    if include_barta_echo:
        rows.append(
            {
                "trigger_id": "trg_s5_barta_1712_continuity_audit_echo",
                "status": barta_echo_status,
                "targets": ["npc_ondrej_barta"],
                "interaction_or_collision": note,
            }
        )
    return rows


def _build_beats_289_to_292() -> list[tuple[str, dict[str, Any]]]:
    """Beats 289-292: Carolinum emergency hearing grants Ludvik Kral live Alpine video cross-examination
    for March 20 while locking Old Town Vault unbolting to Thu Mar 4; Sunday wire unites four cities
    over Mistr Jan Prochazka's 1712 glazier family and unbought Harriet Hollis's subpoena alert;
    Cerny tries imposing a 1712 candlelight-only rule to hide 1848-NOV before Gruber and Klara
    Dvorakova check him; and Katarina and Gabriel share an earned hearthlit eve before the vault."""

    # =========================================================================
    # BEAT 289: Hradcany Carolinum Cloister - The Alpine Video Motion
    # =========================================================================
    move_289 = (
        "Advancing eleven hours and twenty-five minutes from our snowy Mala Strana balcony to "
        "Friday morning, February 26, 2027 at 10:15 AM CET (4:15 AM EST) inside Hradcany's "
        "Carolinum Cloister beside Gabriel, censured Celeste, and Neutral Observer Alois Gruber, "
        "I take my seat openly under my sole true legal name opposite Dr. Tomas Havlicek, "
        "Arch-Notary Milada Kolarova, and Senior Bursar Jaroslav Cerny. Pressing Senior Assessor "
        "Henrik Lindholm on Lake Geneva's live screen not to let impeached Ludvik Kral's Alpine "
        "video petition stall our ten-day Old Town Vault unbolting past Friday March fifth, I "
        "watch closely as Kral's Zurich remand counsel makes his formal motion."
    )

    beat_289_script = (
        "INT. PRAGUE HRADCANY CAROLINUM CLOISTER - MORNING (FRIDAY, FEB 26, 2027 - 10:15 AM CET / 4:15 AM EST)\n\n"
        "Gray winter glare washes carved limestone arches. On Lake Geneva's glowing monitor sit "
        "Senior Assessor Henrik Lindholm, Grafin Mathilde von Sternberg, Frau Verena von Hallwyl, "
        "and Ratsherr Jakob Moser beside Zurich remand counsel Advocate Dr. Martin Zeman. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "prague_hradcany_carolinum_cloister",
                "emotional": "unmasked_prague_act_2_sovereign_readiness -> razor_procedural_vigilance",
            },
            "Katarina entered Carolinum Cloister openly to answer Ludvik Kral's Alpine video petition",
        )
        + "Across oak, Bursar Jaroslav Cerny taps his heavy 1712 iron vault keys.\n\n"
        "ZEMAN (V.O.)\n"
        "Thank you for convening promptly, Dean Havlicek and Assessor Lindholm. As accredited "
        "Swiss remand counsel for petitioner Ludvik Kral, I cite 1712 Hradcany Appeal Statute "
        "Four. My client's alpine iron sentence bars physical travel, NOT statutory cross-examination "
        "of adverse witnesses! We move for live secure video confrontation from Geneva's Alpine "
        "remand wing on Saturday, March twentieth!\n\n"
        "CELESTE\n"
        "Spare us Alpine legal manners, Doctor Zeman, and wipe that calm Austrian neutrality off "
        "your face, Alois Gruber! Three months ago Ludvik Kral lunged across Vienna marble with "
        "a hidden silver pin trying to kill Helena Bouchard, and now Vienna sits here smiling "
        "while his lawyer asks for a broadcast pulpit!\n\n"
        "GRUBER\n"
        "Lower your Parisian heat, Celeste; your Beat One-Twenty censure sits neat on your wool "
        "and Vienna wrote zero words of Zeman's motion. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "prague_hradcany_carolinum_cloister",
                "emotional": "poised_neutral_kingmaker_briefing -> glacial_procedural_lucidity",
                "knowledge_gained": "zeman_filed_live_alpine_video_motion_for_march_20",
            },
            "Alois Gruber defended his neutral observer line sharply against Celeste's accusation",
        )
        + "Granting a chained appellant controlled microphone access removes his sole ground for "
        "post-verdict nullification in Zurich.\n\n"
        "CERNY\n"
        "Precisely! And while Lake Geneva weighs March twentieth, I move that BOTH 1712 "
        "eyewitnesses, Katarina Petrova and censured Celeste, complete full blood-oath "
        "interrogation inside Staromestska Klenotnice BEFORE a single bronze tray opens! Let us "
        "see if Savannah still remembers every syllable before Friday March fifth expires at ten!\n\n"
        "KOLAROVA\n"
        "Stop rattling your key ring like a jailer, Jaroslav. Both women already crossed an ocean "
        "to answer 1712 openly.\n\n"
        "LINDHOLM (V.O.)\n"
        "Ruling entered at ten-twenty-six Central European, Zurich and Bern concurring! "
        + sc(
            "M",
            "person_or_agent",
            "npc_henrik_lindholm",
            25,
            {
                "emotional": "impartial_bernese_vigilance -> crisp_high_seat_command",
                "knowledge_gained": "granted_kral_controlled_march_20_video_and_set_vault_unbolting_thu_mar_4",
            },
            "Henrik Lindholm granted Kral controlled March 20 video while locking Old Town Vault to Thu Mar 4",
        )
        + "First: petitioner Ludvik Kral is granted live audio-video cross-examination from deep "
        "Alpine iron on Saturday, March twentieth, under strict Bernese microphone-cutoff lock. "
        "Second: Bursar Cerny's stalling sequence is DENIED. Staromestska Klenotnice unbolts "
        "Thursday morning, March fourth at ten sharp, twenty-four hours ahead of our Friday "
        "compact deadline, with both 1712 eyewitness oaths and brass-roll inspection under one "
        "six-city lens!\n\n"
        "HAVLICEK\n"
        "Thursday, March fourth at ten sharp, Staromestska Klenotnice. Prepare your records "
        "cleanly, Katarina Petrova, Celeste de Montclair, and Jaroslav Cerny."
    )

    beat_289 = {
        "turn_metadata": {
            "beat_id": 289,
            "scene_title": "The Alpine Video Motion",
            "location_id": "prague_hradcany_carolinum_cloister",
            "in_world_timestamp": "2027-02-26T09:15:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 - 10:15 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 25 minutes",
            "calendar_check": "Advances monotonically +11h25m from Beat 288 (2027-02-25T21:50:00Z) to Fri Feb 26, 2027 10:15 AM CET.",
            "why_cut_here": "Locks the two decisive Act III calendar anchors: Thu Mar 4 10:00 AM CET for Old Town Vault and Sat Mar 20 live Alpine video cross-examination for Kral.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kral's counsel Zeman demands live March 20 video confrontation while Cerny tries burning the 10-day vault clock before the bronze tray opens.",
                    "what_if_they_fail": "If Cerny delays vault inspection past Fri Mar 5 10:00 AM CET, Exception Two enters summary sunset against Savannah and New Orleans.",
                    "why_now": "Kral's emergency Alpine petition hit Geneva's clerk desk twelve hours ago, forcing an immediate Carolinum scheduling ruling.",
                },
                "value_charge_flip": "procedural_control: contested -> sharp_dual_clock",
                "active_opposition_and_clock": "Ten-Day Old Town Vault Compact (72.25h / 240h, now locked to Thu Mar 4) + 60-Day Prague Appeal + Kral's granted March 20 video seat.",
                "someone_behaves_badly": "Celeste snaps acidly at Alois Gruber on the open cloister floor, accusing Vienna of quietly tolerating Kral's broadcast motion.",
            },
            "core_problem": "Allowing an impeached violent appellant a live video pulpit feels outrageous, yet denying his 1712 statutory confrontation right would hand hardliners grounds to void March 20.",
            "pressure_and_dilemma": "Katarina and Celeste must survive BOTH Cerny's rigged vault tray on Thu Mar 4 AND Kral's televised Alpine ambush sixteen days later without touching a single innocent mortal.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "All three Season 5 clocks tick live: Ten-Day Vault Compact scheduled for Thu Mar 4 10:00 AM CET (24h buffer before Fri Mar 5 expiry); Cerny's echo stays armed and latent; Kral's March 20 video seat enters the 60-day appeal."
            ),
            "who_knows_what": {
                "npc_jaroslav_cerny": {
                    "knows": ["Vault unbolts Thu Mar 4 at 10:00 AM CET", "Kolarova holds both Exception One 1712 seals in steel"],
                    "falsely_believes": ["Strict 1712 candlelight rules inside the vault will hide his 1848 dummy roll once Kolarova invokes Exception One"],
                    "hides": ["His plan to impose a 1712 candlelight-only ban on modern raking lamps before Thursday"],
                    "must_not_know": ["About Vaclav Novotny's 1848-NOV blind colophon or Exception Two's exact wording"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Kral won controlled March 20 video cross-examination", "Old Town Vault opens Thu Mar 4 at 10:00 AM CET"],
                    "falsely_believes": ["Cerny's resistance is purely ideological stubbornness rather than physical ledger tampering"],
                    "hides": ["Quiet apprehension over what opening original 1712 Annex Four will reveal to Zurich and Bern"],
                    "must_not_know": ["That Cerny swapped an 1848 three-statute copy into the outer vault tray"],
                },
            },
            "cause_and_effect": "Beat 288 closed Act II with Kral's Alpine petition incoming -> Because Zeman invokes 1712 Statute Four before Lindholm -> Lindholm grants controlled March 20 video while locking Old Town Vault unbolting to Thu Mar 4 10:00 AM CET.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Defend himself warmly to prove he is now Katarina's loyal friend.",
                    "original_chosen_reaction": "Cut Celeste down with glacial Austrian arithmetic, explaining that giving a chained man a controlled microphone kills his appeal for nullification.",
                    "new_light_reframe": "Keeps Gruber formidably lucid and strictly self-interested rather than softened.",
                    "voice_fingerprint_check": "Dry Viennese institutional calculus.",
                },
                {
                    "character_id": "npc_jaroslav_cerny",
                    "obvious_cliche_reaction": "Lose his temper and blurt out that he hid Annex Four.",
                    "original_chosen_reaction": "Pivot smoothly to a procedural interrogation sequence designed to eat up the 240-hour clock.",
                    "new_light_reframe": "Shows why a 465-year-old bursar is genuinely dangerous even under a latent trigger.",
                    "voice_fingerprint_check": "Dry, key-rattling Bohemian institutional hauteur.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1712 reflexes tighten faintly at hearing Ludvik Kral's lawyer claim Prague stone again, steadied by standing openly beside Gabriel.",
                    "whole_life_pressure": "Dry Prague radiator air stinging the healed skin over her Beat 119 left-rib scar beneath charcoal wool.",
                    "sensory_perceptions": {
                        "sight": "Cerny's gloved thumb tapping iron keys across limestone while Lindholm's Bernese crest glows on screen.",
                        "hearing": "Celeste's sharp French heat colliding with Gruber's ice-calm Viennese cadence.",
                        "touch_and_kinesthetics": "Cold oak rail beneath her Beat 59 scarred left palm.",
                        "smell": "Cold limestone dust, beeswax polish, and coal smoke outside the cloister glass.",
                        "taste": "Bitter dark roast from Mala Strana.",
                    },
                    "triggered_memories": ["The sharp clack of Ludvik Kral's wolf-headed cane on Tybee limestone three months ago."],
                    "emotions": {"surface_emotion": "composed_precision", "hidden_underlying_emotion": "cold_readiness_for_kral_on_march_20"},
                    "needs": ["Keep Thu Mar 4 vault verification clean and protect Vaclav Novotny from Hradcany scrutiny"],
                    "intentions": "Brief Savannah, New Orleans, and Charleston Sunday and watch Cerny's every move ahead of Thursday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet tension hearing Ludvik Kral's name back on an active European docket.",
                    "whole_life_pressure": "Tracking the six-hour Savannah time gap so Helena does not stay awake past four-thirty in the morning.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady profile beside him and Milada Kolarova's cool glance silencing Cerny.",
                        "hearing": "Henrik Lindholm's brisk Bernese ruling snapping across the speaker.",
                        "touch_and_kinesthetics": "Beat 1 closed silver watch and Marcel's Bay Street flask solid inside his wool coat.",
                        "smell": "Damp winter wool and stone.",
                        "taste": "Cold morning air.",
                    },
                    "triggered_memories": ["Beat 119's green Vienna marble when Kral lunged for Helena."],
                    "emotions": {"surface_emotion": "calm_watchfulness", "hidden_underlying_emotion": "sharp_protective_edge_over_march_20"},
                    "needs": ["Guard the cream Exception Two card dry until Thursday ten sharp"],
                    "intentions": "Check whether Cerny tries changing Old Town Vault's lighting rules before Thursday.",
                    "internal_monologue": "Thursday morning gives us twenty-four hours to spare before the Friday clock hits zero. Kral getting a screen on March twentieth means the vault is only round one.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Parisian pride bristle at hearing Kral's counsel invoke Hradcany statutes beside Gruber's polished neutrality.",
                    "whole_life_pressure": "Her Paris bank trustees waiting on a midday dividend wire signature.",
                    "sensory_perceptions": {
                        "sight": "Cerny's thin smug mouth beneath vaulted Bohemian arches.",
                        "hearing": "Gruber lecturing her calmly on Swiss appellate nullification.",
                        "touch_and_kinesthetics": "Plain Beat 120 un-signeted wool cuff resting squarely on oak.",
                        "smell": "Aged parchment and winter frost.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Standing in Prague's 1712 winter smoke watching Milada Kolarova's wax pan cool."],
                    "emotions": {"surface_emotion": "acid_aristocratic_heat", "hidden_underlying_emotion": "fierce_loyalty_to_finishing_1712_cleanly"},
                    "needs": ["Hold Exception Two steady beside Gabriel and keep her 1712 testimony airtight"],
                    "intentions": "Verify Kolarova's vault protocol ahead of Thursday morning.",
                    "internal_monologue": "Alois is maddeningly right about Swiss appellate law, which only makes me dislike his tailored coat twice as much. Thursday morning Cerny loses his keys.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wholly clear-headed archival outrage watching Cerny prepare a procedural blindfold for Thursday.",
                    "whole_life_pressure": "Cataloging damp 18th-century Bohemian deeds in Carolinum's freezing lower stacks.",
                    "sensory_perceptions": {
                        "sight": "Cerny's clerk stamping a fresh 1712 Candlelight-Only Vault Protocol on the registry desk.",
                        "hearing": "Wax seal pressing heavy against paper.",
                        "touch_and_kinesthetics": "Cold parchment stiff against cotton gloves.",
                        "smell": "Iron-gall ink and basement damp.",
                        "taste": "Weak herbal tea.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner spotting gutter four in Savannah sunlight without a single battery."],
                    "emotions": {"surface_emotion": "clipped_scholarly_rigor", "hidden_underlying_emotion": "quiet_determination_not_to_let_cerny_rig_thursday"},
                    "needs": ["Ensure authentic raking candlelight still exposes the 1848 dummy roll Thursday"],
                    "intentions": "Track Cerny's municipal registry errands across Old Town Square next week.",
                    "internal_monologue": "Jaroslav thinks banning electric lamps saves his 1848 pasteboard. Any real paleographer knows low beeswax flame reads blind colophons sharper than LED glass.",
                    "offscreen_activity": "Wholly uncompelled Klara Dvorakova logs Cerny's newly drafted 1712 Candlelight-Only Vault Inspection rule inside Carolinum's public clerk book.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_289_script},
        "player_handoff": {
            "active_dilemma": "Old Town Vault unbolts Thursday March 4 at 10:00 AM CET, while impeached Ludvik Kral just won live Alpine video cross-examination for March 20.",
            "prompt": "How do you brief Savannah, New Orleans, and Charleston on Sunday and answer the buried 1712 truth Milada Kolarova revealed?",
        },
    }

    # =========================================================================
    # BEAT 290: Mala Strana Inn Parlor - The Glazier's Line on Celetna
    # =========================================================================
    move_290 = (
        "Advancing two days, seven hours, and five minutes to Sunday afternoon, February 28, 2027 "
        "at 5:20 PM CET (11:20 AM EST / 10:20 AM CST) inside our warm Mala Strana inn parlor "
        "beside Gabriel and censured Celeste, I switch the four-city encrypted speaker live to "
        "Savannah, New Orleans, and unbought Charleston. Setting Vaclav Novotny's 1848-NOV key "
        "and Ingrid's 1996 St. Vitus rubbing clearly beside our cream Exception Two card, I face "
        "Harriet Hollis's sharp audit challenge openly and name Mistr Jan Prochazka's 1712 "
        "glass-gilder guild family straight to Gabriel, Helena, and Celeste."
    )

    beat_290_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - AFTERNOON (SUNDAY, FEB 28, 2027 - 5:20 PM CET / 11:20 AM EST / 10:20 AM CST)\n\n"
        "Snow dust silvers frosted casements while the glowing speaker links Savannah's Whitaker "
        "Archive (Helena, Frau Ingrid Steiner, Margot, Marcel, Arthur, Beatrice), New Orleans "
        "(Camille, Maître Broussard), and Charleston (Harriet Hollis, Eleanor Rutledge). "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "prague_malostranska_inn_parlor",
                "knowledge_gained": "confirmed_prochazka_1712_glazier_family_and_harriet_subpoena_challenge",
            },
            "Katarina briefed four cities candidly on Mistr Jan Prochazka's 1712 rescue and answered Harriet's audit check",
        )
        + "On Charleston's screen, unbought Harriet Hollis lifts a blue courier sheet.\n\n"
        "HARRIET (V.O.)\n"
        "Before Savannah breaks out Sunday strudel, listen to what landed on Commissioner "
        "Rutledge's East Bay desk yesterday afternoon! A Prague legal researcher filed a formal "
        "charter inquiry demanding Savannah's public attendance logs AND questioning whether Miss "
        "Petrova tampered with a private Czech bookbinder on Celetna Street Wednesday! "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "emotional": "dry_earned_civic_resolve -> razor_audit_skepticism",
                "knowledge_gained": "prague_researcher_questioned_celetna_street_visit_and_savannah_logs",
            },
            "Unbought Harriet Hollis demanded immediate daylight proof over Prague's Celetna Street inquiry",
        )
        + "Remember our deal: we stay square on the books, not friends. Catch one bent citizen "
        "in Bohemia, and Charleston pulls its audit seal before your Thursday vault even opens!\n\n"
        "INGRID (V.O.)\n"
        "Put your red pencil back in its case, Miss Hollis! Look straight at my camera lens right "
        "now: Master Bookbinder Vaclav Novotny's signed Celetna Street shop receipt AND his "
        "voluntary Czech municipal provenance affidavit, notarized Thursday morning in bright sun! "
        "Zero cash traded, zero shadows on his floorboards, and he charged twenty-two euros for "
        "brass rubbing paper like an honest guildsman!\n\n"
        "HELENA (V.O.)\n"
        "Plus Savannah's first rotating mortal board ran our second spring budget session Friday "
        "with zero immortals inside the building, logged and signed by Margot and Arthur! Now "
        "answer Gabriel's quiet question over there in Prague, Katarina: Mistr Jan Prochazka's "
        "glass-gilder guild family in 1712?\n\n"
        "GABRIEL\n"
        "Three hundred fifteen years you let every court in Europe call you a selfish fugitive, "
        "Katarina, and you never once told even me you broke Hradcany's seal to burn a "
        "three-generation servitude warrant on mortal Bohemian glaziers. Why run for three "
        "centuries instead of putting that charred warrant on Lake Geneva's table?\n\n"
        "CELESTE\n"
        "Because in 1712 Lake Geneva was owned lock and barrel by the exact elders who signed "
        "that warrant, Gabriel! I stood ten feet from Milada Kolarova's crimson wax pan that "
        "winter night and watched Katarina feed Prochazka's servitude parchment straight into the "
        "brazier before vaulting out into Vltava sleet. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "fierce_unrepentant_1712_witness_pride -> sharp_1712_eyewitness_resolve",
            },
            "Celeste affirmed witnessing Katarina burn the 1712 Prochazka servitude warrant while warning of Kolarova's oath",
        )
        + "Only do not expect Milada to hand you a medal Thursday morning, darling. Under blood-oath "
        "she will ask why a woman who spent three centuries trusting nobody suddenly trusts "
        "mortal committees with her house keys.\n\n"
        "RUTLEDGE (V.O.)\n"
        "Vaclav Novotny's notarized shop affidavit clears Charleston's inquiry cleanly, Miss "
        "Steiner. Keep every Czech citizen completely untouched Thursday, Prague; East Bay Street "
        "is watching."
    )

    beat_290 = {
        "turn_metadata": {
            "beat_id": 290,
            "scene_title": "The Glazier's Line on Celetna",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-02-28T16:20:00Z",
            "in_world_day_label": "Sunday, Feb 28, 2027 - 5:20 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 days 7 hours 5 minutes",
            "calendar_check": "Advances monotonically +2d7h5m from Beat 289 (2027-02-26T09:15:00Z) to Sun Feb 28, 2027 5:20 PM CET.",
            "why_cut_here": "Pays off Ingrid's Beat 280 daylight-craft rule against a real Prague audit challenge while deepening Katarina's 1712 glass-gilder backstory ahead of Thursday's oath.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet Hollis demands hard proof that Vaclav Novotny was uncompelled, while Gabriel and Celeste press Katarina on the emotional cost of 315 years of silence.",
                    "what_if_they_fail": "If Charleston doubts Katarina's Czech craft discipline, Harriet pulls East Bay's civic audit seal and collapses the Three-Tier Charter.",
                    "why_now": "Prague's legal researcher just probed Charleston yesterday, four days before Old Town Vault unbolts.",
                },
                "value_charge_flip": "audit_trust: tested -> corroborated_by_daylight",
                "active_opposition_and_clock": "4 days until Thu Mar 4 Old Town Vault unbolting; 5 days until 240h Dual-Key Compact expires; Prague probing Charleston's civic auditor.",
                "someone_behaves_badly": "Harriet Hollis interrupts Savannah's Sunday call without a drop of warmth, threatening to pull Charleston's seal on the spot if Prague touched one mortal.",
            },
            "core_problem": "Honest daylight craft must survive hostile forensic scrutiny from skeptical allies as well as enemies.",
            "pressure_and_dilemma": "Katarina must answer why 1712 taught her to distrust every institution yet 2027 convinced her to surrender lifetime control to mortal boards.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "Ten-Day Vault Compact (127.33h / 240h) enters final four-day countdown to Thu Mar 4; Cerny echo remains armed and latent; zero innocent mortals touched verified by Novotny's shop affidavit."
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Vaclav Novotny signed an uncompelled notarized shop receipt and provenance affidavit", "Savannah's board met without immortals"],
                    "falsely_believes": ["Prague's researcher was purely checking routine museum provenance ethics"],
                    "hides": ["Grudging respect for Ingrid Steiner's meticulous guild receipts"],
                    "must_not_know": ["Any supernatural truth about 1712 blood-oaths or immortality"],
                },
                "npc_gabriel": {
                    "knows": ["Katarina burned Mistr Jan Prochazka's 1712 servitude warrant before fleeing Prague", "Celeste witnessed the fire beside Kolarova"],
                    "falsely_believes": ["Exposing Cerny's 1848 swap on Thursday settles Hradcany's archival block cleanly"],
                    "hides": ["Quiet ache realizing how lonely those three centuries of silence were for Katarina"],
                    "must_not_know": ["That original 1712 Annex Four hides a final Triple-Chamber Continuity Rider for March 20"],
                },
            },
            "cause_and_effect": "Beat 289 set Thu Mar 4 for Old Town Vault -> Because Prague probes Charleston over Katarina's Celetna Street visit -> Ingrid's daylight-craft discipline clears Harriet's audit while Celeste warns what Milada Kolarova will test under oath Thursday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Reassure Katarina warmly that she trusts her completely now.",
                    "original_chosen_reaction": "Demand documentary proof immediately and keep 'square on the books, not friends' razor-sharp.",
                    "new_light_reframe": "Shows why an unbought auditor is far more valuable to Savannah's case than a sycophant.",
                    "voice_fingerprint_check": "Salty, unsentimental Charleston surveyor clipped prose.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Get flustered by a foreign legal subpoena.",
                    "original_chosen_reaction": "Wave Vaclav's twenty-two-euro brass-rubbing receipt on camera with dry Viennese amusement.",
                    "new_light_reframe": "Turns ordinary artisan bookkeeping into an airtight legal shield.",
                    "voice_fingerprint_check": "Brisk master-craftswoman practicality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1712 instinct to brush past Prochazka's memory with dry irony yields to unshielded candor before Gabriel and Helena.",
                    "whole_life_pressure": "Cold draft leaking around the Mala Strana window sash while she checks the dry seal on Ingrid's rubbing.",
                    "sensory_perceptions": {
                        "sight": "Harriet's cool unblinking gaze on Charleston's screen beside Ingrid's hand-stamped Czech receipt.",
                        "hearing": "Celeste recounting the exact crackle of Prochazka's servitude parchment in 1712.",
                        "touch_and_kinesthetics": "Warm oak desk steady under her Beat 59 scarred palm.",
                        "smell": "Tiled-stove pine heat and fresh black coffee.",
                        "taste": "Crisp roasted chicory-coffee blend.",
                    },
                    "triggered_memories": ["The blue glare of winter ice on the Vltava the night she leaped out of Hradcany's registry arch."],
                    "emotions": {"surface_emotion": "steady_candor", "hidden_underlying_emotion": "quiet_relief_that_ingrids_daylight_rule_protected_novotny"},
                    "needs": ["Protect Pan Vaclav Novotny from any Cerny retaliation ahead of Thursday"],
                    "intentions": "Walk Old Town Square Tuesday in broad daylight to read Cerny's pre-vault posture.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet tenderness mixed with lingering astonishment over Katarina's 1712 glazier rescue.",
                    "whole_life_pressure": "Keeping his wool coat brushed dry of Prague sleet while reviewing Hradcany's vault floorplan.",
                    "sensory_perceptions": {
                        "sight": "Celeste's bare Beat 120 sleeve resting beside Novotny's 1848-NOV colophon rubbing.",
                        "hearing": "Eleanor Rutledge confirming Charleston's audit line stays clean.",
                        "touch_and_kinesthetics": "Warm china cup steady between his palms.",
                        "smell": "Roasted coffee and dry linen paper.",
                        "taste": "Rich dark roast.",
                    },
                    "triggered_memories": ["Katarina quietly buying his life off Delacroix in 1919 and saying nothing for a century."],
                    "emotions": {"surface_emotion": "grounded_focus", "hidden_underlying_emotion": "fierce_pride_in_the_woman_beside_him"},
                    "needs": ["Keep Katarina and Celeste sharp for Cerny's next procedural ambush"],
                    "intentions": "Walk Staromestska Square with Katarina Tuesday afternoon to check Cerny's registry filings.",
                    "internal_monologue": "First 1712 for a mortal glass-gilder's family, then 1919 for me, and she carried both debts in silence until Savannah taught her she did not have to stand alone. Nobody breaks her on Thursday.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp 1712 pride remembering how cleanly Katarina defied Kral's predecessor.",
                    "whole_life_pressure": "Reviewing Geneva's Alpine video security specs for March 20.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire brooch gleaming bright on Savannah's screen.",
                        "hearing": "Ingrid teasing Harriet's red pencil across an ocean.",
                        "touch_and_kinesthetics": "Cream Exception Two card tucked securely inside her dry leather glove case.",
                        "smell": "Woodsmoke from the tiled stove.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["The smell of burning crimson wax inside Hradcany's 1712 winter hall."],
                    "emotions": {"surface_emotion": "wry_unsentimental_steel", "hidden_underlying_emotion": "deep_respect_for_both_katarina_and_ingrid"},
                    "needs": ["Make sure Cerny cannot blind the vault lens Thursday morning"],
                    "intentions": "Inspect Staromestska Klenotnice's public procedural postings Tuesday.",
                    "internal_monologue": "Twenty-two euros for rubbing paper just defeated a Prague legal inquiry across two continents. I really must send Frau Steiner decent burgundy once this winter ends.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vaclav_novotny",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly uncompelled, mildly bemused Czech artisan pride after notarizing his 1848 grandfather's colophon affidavit.",
                    "whole_life_pressure": "Finishing twelve gilt-stamped Charles University law theses before Wednesday noon.",
                    "sensory_perceptions": {
                        "sight": "Bright brass lettering drying cleanly along dark calfskin spines.",
                        "hearing": "Trams chiming faintly past Celetna Street cobbles.",
                        "touch_and_kinesthetics": "Warm hide glue brush steady in his fingers.",
                        "smell": "Beeswax, linen thread, and pine resin.",
                        "taste": "Sweet plum kolac beside his kettle.",
                    },
                    "triggered_memories": ["Ingrid Steiner arguing cheerfully over Czech hemp thread weights in 1996."],
                    "emotions": {"surface_emotion": "content_craft_focus", "hidden_underlying_emotion": "warm_nostalgia_for_old_guild_peers"},
                    "needs": ["Finish his university thesis order on schedule"],
                    "intentions": "Keep his shop bell polite and his books spotless.",
                    "internal_monologue": "Ingrid always had sharp friends, and twenty-two euros for honest provenance paper is good Sunday business. Back to pressing theses.",
                    "offscreen_activity": "Wholly uncompelled Pan Vaclav Novotny stitches Charles University thesis bindings in bright daylight, completely safe and untouched by Old-World intrigue.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_290_script},
        "player_handoff": {
            "active_dilemma": "With Harriet Hollis's Celetna Street audit cleared by Pan Vaclav Novotny's honest receipt, only four days remain before Old Town Vault unbolts and Cerny is preparing a procedural counter-trap.",
            "prompt": "How do you respond when you encounter Jaroslav Cerny and Radek Stransky in Old Town Square on Tuesday afternoon?",
        },
    }

    # =========================================================================
    # BEAT 291: Prague Old Town Square - The Scraped Colophon Threat
    # =========================================================================
    move_291 = (
        "Advancing one day, twenty-two hours, and ten minutes to crisp Tuesday afternoon, March 2, "
        "2027 at 3:30 PM CET (9:30 AM EST) across snow-bright Old Town Square forty-two hours "
        "before Staromestska Klenotnice unbolts, I stay scrupulously clear of Vaclav Novotny's "
        "Celetna Street doorway beside Gabriel and censured Celeste. Stepping calmly into the "
        "stone arcade as Senior Bursar Jaroslav Cerny and Bailiff Radek Stransky emerge from the "
        "Old Town Registry Office carrying a freshly stamped vault protocol under wholly "
        "clear-headed Magistra Klara Dvorakova's cool watch, I challenge Cerny openly on what "
        "blindfold he just stamped for Thursday morning."
    )

    beat_291_script = (
        "EXT. PRAGUE OLD TOWN SQUARE - TYN ARCADE - AFTERNOON (TUESDAY, MAR 2, 2027 - 3:30 PM CET / 9:30 AM EST)\n\n"
        "Sharp March sun glints off Tyn Church's twin spires while tourist chatter stays well across "
        "the cobbled plaza. Senior Bursar Jaroslav Cerny pauses beneath the vaulted stone arcade "
        "beside Bailiff Radek Stransky, unfurling a black-ribboned vault inspection writ with dry, "
        "venomous triumph. "
        + sc(
            "M",
            "person_or_agent",
            "npc_jaroslav_cerny",
            25,
            {
                "location": "prague_old_town_square",
                "emotional": "bristling_cornered_1712_bursar_pride -> smug_procedural_ambush",
                "knowledge_gained": "filed_1712_candlelight_only_vault_protocol_banning_raking_lamps",
            },
            "Jaroslav Cerny served a 1712 Candlelight-Only Vault Protocol hoping to conceal his 1848 dummy roll",
        )
        + "Ten paces back by a limestone pillar stands wholly clear-headed Magistra Klara Dvorakova.\n\n"
        "CERNY\n"
        "Afternoon, Katarina Petrova, and keep your electric Savannah gadgets packed in Mala "
        "Strana! Under authentic 1712 Staromestska Vault Conservation Statute Two, all modern "
        "raking lamps, ultraviolet lenses, and steel calipers are hereby BARRED past the iron "
        "threshold Thursday morning! Strict 1712 beeswax tapers only! Let us see how smart your "
        "little bookbinder tricks look in honest Bohemian candlelight.\n\n"
        "STRANSKY\n"
        "And do remind your charming elderly friend down Celetna Street to keep his municipal "
        "guild rent current, Frau Petrova! Old Town clerks have remarkably sharp eyes for "
        "unauthorized historical rubbings taken off Hradcany estate paper.\n\n"
        "GABRIEL\n"
        "Say one more word about a sixty-seven-year-old Czech craftsman's shop lease, Stransky, "
        "and we call Henrik Lindholm onto this cobblestone right now!\n\n"
        "Out from the shadowed archway glides Neutral Constitutional Observer Director Alois "
        "Gruber in black Viennese cashmere, resting one gloved hand smoothly atop his ebony stick "
        "with chilling urbanity.\n\n"
        "GRUBER\n"
        "Spare Monsieur Gabriel the telephone charge, Bailiff Stransky. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "prague_old_town_square",
                "emotional": "glacial_procedural_lucidity -> sharp_neutral_enforcement",
                "knowledge_gained": "blocked_stranskys_veiled_threat_against_celetna_bindery",
            },
            "Alois Gruber invoked Compact Exception One on the spot to shield Pan Vaclav Novotny",
        )
        + "As accredited Neutral Constitutional Observer, I hereby log your veiled remark "
        "regarding Celetna Street onto Vienna's wire. Should a single Hradcany clerk knock on "
        "Master Novotny's shop bell before Friday, Exception One of our Ten-Day Compact forfeits "
        "Prague's entire 1712 appeal before noon! Keep your clerks off mortal streets, Jaroslav.\n\n"
        "Before Cerny can answer, wholly clear-headed Magistra Klara Dvorakova steps cleanly "
        "into the patch of pale sun, refusing Katarina's gaze yet pinning Cerny squarely through "
        "her silver-rimmed pince-nez.\n\n"
        "DVORAKOVA\n"
        "Do not flatter yourself thinking I stepped forward for Georgia's sake, Katarina Petrova; "
        "my grudge from Factors Walk stays intact. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            25,
            {
                "location": "prague_old_town_square",
                "emotional": "candid_unforgiving_archival_integrity -> sharp_paleographic_warning",
                "knowledge_gained": "reminded_cerny_low_angled_beeswax_tapers_cast_sharper_shadows_than_electric_lamps",
            },
            "Wholly uncompelled Klara Dvorakova undercut Cerny's candlelight trick on pure paleography",
        )
        + "Only as Chief Archival Syndic, Jaroslav, you clearly skipped your nineteenth-century "
        "bindery lectures! A single low-angled 1712 beeswax taper held three inches off green "
        "silk pasteboard throws sharper raking relief than any battery lamp on earth. Enjoy your "
        "candlelight protocol Thursday at ten sharp."
    )

    beat_291 = {
        "turn_metadata": {
            "beat_id": 291,
            "scene_title": "The Scraped Colophon Threat",
            "location_id": "prague_old_town_square",
            "in_world_timestamp": "2027-03-02T14:30:00Z",
            "in_world_day_label": "Tuesday, Mar 02, 2027 - 3:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 day 22 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d22h10m from Beat 290 (2027-02-28T16:20:00Z) to Tue Mar 2, 2027 3:30 PM CET.",
            "why_cut_here": "Cuts right after Cerny's candlelight ambush and Stransky's Celetna threat are checked by Gruber's neutral rigor and Dvorakova's sharp paleographic clue.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Cerny wants to ban modern raking lamps inside Old Town Vault so nobody reads 1848-NOV beneath silk, while Stransky tries intimidating Novotny.",
                    "what_if_they_fail": "If Cerny blinds Thursday's optical check or scares off Novotny's provenance support, Savannah loses physical proof of the 1848 swap.",
                    "why_now": "Forty-two hours remain before Staromestska Klenotnice unbolts Thursday morning.",
                },
                "value_charge_flip": "tactical_advantage: Cerny_ambush -> countered_by_craft",
                "active_opposition_and_clock": "42.5 hours to Thu Mar 4 10:00 AM CET vault unbolting (173.5h / 240h elapsed on Ten-Day Compact).",
                "someone_behaves_badly": "Bailiff Radek Stransky drops a nasty veiled threat against 67-year-old Master Binder Vaclav Novotny's Celetna Street shop lease in broad daylight.",
            },
            "core_problem": "Cerny weaponizes authentic 1712 conservation statutes to blind modern forensics, forcing Savannah to beat an 1848 forgery using 1712 tools.",
            "pressure_and_dilemma": "Must shield Pan Vaclav Novotny completely without breaching Exception One or stepping across his threshold again.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "Ten-Day Vault Compact (173.5h / 240h) Exception One actively shields mortal Pan Vaclav Novotny via Alois Gruber's neutral enforcement; Cerny's echo remains armed and latent ahead of Thursday."
            ),
            "who_knows_what": {
                "npc_jaroslav_cerny": {
                    "knows": ["Alois Gruber just barred Hradcany from touching Celetna Street", "Klara Dvorakova knows low beeswax flame reads blind impressions"],
                    "falsely_believes": ["Milada Kolarova's Exception One seals will still freeze him before Savannah proves 1848-NOV"],
                    "hides": ["Sudden cold sting realizing Klara Dvorakova already suspects his 1848 tray swap"],
                    "must_not_know": ["That Katarina holds Vaclav Novotny's exact 1848-NOV brass rubbing and Exception Two"],
                },
                "npc_klara_dvorakova": {
                    "knows": ["Cerny banned electric lamps strictly to hide his 1848 pasteboard swap", "Gruber protected Celetna Street"],
                    "falsely_believes": ["Katarina still needs reminding how low beeswax flame works on silk pasteboard"],
                    "hides": ["Quiet satisfaction watching Jaroslav Cerny's mouth go tight beneath Tyn Arcade"],
                    "must_not_know": ["About trg_s5_cerny_old_town_vault_ledger_echo planted on St. Agnes Quay"],
                },
            },
            "cause_and_effect": "Beat 290 cleared Harriet's Celetna inquiry -> Because Cerny tries blinding Thursday's inspection with a 1712 candlelight ban while Stransky threatens Novotny -> Gruber invokes Exception One to protect Novotny and Dvorakova confirms low beeswax candlelight exposes blind pasteboard stamps cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Forgive Katarina warmly and offer to secretly unlock the vault tonight.",
                    "original_chosen_reaction": "Keep her Factors Walk grudge ice-cold while casually destroying Cerny's candlelight ploy with pure 19th-century paleography.",
                    "new_light_reframe": "Preserves her prickly autonomy while gifting Katarina the exact optical countermove for Thursday.",
                    "voice_fingerprint_check": "Tart, crisp Bohemian academic precision.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Stay silent to see if Savannah survives alone.",
                    "original_chosen_reaction": "Step smoothly out of the arch and enforce Compact Exception One with cold Viennese authority.",
                    "new_light_reframe": "Demonstrates Gruber's lucid self-interest in keeping Hradcany's hardliners pinned to fair rules.",
                    "voice_fingerprint_check": "Immaculate Austrian diplomatic iron.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant protective flash over Pan Vaclav Novotny checked smoothly as Gruber invokes Exception One.",
                    "whole_life_pressure": "March wind chilling her Beat 59 scarred palm as she keeps her coat buttoned cleanly over her ribs.",
                    "sensory_perceptions": {
                        "sight": "Cerny's black-ribboned writ snapping in sunlight while Dvorakova adjusts her silver pince-nez.",
                        "hearing": "Tyn Church's half-hour chime echoing across cobblestones.",
                        "touch_and_kinesthetics": "Cold granite wind pushing against her tailored wool.",
                        "smell": "Roasting Prague chestnuts far across the square and damp limestone.",
                        "taste": "Crisp March frost.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner warning her in Savannah to keep every shadow off Vaclav's shop floor."],
                    "emotions": {"surface_emotion": "cool_unblinking_poise", "hidden_underlying_emotion": "sharp_gratitude_for_dvorakovas_beeswax_clue"},
                    "needs": ["Hold discipline until Thursday ten sharp when Cerny opens the outer tray"],
                    "intentions": "Prepare both 1712 eyewitness oaths with Celeste and rest beside Gabriel Wednesday night.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective heat flaring fast at Stransky's threat toward an elderly mortal craftsman.",
                    "whole_life_pressure": "Double-checking that Celeste's leather glove pocket still holds the dry cream Exception Two card.",
                    "sensory_perceptions": {
                        "sight": "Gruber's gloved hand resting calm atop his ebony cane between Stransky and Celetna Street.",
                        "hearing": "Dvorakova's crisp paleography lecture rattling Cerny.",
                        "touch_and_kinesthetics": "Warm wool collar pulled snug against March breeze.",
                        "smell": "Cold stone and woodsmoke.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Konrad Weiss threatening Ingrid Steiner's Josefstadt bindery in Rotterdam before getting shut down."],
                    "emotions": {"surface_emotion": "taut_protective_edge", "hidden_underlying_emotion": "dry_amusement_watching_gruber_check_stransky"},
                    "needs": ["Keep Katarina centered tomorrow night before Thursday's confrontation"],
                    "intentions": "Walk back across Charles Bridge to Mala Strana and review Exception Two word for word.",
                    "internal_monologue": "Stransky tried the exact same bindery bluff Weiss pulled in Rotterdam, and Gruber cut his knees out before we even reached for a phone. Beeswax flame it is on Thursday.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp delight watching Cerny lose a tactical gambit to his own junior syndic.",
                    "whole_life_pressure": "Cold cobblestones aching through slim Parisian boots.",
                    "sensory_perceptions": {
                        "sight": "Cerny folding his black-ribboned writ with stiff fingers.",
                        "hearing": "Gruber's smooth Austrian warning silencing Stransky.",
                        "touch_and_kinesthetics": "Cream Exception Two card safe inside her coat.",
                        "smell": "Cold stone and faint incense from Tyn Church.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Reading 1712 parchment strictly by beeswax flame before electric light existed."],
                    "emotions": {"surface_emotion": "dry_parisian_amusement", "hidden_underlying_emotion": "keen_readiness_for_thursday_vault"},
                    "needs": ["Keep her 1712 eyewitness testimony crisp alongside Katarina's"],
                    "intentions": "Rehearse the exact Exception Two cue with Gabriel before Thursday ten sharp.",
                    "internal_monologue": "Beeswax flame at three inches off green silk pasteboard. Jaroslav Cerny has lived four hundred sixty-five years and still forgot how candlelight catches an iron punch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_milada_kolarova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Heavy statutory duty colliding with silent respect for Katarina's 1712 glazier rescue.",
                    "whole_life_pressure": "Polishing the tarnished brass clasps of her private 1712 steel seal chest.",
                    "sensory_perceptions": {
                        "sight": "The 1712 Hradcany Golden Bull Seal resting beside Katarina's original Crimson Breakage Warrant.",
                        "hearing": "Wind rattling Carolinum's tall casement lead.",
                        "touch_and_kinesthetics": "Cold iron chest latch heavy beneath her fingers.",
                        "smell": "Old beeswax and dry stone.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Holding the crimson wax pan in 1712 while youthful Katarina burned Prochazka's servitude writ."],
                    "emotions": {"surface_emotion": "granite_calm", "hidden_underlying_emotion": "quiet_resolve_to_read_annex_four_verbatim_once_opened"},
                    "needs": ["Honor 1712 statutory protocol strictly without letting Cerny corrupt the record"],
                    "intentions": "Carry both 1712 seals into Staromestska Klenotnice Thursday morning.",
                    "internal_monologue": "If Jaroslav forces my statutory hand on Thursday, I will lay both seals down by law. And the instant true Annex Four sees candlelight, I will read its final clause aloud to all six cities.",
                    "offscreen_activity": "Arch-Notary Milada Kolarova inventories both 1712 Exception One seals inside her steel chest ahead of Thursday morning's vault unbolting.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_291_script},
        "player_handoff": {
            "active_dilemma": "Jaroslav Cerny banned electric lamps inside Old Town Vault, leaving low-angled 1712 beeswax flame to expose 1848-NOV while Milada Kolarova brings both Exception One seals Thursday morning.",
            "prompt": "How do you spend the snowy eve before Old Town Vault unbolts beside Gabriel in your Mala Strana inn parlor?",
        },
    }

    # =========================================================================
    # BEAT 292: Mala Strana Inn Parlor - Candles Before the Vault (Intimacy #1)
    # =========================================================================
    move_292 = (
        "Advancing thirty-one hours and ten minutes to Wednesday night, March 3, 2027 at 10:40 PM "
        "CET inside our quiet timber-beamed Mala Strana inn parlor overlooking floodlit Hradcany "
        "Castle twelve hours before Old Town Vault unbolts, I lay Gabriel's closed Beat 1 silver "
        "pocket watch beside Ingrid's 1996 St. Vitus rubbing, Vaclav Novotny's 1848-NOV colophon "
        "key, and our cream Exception Two card on oak. Stepping cleanly into Gabriel's arms "
        "without a single mask left after 315 winters, I guide his warm hands inside my silk "
        "collar to meet slow kisses along jaw, throat, collarbone, and parted lips across our "
        "permanent scars in consenting adult parity, before fading cleanly to black into Thursday "
        "morning at 7:45 AM CET as Celeste knocks briskly with a dawn bulletin from Lake Geneva."
    )

    beat_292_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - NIGHT (WEDNESDAY, MAR 3, 2027 - 10:40 PM CET)\n\n"
        "Warm stove glow softens frosted casements overlooking floodlit Hradcany spires beside "
        "Gabriel's closed Beat 1 silver watch, Novotny's 1848-NOV rubbing, and our cream "
        "Exception Two card. Gabriel slips dark wool gently off Katarina's shoulders, cupping "
        "her cheek softly as his thumb brushes beneath her ear. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "razor_procedural_vigilance -> unshielded_1712_parity_before_vault",
            },
            "Katarina met Gabriel in unguarded consenting closeness on the snowy eve of Prague's Old Town Vault unbolting",
        )
        + "\n\nGABRIEL\n"
        "Eleven hours until Staromestska Klenotnice opens its iron doors, Katarina, and tonight "
        "you are standing in Prague owning the exact truth you carried in silence since 1712. "
        "You broke Hradcany's lock for a mortal glass-gilder's children, paid three hundred "
        "fifteen winters on the run for it, and never once asked a soul to applaud. Leave "
        "Jaroslav Cerny's candles outside our latch until sunrise, love.\n\n"
        "His lips linger slow along her jawline and down the warm curve of her neck, kissing "
        "gently across the hollow above her collarbone while his palms glide warm along her "
        "waist, spine, and hips beneath dark silk.\n\n"
        "GABRIEL\n"
        "Easy over your knitted Beat One-Nineteen left ribs and your pale-pink Bayou forearm. "
        "Feel how quiet and steady your breath runs against my parted lips right here in snowlit "
        "Bohemia, zero masks left anywhere between us, just warm skin and both of us carrying "
        "equal weight until morning breaks over Charles Bridge. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "serene_unshielded_devotion_before_prague -> deeply_anchored_bohemian_parity",
            },
            "Gabriel shared unhurried, unarmored consenting intimacy with Katarina on the eve of Old Town Vault",
        )
        + "\n\nKatarina rests her Beat 59 scarred left palm warm across his chest over his permanent "
        "silver rib line as slow kisses and gentle caresses deepen in amber stove light.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. PRAGUE MALA STRANA INN PARLOR - MORNING (THURSDAY, MAR 4, 2027 - 7:45 AM CET / 1:45 AM EST)\n\n"
        "Crisp Thursday sunlight stripes two steaming Czech coffee mugs as censured Celeste steps "
        "briskly through the opened oak door holding an overnight Lake Geneva docket strip.\n\n"
        "CELESTE\n"
        "Drink hot and skip small talk, both of you; two hours and fifteen minutes to ten sharp! "
        "At midnight Alpine time, Jaroslav Cerny filed formal statutory notice requiring "
        "Arch-Notary Milada Kolarova to bring BOTH her steel-locked 1712 Golden Bull Seal AND "
        "your original 1712 Crimson Breakage Warrant straight into Staromestska Klenotnice! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "emotional": "sharp_1712_eyewitness_resolve -> coiled_vault_day_precision",
                "knowledge_gained": "cerny_filed_midnight_notice_bringing_kolarovas_two_1712_seals_into_vault",
            },
            "Celeste delivered Geneva's dawn notice confirming Exception One is loaded inside the vault",
        )
        + "He loaded Exception One in broad daylight before coffee even boiled!\n\n"
        "GABRIEL\n"
        "Good. We already knew Milada held both pieces, and Exception Two is sitting right here "
        "dry beside Novotny's 1848-NOV key and Ingrid's four-petal rubbing. Let Jaroslav light "
        "every beeswax taper inside Prague if he likes; honest craft outlasts old vaults. Coat up "
        "cleanly, Katarina Petrova; at ten o'clock sharp we unbolt 1712 in candlelight."
    )

    beat_292 = {
        "turn_metadata": {
            "beat_id": 292,
            "scene_title": "Candles Before the Vault",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-03-04T06:45:00Z",
            "in_world_day_label": "Thursday, Mar 04, 2027 - 7:45 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 day 16 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d16h15m from Beat 291 (2027-03-02T14:30:00Z) across Wed Mar 3 night to Thu Mar 4, 2027 7:45 AM CET.",
            "why_cut_here": "Balances earned soft-erotic adult parity with crisp HBO fade-to-black straight into Thursday morning's two-hour countdown to Old Town Vault.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Katarina claim one honest, unarmored night before confronting 315 years of Prague ghosts, then Celeste snaps them straight into Cerny's midnight Exception One filing.",
                    "what_if_they_fail": "If Kolarova's Exception One seals freeze Cerny before 1848-NOV and Exception Two hit Henrik Lindholm's lens, Savannah forfeits under Exception Two of the Vault Compact.",
                    "why_now": "Old Town Vault unbolts in exactly two hours and fifteen minutes at 10:00 AM CET.",
                },
                "value_charge_flip": "quiet_intimacy: serene -> razor_two_hour_countdown",
                "active_opposition_and_clock": "2 hours 15 minutes until Thu Mar 4 10:00 AM CET vault unbolting (213.75h / 240h elapsed); Cerny just loaded Milada Kolarova's Exception One seals formally.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Emotional wholeness earned in private must immediately withstand a high-stakes procedural ambush in public candlelight.",
            "pressure_and_dilemma": "Must execute the exact sequence inside Old Town Vault: 1712 eyewitness oaths -> beeswax raking proof of 1848-NOV -> Cerny's echo firing -> Exception Two dissolving Cerny cleanly before Kolarova's Exception One closes the coffer.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "Ten-Day Vault Compact (213.75h / 240h) enters its final morning; Cerny's echo stands armed and poised as Cerny formally subpoenas Milada Kolarova's Exception One seals into the vault."
            ),
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Cerny formally summoned Kolarova's Exception One seals into the vault", "Exception Two card, Ingrid's 1996 rubbing, and Novotny's 1848-NOV rubbing are dry and ready"],
                    "falsely_believes": ["Exposing authentic 1712 Annex Four settles the archival half cleanly before Kral's video"],
                    "hides": ["Quiet, unshakeable devotion standing beside Katarina on Prague stone"],
                    "must_not_know": ["About Annex Four's unseen Clause Seven Triple-Chamber Continuity Rider"],
                },
                "npc_celeste": {
                    "knows": ["Cerny filed his midnight notice for Kolarova's seals", "Both 1712 eyewitnesses swear openly at ten sharp"],
                    "falsely_believes": ["Cerny will collapse entirely once Exception Two frees him beside true Annex Four"],
                    "hides": ["Dry nervousness over speaking 1712 aloud before Milada Kolarova again"],
                    "must_not_know": ["About Annex Four's unseen Clause Seven Continuity Rider"],
                },
            },
            "cause_and_effect": "Beat 291 left Cerny relying on candlelight and Kolarova's seals -> Because Cerny formally subpoenas Kolarova's 1712 seals at midnight -> Katarina, Gabriel, and Celeste head into Staromestska Klenotnice two hours later ready to counter Exception One with 1848-NOV and Exception Two.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a dramatic speech promising to fight every elder in Prague.",
                    "original_chosen_reaction": "Honor Katarina's quiet 315-year silence over Prochazka's family with unhurried tenderness and then pivot cleanly to dry coffee and pocket rubbings at dawn.",
                    "new_light_reframe": "Anchors high-stakes gothic politics in lived adult partnership.",
                    "voice_fingerprint_check": "Warm, grounded Southern-continental cadence.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Apologize awkwardly for interrupting their morning.",
                    "original_chosen_reaction": "Tell them to skip small talk and drop Cerny's midnight Exception One notice straight onto the breakfast table.",
                    "new_light_reframe": "Keeps Celeste crisp, unsentimental, and relentlessly sharp.",
                    "voice_fingerprint_check": "Brisk Parisian urgency.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete stillness replacing three centuries of Bohemian exile dread.",
                    "whole_life_pressure": "Checking the waxed tie around Ingrid's 1996 St. Vitus rubbing before buttoning her wool coat.",
                    "sensory_perceptions": {
                        "sight": "Bright Czech morning sun striping coffee steam and Celeste's Lake Geneva strip.",
                        "hearing": "Celeste reading Cerny's midnight seal subpoena aloud.",
                        "touch_and_kinesthetics": "Warmth lingering softly along her collarbone and Beat 59 scarred palm.",
                        "smell": "Fresh dark coffee and warm woodstove pine.",
                        "taste": "Rich Czech roast.",
                    },
                    "triggered_memories": ["Leaving Prague in sleet three centuries ago with nothing except a burned warrant and a stolen cloak."],
                    "emotions": {"surface_emotion": "luminous_vault_day_calm", "hidden_underlying_emotion": "deep_anchored_wholeness"},
                    "needs": ["Enter Staromestska Klenotnice at ten sharp and expose 1848-NOV cleanly"],
                    "intentions": "Testify honestly under 1712 oath beside Celeste and spring the beeswax raking check on Cerny's dummy roll.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep steady calm paired with sharp tactical alertness.",
                    "whole_life_pressure": "Fastening his cuff over his Beat 59 silver rib scar while checking his pocket watch.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze beside the open Geneva strip.",
                        "hearing": "Celeste's crisp heels tapping floorboards.",
                        "touch_and_kinesthetics": "Dry cream Exception Two card snug inside his breast pocket.",
                        "smell": "Coffee and crisp wool.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Standing beside Katarina on Lake Geneva's floor two months ago as three brass corners locked flush."],
                    "emotions": {"surface_emotion": "serene_readiness", "hidden_underlying_emotion": "fierce_resolve_to_clear_prague_forever"},
                    "needs": ["Time Exception Two to the exact second after Cerny lifts authentic Annex Four"],
                    "intentions": "Walk beside Katarina and Celeste across Charles Bridge to Staromestska Klenotnice.",
                    "internal_monologue": "Cerny loaded Exception One at midnight because he has nothing left except procedure. Two hours from now he learns what 1848-NOV looks like in beeswax light.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Parisian nerve humming bright ahead of facing Milada Kolarova under oath.",
                    "whole_life_pressure": "Cold morning breeze biting through her thin cashmere gloves.",
                    "sensory_perceptions": {
                        "sight": "Two coffee mugs and Novotny's brass rubbing sitting dry on oak.",
                        "hearing": "Gabriel's even confidence answering her dawn warning.",
                        "touch_and_kinesthetics": "Plain Beat 120 lapel smooth under her fingertips.",
                        "smell": "Czech coffee and woodsmoke.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Testifying beside Katarina on Vienna's marble floor in December without flinching."],
                    "emotions": {"surface_emotion": "razor_focused_urgency", "hidden_underlying_emotion": "unsentimental_pride_finishing_1712_beside_katarina"},
                    "needs": ["Keep her 1712 eyewitness testimony indisputable before Kolarova and Lindholm"],
                    "intentions": "Step inside Old Town Vault at ten sharp holding Ingrid's rubbing beside Gabriel.",
                    "internal_monologue": "Milada brings her steel chest, Jaroslav brings his 1848 dummy, and we bring honest guild ink. Let ten o'clock strike.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Latent 1712 bursar parity echo humming silently beneath his smug confidence.",
                    "whole_life_pressure": "Lighting forty tall 1712 beeswax tapers around Staromestska Klenotnice's outer bronze stand.",
                    "sensory_perceptions": {
                        "sight": "The intact 1848 three-statute copy gleaming softly atop the outer display tray above the locked iron floor coffer.",
                        "hearing": "Heavy vault hinges echoing down limestone stairs.",
                        "touch_and_kinesthetics": "Cold 1712 iron floor-coffer key resting heavy at his belt.",
                        "smell": "Melting beeswax and ancient cellar limestone.",
                        "taste": "Dry cellar dust.",
                    },
                    "triggered_memories": ["Locking authentic brass-bound 1712 Annex Four into the concealed floor coffer in 1848."],
                    "emotions": {"surface_emotion": "glacial_triumph", "hidden_underlying_emotion": "thin_unspoken_unease_at_katarinas_calm"},
                    "needs": ["Display the 1848 three-statute roll, claim Annex Four never existed, and force summary sunset"],
                    "intentions": "Signal Milada Kolarova to invoke Exception One if Katarina's St. Agnes echo interferes.",
                    "internal_monologue": "Electric lamps are barred, Milada's steel chest holds both 1712 seals, and Lake Geneva's camera sits six feet back. By ten-thirty Savannah's non-dynastic fairy tale ends.",
                    "offscreen_activity": "Jaroslav Cerny lights beeswax tapers inside Staromestska Klenotnice, verifying the 1848 dummy roll on the outer tray above the concealed floor coffer.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_292_script},
        "player_handoff": {
            "active_dilemma": "Two hours and fifteen minutes remain before Staromestska Klenotnice unbolts at 10:00 AM CET, with Cerny's 1848 dummy roll staged on the outer tray and Kolarova's Exception One seals loaded.",
            "prompt": "How do you deliver your sworn 1712 eyewitness testimony and confront Cerny's rigged bronze tray once Old Town Vault unbolts?",
        },
    }

    return [
        (move_289, beat_289),
        (move_290, beat_290),
        (move_291, beat_291),
        (move_292, beat_292),
    ]


def _build_beats_293_to_296() -> list[tuple[str, dict[str, Any]]]:
    """Beats 293-296: The Prague Old Town Vault showdown. Katarina and censured Celeste enter open
    1712 eyewitness testimony; Cerny presents the rigged 1848 dummy roll; low-angled 1712 beeswax
    flame exposes Vaclav Novotny's 1848-NOV blind colophon; trg_s5_cerny_old_town_vault_ledger_echo
    fires live unsealing authentic brass-bound 1712 Annex Four before Kolarova trips Exception One;
    Gabriel and Celeste speak Exception Two ('Vltava, St. Vitus, Four Petals Unbroken') dissolving
    Cerny cleanly to expired; Kolarova unveils Annex Four Clause Seven; and on Fri Mar 5 Lake Geneva
    retires trg_s5_prague_old_town_vault_dual_key_compact to expired while entering the 15-day
    trg_s5_vladislav_1712_quorum_continuity_compact for Sat Mar 20's Series Finale."""

    # =========================================================================
    # BEAT 293: Prague Old Town Vault - Staromestska Klenotnice Unbolted
    # =========================================================================
    move_293 = (
        "Advancing two hours and fifteen minutes to Thursday morning, March 4, 2027 at 10:00 AM "
        "CET (4:00 AM EST / 3:00 AM CST), I step openly under my sole true legal name beneath "
        "the carved 1712 stone lintel 'Stara Mesta Nezapominaji' into candlelit Staromestska "
        "Klenotnice beside Gabriel, censured Celeste, and Neutral Observer Alois Gruber. Placing "
        "my Beat 59 scarred left palm flat on Hradcany's open 1712 register before Dr. Tomas "
        "Havlicek, Arch-Notary Milada Kolarova, and live six-city lenses, I swear openly to "
        "burning the Prochazka servitude warrant in 1712 beside Celeste's sworn corroboration, "
        "then hold razor-still as Jaroslav Cerny unlocks the outer bronze display tray."
    )

    beat_293_script = (
        "INT. PRAGUE OLD TOWN VAULT (STAROMESTSKA KLENOTNICE) - MORNING (THURSDAY, MAR 4, 2027 - 10:00 AM CET / 4:00 AM EST / 3:00 AM CST)\n\n"
        "Forty tall beeswax tapers warm vaulted 1712 limestone beneath the carved lintel 'Stara "
        "Mesta Nezapominaji' while six glowing screens unite Lake Geneva, Savannah (Helena, "
        "Ingrid Steiner, Beatrice, Margot, Marcel), New Orleans (Camille, Broussard), and "
        "Charleston (Harriet Hollis, Eleanor Rutledge). "
        + sc(
            "W",
            "location",
            "prague_old_town_vault",
            50,
            {
                "lighting": "1712_beeswax_tapers_only_under_six_city_diplomatic_lens",
                "atmosphere": "candlelit_bohemian_vault_crucible_zero_mortals_compelled",
                "access_security": "outer_bronze_display_tray_unlocked_inner_floor_coffer_concealed",
            },
            "Staromestska Klenotnice unbolted cleanly under ten-day compact with six cities witnessing live",
        )
        + "Katarina lifts her Beat 59 scarred left palm cleanly off the sworn 1712 minute book.\n\n"
        "KOLAROVA\n"
        "Logged at ten-zero-six Central European, Assessor Lindholm! Katarina Petrova has sworn "
        "openly under her sole legal name that she broke Hradcany's 1712 lock to burn a "
        "three-generation servitude warrant enslaving Master Glass-Gilder Jan Prochazka's guild "
        "family. Madame Celeste de Montclair, confirm your 1712 eyewitness oath beside my steel "
        "chest.\n\n"
        "CELESTE\n"
        "With my Beat One-Twenty Vienna censure pinned untouched on my wool, Milada, I swear "
        "under 1712 eyewitness oath: I stood ten feet from your crimson wax pan, watched "
        "Katarina feed Prochazka's servitude writ into the brazier, AND read authentic "
        "brass-bound Annex Four sewn straight into gutter four of Hradcany's 1712 Founding Roll "
        "before that winter ended!\n\n"
        "LINDHOLM (V.O.)\n"
        "Both living 1712 eyewitness oaths verified complete on Lake Geneva record! "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            25,
            {
                "location": "prague_old_town_vault",
                "emotional": "solemn_reciprocal_constitutional_respect -> grave_historic_reckoning",
                "knowledge_gained": "both_living_1712_eyewitnesses_confirmed_prochazka_servitude_warrant_under_oath",
            },
            "Dr. Tomas Havlicek logged both sworn 1712 eyewitness oaths before ordering the vault tray opened",
        )
        + "Dean Havlicek, unbolt your outer bronze display tray and present Prague's original "
        "1712 Founding Roll beneath our lens.\n\n"
        "Senior Bursar Jaroslav Cerny steps forward with dry, unhurried pride. Turning his heavy "
        "1712 iron key inside the outer bronze display tray, he lifts a crisp leather-bound "
        "folio bearing three neat gilded statutes and lays it wide beneath Henrik Lindholm's "
        "camera.\n\n"
        "CERNY\n"
        "Inspect every unblemished leaf yourself, Lake Geneva, Zurich, Bern, and Georgia! "
        + sc(
            "W",
            "object",
            "obj_prague_1848_dummy_roll",
            50,
            {
                "spatial_location": "prague_old_town_vault_outer_bronze_tray",
                "physical_condition": "pristine_three_statute_1848_copy_concealing_blind_1848_nov_colophon",
                "ownership_possession": "presented_under_camera_by_bursar_jaroslav_cerny",
            },
            "Jaroslav Cerny presented the swapped 1848 three-statute dummy roll claiming 1712 Annex Four never existed",
        )
        + "Three original 1712 statutes, intact green silk endpapers, zero scraped gutters, and "
        "ZERO St. Vitus Craft-Guild Annex! Frau Steiner's pretty Savannah rubbing matches nothing "
        "inside Staromestska Klenotnice! Under Exception Two of our Ten-Day Compact, I move for "
        "immediate summary sunset against Savannah's Eighth Chair and New Orleans's Gulf Annex!\n\n"
        "HAVLICEK\n"
        "Hold the motion ten minutes, Jaroslav! Lake Geneva, Savannah, New Orleans, and "
        "Charleston are all watching live beneath these arches, and no 1712 bench rules in haste. "
        "Katarina Petrova, observe the open folio under 1712 beeswax light. If you possess lawful "
        "physical grounds to challenge this roll, speak now."
    )

    beat_293 = {
        "turn_metadata": {
            "beat_id": 293,
            "scene_title": "Staromestska Klenotnice Unbolted",
            "location_id": "prague_old_town_vault",
            "in_world_timestamp": "2027-03-04T09:00:00Z",
            "in_world_day_label": "Thursday, Mar 04, 2027 - 10:00 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h15m from Beat 292 (2027-03-04T06:45:00Z) to Thu Mar 4, 2027 10:00 AM CET.",
            "why_cut_here": "Cuts at the exact pinch where both 1712 oaths stand complete and Cerny lays the pristine 1848 dummy roll under Geneva's camera demanding summary sunset.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Cerny wants Lindholm and Havlicek to certify his three-statute dummy roll and enter summary sunset against Savannah and New Orleans.",
                    "what_if_they_fail": "If Katarina cannot prove the outer tray holds an 1848 forgery using only 1712 candlelight, Exception Two sunsets post-1712 seats.",
                    "why_now": "The outer bronze tray just swung open before six cities with ten minutes granted for physical challenge.",
                },
                "value_charge_flip": "archival_proof: poised -> threatened_by_1848_dummy",
                "active_opposition_and_clock": "10 minutes to answer Cerny's summary-sunset motion inside candlelit Staromestska Klenotnice (216.0h / 240h elapsed).",
                "someone_behaves_badly": "Jaroslav Cerny brazenly passes off an 1848 three-statute binder's copy as Prague's authentic 1712 roll directly beneath Lake Geneva's camera.",
            },
            "core_problem": "Cerny's staged 1848 dummy roll looks spotless under overhead beeswax light, threatening to paint Ingrid Steiner's 1996 St. Vitus rubbing as a foreign fabrication.",
            "pressure_and_dilemma": "Must expose 1848-NOV purely with 1712 beeswax flame and trigger Cerny's vault echo without crossing a single line of safe-conduct or touching a mortal.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "Ten-Day Vault Compact (216.0h / 240h) active in live session; Cerny has just met the exact firing condition of trg_s5_cerny_old_town_vault_ledger_echo by presenting the 1848 dummy roll under Lake Geneva's camera."
            ),
            "who_knows_what": {
                "npc_jaroslav_cerny": {
                    "knows": ["Both 1712 oaths are entered", "He just laid the 1848 three-statute copy beneath Lindholm's camera"],
                    "falsely_believes": ["Zero electric lamps means nobody can spot anything wrong with his 1848 copy"],
                    "hides": ["The concealed iron floor coffer bolt directly beneath his boots"],
                    "must_not_know": ["That Novotny's grandfather blind-stamped 1848-NOV beneath the lower-left green silk endpaper"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Katarina and Celeste swore under oath to Prochazka's 1712 glazier rescue", "Cerny's roll shows three intact statutes"],
                    "falsely_believes": ["Cerny's outer tray roll may genuinely be an intact 1712 copy"],
                    "hides": ["Deep personal jolt hearing Katarina own the 1712 servitude warrant aloud without self-pity"],
                    "must_not_know": ["That Cerny substituted an 1848 copy into the display tray"],
                },
            },
            "cause_and_effect": "Beat 292 brought Katarina, Gabriel, and Celeste to ten sharp -> Because Cerny opens the outer bronze tray and presents the swapped 1848 dummy roll demanding summary sunset -> Katarina has ten minutes to expose 1848-NOV in candlelight and fire Cerny's echo.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Interrupt Cerny emotionally to accuse him of fraud right away.",
                    "original_chosen_reaction": "Log both 1712 oaths with granite judicial fairness and wait strictly for physical evidence.",
                    "new_light_reframe": "Establishes Kolarova's incorruptible statutory spine before Exception One collides.",
                    "voice_fingerprint_check": "Granite-calm, exact Bohemian arch-notary precision.",
                },
                {
                    "character_id": "npc_jaroslav_cerny",
                    "obvious_cliche_reaction": "Sweat nervously and glance at the floor coffer.",
                    "original_chosen_reaction": "Invite Lake Geneva calmly to inspect every pristine leaf and move briskly for summary sunset.",
                    "new_light_reframe": "Makes his impending exposure under low candlelight far more devastating.",
                    "voice_fingerprint_check": "Smooth, contemptuous four-century bursar command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of Prague ghosts settle into razor-sharp courtroom stillness.",
                    "whole_life_pressure": "Wax heat warming her face while she gauges the exact three-inch raking angle to the lower-left endpaper.",
                    "sensory_perceptions": {
                        "sight": "Green silk endpapers gleaming flat under high tapers beside Milada Kolarova's locked steel chest.",
                        "hearing": "Cerny's dry boast ringing across vaulted limestone.",
                        "touch_and_kinesthetics": "Cold carved limestone rail steady beneath her Beat 59 scarred palm.",
                        "smell": "Warm beeswax, old calfskin, and centuries of cellar stone.",
                        "taste": "Dry candle smoke.",
                    },
                    "triggered_memories": ["Pan Vaclav Novotny tapping his grandfather's iron 1848-NOV colophon die on Celetna Street."],
                    "emotions": {"surface_emotion": "ice_calm_command", "hidden_underlying_emotion": "quiet_certainty_that_honest_craft_is_about_to_speak"},
                    "needs": ["Have Havlicek angle a single beeswax taper across the lower-left green silk endpaper and trigger Cerny's echo"],
                    "intentions": "Expose 1848-NOV cleanly on live six-city lens and invoke Cerny's 1712 motto.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Coiled vigilance tracking both Cerny's belt keys and Kolarova's steel chest clasp.",
                    "whole_life_pressure": "Holding his palm close to his breast pocket where the dry cream Exception Two card rests.",
                    "sensory_perceptions": {
                        "sight": "Cerny's gloved thumb resting inches from the lower-left silk corner.",
                        "hearing": "Havlicek granting Katarina ten minutes on open wire.",
                        "touch_and_kinesthetics": "Ingrid's 1996 St. Vitus rubbing tube cool beside Novotny's 1848-NOV key in his coat.",
                        "smell": "Beeswax and cold stone.",
                        "taste": "Faint candle soot.",
                    },
                    "triggered_memories": ["Stepping up beside Celeste inside Rotterdam's Scheepvaartkwartier Vault with Exception Two ready."],
                    "emotions": {"surface_emotion": "steady_watchfulness", "hidden_underlying_emotion": "sharp_anticipation_for_exception_two"},
                    "needs": ["Stand ready beside Celeste the instant Kolarova lays down Exception One"],
                    "intentions": "Track Kolarova's steel chest and match Celeste's stride onto the limestone lectern.",
                    "internal_monologue": "He put the dummy straight under Henrik's lens, green silk and all. One lowered beeswax candle and his four-century bluff splits right down the spine.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce satisfaction having placed her 1712 eyewitness oath onto permanent record without touching her Beat 120 censure.",
                    "whole_life_pressure": "Drafty cellar cold seeping through thin black wool.",
                    "sensory_perceptions": {
                        "sight": "Klara Dvorakova standing rigid beside the side wall staring straight at Cerny's green silk endpaper.",
                        "hearing": "Cerny calling for summary sunset with glacial arrogance.",
                        "touch_and_kinesthetics": "Gloved fingers resting ready atop her leather case holding Novotny's brass rubbing.",
                        "smell": "Beeswax and old parchment.",
                        "taste": "Cool air.",
                    },
                    "triggered_memories": ["Reading original brass-bound Annex Four in 1712 before a single Hradcany clerk touched a scraping knife."],
                    "emotions": {"surface_emotion": "glacial_parisian_poise", "hidden_underlying_emotion": "fierce_readiness_to_break_cernys_lock"},
                    "needs": ["Speak Exception Two cleanly beside Gabriel before Cerny seals the floor coffer"],
                    "intentions": "Hold her ground until Katarina springs 1848-NOV and Cerny lifts the true 1712 roll.",
                    "internal_monologue": "Intact green silk endpapers on a 1712 roll? Jaroslav really did think Savannah would show up without a bookbinder.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly uncompelled Viennese master-binder indignation watching Cerny wave an 1848 green-silk copy on Savannah's screen.",
                    "whole_life_pressure": "Leaning forward over Whitaker Archive's cedar table at four in the morning Georgia time with her thermos of hot coffee.",
                    "sensory_perceptions": {
                        "sight": "Cerny's green silk endpaper glowing clearly on Beatrice's diplomatic monitor.",
                        "hearing": "Cerny claiming her 1996 St. Vitus rubbing matches nothing.",
                        "touch_and_kinesthetics": "Bone folder tapping briskly against cedar.",
                        "smell": "Strong morning coffee and lemon vervain.",
                        "taste": "Black Viennese roast.",
                    },
                    "triggered_memories": ["Vaclav Novotny showing her his grandfather's 1848-NOV blind punch in 1996."],
                    "emotions": {"surface_emotion": "tart_craft_scorn", "hidden_underlying_emotion": "quiet_pride_watching_katarina_stay_calm"},
                    "needs": ["See low beeswax flame catch Vaclav's grandfather's blind colophon live on screen"],
                    "intentions": "Verify gutter four live for Henrik Lindholm the instant authentic 1712 Annex Four surfaces.",
                    "internal_monologue": "Green silk endpaper on a 1712 Bohemian charter! Vaclav's grandfather put 1848-NOV straight under that silk so liars like Cerny could never cheat the guild.",
                    "offscreen_activity": "Watching live from Savannah's 4:00 AM Whitaker Archive alongside Helena, Margot, Marcel, and Beatrice, wholly uncompelled Frau Ingrid Steiner points out Cerny's anachronistic 1848 green silk endpaper.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_293_script},
        "player_handoff": {
            "active_dilemma": "Jaroslav Cerny just laid his pristine 1848 three-statute dummy roll under Henrik Lindholm's camera demanding summary sunset, with only ten minutes granted to challenge it in 1712 candlelight.",
            "prompt": "How do you expose Vaclav Novotny's 1848-NOV blind colophon using only 1712 beeswax flame and trigger Cerny's vault-parity echo?",
        },
    }

    # =========================================================================
    # BEAT 294: Prague Old Town Vault - The Blind Colophon and the Floor Coffer
    # =========================================================================
    move_294 = (
        "Holding completely motionless sixteen minutes into the vault session at Thursday "
        "10:16 AM CET with zero electric lamps and zero mortals touched, I keep my Beat 59 "
        "scarred left palm flat on the limestone rail and invite Dr. Tomas Havlicek to lower "
        "one single 1712 beeswax taper three inches beside the lower-left green silk endpaper. "
        "The instant Pan Vaclav Novotny's grandfather's blind-stamped '1848-NOV' colophon leaps "
        "into sharp relief beneath Henrik Lindholm's live lens, I lock level eyes across the "
        "flame onto culpable 465-year-old Jaroslav Cerny and ask him calmly whether 'Stara Mesta "
        "Nezapominaji' truly lets an Old Town Bursar pass an 1848 binder's dummy off as 1712 "
        "brass, letting trg_s5_cerny_old_town_vault_ledger_echo fire live straight into Milada "
        "Kolarova's Exception One seals."
    )

    beat_294_script = (
        "INT. PRAGUE OLD TOWN VAULT (STAROMESTSKA KLENOTNICE) - MORNING (THURSDAY, MAR 4, 2027 - 10:16 AM CET / 4:16 AM EST)\n\n"
        "Dr. Tomas Havlicek lowers one tall 1712 beeswax taper three inches beside the lower-left "
        "green silk endpaper. Instantly, crisp raking shadow cuts out six unmistakable embossed "
        "characters straight under Lake Geneva's zoom lens: 1848-NOV!\n\n"
        "HAVLICEK\n"
        "1848-NOV! Embossed straight through the pasteboard beneath green silk! Jaroslav, you "
        "brought an 1848 binder's copy onto our outer bronze stand in front of six cities?!\n\n"
        "Across the flame, Jaroslav Cerny's gloved hand freezes dead above the dummy spine. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_cerny_old_town_vault_ledger_echo",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "1712_bursar_honor_fired_live_under_six_city_lens",
            },
            "trg_s5_cerny_old_town_vault_ledger_echo fired live as Cerny presented the 1848 dummy roll and Katarina invoked Stara Mesta Nezapominaji",
            trigger_id="trg_s5_cerny_old_town_vault_ledger_echo",
            targets=["npc_jaroslav_cerny"],
        )
        + "Driven by his own 1712 bursar pride, Cerny drops sharply to one knee, drives his "
        "iron belt key into a concealed floor plate beneath the oak stand, wrenches open the "
        "inner iron floor coffer, and lifts authentic Original Brass-Bound Hradcany 1712 Annex "
        "Four squarely onto the oak rail beneath Henrik Lindholm's camera!\n\n"
        "CERNY\n"
        "No! Stara Mesta Nezapominaji! No bursar of Staromestska Klenotnice hides behind a "
        "nineteenth-century binder's dummy like a common street forger! "
        + sc(
            "W",
            "object",
            "obj_original_1712_brass_annex_four",
            75,
            {
                "spatial_location": "prague_old_town_vault_oak_camera_rail",
                "physical_condition": "authentic_1712_brass_bound_roll_with_intact_gutter_four_and_st_vitus_watermark",
                "ownership_possession": "lifted_from_concealed_floor_coffer_by_jaroslav_cerny",
            },
            "Jaroslav Cerny unlocked the hidden floor coffer and placed authentic brass-bound 1712 Annex Four under Geneva's lens",
        )
        + "Look straight under your lens, Assessor Lindholm! Original Brass-Bound Hradcany 1712 "
        "Annex Four, intact hemp-stitched gutter four and St. Vitus four-petal flax watermark! "
        "Yes, I swapped the 1848 three-statute copy into the display tray Tuesday night to bury "
        "non-dynastic succession forever!\n\n"
        "STRANSKY\n"
        "Arch-Notary Kolarova, invoke statutory 1712 hierarchy right now! His tongue has been "
        "meddled with on consecrated vault stone!\n\n"
        "Arch-Notary Milada Kolarova casts one granite glare of pure disgust at Cerny, yet "
        "statutory 1712 duty binds her hand. Unlocking her steel chest cleanly, she sets the "
        "heavy gold 1712 Hradcany Golden Bull Charter Seal squarely beside Katarina Petrova's "
        "original 1712 Crimson Breakage Warrant bearing youthful blood-wax dead inside Cerny's "
        "sightline.\n\n"
        "KOLAROVA\n"
        "By 1712 College Statute, I enter the Hradcany Golden Bull Charter Seal paired with "
        "Katarina Petrova's original 1712 Crimson Breakage Warrant! "
        + sc(
            "M",
            "person_or_agent",
            "npc_jaroslav_cerny",
            50,
            {
                "emotional": "firing_bursar_confession -> rigid_exception_one_statutory_freeze",
            },
            "Milada Kolarova's two 1712 seals tripped Exception One, freezing Cerny mid-gesture",
        )
        + "Statutory seal hierarchy suspends irregular vault testimony immediately!\n\n"
        "Cerny snaps board-stiff staring at the crimson blood-wax, both hands clamping "
        "mechanically onto the brass-bound 1712 roll to drag it straight back into the dark "
        "floor coffer!\n\n"
        "CERNY\n"
        "Golden Bull Seal and 1712 Breakage Warrant verified! I seal this inner coffer shut as "
        "privileged Hradcany property!\n\n"
        "GABRIEL\n"
        "Too late to erase 1848-NOV or brass-bound Annex Four off six continents, Jaroslav! "
        "Celeste, step straight onto the oak rail with Ingrid's rubbing and Novotny's key right "
        "now! Exception Two!"
    )

    beat_294 = {
        "turn_metadata": {
            "beat_id": 294,
            "scene_title": "The Blind Colophon and the Floor Coffer",
            "location_id": "prague_old_town_vault",
            "in_world_timestamp": "2027-03-04T09:16:00Z",
            "in_world_day_label": "Thursday, Mar 04, 2027 - 10:16 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from Beat 293 (2027-03-04T09:00:00Z) to Thu Mar 4, 2027 10:16 AM CET.",
            "why_cut_here": "Cuts at maximum white-knuckle collision: 1848-NOV exposed in candlelight, Cerny's echo fired lifting authentic 1712 Annex Four, Kolarova tripping Exception One, and Gabriel + Celeste surging forward with Exception Two.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina forces Cerny's 1848 deception into daylight using pure beeswax flame and his own 1712 honor, while Stransky forces Kolarova to trip Exception One.",
                    "what_if_they_fail": "If Cerny shoves authentic brass-bound Annex Four back into the floor coffer before Exception Two lands, Hradcany seals it under statutory privilege.",
                    "why_now": "Cerny's hands are physically dragging the authentic 1712 brass roll back toward the floor coffer.",
                },
                "value_charge_flip": "archival_proof: concealed -> exposed_then_contested_by_exception_one",
                "active_opposition_and_clock": "Seconds before Cerny re-locks the inner floor coffer under Exception One.",
                "someone_behaves_badly": "Radek Stransky cries foul to shield Cerny's proven 1848 forgery by forcing Kolarova's statutory 1712 seals onto the oak rail.",
            },
            "core_problem": "Uncovering the truth via a triggered echo collides head-on with Milada Kolarova's incorruptible statutory duty to invoke Exception One.",
            "pressure_and_dilemma": "Gabriel and Celeste must dissolve Cerny cleanly via Exception Two on open daylight proof so authentic Annex Four stays on the table wholly free of compulsion taint.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "trg_s5_cerny_old_town_vault_ledger_echo FIRED LIVE exposing 1848-NOV and lifting authentic brass-bound 1712 Annex Four, then collided head-on with Exception One (1712 Golden Bull Seal + Katarina's 1712 Crimson Breakage Warrant); Exception Two poised next beat.",
                cerny_echo_status="firing",
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Cerny's outer roll bears 1848-NOV embossed under silk", "Authentic brass-bound 1712 Annex Four exists inside the floor coffer"],
                    "falsely_believes": ["Kolarova's Exception One seals might force a messy procedural mistrial"],
                    "hides": ["Cold, blistering outrage at Jaroslav Cerny for disgracing Hradcany before six cities"],
                    "must_not_know": ["What exact Exception Two words Gabriel and Celeste are about to speak"],
                },
                "npc_milada_kolarova": {
                    "knows": ["Cerny committed blatant 1848 forgery inside her vault", "Authentic 1712 Annex Four now sits in full view of Lake Geneva"],
                    "falsely_believes": ["She has honored statutory law while ensuring Geneva already saw the authentic brass roll"],
                    "hides": ["Quiet readiness to read Annex Four's final Clause Seven aloud the instant Cerny's echo clears"],
                    "must_not_know": ["That Gabriel and Celeste hold an explicit Beat 163 off-switch card dissolving Cerny cleanly"],
                },
            },
            "cause_and_effect": "Beat 293 gave Katarina ten minutes to challenge the outer tray -> Because low beeswax flame exposes 1848-NOV and fires Cerny's echo lifting authentic 1712 Annex Four -> Stransky forces Kolarova's Exception One seals onto the rail, triggering Gabriel and Celeste's Exception Two countermove.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Refuse to lay down the seals and cheer for Katarina.",
                    "original_chosen_reaction": "Glare at Cerny in pure disgust yet still lay down both 1712 seals because statutory duty is her spine.",
                    "new_light_reframe": "Makes Exception One feel earned, authentic, and unbent by plot convenience.",
                    "voice_fingerprint_check": "Unbending granite-formal Arch-Notary rigor.",
                },
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Cover up for his fellow Prague elder.",
                    "original_chosen_reaction": "Hold the beeswax taper himself and call out 1848-NOV aloud in front of six cities.",
                    "new_light_reframe": "Confirms Havlicek's genuine constitutional integrity versus Cerny's corruption.",
                    "voice_fingerprint_check": "Austere, principled Bohemian academic shock.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old ghost of her youthful 1712 blood-wax stirs faintly across the oak rail, steadied instantly by standing unmasked in broad witness.",
                    "whole_life_pressure": "Tallow smoke drifting sharp past her eyes while she holds her stance strictly behind the rail.",
                    "sensory_perceptions": {
                        "sight": "Her own 1712 crimson blood-wax gleaming beside authentic brass-bound Annex Four while Cerny's gloved hands clamp the leather.",
                        "hearing": "Gabriel calling Celeste straight to the oak lectern.",
                        "touch_and_kinesthetics": "Limestone rail cool beneath her Beat 59 scarred palm.",
                        "smell": "Hot beeswax, iron dust from the opened floor coffer, and aged brass.",
                        "taste": "Sharp wax smoke.",
                    },
                    "triggered_memories": ["Signing that 1712 blood-wax seal three centuries ago before learning how to fight in daylight."],
                    "emotions": {"surface_emotion": "unflinching_stillness", "hidden_underlying_emotion": "fierce_trust_in_gabriel_and_celeste"},
                    "needs": ["Step cleanly back so Exception Two dissolves Cerny permanently with zero residue"],
                    "intentions": "Yield the lectern wholly to Gabriel, Celeste, and uncompelled Klara Dvorakova.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pure kinetic clarity as every beat of planning locks into place.",
                    "whole_life_pressure": "Keeping the thin linen rubbing flat against his thumb so candle heat does not curl its corner.",
                    "sensory_perceptions": {
                        "sight": "Cerny's rigid forearms straining over the authentic 1712 brass roll.",
                        "hearing": "Henrik Lindholm leaning forward across Geneva's live speaker.",
                        "touch_and_kinesthetics": "Cream Exception Two card crisp in his left fingers, Ingrid's 1996 St. Vitus rubbing in his right.",
                        "smell": "Beeswax and damp iron.",
                        "taste": "Dry cellar air.",
                    },
                    "triggered_memories": ["Speaking Exception Two beside Celeste in Rotterdam and Antwerp to free a rival clean."],
                    "emotions": {"surface_emotion": "sharp_decisive_command", "hidden_underlying_emotion": "quiet_exultation_seeing_novotnys_craft_win"},
                    "needs": ["Speak 'Vltava, St. Vitus, Four Petals Unbroken' beside Celeste right now"],
                    "intentions": "Dissolve Cerny's trigger cleanly to expired so authentic Annex Four stands unchallenged.",
                    "internal_monologue": "Right on cue. Milada obeyed her statute, Cerny froze dead over the brass, and now our open-cards oath clears the whole vault clean.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Exhilarated four-century poise stepping shoulder-to-shoulder with Gabriel.",
                    "whole_life_pressure": "Watching the beeswax flame stay clear of Novotny's brass rubbing paper.",
                    "sensory_perceptions": {
                        "sight": "Original Brass-Bound 1712 Annex Four gleaming warm in candlelight for the first time in 315 winters.",
                        "hearing": "Stransky shouting over Milada's calm cadence.",
                        "touch_and_kinesthetics": "Pan Vaclav Novotny's 1848-NOV key steady in her gloved hand.",
                        "smell": "Old calfskin and melting wax.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Seeing that exact tarnished brass clasp in Prague in 1712."],
                    "emotions": {"surface_emotion": "razor_aristocratic_triumph", "hidden_underlying_emotion": "deep_satisfaction_vindicating_1712_honestly"},
                    "needs": ["Lay Novotny's key flush beside Ingrid's rubbing and release Cerny cleanly"],
                    "intentions": "Deliver Exception Two in crisp harmony with Gabriel.",
                    "internal_monologue": "There sits the real 1712 brass clasp I swore to under oath. Time to take Katarina's leash clean off Jaroslav's neck and let him choke on honest candlelight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Electrified artisan awe watching 1848-NOV leap out in beeswax shadow across an ocean.",
                    "whole_life_pressure": "Gripping her warm Bull Street vervain mug at 4:16 AM Eastern beside Ingrid Steiner and Beatrice Moreau.",
                    "sensory_perceptions": {
                        "sight": "Authentic brass-bound 1712 Annex Four glowing across Savannah's diplomatic screen.",
                        "hearing": "Cerny confessing his Tuesday night swap aloud before six cities.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid against her wool sweater.",
                        "smell": "Lemon vervain and cedar shelves.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Shining her own raking lamp across Clarisse's 1790 watermark in Beat 12."],
                    "emotions": {"surface_emotion": "fierce_breathless_focus", "hidden_underlying_emotion": "immense_pride_in_katarina_gabriel_and_celeste"},
                    "needs": ["Watch Exception Two dissolve Cerny cleanly and confirm authentic gutter four"],
                    "intentions": "Prepare Savannah's board verification for Henrik Lindholm.",
                    "internal_monologue": "A single 1712 beeswax taper beat four centuries of vault locks. Come on, Gabriel and Celeste, read Exception Two and finish it clean.",
                    "offscreen_activity": "Watching live from Savannah's Whitaker Archive beside Ingrid Steiner, Beatrice, Margot, and Marcel as Gabriel and Celeste step up to Prague's oak rail.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_294_script},
        "player_handoff": {
            "active_dilemma": "Exception One just froze Jaroslav Cerny with his hands clamping authentic brass-bound 1712 Annex Four toward the floor coffer.",
            "prompt": "Yield the oak rail cleanly to Gabriel and Celeste so Exception Two dissolves Cerny permanently and exposes what authentic 1712 Annex Four truly contains.",
        },
    }

    # =========================================================================
    # BEAT 295: Prague Old Town Vault - Four Petals Unbroken
    # =========================================================================
    move_295 = (
        "Stepping one clean pace back from the oak rail twelve minutes later at Thursday "
        "10:28 AM CET with both hands open and zero compulsion touching any mortal soul across "
        "all six cities, I yield the floor smoothly to Gabriel and censured Celeste. Watching "
        "them lay Frau Ingrid Steiner's certified 1996 St. Vitus four-petal flax rubbing flush "
        "beside Pan Vaclav Novotny's 1848-NOV colophon key and speak Exception Two aloud, "
        "'Vltava, St. Vitus, Four Petals Unbroken,' cleanly dissolving "
        "trg_s5_cerny_old_town_vault_ledger_echo permanently to expired, I watch wholly "
        "clear-headed Magistra Klara Dvorakova verify gutter four and brace sharply as Arch-Notary "
        "Milada Kolarova turns the final brass-clasp leaf of authentic 1712 Annex Four."
    )

    beat_295_script = (
        "INT. PRAGUE OLD TOWN VAULT (STAROMESTSKA KLENOTNICE) - MORNING (THURSDAY, MAR 4, 2027 - 10:28 AM CET / 4:28 AM EST)\n\n"
        "Gabriel and censured Celeste stride cleanly to the oak lectern, laying Frau Ingrid "
        "Steiner's certified 1996 St. Vitus four-petal flax rubbing flush beside Pan Vaclav "
        "Novotny's 1848-NOV colophon key directly beneath Henrik Lindholm's live lens.\n\n"
        "GABRIEL\n"
        "Vltava, St. Vitus, Four Petals Unbroken! Keep your 1712 seals dry, Arch-Notary "
        "Kolarova; Savannah does not need Jaroslav Cerny's wrist when two uncompelled "
        "bookbinders from Vienna and Celetna Street already broke his 1848 swap in daylight! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_cerny_old_town_vault_ledger_echo",
            100,
            {
                "activation_status": "firing -> expired",
                "intensity_level": "dissolved_cleanly_zero_residue_via_exception_two",
            },
            "Gabriel and Celeste spoke Exception Two beside Ingrid's 1996 rubbing and Novotny's 1848-NOV key, retiring trg_s5_cerny_old_town_vault_ledger_echo cleanly to expired",
            trigger_id="trg_s5_cerny_old_town_vault_ledger_echo",
            targets=["npc_jaroslav_cerny"],
        )
        + "\n\nEvery trace of stiffness drains instantly out of Jaroslav Cerny's shoulders. Blinking "
        "twice wholly clear-headed and uncompelled again, Cerny releases the brass-bound roll in "
        "ash-gray, bitter 465-year-old defeat as wholly clear-headed Magistra Klara Dvorakova "
        "steps briskly forward with her pocket magnifier. "
        + sc(
            "M",
            "person_or_agent",
            "npc_jaroslav_cerny",
            75,
            {
                "emotional": "rigid_exception_one_statutory_freeze -> bitter_exposed_bohemian_defeat",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_mind_wholly_free",
            },
            "Cerny's mind cleared completely via Exception Two while exposed in front of six cities",
        )
        + "\n\nDVORAKOVA\n"
        "Verified under Staromestska paleographic oath, Dean Havlicek and Assessor Lindholm! "
        "Frau Steiner's 1996 four-petal St. Vitus rubbing mates gutter four of this authentic "
        "brass-bound 1712 roll down to a tenth of a millimeter! Cerny's outer tray folio was an "
        "1848 Novotny workshop copy substituted deliberately to deceive Lake Geneva!\n\n"
        "HAVLICEK\n"
        "Surrender your 1712 iron vault keys onto this oak right now, Jaroslav! You stand "
        "suspended from Staromestska Klenotnice effective this instant for archival fraud before "
        "six cities! Not one more Hradcany seal sits in your pocket after today. Magistra Klara "
        "Dvorakova assumes Interim Vault Warden custody under Lake Geneva's open ledger!\n\n"
        "CERNY\n"
        "Take the iron ring, Tomas, and enjoy your applause from Georgia! Only tell Arch-Notary "
        "Kolarova to turn the FINAL brass-clasp leaf of Annex Four before Savannah starts "
        "packing champagne!\n\n"
        "Silence drops cold across the candlelit vault. Arch-Notary Milada Kolarova eases the "
        "tarnished brass clasp open cleanly beneath Henrik Lindholm's live lens, her granite "
        "voice ringing sharp across two continents. "
        + sc(
            "M",
            "person_or_agent",
            "npc_milada_kolarova",
            50,
            {
                "location": "prague_old_town_vault",
                "emotional": "piercing_historical_candor -> austere_constitutional_gravity",
                "knowledge_gained": "read_unseen_1712_annex_four_clause_seven_continuity_rider_aloud",
            },
            "Milada Kolarova unsealed and read the unseen final Clause Seven of authentic 1712 Annex Four",
        )
        + "\n\nKOLAROVA\n"
        "Read Clause Seven of authentic 1712 Annex Four verbatim onto Lake Geneva's docket, "
        "Henrik: 'Non-dynastic craft succession vests in perpetuity ONLY upon surviving "
        "Hradcany's Triple-Chamber Mortal-Continuity Stress Audit inside Great Vladislav Hall, "
        "where living non-immortal custodians AND an accredited independent civic auditor must "
        "withstand live cross-examination alongside the appellant completely independent of "
        "immortal shields!' March twentieth just found its real blade, Katarina Petrova."
    )

    beat_295 = {
        "turn_metadata": {
            "beat_id": 295,
            "scene_title": "Four Petals Unbroken",
            "location_id": "prague_old_town_vault",
            "in_world_timestamp": "2027-03-04T09:28:00Z",
            "in_world_day_label": "Thursday, Mar 04, 2027 - 10:28 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from Beat 294 (2027-03-04T09:16:00Z) to Thu Mar 4, 2027 10:28 AM CET.",
            "why_cut_here": "Delivers a triumphant 'Yes, But Worse!' reversal: Cerny's echo expires cleanly and authentic 1712 Annex Four is won, ONLY to unveil unseen Clause Seven forcing Savannah, New Orleans, and unbought Charleston's living mortals to face Great Vladislav Hall live on March 20.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Celeste dissolve Cerny cleanly and lock authentic 1712 Annex Four on record, while Kolarova enforces Annex Four's unforgiving Clause Seven test for March 20.",
                    "what_if_they_fail": "If Savannah's mortal custodians and Charleston's unbought civic auditor cannot withstand live Vladislav Hall scrutiny on March 20, non-dynastic succession fails.",
                    "why_now": "Authentic brass-bound 1712 Annex Four just opened under Geneva's camera for the first time since 1848.",
                },
                "value_charge_flip": "victory: vault_won -> steep_march_20_mortal_audit_gauntlet",
                "active_opposition_and_clock": "trg_s5_cerny_old_town_vault_ledger_echo retired cleanly to expired; Ten-Day Vault Compact closes tomorrow Fri Mar 5; Clause Seven points straight to Sat Mar 20 Great Vladislav Hall.",
                "someone_behaves_badly": "Even stripped of his iron keys, Jaroslav Cerny sneers bitterly and points straight to Clause Seven to twist the knife into Savannah's triumph.",
            },
            "core_problem": "Winning authentic 1712 Annex Four proves non-dynastic craft succession IS lawful, yet binds living mortal citizens (including unbought Harriet Hollis) to withstand Europe's fiercest constitutional stress audit live on March 20.",
            "pressure_and_dilemma": "Katarina cannot fight Clause Seven for Helena, Camille, or Harriet; she can only clear the board honestly and trust uncompelled mortals to stand on Prague stone.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "trg_s5_cerny_old_town_vault_ledger_echo DISSOLVED PERMANENTLY TO EXPIRED via Exception Two with zero residue and zero innocent mortals touched; Ten-Day Vault Compact ready for formal closure Fri Mar 5; 60-Day Prague Appeal escalates sharply via Annex Four Clause Seven.",
                cerny_echo_status="expired_explicitly",
            ),
            "who_knows_what": {
                "npc_jaroslav_cerny": {
                    "knows": ["His mind is 100% clear and uncompelled again", "He is suspended from vault custody", "Clause Seven binds March 20 to a Mortal-Continuity Stress Audit"],
                    "falsely_believes": ["Hardline minority elders appointing Procurator Ondrej Barta as Constitutional Examiner will still crush Savannah on March 20"],
                    "hides": ["His plan to invoke College Bylaw Four tonight to nominate culpable 410yo Procurator Ondrej Barta as Senior Constitutional Examiner"],
                    "must_not_know": ["That newly installed Interim Vault Warden Klara Dvorakova is about to audit his suspended 1712 Exchequer drawers"],
                },
                "npc_klara_dvorakova": {
                    "knows": ["Authentic 1712 Annex Four matches Ingrid's rubbing to 0.1mm", "Havlicek just made her Interim Vault Warden"],
                    "falsely_believes": ["Cerny's suspension removes the worst archival sabotage from Hradcany"],
                    "hides": ["Quiet scholarly triumph taking custody of Staromestska Klenotnice's iron keys"],
                    "must_not_know": ["What suppressed 1712 Exchequer Fee Receipt naming Ondrej Barta sits inside Cerny's locked cabinet"],
                },
            },
            "cause_and_effect": "Beat 294 left Cerny frozen under Exception One -> Because Gabriel and Celeste speak Exception Two beside Ingrid's rubbing and Novotny's key -> trg_s5_cerny_old_town_vault_ledger_echo expires cleanly, Havlicek suspends Cerny and names Klara Dvorakova Interim Vault Warden, and Kolarova reads unseen Clause Seven setting up March 20's Series Finale gauntlet.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "obvious_cliche_reaction": "Break down apologizing for hiding Annex Four.",
                    "original_chosen_reaction": "Drop the iron key ring onto oak with venomous dignity and tell Milada to turn the final brass clasp so Clause Seven hits Savannah right in the ribs.",
                    "new_light_reframe": "Prevents a hollow villain collapse and organically bridges straight to the Series Finale.",
                    "voice_fingerprint_check": "Acidic four-century Bohemian traditionalist grit.",
                },
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Skip Clause Seven out of sympathy for Katarina's 1712 glazier rescue.",
                    "original_chosen_reaction": "Read every unforgiving syllable of Clause Seven straight onto Lake Geneva's docket.",
                    "new_light_reframe": "Maintains Kolarova's incorruptible granite credibility.",
                    "voice_fingerprint_check": "Unsparing legal clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant protective chill realizing Clause Seven calls Helena, Camille, and an unbought civic auditor straight onto Prague stone beside Kral's wire.",
                    "whole_life_pressure": "Watching Klara Dvorakova lift the heavy iron vault key ring cleanly off the oak rail.",
                    "sensory_perceptions": {
                        "sight": "Authentic brass-bound 1712 Annex Four gleaming open beside Ingrid's 1996 St. Vitus rubbing and Novotny's 1848-NOV key.",
                        "hearing": "Milada Kolarova's granite cadence reading Clause Seven across six diplomatic speakers.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm warm against the wool of her sleeve.",
                        "smell": "Beeswax, old brass, and damp Prague stone.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Harriet Hollis tearing Willem van Dijk's $140,000 waiver in half on live Charleston camera."],
                    "emotions": {"surface_emotion": "composed_sovereign_focus", "hidden_underlying_emotion": "fierce_determination_to_shield_savannahs_mortal_delegates_honestly"},
                    "needs": ["Close the Ten-Day Vault Compact cleanly tomorrow morning and lock strict safe-conduct rules for March 20"],
                    "intentions": "Meet Havlicek, Kolarova, Lindholm, and Gruber in Carolinum Cloister tomorrow morning to retire the vault compact and seal March 20's terms.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp relief at retiring Cerny's echo cleanly followed instantly by cold vigilance over Clause Seven.",
                    "whole_life_pressure": "Folding the spent cream Exception Two card cleanly inside his coat beside Marcel's flask.",
                    "sensory_perceptions": {
                        "sight": "Cerny's bitter glare across the candlelit vault and Klara Dvorakova cradling the authentic brass roll.",
                        "hearing": "Savannah and Charleston's sudden hushed intake over the diplomatic speakers.",
                        "touch_and_kinesthetics": "Cold limestone floor steady beneath his boots.",
                        "smell": "Beeswax and aged leather.",
                        "taste": "Faint candle smoke.",
                    },
                    "triggered_memories": ["Watching Helena stand unflinching across green Vienna marble three months ago."],
                    "emotions": {"surface_emotion": "steady_calmed_resolve", "hidden_underlying_emotion": "alert_readiness_for_cernys_hardline_countermove"},
                    "needs": ["Ensure tomorrow's Carolinum compact locks ironclad mortal-witness protections onto Great Vladislav Hall"],
                    "intentions": "Watch Cerny's allies closely after Havlicek adjourns today's vault session.",
                    "internal_monologue": "Cerny lost his keys and his dummy roll died in candlelight, yet Clause Seven just moved the whole chessboard straight into Great Vladislav Hall on March twentieth.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep vindication seeing authentic 1712 Annex Four verified after three centuries.",
                    "whole_life_pressure": "Cold stone floor numbing her toes inside thin leather boots.",
                    "sensory_perceptions": {
                        "sight": "Henrik Lindholm nodding crisp approval on Geneva's monitor beside Mathilde von Sternberg.",
                        "hearing": "Milada Kolarova's Clause Seven citation echoing off the vault arch.",
                        "touch_and_kinesthetics": "Plain Beat 120 wool cuff steady beside Novotny's brass rubbing.",
                        "smell": "Melting tallow and ancient vellum.",
                        "taste": "Cool cellar air.",
                    },
                    "triggered_memories": ["Standing in Geneva's High Seat Chamber when three brass corners clicked flush."],
                    "emotions": {"surface_emotion": "cool_unsentimental_steel", "hidden_underlying_emotion": "sharp_admiration_for_katarinas_discipline"},
                    "needs": ["Retire the Ten-Day Vault Compact cleanly tomorrow morning before ten sharp"],
                    "intentions": "Help Lindholm and Sternberg draft tight Vladislav Hall rules tomorrow in Carolinum.",
                    "internal_monologue": "Zero residue on Jaroslav, zero innocent Czechs touched, and original Annex Four verified to a tenth of a millimeter. Now we see whether Charleston's unbought surveyor is stubborn enough to fly to Prague.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly uncompelled Lowcountry grit sharpening instantly at hearing Prague summon an independent civic auditor to Europe.",
                    "whole_life_pressure": "Sipping hot coffee from her scuffed steel King Street thermos at 4:28 AM inside Charleston Harbor Exchange beside Commissioner Eleanor Rutledge.",
                    "sensory_perceptions": {
                        "sight": "Candlelit Prague limestone flickering across Charleston's glowing video monitor.",
                        "hearing": "Milada Kolarova reading Clause Seven's requirement for an accredited independent civic auditor.",
                        "touch_and_kinesthetics": "Warm steel thermos cap solid in her palm.",
                        "smell": "Strong black coffee and harbor salt outside East Bay glass.",
                        "taste": "Bitter dark roast.",
                    },
                    "triggered_memories": ["Tearing Rotterdam's $140,000 private waiver cleanly in half on East Bay Street."],
                    "emotions": {"surface_emotion": "cool_unblinking_grit", "hidden_underlying_emotion": "fierce_refusal_to_let_european_elders_audit_charlestons_seal_behind_her_back"},
                    "needs": ["Verify with Eleanor Rutledge that Charleston's municipal travel voucher covers an independent trip if required"],
                    "intentions": "Keep absolute civic independence from Savannah and Prague alike.",
                    "internal_monologue": "A Prague notary wants an independent civic auditor standing inside a Bohemian castle on March twentieth? Nobody audits Charleston's brass stamp behind my back.",
                    "offscreen_activity": "Watching live from Charleston Harbor Exchange beside Eleanor Rutledge, wholly unbought Harriet Hollis checks her passport expiration date and Charleston's civic audit budget.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_295_script},
        "player_handoff": {
            "active_dilemma": "Cerny's echo is cleanly expired and authentic brass-bound 1712 Annex Four stands verified, yet unseen Clause Seven demands a Triple-Chamber Mortal-Continuity Stress Audit in Great Vladislav Hall on March 20.",
            "prompt": "How do you formally retire the Ten-Day Old Town Vault Compact tomorrow morning and lock binding rules onto March 20's Series Finale Conclave?",
        },
    }

    # =========================================================================
    # BEAT 296: Hradcany Carolinum Cloister - The Compact Retired and the Clock to March Twenty
    # =========================================================================
    move_296 = (
        "Advancing twenty-three hours and seventeen minutes to Friday morning, March 5, 2027 at "
        "9:45 AM CET (3:45 AM EST / 2:45 AM CST), fifteen minutes before our 240-hour Old Town "
        "Vault Dual-Key Compact reaches full term, I step openly into Hradcany's Carolinum "
        "Cloister beside Gabriel, censured Celeste, and Neutral Observer Alois Gruber. Watching "
        "Senior Assessor Henrik Lindholm certify authentic brass-bound 1712 Annex Four and retire "
        "trg_s5_prague_old_town_vault_dual_key_compact permanently to expired with wholly "
        "clear-headed Klara Dvorakova seated as Interim Vault Warden, I co-enter our fifteen-day "
        "trg_s5_vladislav_1712_quorum_continuity_compact locking strict mortal-witness shields "
        "onto Saturday March twentieth's Final High Conclave inside Great Vladislav Hall."
    )

    beat_296_script = (
        "INT. PRAGUE HRADCANY CAROLINUM CLOISTER - MORNING (FRIDAY, MAR 5, 2027 - 9:45 AM CET / 3:45 AM EST / 2:45 AM CST)\n\n"
        "Clear March sunlight fills carved limestone arches where authentic brass-bound 1712 "
        "Annex Four rests sealed under glass beside wholly clear-headed Interim Vault Warden "
        "Klara Dvorakova. Across six glowing monitors sit Lake Geneva, Savannah, New Orleans, "
        "and Charleston while Dr. Tomas Havlicek, Arch-Notary Milada Kolarova, Neutral Observer "
        "Alois Gruber, Katarina, Gabriel, and censured Celeste stand at the oak rail.\n\n"
        "LINDHOLM (V.O.)\n"
        "Entered at nine-forty-eight Central European, twelve minutes ahead of our two-hundred-"
        "forty-hour deadline! Original Brass-Bound Hradcany 1712 Annex Four stands physically "
        "authenticated against Frau Ingrid Steiner's 1996 St. Vitus rubbing, both living 1712 "
        "eyewitness oaths stand complete, and zero innocent Czech citizens were compelled! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_prague_old_town_vault_dual_key_compact",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "satisfied_and_retired_ahead_of_240h_deadline",
            },
            "Henrik Lindholm certified original 1712 Annex Four and both eyewitness oaths, retiring trg_s5_prague_old_town_vault_dual_key_compact cleanly to expired",
            trigger_id="trg_s5_prague_old_town_vault_dual_key_compact",
            targets=[
                "pc_katarina",
                "npc_gabriel",
                "npc_celeste",
                "npc_tomas_havlicek",
                "npc_jaroslav_cerny",
                "npc_milada_kolarova",
            ],
        )
        + "The Ten-Day Old Town Vault Dual-Key Compact is hereby SATISFIED AND PERMANENTLY RETIRED! "
        "Suspended Bursar Jaroslav Cerny's summary-sunset motion is DENIED WITH PREJUDICE!\n\n"
        "HAVLICEK\n"
        "Hradcany accepts Geneva's certification cleanly, Henrik, and confirms Magistra Klara "
        "Dvorakova as Interim Vault Warden. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            50,
            {
                "role": "prague_1712_interim_old_town_vault_warden",
                "emotional": "sharp_paleographic_warning -> stern_unbought_vault_stewardship",
            },
            "Dr. Tomas Havlicek formally confirmed wholly uncompelled Klara Dvorakova as Interim Vault Warden",
        )
        + "Now honor Annex Four Clause Seven in wet ink! Fifteen days remain until Saturday, "
        "March twentieth inside Hradcany's Great Vladislav Hall. Co-sign our Vladislav "
        "Triple-Chamber Continuity Compact right now!\n\n"
        "STERNBERG (V.O.)\n"
        "Countersigned by House Sternberg, Zurich, and Bern! Read both hard safeguards aloud, "
        "Henrik, before a single pen lifts: Exception One forfeits any party's constitutional "
        "standing instantly upon breaching safe-conduct, coercing any mortal witness, OR "
        "tampering with Ludvik Kral's Alpine video feed! Exception Two enters a fifty-year "
        "Hradcany regency ONLY if Savannah's rotating mortal custodians and their unbought "
        "independent civic auditor fail to withstand live continuity examination on March "
        "twentieth!\n\n"
        "GRUBER\n"
        "Countersigned as Neutral Constitutional Observer. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_vladislav_1712_quorum_continuity_compact",
            75,
            {
                "name": "Great Vladislav Hall 1712 Triple-Chamber Mortal-Continuity Compact (15-Day / 360h Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 360.0,
                "condition": "Within 15 days (expiring Sat Mar 20, 2027 9:45 AM CET ahead of Great Vladislav Hall's Final High Conclave roll-call), Hradcany's 1712 College, Lake Geneva's High Seat, Neutral Observer Vienna, and Savannah/New Orleans/Charleston's living mortal delegates must convene in open daylight for Final High Conclave judgment on perpetual non-dynastic succession, including impeached Ludvik Kral's controlled live Alpine video cross-examination and Prague's Mortal-Continuity Stress Audit.",
                "exceptions": [
                    "Exception 1: Any breach of Katarina Petrova and Gabriel's permanent European safe-conduct, coercion of any innocent mortal delegate, or unauthorized tampering/splicing of Ludvik Kral's live Alpine video feed permanently forfeits the offending party's constitutional standing.",
                    "Exception 2: If Savannah's rotating mortal custodians (Helena, Camille) and their unbought independent civic auditor fail to demonstrate unanimous uncompelled self-governance independent of immortal shields on March 20, Hradcany enters a 50-year probationary regency over post-1712 seats.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled across all 296+ beats",
                    "Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, 18,000 oz Bi-River Endowment, and Harriet Hollis's $1,230,000 Charleston fund remain inviolate",
                    "Celeste's freed 1919 Paris bank stays untouched and her Beat 120 Two-Year Enforcement Censure remains scrupulously intact",
                ],
                "intensity_driver": "15_day_series_finale_vladislav_hall_convergence",
            },
            "All six cities co-entered the 15-day Vladislav Triple-Chamber Mortal-Continuity Compact locking Sat Mar 20's Series Finale",
            trigger_id="trg_s5_vladislav_1712_quorum_continuity_compact",
            targets=[
                "pc_katarina",
                "npc_gabriel",
                "npc_helena",
                "npc_camille_bouchard",
                "npc_celeste",
                "npc_tomas_havlicek",
                "npc_milada_kolarova",
            ],
        )
        + "Fifteen days to Great Vladislav Hall, Katarina Petrova, zero velvet curtains left and "
        "Vienna watching every witness door from Charles Bridge to Hradcany Square.\n\n"
        "HELENA (V.O.)\n"
        "Signed for Savannah's rotating mortal board! Camille, Frau Ingrid Steiner, Beatrice "
        "Moreau, and I are booking our flight straight to Prague, and every spring apprentice "
        "stays safely bolted inside Whitaker Archive while we answer Hradcany face to face!\n\n"
        "KOLAROVA\n"
        "Compact sealed. Only hear one statutory notice before adjourning, Dean Havlicek: under "
        "1712 College Bylaw Four, our hardline minority bench just exercised its formal right to "
        "appoint March twentieth's Senior Constitutional Examiner."
    )

    beat_296 = {
        "turn_metadata": {
            "beat_id": 296,
            "scene_title": "The Compact Retired and the Clock to March Twenty",
            "location_id": "prague_hradcany_carolinum_cloister",
            "in_world_timestamp": "2027-03-05T08:45:00Z",
            "in_world_day_label": "Friday, Mar 05, 2027 - 9:45 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 17 minutes",
            "calendar_check": "Advances monotonically +23h17m from Beat 295 (2027-03-04T09:28:00Z) to Fri Mar 5, 2027 9:45 AM CET (239.75h / 240h on Ten-Day Vault Compact).",
            "why_cut_here": "Cleanly retires the Ten-Day Vault Compact to expired, plants the 15-day Great Vladislav Hall Continuity Compact, and drops Kolarova's ominous button that hardline minority elders just appointed March 20's Senior Constitutional Examiner.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and Lake Geneva lock strict safe-conduct and video-integrity rules into March 20's Series Finale compact, while Prague's hardline minority elders move to seize the Examiner's chair.",
                    "what_if_they_fail": "If an unchecked hardline Examiner rigs March 20's stress audit or ambushes Savannah's mortal witnesses, Hradcany imposes a 50-year probationary regency.",
                    "why_now": "The 240-hour Old Town Vault Compact expires in 15 minutes, opening the final 15-day sprint to Saturday March 20.",
                },
                "value_charge_flip": "momentum: vaulted_triumph -> hardline_examiner_shadow",
                "active_opposition_and_clock": "trg_s5_prague_old_town_vault_dual_key_compact RETIRED TO EXPIRED; NEW 15-day trg_s5_vladislav_1712_quorum_continuity_compact (360h to Sat Mar 20 9:45 AM CET) + 60-day Prague Appeal.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Suspending Jaroslav Cerny cleansed the vault keys, yet Hradcany's 1712 bylaws still hand the hardline minority bench the power to name March 20's Senior Constitutional Examiner.",
            "pressure_and_dilemma": "Must uncover whom Cerny's minority elders appointed and how they plan to link up with Ludvik Kral's Alpine video cross-examination before Savannah's mortal delegates land in Prague.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "trg_s5_prague_old_town_vault_dual_key_compact RETIRED PERMANENTLY TO EXPIRED (239.75h / 240h); NEW trg_s5_vladislav_1712_quorum_continuity_compact (360h / 15-day clock to Sat Mar 20) planted cleanly alongside the 60-day Prague Appeal.",
                vault_compact_status="expired_explicitly",
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
            ),
            "who_knows_what": {
                "npc_milada_kolarova": {
                    "knows": ["The Ten-Day Vault Compact retired cleanly", "Hardline minority elders invoked Bylaw Four to appoint March 20's Senior Constitutional Examiner"],
                    "falsely_believes": ["Dean Havlicek and Lake Geneva can keep the Examiner strictly inside written rules"],
                    "hides": ["Cold dislike for Procurator Ondrej Barta, whom she remembers from 1712"],
                    "must_not_know": ["That Barta is secretly coordinating an unauthorized Alpine relay splice with Kral's counsel"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Klara Dvorakova holds Interim Vault Warden custody", "Fifteen days remain until Great Vladislav Hall"],
                    "falsely_believes": ["A vigorous continuity stress audit will genuinely test whether non-dynastic craft can endure"],
                    "hides": ["Quiet unease over hardline Bylaw Four politics tainting his constitutional court"],
                    "must_not_know": ["That Barta took a 1712 gold-gilding kickback on the Prochazka servitude warrant"],
                },
            },
            "cause_and_effect": "Beat 295 exposed authentic 1712 Annex Four and unseen Clause Seven -> Because Lake Geneva retires the Ten-Day Vault Compact cleanly and seals the 15-day Vladislav Compact -> Prague's hardline minority invokes Bylaw Four to appoint a hostile Senior Constitutional Examiner for March 20.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Concede the entire 60-day appeal immediately because Cerny cheated.",
                    "original_chosen_reaction": "Accept Geneva's vault ruling cleanly, install unbought Klara Dvorakova as Warden, and still hold Savannah strictly to Annex Four Clause Seven.",
                    "new_light_reframe": "Keeps Havlicek a principled, formidable constitutional jurist rather than a paper tiger.",
                    "voice_fingerprint_check": "Austere Bohemian legal rigor.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Warn Katarina anxiously about the hardline minority.",
                    "original_chosen_reaction": "Sign cleanly as Neutral Constitutional Observer with one ice-dry line noting zero velvet curtains remain.",
                    "new_light_reframe": "Maintains Gruber's calm grandmaster poise before he brings Bern's intelligence Sunday.",
                    "voice_fingerprint_check": "Measured Viennese understatement.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant sharp instinct clicking onto Kolarova's closing Bylaw Four warning.",
                    "whole_life_pressure": "Ink drying neat on her wet-ink signature under March window sun beside her Beat 59 scarred palm.",
                    "sensory_perceptions": {
                        "sight": "Authentic brass-bound 1712 Annex Four gleaming under glass beside Klara Dvorakova's steady hands.",
                        "hearing": "Henrik Lindholm retiring the Ten-Day Vault Compact on permanent Geneva record.",
                        "touch_and_kinesthetics": "Warm fountain pen nib lifting cleanly off vellum.",
                        "smell": "Limestone, oak polish, and fresh ink.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Signing away her lifetime vote on Beatrice's bench a month ago knowing real craft had to stand without her."],
                    "emotions": {"surface_emotion": "composed_vigilance", "hidden_underlying_emotion": "sharp_curiosity_over_whom_cernys_bloc_appointed"},
                    "needs": ["Identify Hradcany's newly appointed Senior Constitutional Examiner immediately and warn Savannah"],
                    "intentions": "Meet Neutral Observer Alois Gruber and Celeste once Geneva's clerk file prints the Examiner's name.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep satisfaction retiring both Cerny's echo and the vault compact, tempered immediately by Bylaw Four.",
                    "whole_life_pressure": "Checking the March 14 US Daylight Saving time shift on his travel pocket calendar for Helena's flight.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber's cool gaze narrowing fractionally at Kolarova's final sentence.",
                        "hearing": "Helena's bright Georgia voice promising Savannah's board is flying east.",
                        "touch_and_kinesthetics": "Beat 1 closed silver watch warm inside his waistcoat.",
                        "smell": "Cold stone and parchment.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Season 3 Beat 187 when retiring Vienna's audit immediately woke Rotterdam and Charleston."],
                    "emotions": {"surface_emotion": "steady_poise", "hidden_underlying_emotion": "sharp_tactical_alertness"},
                    "needs": ["Find out who Cerny's hardline minority just named Examiner and how it ties to Kral"],
                    "intentions": "Press Alois Gruber over Sunday afternoon coffee once Bern wires the docket name.",
                    "internal_monologue": "Two Prague clocks down clean, zero innocent souls touched, and fifteen days to Great Vladislav Hall. Whoever Cerny's bloc just put in the Examiner's chair is not planning polite questions.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant 1712 memory twitching at the mention of Hradcany's hardline minority invoking Bylaw Four.",
                    "whole_life_pressure": "Waiting on her Paris bank clerk's afternoon confirmation wire.",
                    "sensory_perceptions": {
                        "sight": "Milada Kolarova locking her steel chest shut with a crisp metallic snap.",
                        "hearing": "Mathilde von Sternberg locking video-tampering safeguards into Exception One.",
                        "touch_and_kinesthetics": "Un-signeted Beat 120 lapel resting neat against her collar.",
                        "smell": "Aged paper and cold March frost.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["The cold-eyed 1712 Prague Continuity Bureau censors who sat behind Ludvik Kral's predecessor."],
                    "emotions": {"surface_emotion": "sharp_parisian_alertness", "hidden_underlying_emotion": "cold_dread_suspecting_ondrej_bartas_name"},
                    "needs": ["Confirm via Geneva's registry whether Procurator Ondrej Barta took the Examiner chair"],
                    "intentions": "Pull Geneva's 1712 Continuity Bureau dossier tonight before meeting Gruber Sunday.",
                    "internal_monologue": "Bylaw Four. If Jaroslav's minority elders dragged Ondrej Barta out of the Continuity Bureau, March twentieth is going straight for Savannah's mortal witnesses.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four-century bureaucratic venom savoring his Bylaw Four appointment as Senior Constitutional Examiner.",
                    "whole_life_pressure": "Inspecting his locked 1712 leather portfolio holding archival photographs from 1919 New Orleans and 1986 Charleston.",
                    "sensory_perceptions": {
                        "sight": "Three dated photographs of Katarina Petrova separated by a century laid side by side on dark walnut.",
                        "hearing": "Encrypted phone chime signaling Advocate Dr. Martin Zeman's Alpine courier.",
                        "touch_and_kinesthetics": "Heavy 1712 Continuity Bureau seal cold in his gloved fist.",
                        "smell": "Cedar drawer polish and cold stone.",
                        "taste": "Bitter black Bohemian tea.",
                    },
                    "triggered_memories": ["Drafting the 1712 Prochazka servitude warrant for gold-gilding coin before Katarina burned it."],
                    "emotions": {"surface_emotion": "bloodless_bureaucratic_calm", "hidden_underlying_emotion": "cold_vindictive_satisfaction"},
                    "needs": ["Coordinate with Kral's Alpine counsel to ambush Savannah's mortal witnesses and Harriet Hollis on March 20"],
                    "intentions": "Petition Dean Havlicek next week for sole preliminary exhibit-screening authority ahead of Vladislav Hall.",
                    "internal_monologue": "Jaroslav played clumsy games with 1848 paper and lost his keys. On March twentieth I do not need forged books; one unaging photograph laid before South Carolina's surveyor shatters their mortal charter in ten seconds.",
                    "offscreen_activity": "Newly appointed Senior Constitutional Examiner Procurator Ondrej Barta (410) prepares his March 20 Mortal-Exposure dossier and coordinates quietly with Kral's Alpine counsel.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_296_script},
        "player_handoff": {
            "active_dilemma": "The Ten-Day Vault Compact is retired cleanly and the 15-day Great Vladislav Hall Continuity Compact is live, yet Prague's hardline minority just appointed March 20's Senior Constitutional Examiner under Bylaw Four.",
            "prompt": "How do you react when Neutral Observer Alois Gruber brings Bern's decoded remand dispatch into your Mala Strana parlor on Sunday afternoon?",
        },
    }

    return [
        (move_293, beat_293),
        (move_294, beat_294),
        (move_295, beat_295),
        (move_296, beat_296),
    ]


def _build_beats_297_to_300() -> list[tuple[str, dict[str, Any]]]:
    """Beats 297-300: Alois Gruber exposes Cerny's Bylaw Four appointment of culpable 410-year-old
    Procurator Ondrej Barta and Kral's March 20 unaging-photograph ambush aimed at unbought
    Harriet Hollis; Katarina lays the crisis flat on Savannah and New Orleans's wire as Harriet
    decides autonomously to fly to Prague on Charleston's own travel voucher; wholly clear-headed
    Interim Vault Warden Klara Dvorakova uncovers Barta's suppressed 1712 Prochazka kickback
    receipt, Kral's unauthorized Alpine relay splice, and Barta's Vysehrad Casemate Gate walk;
    and Katarina honors Beat 163's open-cards oath live on Savannah's wire ahead of Vysehrad."""

    # =========================================================================
    # BEAT 297: Mala Strana Inn Parlor - The Shadow Beneath Kral's Wire
    # =========================================================================
    move_297 = (
        "Advancing two days, six hours, and forty-five minutes to Sunday afternoon, March 7, 2027 "
        "at 4:30 PM CET (10:30 AM EST) inside our warm Mala Strana inn parlor thirteen days ahead "
        "of Great Vladislav Hall, I admit Neutral Constitutional Observer Director Alois Gruber "
        "openly beside Gabriel and censured Celeste. Setting my Beat 59 scarred palm calmly "
        "beside Henrik Lindholm's freshly decoded Bernese remand cable, I ask Gruber straight "
        "whom Jaroslav Cerny's hardline minority elders just seated as Senior Constitutional "
        "Examiner and how they linked up with Ludvik Kral's Alpine wire."
    )

    beat_297_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - AFTERNOON (SUNDAY, MAR 7, 2027 - 4:30 PM CET / 10:30 AM EST)\n\n"
        "Dry Bohemian snow dusts the sill while Director Alois Gruber sets a sealed Bernese "
        "telegraph folder squarely onto oak beside Gabriel's Beat 1 silver watch and Celeste's "
        "untouched espresso cup. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "sharp_neutral_enforcement -> lucid_strategic_gravity",
                "knowledge_gained": "procurator_ondrej_barta_named_examiner_planning_unaging_photograph_ambush",
            },
            "Alois Gruber delivered Bern's decoded intelligence naming Procurator Ondrej Barta and Kral's photograph ambush",
        )
        + "\n\nGRUBER\n"
        "Drink your coffee warm, Katarina Petrova; Bern's clerk file just named the viper "
        "Jaroslav Cerny's minority elders elevated under Bylaw Four. Procurator Ondrej Barta, "
        "four hundred ten years old, head of Hradcany's Constitutional Continuity Bureau, and "
        "the exact junior clerk who co-drafted Mistr Jan Prochazka's 1712 servitude warrant "
        "before you fed it to the fire.\n\n"
        "CELESTE\n"
        "Ondrej Barta! Four centuries of bloodless ink and cold eyes! I knew that frozen "
        "Bohemian ledger-rat was still breathing behind Carolinum's walls! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "emotional": "razor_focused_urgency -> fierce_1712_recognition_alert",
                "knowledge_gained": "ondrej_barta_co_drafted_1712_prochazka_servitude_warrant",
            },
            "Celeste recognized Ondrej Barta from 1712 as co-author of the Prochazka servitude warrant",
        )
        + "Wait a second, Alois: Barta never wastes breath debating medieval paper. What knife "
        "is he sharpening for March twentieth beside Ludvik Kral's Alpine camera?\n\n"
        "GRUBER\n"
        "Remember Bailiff Radek Stransky's parting question in Savannah's boardroom five weeks "
        "ago, Katarina? How an unaging woman explains her face decade after decade under open "
        "mortal audits! Bern intercepted remand correspondence between Advocate Martin Zeman and "
        "Barta's office. On March twentieth, Kral and Barta intend to lay dated archival "
        "photographs from 1919 New Orleans, 1986 Charleston, and 2027 Savannah straight in front "
        "of your unbought Charleston civic auditor live on Great Vladislav Hall's lens!\n\n"
        "GABRIEL\n"
        "They are not trying to beat Helena on 1712 charter law anymore! "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "emotional": "steady_poise -> razor_protective_urgency",
                "knowledge_gained": "barta_and_kral_plan_mortal_exposure_ambush_on_harriet_hollis_march_20",
            },
            "Gabriel realized Barta and Kral aim to shatter Charleston's audit by ambushing Harriet Hollis with unaging photographs",
        )
        + "They want to ambush Harriet Hollis and Eleanor Rutledge in broad daylight, trigger "
        "mortal panic on camera, force Charleston to rip its audit seal off the Three-Tier "
        "Charter, and hand Hradcany fifty years of regency under Exception Two!\n\n"
        "GRUBER\n"
        "Precisely. Notice how fiendishly clean it looks on paper: zero sanctuaries crossed, "
        "zero mortals compelled, purely weaponizing your own three-century face against the one "
        "woman in South Carolina you refused to buy or bend. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "prague_malostranska_inn_parlor",
                "knowledge_gained": "barta_and_kral_targeting_harriet_hollis_with_1919_1986_2027_photographs",
            },
            "Katarina learned of Barta and Kral's March 20 Mortal-Exposure photograph ambush targeting Harriet Hollis",
        )
        + "Vienna stays strictly neutral on March twentieth, Katarina, yet if Barta breaks your "
        "mortal board through fear, Prague's hardliners rule Europe for the next century. "
        "Decide before Tuesday what you tell Savannah, New Orleans, and Charleston."
    )

    beat_297 = {
        "turn_metadata": {
            "beat_id": 297,
            "scene_title": "The Shadow Beneath Kral's Wire",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-03-07T15:30:00Z",
            "in_world_day_label": "Sunday, Mar 07, 2027 - 4:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 days 6 hours 45 minutes",
            "calendar_check": "Advances monotonically +2d6h45m from Beat 296 (2027-03-05T08:45:00Z) to Sun Mar 7, 2027 4:30 PM CET.",
            "why_cut_here": "Pays off Radek Stransky's Beat 267 haunting foreshadowing by revealing culpable 410yo Procurator Ondrej Barta and Kral's March 20 unaging-photograph ambush aimed directly at unbought Harriet Hollis.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Barta and Kral want to ambush unbought Harriet Hollis with 1919/1986/2027 photographs of Katarina on March 20 so Charleston panics and pulls its audit seal.",
                    "what_if_they_fail": "If Savannah's mortal delegation fractures under live exposure shock on March 20, Exception Two imposes a 50-year Hradcany regency.",
                    "why_now": "Thirteen days remain until Great Vladislav Hall, and Savannah's mortal delegation is booking flights this week.",
                },
                "value_charge_flip": "security: vault_secured -> threatened_by_mortal_exposure_ambush",
                "active_opposition_and_clock": "15-Day Vladislav Continuity Compact (54.75h / 360h) + 60-Day Prague Appeal (1130.0h / 1440h); Procurator Ondrej Barta coordinating with Kral's Alpine counsel.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Katarina's greatest moral triumph, refusing to compel or buy Harriet Hollis, now becomes the exact open hinge Barta and Kral plan to exploit via unaging photographs.",
            "pressure_and_dilemma": "Hide the photograph threat to protect Charleston's innocence and get blindsided live on March 20, OR lay the ambush open to Savannah, New Orleans, and Charleston right now and risk shattering their coalition early.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "60-Day Prague Appeal (1130.0h / 1440h) and 15-Day Vladislav Continuity Compact (54.75h / 360h) tick cleanly; Cerny's hardliners installed culpable immortal Procurator Ondrej Barta as Senior Constitutional Examiner.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
            ),
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": ["Barta took the Examiner chair under Bylaw Four", "Barta and Zeman plan a 1919/1986/2027 photograph ambush targeting Harriet Hollis"],
                    "falsely_believes": ["Katarina may be tempted to ask Charleston's auditor to stay home from Prague to dodge the trap"],
                    "hides": ["Genuine intellectual curiosity watching how Katarina solves an exposure paradox without velvet or compulsion"],
                    "must_not_know": ["About Klara Dvorakova auditing Cerny's suspended 1712 Exchequer drawers"],
                },
                "npc_ondrej_barta": {
                    "knows": ["He holds Bylaw Four Examiner authority", "Zeman's Alpine courier carries his sealed March 20 photograph packet"],
                    "falsely_believes": ["Neither Katarina nor Savannah knows about his 1919/1986/2027 photograph dossier"],
                    "hides": ["His suppressed 1712 gold-gilding kickback on the Prochazka servitude warrant and Kral's unauthorized Alpine relay splice"],
                    "must_not_know": ["That Gruber just warned Katarina via Bern's decoded remand cable"],
                },
            },
            "cause_and_effect": "Beat 296 closed with Bylaw Four appointing a hardline Examiner -> Because Gruber delivers Bern's decoded remand intelligence naming Ondrej Barta and the photograph ambush -> Katarina must decide immediately whether to warn Savannah, New Orleans, and Charleston openly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Offer to quietly steal Barta's photograph dossier for Katarina tonight.",
                    "original_chosen_reaction": "Lay the decoded intelligence flat on oak, reaffirm Vienna's strict neutrality, and leave the impossible paradox squarely in Katarina's lap.",
                    "new_light_reframe": "Honors Gruber's neutral grandmaster dignity while raising genuine strategic stakes.",
                    "voice_fingerprint_check": "Cool Viennese realpolitik with zero sentimentality.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Suggest compelling Harriet Hollis lightly so she ignores the photographs.",
                    "original_chosen_reaction": "Identify Ondrej Barta instantly from 1712 with blistering Parisian disdain and demand to know his exact operational blade.",
                    "new_light_reframe": "Respects the hard zero-mortal-compulsion invariant while anchoring Barta in authentic 1712 history.",
                    "voice_fingerprint_check": "Sharp, historical Parisian fire.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant sharp memory of Radek Stransky's parting warning in Whitaker Archive's boardroom clicking dead into place.",
                    "whole_life_pressure": "Cold March sleet rapping the Mala Strana window glass while she reads Bern's decoded slip.",
                    "sensory_perceptions": {
                        "sight": "Gruber's gloved fingertip resting calmly on Ondrej Barta's printed 1712 docket line.",
                        "hearing": "Celeste's sharp intake naming Barta from 1712.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool against the oak tabletop.",
                        "smell": "Espresso, snow-damp cashmere, and pine woodsmoke.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Radek Stransky standing by Whitaker Archive's cedar rail asking how an unaging face survives public mortal boards."],
                    "emotions": {"surface_emotion": "ice_clear_focus", "hidden_underlying_emotion": "fierce_refusal_to_hide_behind_velvet_again"},
                    "needs": ["Put Barta's exact photograph ambush onto Savannah, New Orleans, and Charleston's open wire without flinching"],
                    "intentions": "Convene all three Southern harbors on Tuesday's wire and let unbought citizens choose their own ground.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective dread colliding with deep respect for Katarina's refusal to cut Harriet out of the truth.",
                    "whole_life_pressure": "Double-checking the daylight saving clock shift next Sunday so Tuesday's transatlantic call connects cleanly.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes locking straight onto Bern's decoded telegraph.",
                        "hearing": "Gruber mapping Barta's exact Exception Two trap.",
                        "touch_and_kinesthetics": "Closed silver pocket watch heavy inside his vest.",
                        "smell": "Wet wool and woodsmoke.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Harriet Hollis staring him dead in the eye on King Street Wharf planks in January."],
                    "emotions": {"surface_emotion": "taut_strategic_resolve", "hidden_underlying_emotion": "quiet_admiration_for_katarinas_candor"},
                    "needs": ["Keep Savannah and Charleston aligned without crossing a single moral boundary"],
                    "intentions": "Back Katarina's full disclosure to Helena, Camille, and Harriet on Tuesday's wire.",
                    "internal_monologue": "Barta thinks five centuries of secrecy gave him an unbeatable photograph weapon. He has never watched Harriet Hollis stare down a European syndicate.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three-century revulsion remembering Ondrej Barta's cold face beside Kral's predecessor in 1712.",
                    "whole_life_pressure": "Waiting on Klara Dvorakova's formal Carolinum archive inventory notice.",
                    "sensory_perceptions": {
                        "sight": "Gruber closing his black leather folio with calm Viennese detachment.",
                        "hearing": "Gabriel naming the exact trap aimed at South Carolina.",
                        "touch_and_kinesthetics": "Plain Beat 120 lapel firm under her fingers.",
                        "smell": "Cold espresso and stove warmth.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Ondrej Barta ink-stamping the 1712 Prochazka servitude warrant without blinking."],
                    "emotions": {"surface_emotion": "sharp_historical_fury", "hidden_underlying_emotion": "keen_instinct_that_barta_left_dirty_ink_in_1712"},
                    "needs": ["Search Carolinum's public vault logs with Interim Warden Dvorakova for Barta's 1712 paper trail"],
                    "intentions": "Request an official Carolinum archive inspection appointment with Klara Dvorakova Thursday.",
                    "internal_monologue": "Ondrej Barta never drafted a single warrant in 1712 for free. If Klara Dvorakova holds Jaroslav's suspended keys now, it is time to check Prague's 1712 Exchequer receipts.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce autonomous paleographic integrity inspecting Jaroslav Cerny's suspended 1712 Exchequer drawers.",
                    "whole_life_pressure": "Freezing fingertips sorting iron-banded cellar cartons inside Staromestska Klenotnice's side annex.",
                    "sensory_perceptions": {
                        "sight": "A suppressed 1712 Exchequer gold-gilding fee receipt signed 'O. Barta' wedged behind an 1848 shelf cleat.",
                        "hearing": "Dry parchment rustling in the quiet stone vault.",
                        "touch_and_kinesthetics": "Cotton archive gloves stiff with cellar chill.",
                        "smell": "Old iron-gall ink and limestone dust.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Swearing on Staromestska stone never to let hardliners disgrace Prague's stacks."],
                    "emotions": {"surface_emotion": "cool_scholarly_focus", "hidden_underlying_emotion": "cold_outrage_uncovering_bartas_1712_kickback"},
                    "needs": ["Cross-check the 1712 receipt against March 20's Alpine video relay wiring log"],
                    "intentions": "Receive Celeste, Gabriel, and Katarina strictly in Carolinum's public gallery Thursday afternoon.",
                    "internal_monologue": "Look what Jaroslav hid behind the bottom cleat: a 1712 gold-gilding kickback receipt signed by Ondrej Barta himself. And he dared call himself Senior Constitutional Examiner.",
                    "offscreen_activity": "Auditing Jaroslav Cerny's suspended vault stacks wholly of her own free conscience, Interim Vault Warden Klara Dvorakova uncovers a suppressed 1712 Exchequer Fee Receipt implicating Procurator Ondrej Barta.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_297_script},
        "player_handoff": {
            "active_dilemma": "Procurator Ondrej Barta and impeached Ludvik Kral plan to ambush unbought Harriet Hollis with 1919/1986/2027 photographs of Katarina on March 20 to shatter the Three-Tier Charter.",
            "prompt": "How do you lay this exact threat openly before Savannah, New Orleans, and Charleston on Tuesday's wire without hiding behind velvet?",
        },
    }

    # =========================================================================
    # BEAT 298: Mala Strana Inn Parlor - The Photograph in the Drawer
    # =========================================================================
    move_298 = (
        "Advancing one day, twenty-two hours, and forty-five minutes to Tuesday afternoon, March 9, "
        "2027 at 3:15 PM CET (9:15 AM EST / 8:15 AM CST) inside our Mala Strana inn parlor "
        "beside Gabriel and censured Celeste, I refuse to bury Ondrej Barta's photograph ambush "
        "behind velvet secrecy. Opening our live four-city wire to Savannah (Helena, Margot "
        "Beauchamp, Marcel, Arthur Pendelton, Beatrice Moreau, Frau Ingrid Steiner), New Orleans "
        "(Camille, Maître Simone Broussard), and unbought Charleston (Harriet Hollis and "
        "Commissioner Eleanor Rutledge), I lay Barta and Kral's March twentieth exposure plan "
        "plainly on the table and invite every mortal custodian to judge freely."
    )

    beat_298_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - AFTERNOON (TUESDAY, MAR 9, 2027 - 3:15 PM CET / 9:15 AM EST / 8:15 AM CST)\n\n"
        "Four glowing panels link Savannah's Whitaker Archive, New Orleans's 1842 studio, "
        "Charleston Harbor Exchange, and Prague. After Katarina finishes laying out Ondrej "
        "Barta's March 20 archival photograph threat without softening one syllable, Marcel "
        "slaps his palm hard onto Georgia cedar.\n\n"
        "MARCEL (V.O.)\n"
        "Hold on a damn minute! Every soul on Whitaker Street already bled through Vienna, "
        "Bayou St. John, and Lake Geneva knowing what Katarina and Gabriel are! Nobody in "
        "Savannah blinks over an old black-and-white snapshot!\n\n"
        "MARGOT (V.O.)\n"
        "Sit down and shut up for ten seconds, Marcel! We are NOT the ones Barta is aiming at! "
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            25,
            {
                "emotional": "iron_unbought_boardroom_command -> fierce_protective_candor",
            },
            "Margot Beauchamp bluntly warned Savannah that unbought Harriet Hollis owes immortals zero secrecy",
        )
        + "Harriet Hollis and Eleanor Rutledge are sitting right there on East Bay Street! They "
        "did NOT sign up for European ghost stories, and they owe nobody in this room silence "
        "if some Prague prosecutor waves century-old portraits under live cameras!\n\n"
        "HELENA (V.O.)\n"
        "Then hear the only constitutional truth that actually matters on March twentieth, "
        "Harriet and Eleanor! Read Article Six of our ratified Three-Tier Charter again! "
        "Katarina Petrova and Gabriel hold ZERO votes, ZERO bank signatures, and ZERO seats "
        "inside our executive boardroom! Whether Prague waves forged portraits, family "
        "lookalikes, or three hundred years of rumors, Savannah's Whitaker Archive and Camille's "
        "Bayou St. John forge belong strictly to living mortal hands!\n\n"
        "On Charleston's screen, wholly unbought Harriet Hollis sets her scuffed steel thermos "
        "down beside Commissioner Eleanor Rutledge without flinching a single millimeter. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            50,
            {
                "emotional": "razor_audit_skepticism -> flinty_unbought_resolve_for_prague",
                "knowledge_gained": "decided_to_fly_to_prague_on_charleston_municipal_travel_voucher_for_march_20",
            },
            "Unbought Harriet Hollis decided autonomously to fly to Prague on Charleston's own voucher for March 20",
        )
        + "\n\nHARRIET (V.O.)\n"
        "Save the breathless drama, all of you! I have walked King Street docks since nineteen "
        "eighty-six, Miss Petrova; I already clocked half a dozen uncanny things about your face "
        "and chose to audit LEDGERS instead of fairy tales! Hear my answer plain: I am NOT "
        "hiding behind a Georgia phone line while some Prague bureaucrat puts Charleston's brass "
        "stamp on trial! Eleanor already approved my municipal coastal audit travel voucher. "
        "I am boarding Monday's Prague flight right beside Miss Helena, Doctor Bouchard-Dupre, "
        "Frau Steiner, and Judge Moreau, paying my OWN hotel bill! Still square on the books, "
        "not friends!\n\n"
        "CAMILLE (V.O.)\n"
        "Three living Southern harbors landing together in Prague Tuesday morning, March "
        "sixteenth! Let Ondrej Barta bring every dusty photograph drawer he owns!\n\n"
        "CELESTE\n"
        "Magnificent Lowcountry nerve, Miss Hollis. And before Monday's plane lifts, Katarina "
        "and Gabriel: Interim Vault Warden Klara Dvorakova just cleared our public Carolinum "
        "archive pass for Thursday afternoon at five-ten sharp."
    )

    beat_298 = {
        "turn_metadata": {
            "beat_id": 298,
            "scene_title": "The Photograph in the Drawer",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-03-09T14:15:00Z",
            "in_world_day_label": "Tuesday, Mar 09, 2027 - 3:15 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 day 22 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d22h45m from Beat 297 (2027-03-07T15:30:00Z) to Tue Mar 9, 2027 3:15 PM CET.",
            "why_cut_here": "Resolves the photograph-ambush panic through real mortal friction and Harriet Hollis's fiercely unbought decision to fly to Prague on Charleston's own travel voucher.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina refuses to blindside Charleston and lays Barta's photograph trap flat, while Margot challenges Marcel's complacency and Helena stakes everything on the Sunset Clause firewall.",
                    "what_if_they_fail": "If Harriet pulls Charleston's audit seal out of shock or distrust, Prague wins a 50-year regency on March 20.",
                    "why_now": "Transatlantic flight rosters for Monday March 15 close tonight ahead of March 20.",
                },
                "value_charge_flip": "coalition_unity: strained_by_exposure_fear -> hardened_by_unbought_grit",
                "active_opposition_and_clock": "11 days to Sat Mar 20 Vladislav Hall (101.5h / 360h elapsed); Barta preparing his photograph ambush.",
                "someone_behaves_badly": "Marcel explodes impatiently across the speaker and Dr. Margot Beauchamp snaps right back telling him to shut up because Harriet Hollis owes Savannah zero secrets.",
            },
            "core_problem": "Genuine transparency with uncompelled outsiders carries real risk of rupture, yet hiding the threat repeats centuries of velvet alibis.",
            "pressure_and_dilemma": "Even with Harriet Hollis flying to Prague wholly unbought, Barta still holds Bylaw Four Examiner authority and an unknown link to Kral's Alpine wire.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "15-Day Vladislav Continuity Compact (101.5h / 360h) and 60-Day Prague Appeal (1176.75h / 1440h) advance cleanly as all three Southern mortal delegations lock their Tue Mar 16 Prague arrival.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Prague's Examiner plans to wave old photographs matching Katarina to rattle Charleston", "Katarina and Gabriel hold zero votes or bank access under Article Six", "She is flying to Prague on Charleston's municipal voucher"],
                    "falsely_believes": ["The odd likenesses are murky Old-World family/alias fraud she refuses to let derail public port accounting"],
                    "hides": ["Fierce satisfaction paying her own way so nobody in Georgia or Europe owns her ticket"],
                    "must_not_know": ["Any explicit supernatural verification of vampirism"],
                },
                "npc_helena": {
                    "knows": ["Harriet is flying to Prague beside her, Camille, Ingrid, and Beatrice", "Klara Dvorakova granted Celeste a Thursday Carolinum archive pass"],
                    "falsely_believes": ["Harriet's fierce presence alone might neutralize half of Barta's courtroom shock"],
                    "hides": ["Quiet awe watching Harriet Hollis stand taller than every European banker they have met"],
                    "must_not_know": ["What 1712 Exchequer kickback Klara Dvorakova just uncovered on Ondrej Barta"],
                },
            },
            "cause_and_effect": "Beat 297 revealed Barta's photograph ambush -> Because Katarina discloses the threat openly and Helena anchors the firewall in the Sunset Clause -> Unbought Harriet Hollis chooses freely to fly to Prague on Charleston's voucher while Dvorakova opens Carolinum's archive pass for Thursday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Gasp in shock at the supernatural hint or warmly hug Katarina over video.",
                    "original_chosen_reaction": "Admit dryly she already noticed uncanny things since 1986, choose to audit LEDGERS rather than fairy tales, and fly to Prague on Charleston's own municipal voucher paying her own hotel bill.",
                    "new_light_reframe": "Makes Harriet Hollis one of the most grounded, unforgettable unbought mortals in the entire series.",
                    "voice_fingerprint_check": "Crisp, pragmatic, no-nonsense Charleston waterfront surveyor.",
                },
                {
                    "character_id": "npc_margot_beauchamp",
                    "obvious_cliche_reaction": "Politely soothe Marcel's outburst.",
                    "original_chosen_reaction": "Tell Marcel flatly to sit down and shut up because Harriet Hollis has zero obligation to protect Savannah's secrets.",
                    "new_light_reframe": "Delivers real, sharp institutional friction inside the home circle.",
                    "voice_fingerprint_check": "Commanding Southern chief curator bluntness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep unexpected stillness hearing Harriet Hollis choose ledgers over fear without a drop of velvet persuasion.",
                    "whole_life_pressure": "Noting the exact flight landing hour next Tuesday after Sunday's US Daylight Saving clock shift.",
                    "sensory_perceptions": {
                        "sight": "Harriet's steady hands setting down her scuffed steel thermos on Charleston's screen beside Helena's sapphire brooch on Savannah's.",
                        "hearing": "Margot cutting Marcel clean across the wire and Camille's bright Gulf laugh.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting beside her Beat 59 scarred palm.",
                        "smell": "Tiled-stove wood heat and dark Czech coffee.",
                        "taste": "Crisp black roast.",
                    },
                    "triggered_memories": ["Standing behind Harriet's King Street porch rail in January expecting nothing except honest debt."],
                    "emotions": {"surface_emotion": "steady_gratitude", "hidden_underlying_emotion": "profound_respect_for_unbought_human_grit"},
                    "needs": ["Discover what Interim Warden Klara Dvorakova found inside Carolinum's archives Thursday"],
                    "intentions": "Meet Klara Dvorakova cleanly in Carolinum's public gallery Thursday afternoon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Warm wry admiration for Harriet Hollis mixed with keen tactical focus on Thursday's Carolinum pass.",
                    "whole_life_pressure": "Jotting down Mala Strana pension bookings near Charles Bridge for Helena, Camille, Ingrid, and Beatrice.",
                    "sensory_perceptions": {
                        "sight": "Katarina's quiet unmasked relief across the table.",
                        "hearing": "Celeste announcing Dvorakova's five-ten Thursday gallery clearance.",
                        "touch_and_kinesthetics": "Pencil moving crisp over his folded Prague street map.",
                        "smell": "Coffee and winter snow outside the window.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Marcel and Margot standing down Vienna's building lien back in December."],
                    "emotions": {"surface_emotion": "warm_focused_calm", "hidden_underlying_emotion": "quiet_pride_watching_savannahs_circle_stand_tall"},
                    "needs": ["See what hard paper trail Klara Dvorakova pulled out of Cerny's suspended vault"],
                    "intentions": "Accompany Katarina and Celeste to Carolinum Archive Gallery Thursday at five-ten.",
                    "internal_monologue": "Harriet Hollis paying her own Prague hotel bill out of Charleston's audit budget just broke half of Ondrej Barta's trap before he even stepped to the microphone.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuinely impressed Parisian amusement at watching a South Carolina surveyor out-dignify every European courtier.",
                    "whole_life_pressure": "Checking her leather gloves for Thursday's walk up the icy Carolinum stairs.",
                    "sensory_perceptions": {
                        "sight": "Klara Dvorakova's stiff blue-ink pass slip resting beside the diplomatic speaker.",
                        "hearing": "Helena locking Tuesday's Prague arrival roster.",
                        "touch_and_kinesthetics": "Beat 120 plain lapel crisp against her dark wool.",
                        "smell": "Warm pine stove air.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Harriet tearing Rotterdam's waiver in half on live four-city camera."],
                    "emotions": {"surface_emotion": "wry_delighted_approval", "hidden_underlying_emotion": "keen_anticipation_for_dvorakovas_1712_receipt"},
                    "needs": ["Audit Barta's 1712 Continuity Bureau records with Klara Dvorakova Thursday"],
                    "intentions": "Bring Katarina and Gabriel straight to Carolinum's public gallery Thursday at five-ten.",
                    "internal_monologue": "I would pay good Parisian francs to watch Ondrej Barta's face when Harriet Hollis marches into Great Vladislav Hall carrying her own steel thermos.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold bureaucratic triumph supervising a covert Alpine video relay line test inside Great Vladislav Hall.",
                    "whole_life_pressure": "Signing an encrypted equipment clearance slip bypassing Hradcany's neutral Geneva cable check.",
                    "sensory_perceptions": {
                        "sight": "A secondary copper junction box tucked discreetly behind Vladislav Hall's east stone pillar.",
                        "hearing": "Low static hum from the Alpine remand test line.",
                        "touch_and_kinesthetics": "Cold brass wire-tap key tucked neat inside his wool vest.",
                        "smell": "Cold stone and hot solder.",
                        "taste": "Dry winter dust.",
                    },
                    "triggered_memories": ["Ludvik Kral promising Barta sole presidency of Hradcany's Continuity Bureau once Savannah falls."],
                    "emotions": {"surface_emotion": "glacial_efficiency", "hidden_underlying_emotion": "arrogant_certainty_that_zero_monitors_caught_the_splice"},
                    "needs": ["Petition Dean Havlicek Friday for sole preliminary exhibit-screening power ahead of March 20"],
                    "intentions": "Keep his Friday dusk Vysehrad Casemate walk strictly on schedule while locking the Alpine relay splice.",
                    "internal_monologue": "Bern thinks their microphone cutoff controls Ludvik's feed. One hidden east-pillar splice lets Ludvik drop our unvetted mortality files straight onto six continents before Henrik Lindholm can blink.",
                    "offscreen_activity": "Procurator Ondrej Barta authorizes an unauthorized secondary Alpine video relay splice behind Vladislav Hall's east pillar and drafts a petition seeking sole preliminary exhibit screening.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_298_script},
        "player_handoff": {
            "active_dilemma": "Unbought Harriet Hollis is flying to Prague beside Helena, Camille, Ingrid, and Beatrice on Charleston's own voucher, while Interim Vault Warden Klara Dvorakova just cleared a Thursday Carolinum archive pass.",
            "prompt": "What do you uncover when you meet wholly clear-headed Klara Dvorakova inside Carolinum's public archive gallery on Thursday afternoon?",
        },
    }

    # =========================================================================
    # BEAT 299: Carolinum Archive Gallery - The Censor's Quiet Trail
    # =========================================================================
    move_299 = (
        "Advancing two days, one hour, and fifty-five minutes to Thursday afternoon, March 11, "
        "2027 at 5:10 PM CET (11:10 AM EST) inside Hradcany's snow-lit Carolinum Public Archive "
        "Gallery beside Gabriel and censured Celeste, I keep both hands resting cleanly on the "
        "oak visitor rail with zero velvet warmth toward wholly clear-headed Interim Vault "
        "Warden Magistra Klara Dvorakova. Respecting her icy distance from Factors Walk, I ask "
        "on pure paleographic record what her independent audit of Jaroslav Cerny's suspended "
        "vault stacks uncovered regarding Procurator Ondrej Barta."
    )

    beat_299_script = (
        "INT. PRAGUE CAROLINUM PUBLIC ARCHIVE GALLERY - LATE AFTERNOON (THURSDAY, MAR 11, 2027 - 5:10 PM CET / 11:10 AM EST)\n\n"
        "Low amber dusk slants across vaulted leather stacks. Wearing Staromestska Klenotnice's "
        "heavy iron key ring cleanly at her waist, wholly uncompelled Interim Vault Warden "
        "Magistra Klara Dvorakova sets two plastic-sleeved slips strictly on Celeste's side of "
        "the oak reading rail without once softening her glare toward Katarina.\n\n"
        "DVORAKOVA\n"
        "Keep your hands on your side of the rail, Katarina Petrova, and save Savannah gratitude; "
        "I am handing certified inventory copies to Geneva observer Celeste de Montclair strictly "
        "because Jaroslav Cerny left sewage inside my stacks! "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            25,
            {
                "location": "prague_carolinum_archive_gallery",
                "emotional": "stern_unbought_vault_stewardship -> ice_clear_whistleblower_rigor",
                "knowledge_gained": "shared_bartas_1712_prochazka_kickback_receipt_and_alpine_relay_splice_log",
            },
            "Wholly uncompelled Klara Dvorakova delivered certified copies of Barta's 1712 kickback receipt and Vladislav relay splice log",
        )
        + "Exhibit One, pulled from behind Cerny's bottom 1712 Exchequer shelf cleat: an "
        "authentic 1712 Exchequer Fee Receipt proving Procurator Ondrej Barta pocketed forty "
        "Bohemian gold ducats in covert gilding kickbacks to draft Mistr Jan Prochazka's "
        "servitude warrant!\n\n"
        "CELESTE\n"
        "Forty gold ducats in dirty 1712 bribes! And what is Exhibit Two stamped with "
        "yesterday's Vladislav Hall electrician seal, Magistra?\n\n"
        "DVORAKOVA\n"
        "An off-docket work order signed by Ondrej Barta wiring an unauthorized closed-circuit "
        "Alpine relay splice behind Great Vladislav Hall's east stone pillar! On March twentieth "
        "he means to feed impeached Ludvik Kral's unvetted forged mortality exhibits straight "
        "onto the six-city lens bypassing Bern's cutoff switch! "
        + sc(
            "W",
            "object",
            "obj_barta_1712_exchequer_kickback_receipt",
            50,
            {
                "spatial_location": "celeste_leather_folio_prague",
                "physical_condition": "certified_copy_of_1712_prochazka_kickback_receipt_plus_vladislav_splice_log",
                "ownership_possession": "delivered_autonomously_by_uncompelled_interim_warden_klara_dvorakova",
            },
            "Klara Dvorakova placed certified copies of Barta's 1712 Exchequer receipt and Vladislav splice log into Celeste's hands",
        )
        + "Check the bronze 1712 Exchequer plaque above that doorway on your way out: Barta's "
        "sworn Continuity motto reads 'Pravda Bez Prikras,' Truth Without Ornament. Every Friday "
        "dusk at six sharp he walks deserted Vysehrad Brick Casemate Gate alone after the "
        "winter park locks at five-thirty. Now vacate my gallery before closing bell.\n\n"
        "Klara Dvorakova turns cleanly back to her cedar shelves. Stepping out into the cold "
        "cloister corridor, Celeste lets out a crisp Parisian smirk.\n\n"
        "CELESTE\n"
        "Tomorrow at six sharp on deserted Vysehrad stone, zero mortals within four blocks, and "
        "Savannah is four thousand miles west packing luggage. Surely we do not need to wake "
        "Helena over another Georgia index card tonight, Katarina?\n\n"
        "GABRIEL\n"
        "Stop right there, Celeste! "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "prague_carolinum_archive_gallery",
                "emotional": "warm_focused_calm -> iron_open_cards_discipline",
            },
            "Gabriel shut down Celeste's shortcut immediately, enforcing Beat 163's open-cards oath on Prague stone",
        )
        + "Beat One-Sixty-Three holds on Bohemian cobbles just like Bay Street and Rotterdam! "
        "Every syllable of Exception Two goes onto Helena's wire in wet ink tomorrow afternoon "
        "BEFORE Katarina sets one boot near Vysehrad Gate, or nobody walks out that door!"
    )

    beat_299 = {
        "turn_metadata": {
            "beat_id": 299,
            "scene_title": "The Censor's Quiet Trail",
            "location_id": "prague_carolinum_archive_gallery",
            "in_world_timestamp": "2027-03-11T16:10:00Z",
            "in_world_day_label": "Thursday, Mar 11, 2027 - 5:10 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 days 1 hour 55 minutes",
            "calendar_check": "Advances monotonically +2d1h55m from Beat 298 (2027-03-09T14:15:00Z) to Thu Mar 11, 2027 5:10 PM CET.",
            "why_cut_here": "Pays off Klara Dvorakova's wholly autonomous vault stewardship by exposing Barta's 1712 Prochazka kickback and Vladislav Hall Alpine splice while pitting Celeste's old shortcut reflex against Gabriel's iron enforcement of Beat 163's open-cards oath.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Klara Dvorakova hands Celeste hard evidence of Barta's 1712 corruption and illegal March 20 video splice without forgiving Katarina, while Celeste tempts Katarina to skip Beat 163's open-cards wire.",
                    "what_if_they_fail": "If Barta triggers his hidden east-pillar Alpine splice on March 20, Kral hijacks six continents' screens before Bern can cut audio.",
                    "why_now": "Barta's solitary Vysehrad inspection walk occurs tomorrow evening at 6:00 PM CET, nine days before March 20.",
                },
                "value_charge_flip": "leverage: Barta_hidden -> Barta_exposed_in_paper_trail",
                "active_opposition_and_clock": "9 days to Sat Mar 20 Vladislav Hall (151.42h / 360h elapsed); Barta's hidden Alpine relay splice already installed behind Vladislav Hall's east pillar.",
                "someone_behaves_badly": "Celeste slyly tempts Katarina to skip Beat 163's open-cards Savannah wire because Helena is four thousand miles away packing bags, forcing Gabriel to snap her back into line.",
            },
            "core_problem": "Uncovering an illicit video splice proves Barta is breaking Compact Exception One, yet exposing him safely requires catching him cleanly on March 20 without touching a single mortal or breaking Beat 163's oath.",
            "pressure_and_dilemma": "Must honor Beat 163's open-cards wire completely tomorrow afternoon before stepping onto Vysehrad Gate at 6:00 PM CET.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "15-Day Vladislav Continuity Compact (151.42h / 360h) Exception One explicitly prohibits unauthorized Alpine video tampering, giving Katarina a surgical legal hook against culpable immortal Ondrej Barta.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
            ),
            "who_knows_what": {
                "npc_klara_dvorakova": {
                    "knows": ["Barta took 40 gold ducats in 1712 to draft Prochazka's servitude warrant", "Barta wired an unauthorized east-pillar Alpine splice inside Vladislav Hall", "Barta walks Vysehrad Casemate Gate Fridays at 6:00 PM"],
                    "falsely_believes": ["Celeste will simply bring the certified copies straight to Henrik Lindholm next week"],
                    "hides": ["Quiet, icy satisfaction knowing Barta's corruption will not survive March 20"],
                    "must_not_know": ["That Katarina intends to plant a conditional echo on culpable immortal Barta at Vysehrad tomorrow"],
                },
                "npc_celeste": {
                    "knows": ["Barta's 1712 kickback receipt and east-pillar splice log sit in her folio", "Gabriel refuses to bend Beat 163 by an inch"],
                    "falsely_believes": ["Helena will spend twenty minutes lecturing them tomorrow afternoon before approving the Vysehrad card"],
                    "hides": ["Grudging respect for how fiercely Gabriel guards Katarina's daylight code"],
                    "must_not_know": ["That Barta is petitioning Dean Havlicek tonight for sole preliminary exhibit screening"],
                },
            },
            "cause_and_effect": "Beat 298 locked Thursday's Carolinum archive pass -> Because uncompelled Klara Dvorakova exposes Barta's 1712 kickback receipt, Vladislav splice, and Vysehrad motto -> Katarina and Gabriel commit to honoring Beat 163 live on Savannah's wire tomorrow before facing Barta at Vysehrad.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Shake Katarina's hand warmly and join her circle.",
                    "original_chosen_reaction": "Order Katarina's hands off her oak rail, deliver the certified copies strictly to Celeste as Geneva observer, and tell them to clear her gallery before closing bell.",
                    "new_light_reframe": "Preserves real, prickly institutional autonomy rather than turning every ex-antagonist into a cheerleader.",
                    "voice_fingerprint_check": "Crisp, frost-edged Staromestska paleographer.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Agree with Celeste just this once since time is tight.",
                    "original_chosen_reaction": "Cut Celeste off cold in the cloister corridor, holding Beat 163's open-cards oath as non-negotiable.",
                    "new_light_reframe": "Shows Gabriel as Katarina's true moral equal and anchor.",
                    "voice_fingerprint_check": "Unblinking, flint-steady partner integrity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold four-century clarity linking Barta's 1712 Prochazka kickback straight across 315 years to March 20's Vladislav Hall splice.",
                    "whole_life_pressure": "Memorizing the exact spelling of 'Pravda Bez Prikras' carved above Carolinum's Exchequer lintel.",
                    "sensory_perceptions": {
                        "sight": "The tarnished 1712 Exchequer bronze plaque gleaming above the doorway beside Celeste's gloved grip on Dvorakova's copies.",
                        "hearing": "Gabriel shutting down Celeste's shortcut without raising his voice.",
                        "touch_and_kinesthetics": "Cold cloister air stinging her Beat 59 scarred palm.",
                        "smell": "Dry leather bindings, limestone, and snow wind.",
                        "taste": "Crisp twilight frost.",
                    },
                    "triggered_memories": ["Mistr Jan Prochazka's ink-stained hands trembling before the 1712 warrant burned."],
                    "emotions": {"surface_emotion": "razor_poised_certainty", "hidden_underlying_emotion": "deep_quiet_pride_in_gabriels_unbending_standard"},
                    "needs": ["Draft Exception Two cleanly on cream card and read it aloud onto Helena's Savannah wire tomorrow afternoon"],
                    "intentions": "Connect Savannah and New Orleans Friday at 3:20 PM CET before walking to Vysehrad at 6:00 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshakeable conviction that every shortcut Katarina refuses makes their future cleaner.",
                    "whole_life_pressure": "Studying the public Vysehrad park closing schedule posted by the tram stop so zero mortals are anywhere near the casemate.",
                    "sensory_perceptions": {
                        "sight": "Celeste rolling her eyes yet nodding crisply in reluctant concession.",
                        "hearing": "Carolinum's iron gallery doors bolting shut behind Klara Dvorakova.",
                        "touch_and_kinesthetics": "Heavy wool coat collar turned up against evening sleet.",
                        "smell": "Coal smoke and damp stone.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": ["Helena demanding the Beat 163 open-cards oath over Camille's drafting table in New Orleans."],
                    "emotions": {"surface_emotion": "firm_steady_resolve", "hidden_underlying_emotion": "quiet_gratitude_for_dvorakovas_honest_stacks"},
                    "needs": ["Scout Vysehrad's lower bastion stair tonight so zero Czech civilians enter within four blocks tomorrow dusk"],
                    "intentions": "Walk Vysehrad's outer rampart tonight and receive the wet-ink Exception Two card live on Savannah's wire tomorrow.",
                    "internal_monologue": "Forty gold ducats in 1712 and an illegal Alpine wire splice in 2027. Barta built his own trap; all we have to do is keep our hands spotless.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Mild Parisian irritation at Gabriel's lecture giving way quickly to genuine appreciation for the ironclad paper trail in her folio.",
                    "whole_life_pressure": "Protecting Dvorakova's certified copies from wet snow flaking into the cloister.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's level glare leaving zero room for Parisian shortcuts.",
                        "hearing": "Distant Charles Bridge tram bells echoing through dusk.",
                        "touch_and_kinesthetics": "Certified 1712 Exchequer receipt crisp inside her leather folio.",
                        "smell": "Cold stone and sleet.",
                        "taste": "Crisp frost.",
                    },
                    "triggered_memories": ["Speaking Exception Two beside Gabriel inside Rotterdam, Antwerp, and Old Town Vault."],
                    "emotions": {"surface_emotion": "dry_amused_concession", "hidden_underlying_emotion": "fierce_excitement_to_expose_barta_on_march_20"},
                    "needs": ["Keep Dvorakova's certified copies dry and ready for Henrik Lindholm's lens on March 20"],
                    "intentions": "Join tomorrow's 3:20 PM Savannah open-cards wire cleanly.",
                    "internal_monologue": "Fine, let Georgia hear every syllable on a cream card tomorrow afternoon. Watching Ondrej Barta choke on forty gold ducats from 1712 is worth ten Savannah wires.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_milada_kolarova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp institutional disgust receiving Ondrej Barta's emergency petition demanding sole preliminary exhibit-screening authority for March 20.",
                    "whole_life_pressure": "Drafting a crisp courier warning slip in her stone Carolinum study before dusk.",
                    "sensory_perceptions": {
                        "sight": "Barta's bold black signature claiming sole right to vet Southern exhibits ahead of Vladislav Hall.",
                        "hearing": "Quill nib scratching sharp across heavy cream bond.",
                        "touch_and_kinesthetics": "Warm sealing wax hardening crisp beneath her silver signet.",
                        "smell": "Iron-gall ink and dry cedar.",
                        "taste": "Strong dark tea.",
                    },
                    "triggered_memories": ["Watching Barta try to hide 1712 Exchequer records after Katarina burned the servitude warrant."],
                    "emotions": {"surface_emotion": "granite_indignation", "hidden_underlying_emotion": "quiet_resolve_to_keep_march_20_honest"},
                    "needs": ["Notify Neutral Observer Gruber and Katarina's circle tomorrow before Barta's petition hits Dean Havlicek's desk"],
                    "intentions": "Dispatch a formal sealed procedural alert to Mala Strana Inn Friday afternoon.",
                    "internal_monologue": "Sole preliminary screening authority? Ondrej intends to rule Charleston's civic audit inadmissible before Henrik Lindholm even bangs the gavel. Not on my minute book.",
                    "offscreen_activity": "Arch-Notary Milada Kolarova seals a formal procedural alert warning that Procurator Ondrej Barta just petitioned Dean Havlicek for sole preliminary exhibit-screening power on March 20.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_299_script},
        "player_handoff": {
            "active_dilemma": "Wholly uncompelled Klara Dvorakova exposed Barta's 1712 Prochazka kickback receipt and illegal Vladislav Hall Alpine splice, plus his solitary 6:00 PM Friday Vysehrad walk, while Gabriel insists Beat 163's open-cards oath holds before anyone steps near Vysehrad.",
            "prompt": "How do you honor Beat 163's open-cards oath live on Savannah and New Orleans's wire tomorrow afternoon ahead of Vysehrad Gate?",
        },
    }

    # =========================================================================
    # BEAT 300: Mala Strana Inn Parlor - Open Cards Before Vysehrad
    # =========================================================================
    move_300 = (
        "Advancing twenty-two hours and ten minutes to Friday afternoon, March 12, 2027 at "
        "3:20 PM CET (9:20 AM EST / 8:20 AM CST) inside our warm Mala Strana inn parlor two hours "
        "and forty minutes ahead of Vysehrad Casemate Gate, I honor Helena's Beat 163 open-cards "
        "oath verbatim on live encrypted wire uniting Savannah (Helena, Frau Ingrid Steiner, "
        "Beatrice Moreau) and New Orleans (Camille). Writing Exception Two cleanly in wet black "
        "ink onto a cream card, 'Prochazka, 1712, No Chains on Honest Craft,' I read every word "
        "aloud into the microphone and place physical custody straight into Gabriel's and "
        "Celeste's hands just as Milada Kolarova's sealed courier warning arrives at our door."
    )

    beat_300_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - AFTERNOON (FRIDAY, MAR 12, 2027 - 3:20 PM CET / 9:20 AM EST / 8:20 AM CST)\n\n"
        "Afternoon winter sun warms the oak desk where Katarina sets a freshly inked cream card "
        "beside Klara Dvorakova's certified 1712 Exchequer Fee Receipt and Vladislav splice log, "
        "sliding the card squarely into Gabriel's and Celeste's custody as Savannah and New "
        "Orleans listen live. "
        + sc(
            "W",
            "object",
            "obj_barta_exception_two_card",
            50,
            {
                "spatial_location": "gabriel_and_celeste_custody_prague",
                "physical_condition": "wet_ink_cream_card_prochazka_1712_no_chains_on_honest_craft",
                "ownership_possession": "held_jointly_by_gabriel_and_celeste_witnessed_live_by_helena_camille_and_ingrid",
            },
            "Katarina honored Beat 163's open-cards oath verbatim by placing Exception Two in ink into Gabriel and Celeste's hands live on Savannah and New Orleans's wire",
        )
        + "\n\nCELESTE\n"
        "Entered verbatim onto Savannah and New Orleans's record, Helena, with zero Parisian "
        "shortcuts taken: 'Prochazka, 1712, No Chains on Honest Craft.' Coupled directly to "
        "Klara Dvorakova's certified 1712 Exchequer Fee Receipt and original brass-bound 1712 "
        "Annex Four, strictly targeting culpable four-hundred-ten-year-old immortal Procurator "
        "Ondrej Barta with zero Czech mortals within four blocks!\n\n"
        "HELENA (V.O.)\n"
        "Logged in wet ink on my Bull Street ledger beside Frau Steiner's rubbing, Katarina! "
        "Thank you for keeping Beat One-Sixty-Three spotless all the way to Bohemia. Our "
        "suitcases are buckled, Harriet Hollis already checked in with her Charleston voucher "
        "and steel thermos, and remember Sunday's Georgia clocks jump an hour forward to "
        "Daylight Saving before we land in Prague Tuesday morning!\n\n"
        "CAMILLE (V.O.)\n"
        "Adeline's bronze counter-seal and Clarisse's rescued 1791 foundry deeds are packed dry "
        "beside Helena's Beat One sapphire brooch! Keep zero mortals within four blocks tonight, "
        "Gabriel!\n\n"
        "INGRID (V.O.)\n"
        "And remind Pan Vaclav Novotny nothing at all; let an honest bookbinder keep sewing "
        "theses in peace while you finish your court business!\n\n"
        "Three brisk knocks sound at the parlor oak. Gabriel opens the latch to accept a "
        "silver-waxed Carolinum docket slip from an Hradcany runner, scanning Milada Kolarova's "
        "crisp cursive before laying it flat beside the speaker. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "knowledge_gained": "kolarova_warned_barta_petitioned_havlicek_for_sole_exhibit_screening_authority",
            },
            "Milada Kolarova warned Katarina that Ondrej Barta petitioned Dean Havlicek for sole March 20 exhibit screening",
        )
        + "\n\nGABRIEL\n"
        "From Arch-Notary Milada Kolarova, Helena, stamped fifteen minutes ago: Procurator "
        "Ondrej Barta just petitioned Dean Havlicek for sole preliminary exhibit-screening "
        "authority over Great Vladislav Hall! If Havlicek grants him that gavel before March "
        "twentieth, Barta can rule Charleston's civic audit inadmissible on arrival while "
        "piping Kral's spliced feed straight onto the screen!\n\n"
        "BEATRICE (V.O.)\n"
        "Then tonight at six sharp on deserted Vysehrad stone matters for everything, Katarina. "
        "Keep every rule clean; Tuesday morning all five of us walk straight onto Prague cobbles "
        "beside you."
    )

    beat_300 = {
        "turn_metadata": {
            "beat_id": 300,
            "scene_title": "Open Cards Before Vysehrad",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-03-12T14:20:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 3:20 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 10 minutes",
            "calendar_check": "Advances monotonically +22h10m from Beat 299 (2027-03-11T16:10:00Z) to Fri Mar 12, 2027 3:20 PM CET.",
            "why_cut_here": "Locks Beat 163's open-cards oath cleanly on transatlantic record AND escalates urgency via Milada Kolarova's warning about Barta's sole-screening petition two hours and forty minutes before Vysehrad.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina locks Exception Two into Gabriel and Celeste's hands live before Savannah and New Orleans, while Barta moves to seize sole exhibit-screening power over March 20.",
                    "what_if_they_fail": "If Barta wins sole exhibit screening and triggers his illegal Alpine splice unopposed on March 20, Charleston's audit gets barred before the vote.",
                    "why_now": "Vysehrad's winter park locks at 5:30 PM CET and Barta walks the deserted Brick Casemate Gate strictly alone at 6:00 PM CET.",
                },
                "value_charge_flip": "preparation: steady -> urgent_pre_vysehrad_countdown",
                "active_opposition_and_clock": "2 hours 40 minutes to Barta's 6:00 PM Vysehrad walk; 8 days to Sat Mar 20 Great Vladislav Hall (173.58h / 360h elapsed).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Barta's petition for sole preliminary exhibit screening threatens to weaponize lawful procedure to silence Charleston's unbought civic auditor on March 20.",
            "pressure_and_dilemma": "Must plant a surgical, honor-bound conditional echo strictly on culpable immortal Ondrej Barta at Vysehrad tonight with zero Czech mortals within four blocks and open-cards Exception Two already held by allies.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "15-Day Vladislav Continuity Compact (173.58h / 360h) and 60-Day Prague Appeal (1248.83h / 1440h) advance cleanly; Beat 163 open-cards oath satisfied verbatim on Savannah-New Orleans wire prior to Vysehrad.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Exception Two exact wording ('Prochazka, 1712, No Chains on Honest Craft') sits in Gabriel and Celeste's custody", "Barta petitioned for sole exhibit screening", "US clocks spring forward Sunday March 14 ahead of Monday's Prague flight"],
                    "falsely_believes": ["Barta has no hidden seals waiting for Exception One on March 20"],
                    "hides": ["Quiet excitement about standing on Prague stone beside Katarina, Camille, Ingrid, and Harriet"],
                    "must_not_know": ["That Jaroslav Cerny already smuggled both 1712 Exception One seals into Advocate Martin Zeman's Alpine courier pouch"],
                },
                "npc_gabriel": {
                    "knows": ["He and Celeste hold the wet-ink Exception Two card", "Vysehrad winter park gates lock at 5:30 PM leaving zero mortals within four blocks", "Barta is seeking sole exhibit screening"],
                    "falsely_believes": ["Exposing Barta's 1712 kickback and Alpine splice will dismantle Kral's last March 20 weapon cleanly"],
                    "hides": ["Cold alertness over what surprise Exception One card Barta might reveal tonight"],
                    "must_not_know": ["What final personal blade impeached Ludvik Kral is preparing for March 20"],
                },
            },
            "cause_and_effect": "Beat 299 uncovered Barta's 1712 receipt and Vysehrad routine -> Because Katarina fulfills Beat 163 live on Savannah's wire right as Kolarova warns of Barta's sole-screening petition -> Katarina and Gabriel head straight to deserted Vysehrad Casemate Gate at 6:00 PM CET.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Grumble sullenly about being forced to honor Savannah's rules.",
                    "original_chosen_reaction": "Read every word of Exception Two onto Helena's wire with bone-dry Parisian poise and zero resentment.",
                    "new_light_reframe": "Shows Celeste's genuine growth working inside Savannah's daylight code.",
                    "voice_fingerprint_check": "Crisp, witty, aristocratic precision.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Offer to call Pan Vaclav Novotny again to help against Barta.",
                    "original_chosen_reaction": "Remind everyone sharply to leave Pan Vaclav completely out of Hradcany's politics so an honest craftsman stays untouched.",
                    "new_light_reframe": "Protects the zero-innocent-mortal boundary organically through character conscience.",
                    "voice_fingerprint_check": "Grounded, protective master-binder common sense.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm, focused resolve linking Prochazka's 1712 rescue straight into Exception Two's exact wording.",
                    "whole_life_pressure": "Dry fountain ink curing neat on cream cotton stock before Gabriel tucks it beside his Beat 1 silver watch.",
                    "sensory_perceptions": {
                        "sight": "Milada Kolarova's silver-waxed warning slip resting beside Dvorakova's certified 1712 Exchequer copy.",
                        "hearing": "Helena's steady voice confirming Harriet Hollis already checked in with her steel thermos.",
                        "touch_and_kinesthetics": "Warm oak desk beneath her Beat 59 scarred palm.",
                        "smell": "Fresh black ink, wax smoke, and stove pine.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Standing on deserted St. Agnes Quay two weeks ago before exposing Jaroslav Cerny."],
                    "emotions": {"surface_emotion": "ice_calm_readiness", "hidden_underlying_emotion": "quiet_gratitude_for_milada_kolarovas_integrity"},
                    "needs": ["Intercept culpable 410yo Ondrej Barta strictly alone at Vysehrad Brick Casemate Gate at 6:00 PM CET"],
                    "intentions": "Walk up Vysehrad ramparts beside Gabriel once the 5:30 PM park gates bolt shut.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady tactical focus checking every lock and stair of Vysehrad's lower bastion in his head.",
                    "whole_life_pressure": "Slipping the dry cream card into his inner wool breast pocket beside Marcel's Bay Street flask.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze meeting his over Kolarova's silver wax.",
                        "hearing": "Beatrice Moreau's firm Georgia sign-off over the encrypted speaker.",
                        "touch_and_kinesthetics": "Heavy wool coat ready over the chair back.",
                        "smell": "Woodsmoke and cold Prague mist beyond the window.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Guarding St. Agnes bridge, Berth Seven sluice, and Old Mint Wharf footbridge so zero mortals ever walked into range."],
                    "emotions": {"surface_emotion": "anchored_focus", "hidden_underlying_emotion": "quiet_confidence_in_their_partnership"},
                    "needs": ["Hold Vysehrad's lower stone stair tight at 6:00 PM guaranteeing zero Czech civilians within four blocks"],
                    "intentions": "Move out at five-twenty so both of them clear the rampart cleanly once the winter gate locks.",
                    "internal_monologue": "Open cards dry in my coat, Milada warning us in time, and Helena plus Harriet landing Tuesday. One clean dusk walk at Vysehrad, and every board piece is set for March twentieth.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp readiness watching every strand of 1712 close toward Great Vladislav Hall.",
                    "whole_life_pressure": "Double-checking that Dvorakova's certified 1712 Exchequer copies stay locked inside her Mala Strana safe tonight.",
                    "sensory_perceptions": {
                        "sight": "Milada Kolarova's unmistakable silver arch-notary wax gleaming on oak.",
                        "hearing": "Camille listing Adeline's bronze and Clarisse's rescued 1791 deeds.",
                        "touch_and_kinesthetics": "Plain Beat 120 lapel smooth beneath her palm.",
                        "smell": "Fresh ink and cedar.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Standing beside Milada Kolarova in 1712 knowing Milada despised corrupt clerks."],
                    "emotions": {"surface_emotion": "poised_parisian_sharpness", "hidden_underlying_emotion": "quiet_relief_that_milada_still_guards_honest_law"},
                    "needs": ["Secure Dvorakova's certified copies and wait for Katarina and Gabriel's return from Vysehrad"],
                    "intentions": "Hold Mala Strana parlor and wire Bern's clerk once Vysehrad concludes.",
                    "internal_monologue": "Milada Kolarova warned us straight in silver wax. Ondrej Barta is about to learn that three hundred fifteen winters did not soften Katarina Petrova's timing.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Icy self-assurance pacing his cold Carolinum office before his Friday dusk Vysehrad walk.",
                    "whole_life_pressure": "Checking the encrypted courier receipt confirming suspended Bursar Cerny delivered both 1712 Exception One seals safely into Advocate Zeman's Alpine pouch.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling past Hradcany towers toward Vysehrad's dark cliff silhouette.",
                        "hearing": "Clock tower chimes striking half past three.",
                        "touch_and_kinesthetics": "Heavy 1712 iron seal warm in his coat pocket.",
                        "smell": "Cold oak and dry winter wool.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Walking Vysehrad's deserted brick casemate every Friday dusk since 1714."],
                    "emotions": {"surface_emotion": "bloodless_arrogance", "hidden_underlying_emotion": "cold_hunger_for_control_over_march_20"},
                    "needs": ["Confirm Zeman's Alpine relay channel stays clean and maintain his Friday Vysehrad walk"],
                    "intentions": "Step up to Vysehrad Brick Casemate Gate at 6:00 PM sharp once the park clears.",
                    "internal_monologue": "Cerny smuggled both 1712 seals straight into Martin Zeman's Alpine courier bag before Havlicek took his keys. By Tuesday Havlicek rules on my screening petition, and Saturday belongs to us.",
                    "offscreen_activity": "Procurator Ondrej Barta verifies Cerny's secret transfer of the 1712 Hradcany Continuity Seal and Original 1712 Servitude Charter Copy Two to Kral's Alpine counsel before heading toward Vysehrad.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_300_script},
        "player_handoff": {
            "active_dilemma": "Beat 163's open-cards oath is logged live across Savannah and New Orleans, while Milada Kolarova just warned that Procurator Ondrej Barta petitioned for sole March 20 exhibit-screening power.",
            "prompt": "How do you confront culpable 410-year-old immortal Procurator Ondrej Barta strictly alone at deserted Vysehrad Brick Casemate Gate at 6:00 PM CET?",
        },
    }

    return [
        (move_297, beat_297),
        (move_298, beat_298),
        (move_299, beat_299),
        (move_300, beat_300),
    ]


def _build_beats_301_to_304() -> list[tuple[str, dict[str, Any]]]:
    """Beats 301-304: Katarina plants trg_s5_barta_1712_continuity_audit_echo strictly on culpable
    410-year-old immortal Procurator Ondrej Barta at deserted Vysehrad Brick Casemate Gate with
    zero Czech mortals within four blocks; Savannah, New Orleans, and unbought Charleston's
    transatlantic delegation converges on Carolinum Courtyard (Tue Mar 16, US EDT/CDT active);
    Katarina and Gabriel share an unmasked hearthlit eve before the final bell (Thu Mar 18 ->
    Fri Mar 19 dawn); and Season 5 Act III closes white-knuckle on Hradcany's Vladislav Terrace
    14 hours before Sat Mar 20's Series Finale as impeached Ludvik Kral's Alpine wire clicks live."""

    # =========================================================================
    # BEAT 301: Vysehrad Brick Casemate Gate - Truth Without Ornament
    # =========================================================================
    move_301 = (
        "Advancing two hours and forty minutes to Friday dusk, March 12, 2027 at 6:00 PM CET "
        "(12:00 PM EST) along the snow-hushed, completely deserted stone rampart of Vysehrad "
        "Brick Casemate Gate thirty minutes after the winter park iron gates bolted shut while "
        "Gabriel secures the lower bastion stair guaranteeing zero Czech mortals within four "
        "blocks, I step openly into the amber wall-lantern pool under my sole true legal name "
        "beside culpable 410-year-old immortal Procurator Ondrej Barta. Invoking his authentic "
        "1712 Staromestska Exchequer motto, 'Pravda Bez Prikras,' I hold three surgical seconds "
        "of eye contact and plant trg_s5_barta_1712_continuity_audit_echo cleanly onto his fierce "
        "Bohemian censor honor: the instant Barta attempts inside Great Vladislav Hall on March "
        "twentieth to bar Charleston's unbought civic audit OR feed impeached Ludvik Kral's "
        "unvetted Alpine relay splice onto the lens, his 1712 honor compels him to place Klara "
        "Dvorakova's suppressed 1712 Exchequer Fee Receipt beneath Henrik Lindholm's lens, "
        "expose the unauthorized east-pillar Alpine splice, and confess his 1712 forty-ducat "
        "Prochazka kickback aloud, suspending under Exception One if Kral and suspended Bursar "
        "Jaroslav Cerny jointly invoke the 1712 Hradcany Continuity Seal paired with Original "
        "1712 Servitude Charter Copy Two, and dissolving permanently to expired under Exception "
        "Two when Gabriel, Helena, and Celeste lay Dvorakova's certified 1712 Exchequer Fee "
        "Receipt beside original brass-bound 1712 Annex Four and speak 'Prochazka, 1712, No "
        "Chains on Honest Craft' aloud."
    )

    beat_301_script = (
        "EXT. PRAGUE VYSEHRAD BRICK CASEMATE GATE - WINTER DUSK (FRIDAY, MAR 12, 2027 - 6:00 PM CET / 12:00 PM EST)\n\n"
        "Freezing Vltava mist blankets empty seventeenth-century brick bastions beneath one "
        "amber wall lantern thirty minutes past park lockup. Procurator Ondrej Barta, forty-nine "
        "in outward years with ice-gray eyes and severe charcoal Bohemian wool, halts dead "
        "beside the iron bastion gate as Katarina's level gaze holds his across three unbroken "
        "seconds, planting the continuity echo strictly onto culpable 410-year-old immortal "
        "honor while zero Czech mortals stand within four blocks. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_barta_1712_continuity_audit_echo",
            75,
            {
                "name": "Procurator Ondrej Barta 1712 Continuity Audit Echo (Pravda Bez Prikras)",
                "activation_status": "active",
                "condition": "Planted strictly on culpable 410-year-old immortal Prague Procurator Ondrej Barta (zero innocent Czech mortals within four blocks; written Exception Two card handed to Gabriel and Celeste live on Helena, Camille, and Ingrid's wire in Beat 300): the instant Barta attempts inside Great Vladislav Hall on Saturday March 20 to bar Charleston's unbought civic audit OR feed impeached Ludvik Kral's unauthorized east-pillar Alpine relay splice onto the six-city lens, his own 1712 Exchequer motto ('Pravda Bez Prikras') compels him to place the suppressed 1712 Exchequer Fee Receipt beneath Henrik Lindholm's camera, expose Kral's unauthorized Alpine relay splice, and confess aloud his 1712 forty-ducat gold-gilding kickback on the Prochazka servitude warrant while keeping his sharp intellect and proud Bohemian hauteur intact.",
                "exceptions": [
                    "Exception 1: Suspends immediately if impeached Ludvik Kral (via live Alpine video) and suspended Bursar Jaroslav Cerny jointly invoke the 1712 Hradcany Continuity Seal paired with Original 1712 Servitude Charter Copy Two.",
                    "Exception 2: Dissolves permanently to expired with zero residue the instant Gabriel, Sovereign Eighth Peer Helena, and censured Celeste lay Klara Dvorakova's certified 1712 Exchequer Fee Receipt beside original brass-bound 1712 Annex Four and speak 'Prochazka, 1712, No Chains on Honest Craft' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled across all 301+ beats",
                    "Barta's critical intelligence and cutting Bohemian hauteur remain intact",
                    "Beat 163 open-cards oath honored in full prior to planting",
                ],
            },
            "Katarina planted trg_s5_barta_1712_continuity_audit_echo strictly on culpable 410yo immortal Procurator Ondrej Barta on deserted Vysehrad stone",
            trigger_id="trg_s5_barta_1712_continuity_audit_echo",
            targets=["npc_ondrej_barta"],
        )
        + "\n\nBARTA\n"
        "You actually read the bronze 1712 Exchequer plaque above Carolinum's doorway, Katarina "
        "Petrova? 'Pravda Bez Prikras.' Truth Without Ornament. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ondrej_barta",
            50,
            {
                "location": "prague_vysehrad_casemate_gate",
                "emotional": "bloodless_arrogance -> ice_edged_censor_hauteur",
                "psychological_defense": "compelled_1712_continuity_audit_echo_intellect_and_pride_intact",
            },
            "Procurator Ondrej Barta absorbed the 1712 Pravda Bez Prikras parity echo with his intellect and cutting pride intact",
        )
        + "Four hundred ten winters keeping Bohemia's continuity books sterile, and the exact "
        "woman who burned my 1712 Prochazka warrant walks onto Vysehrad lecturing me on plain "
        "truth! Do not mistake my motto for Savannah charity! I still intend to show your "
        "precious Charleston surveyor how an unaging photograph ruins mortal committees! Yet no "
        "Exchequer procurator hides behind dirty back-pillar wire splices or buried gold-ducat "
        "receipts like a street cheat! If Vladislav Hall opens to rig the screen, I will put my "
        "own 1712 forty-ducat receipt and that east-pillar splice straight under Henrik "
        "Lindholm's lens myself!\n\n"
        "Barta lets out one thin, winter-sharp laugh, tapping his gloved thumb softly against "
        "his charcoal lapel with unbroken, lethal cunning.\n\n"
        "BARTA\n"
        "Only do not celebrate on your walk down the rampart, Katarina Petrova! I am a sworn "
        "Hradcany Procurator, NOT a Georgian clerk! Should impeached Ludvik Kral and Jaroslav "
        "Cerny jointly invoke our 1712 Hradcany Continuity Seal paired with Original 1712 "
        "Servitude Charter Copy Two across Vladislav's floor, 1712 statutory seal priority locks "
        "my mouth cold on the spot! And guess what Jaroslav Cerny already smuggled into Advocate "
        "Martin Zeman's Alpine courier pouch yesterday? BOTH of them! Even sharper: wait until "
        "you hear the personal testimony Ludvik Kral saved strictly for Monsieur Gabriel and "
        "Fraulein Helena next Saturday! Now clear Vysehrad stone before the Vltava sleet turns "
        "to black ice.\n\n"
        "Barta vanishes briskly beneath the dark brick casemate arch. Eight seconds later "
        "Gabriel climbs smoothly up from the deserted lower bastion stair beside Katarina.\n\n"
        "GABRIEL\n"
        "Zero Czech mortals within four blocks, three clean seconds on a four-hundred-ten-year-"
        "old censor, and he just confirmed Cerny already shipped both Exception One seals into "
        "Zeman's Alpine pouch. Four days until Helena, Camille, Ingrid, Beatrice, and Harriet "
        "step onto Prague stone; let us get back to Celeste and lock every seam tight."
    )

    beat_301 = {
        "turn_metadata": {
            "beat_id": 301,
            "scene_title": "Truth Without Ornament",
            "location_id": "prague_vysehrad_casemate_gate",
            "in_world_timestamp": "2027-03-12T17:00:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 6:00 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h40m from Beat 300 (2027-03-12T14:20:00Z) to Fri Mar 12, 2027 6:00 PM CET.",
            "why_cut_here": "Plants New Trigger #2 (trg_s5_barta_1712_continuity_audit_echo) strictly on culpable 410yo immortal Ondrej Barta while revealing that Cerny already armed Exception One in Zeman's Alpine pouch and Kral holds one final personal strike for March 20.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina locks Barta's own 1712 Exchequer motto against his illegal east-pillar splice and dirty kickback, while Barta warns that Exception One is already loaded and Kral holds a personal knife for Gabriel and Helena.",
                    "what_if_they_fail": "If Barta triggers Exception One before Exception Two clears him on March 20, Kral's spliced feed hijacks Vladislav Hall.",
                    "why_now": "Friday 6:00 PM is Barta's sole weekly deserted Vysehrad walk before the Southern delegation lands Tuesday.",
                },
                "value_charge_flip": "tactical_readiness: armed -> double_edged_warning",
                "active_opposition_and_clock": "Three active Season 5 triggers now interlocked for Sat Mar 20: 60-Day Prague Appeal + 15-Day Vladislav Continuity Compact + armed trg_s5_barta_1712_continuity_audit_echo.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Even a surgically planted echo on a culpable four-century immortal cannot neutralize Exception One by itself; victory on March 20 will still require Helena, Gabriel, Celeste, and unbought mortals standing together.",
            "pressure_and_dilemma": "Must welcome Savannah, New Orleans, and Charleston's uncompelled delegation onto Prague stone Tuesday ready for both Barta's Exception One seals and Kral's personal Alpine attack.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "NEW trg_s5_barta_1712_continuity_audit_echo planted strictly on culpable 410yo immortal Procurator Ondrej Barta (zero mortals within 4 blocks; Beat 163 open-cards Exception Two already held in writing by Gabriel & Celeste); 60-Day Prague Appeal and 15-Day Vladislav Continuity Compact both tick live toward Sat Mar 20.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
                include_barta_echo=True,
                barta_echo_status="active_latent",
            ),
            "who_knows_what": {
                "npc_ondrej_barta": {
                    "knows": ["Katarina planted a continuity-parity echo on his 1712 motto", "Cerny delivered both Exception One seals into Advocate Martin Zeman's Alpine pouch"],
                    "falsely_believes": ["Savannah lacks certified physical copies of his suppressed 1712 forty-ducat receipt once Exception One freezes him"],
                    "hides": ["The exact nature of Kral's final personal Alpine accusation aimed at Gabriel and Helena"],
                    "must_not_know": ["That Interim Warden Klara Dvorakova already handed Celeste certified copies of his 1712 receipt and Vladislav splice log, or Exception Two's wording"],
                },
                "npc_gabriel": {
                    "knows": ["Zero Czech mortals were within four blocks at Vysehrad", "Cerny armed Exception One in Zeman's pouch", "Kral is targeting him and Helena personally on March 20"],
                    "falsely_believes": ["Kral's personal strike is likely another fabricated 1712 or 1919 accusation"],
                    "hides": ["Cold protective steadiness bracing for whatever venom Kral saved inside Alpine iron"],
                    "must_not_know": ["The exact contents of Kral's sealed March 20 cross-examination packet"],
                },
            },
            "cause_and_effect": "Beat 300 locked Beat 163's open-cards Exception Two into Gabriel and Celeste's hands -> Because Katarina confronts culpable immortal Barta strictly alone at deserted Vysehrad Gate -> trg_s5_barta_1712_continuity_audit_echo stands armed for March 20 while Barta confirms Cerny armed Exception One in Zeman's Alpine pouch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ondrej_barta",
                    "obvious_cliche_reaction": "Panic and confess his entire March 20 conspiracy on the rampart right away.",
                    "original_chosen_reaction": "Keep his cutting Bohemian hauteur intact, own his 1712 motto with ice-dry precision, and counter-warn Katarina that Exception One is already in Zeman's Alpine bag.",
                    "new_light_reframe": "Preserves real adversary stature so March 20's Series Finale remains genuinely white-knuckle.",
                    "voice_fingerprint_check": "Bloodless, razor-sharp four-century Czech procurator.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Angrily demand to chase Barta into the casemate arch.",
                    "original_chosen_reaction": "Confirm zero Czech mortals within four blocks calmly and pivot straight to securing Tuesday's arrival of Helena, Camille, Ingrid, Beatrice, and Harriet.",
                    "new_light_reframe": "Shows calm, seasoned discipline ahead of the Series Finale.",
                    "voice_fingerprint_check": "Grounded, concise partner command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp protective instinct flaring faintly at hearing Kral aim one last blade toward Gabriel and Helena, checked cleanly into ice-calm focus.",
                    "whole_life_pressure": "Freezing Vltava sleet wetting her charcoal wool cuffs above her pale-pink Beat 182 right-forearm scar.",
                    "sensory_perceptions": {
                        "sight": "Barta's dark wool silhouette vanishing cleanly beneath Vysehrad's seventeenth-century brick arch.",
                        "hearing": "Distant river ice creaking below the cliff beside Gabriel's measured boots.",
                        "touch_and_kinesthetics": "Cold wet brick wall steady beside her Beat 59 scarred palm.",
                        "smell": "Icy river mist, wet brick, and faint lantern oil.",
                        "taste": "Sharp sleet air.",
                    },
                    "triggered_memories": ["Standing on St. Agnes Quay, Old Mint Wharf, and Berth Seven knowing every clean off-switch sat in trusted hands."],
                    "emotions": {"surface_emotion": "composed_surgical_stillness", "hidden_underlying_emotion": "fierce_resolve_to_end_krals_shadow_for_good"},
                    "needs": ["Welcome Helena, Camille, Ingrid, Beatrice, and Harriet cleanly Tuesday morning and brief them on Exception One"],
                    "intentions": "Return to Mala Strana with Gabriel and prepare for Tuesday's convergence in Carolinum Courtyard.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm, iron vigilance settling over him at hearing Ludvik Kral named him and Helena for Saturday.",
                    "whole_life_pressure": "Pulling his damp gloves snug against freezing rampart wind.",
                    "sensory_perceptions": {
                        "sight": "Empty snow-dusted bastion stairs behind him confirming zero civilian tracks.",
                        "hearing": "Katarina's steady footsteps matching his across dark brick.",
                        "touch_and_kinesthetics": "Dry Exception Two card warm inside his breast pocket.",
                        "smell": "River sleet and damp wool.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": ["Catching Viktor Novak's blade on Tybee stone and watching Helena stand down Vienna."],
                    "emotions": {"surface_emotion": "unshaken_steadiness", "hidden_underlying_emotion": "cold_readiness_for_ludvik_kral"},
                    "needs": ["Keep Exception Two dry and coordinate Tuesday's arrival with Henrik Lindholm and Mathilde von Sternberg"],
                    "intentions": "Walk back down Vysehrad hill beside Katarina and alert Celeste to Cerny's Alpine pouch.",
                    "internal_monologue": "Let Ludvik Kral aim whatever personal poison he brewed inside Alpine iron. Tuesday our whole circle lands on Prague stone, and Saturday we end 1712 together.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Austere constitutional fairness bristling sharply at reading Ondrej Barta's petition for sole exhibit-screening power.",
                    "whole_life_pressure": "Drafting his formal Carolinum denial order by hand before Sunday.",
                    "sensory_perceptions": {
                        "sight": "Barta's black-ink sole-screening petition laid flat beside authentic brass-bound 1712 Annex Four.",
                        "hearing": "Fountain nib gliding crisp across linen parchment.",
                        "touch_and_kinesthetics": "Heavy Hradcany dean's seal warm against his fingers.",
                        "smell": "Aged walnut and iron-gall ink.",
                        "taste": "Dry herbal tea.",
                    },
                    "triggered_memories": ["Watching uncompelled Frau Ingrid Steiner and Pan Vaclav Novotny expose Cerny's 1848 dummy roll in daylight."],
                    "emotions": {"surface_emotion": "stern_judicial_clarity", "hidden_underlying_emotion": "quiet_determination_that_march_20_will_be_fair"},
                    "needs": ["Deny Barta's sole-screening grab so every exhibit opens openly in Great Vladislav Hall"],
                    "intentions": "Announce his denial publicly Tuesday morning when Savannah, New Orleans, and Charleston arrive at Carolinum Courtyard.",
                    "internal_monologue": "Jaroslav already shamed Hradcany with an 1848 dummy roll. Ondrej Barta may hold Bylaw Four's Examiner chair, yet he will NOT screen a single Southern exhibit behind closed doors.",
                    "offscreen_activity": "Dr. Tomas Havlicek signs a formal decree denying Procurator Ondrej Barta's petition for sole preliminary exhibit screening ahead of Great Vladislav Hall.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_301_script},
        "player_handoff": {
            "active_dilemma": "Procurator Ondrej Barta's continuity echo is armed with zero mortals within four blocks, yet Cerny already loaded Exception One into Zeman's Alpine pouch and Kral is preparing a personal strike for March 20.",
            "prompt": "How do you welcome Helena, Camille, Ingrid Steiner, Beatrice Moreau, and wholly unbought Harriet Hollis onto Prague stone on Tuesday morning?",
        },
    }

    # =========================================================================
    # BEAT 302: Carolinum Courtyard - Four Harbors on Prague Stone
    # =========================================================================
    move_302 = (
        "Advancing three days, seventeen hours, and thirty minutes across Sunday's US Daylight "
        "Saving shift to crisp Tuesday morning, March 16, 2027 at 11:30 AM CET (6:30 AM EDT / "
        "5:30 AM CDT), four days before Saturday's Series Finale, I step openly under my sole "
        "true legal name beside Gabriel and censured Celeste into snow-bright Carolinum "
        "Courtyard. Welcoming Sovereign Eighth Peer Helena wearing her Beat 1 sapphire brooch, "
        "Dr. Camille Bouchard-Dupre, wholly uncompelled Frau Ingrid Steiner, Magistrate Beatrice "
        "Moreau, and wholly unbought Harriet Hollis alongside Senior Assessor Henrik Lindholm "
        "and Grafin Mathilde von Sternberg, I listen closely as Dr. Tomas Havlicek rules on "
        "Ondrej Barta's screening petition and Harriet answers Alois Gruber's hospitality offer."
    )

    beat_302_script = (
        "EXT. PRAGUE CAROLINUM COURTYARD - MORNING (TUESDAY, MAR 16, 2027 - 11:30 AM CET / 6:30 AM EDT / 5:30 AM CDT)\n\n"
        "Bright March sun warms Gothic stone as Savannah, New Orleans, and Charleston's delegates "
        "step off airport coaches: Helena (Beat 1 sapphire brooch), Camille, Ingrid Steiner, "
        "Beatrice Moreau, and unbought Harriet Hollis with her steel thermos. "
        + sc(
            "W",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "prague_carolinum_courtyard",
                "emotional": "serene_chosen_family_blessing -> radiant_unmasked_prague_convergence",
            },
            "Sovereign Eighth Peer Helena arrived openly in Prague beside Camille, Ingrid, Beatrice, and Harriet Hollis",
        )
        + "Across the stone wait Lindholm, Sternberg, Gruber, Havlicek, Kolarova, and clear-headed "
        "Interim Vault Warden Klara Dvorakova.\n\n"
        "HELENA\n"
        "Five-hour clock gap now that Georgia sprang forward Sunday, Katarina, and look who "
        "cleared Prague customs spotless: Clarisse's 1791 foundry deeds, Adeline's bronze, "
        "Marcel's German-silver dividers, Frau Steiner's 1996 rubbing, and every sanctuary "
        "bolted tight behind Marcel, Margot, Arthur, Owen, Raymond, and Lukas!\n\n"
        "GRUBER\n"
        "Welcome to Bohemia, Miss Hollis. As Neutral Constitutional Observer, Haus Bruckner has "
        "reserved a quiet private suite near Lesser Town Square strictly at Vienna's expense.\n\n"
        "HARRIET\n"
        "Keep your Viennese hotel key dry in your cashmere pocket, Director Gruber! "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            50,
            {
                "location": "prague_carolinum_courtyard",
                "emotional": "flinty_unbought_resolve_for_prague -> unshakable_charleston_independence_in_prague",
            },
            "Harriet Hollis flatly refused Alois Gruber's Vienna suite and paid her own Mala Strana pension on Charleston's voucher",
        )
        + "I already booked a plain Mala Strana pension room on Charleston's municipal audit "
        "voucher, and I brought my own King Street coffee thermos! Do not look misty over snow, "
        "Miss Petrova: I crossed an ocean so nobody audits South Carolina's brass stamp behind "
        "closed doors. We stay square on the books, not friends!\n\n"
        "A faint, unmistakable flash of genuine respect crosses both Dr. Tomas Havlicek's and "
        "Arch-Notary Milada Kolarova's granite faces.\n\n"
        "HAVLICEK\n"
        "You have answered half of Prague's doubts before stepping indoors, Miss Hollis. "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            25,
            {
                "location": "prague_carolinum_courtyard",
                "emotional": "grave_historic_reckoning -> stern_impartial_respect",
                "knowledge_gained": "denied_bartas_sole_exhibit_screening_petition_on_open_record",
            },
            "Dr. Tomas Havlicek formally denied Ondrej Barta's sole-screening petition while respecting unbought Harriet Hollis",
        )
        + "Let Lake Geneva's bench record my formal pre-conclave order: Procurator Ondrej "
        "Barta's petition for sole preliminary exhibit screening is DENIED. Every Savannah, "
        "New Orleans, and Charleston document enters Great Vladislav Hall openly Saturday at ten "
        "sharp! However, Bylaw Four stands: Barta remains Senior Constitutional Examiner "
        "alongside Ludvik Kral's live Alpine video.\n\n"
        "LINDHOLM\n"
        "Zurich's Frau Verena von Hallwyl and Bern's Ratsherr Jakob Moser arrive Thursday night, "
        "completing Europe's full High Seat quorum! And Friday dusk at seven-fifty on Vladislav "
        "Terrace, Bern conducts the mandatory technical audio check on Ludvik Kral's Alpine line.\n\n"
        "INGRID\n"
        "Good; then tonight we unpack dry shoes, check our stitching, and show Prague what "
        "unbought craft looks like in winter sun!"
    )

    beat_302 = {
        "turn_metadata": {
            "beat_id": 302,
            "scene_title": "Four Harbors on Prague Stone",
            "location_id": "prague_carolinum_courtyard",
            "in_world_timestamp": "2027-03-16T10:30:00Z",
            "in_world_day_label": "Tuesday, Mar 16, 2027 - 11:30 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "3 days 17 hours 30 minutes",
            "calendar_check": "Advances monotonically +3d17h30m from Beat 301 (2027-03-12T17:00:00Z) across Sun Mar 14 US DST shift to Tue Mar 16, 2027 11:30 AM CET (6:30 AM EDT / 5:30 AM CDT).",
            "why_cut_here": "Brings the entire Season 5 ensemble together on snowy Prague stone while honoring Harriet Hollis's fierce independence and locking Friday dusk's Alpine wire check ahead of Saturday March 20.",
            "dramaturgy_pulse": {
                "beat_function": "convergence",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah, New Orleans, and unbought Charleston assemble physically in Prague while Havlicek denies Barta's closed-door screening grab yet keeps Barta and Kral armed for Saturday.",
                    "what_if_they_fail": "If Barta's Bylaw Four examination and Kral's live Alpine testimony fracture mortal cohesion Saturday, Hradcany takes 50-year regency.",
                    "why_now": "Four days remain until Saturday March 20's Series Finale High Conclave inside Great Vladislav Hall.",
                },
                "value_charge_flip": "convergence: transatlantic_split -> unified_on_prague_stone",
                "active_opposition_and_clock": "4 days until Sat Mar 20 Great Vladislav Hall (265.75h / 360h elapsed on Vladislav Compact; 1341.0h / 1440h on 60-Day Appeal); Barta remains Examiner alongside Kral's Alpine video.",
                "someone_behaves_badly": "Harriet Hollis bluntly tells Director Alois Gruber to keep his Viennese hotel key dry in his cashmere pocket and reminds Katarina not to get misty over snow.",
            },
            "core_problem": "Denying Barta's closed-door screening preserves fair procedure, yet forces every mortal custodian to stand face-to-face with Barta's courtroom examination and Kral's Alpine video in four days.",
            "pressure_and_dilemma": "Katarina must keep every Exception Two document dry alongside Helena, Gabriel, and Celeste while honoring her Sunset Clause and letting living mortals carry their own charter into Vladislav Hall.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "All three Series Finale triggers converge on Prague stone: 60-Day Prague Appeal (1341.0h / 1440h), 15-Day Vladislav Continuity Compact (265.75h / 360h), and armed trg_s5_barta_1712_continuity_audit_echo.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
                include_barta_echo=True,
                barta_echo_status="active_latent",
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Havlicek denied closed-door exhibit screening", "She is staying on Charleston's own municipal voucher", "Saturday at ten sharp opens Great Vladislav Hall"],
                    "falsely_believes": ["Director Gruber's Vienna suite offer was standard European hospitality lobbying"],
                    "hides": ["Quiet amusement seeing Prague's austere Dean actually respect her blunt King Street manners"],
                    "must_not_know": ["Any supernatural compulsion triggers or Ondrej Barta's 410-year age"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Harriet Hollis refused Vienna's money straight to Gruber's face", "Every Southern custodian flew across an ocean in broad daylight", "Barta's sole-screening petition is denied"],
                    "falsely_believes": ["Saturday's stress audit will be conducted strictly under fair constitutional rules"],
                    "hides": ["Growing, profound doubt about whether his 1712 fears of mortal weakness still hold against women like Harriet Hollis, Helena, and Camille"],
                    "must_not_know": ["About Barta's hidden east-pillar Alpine relay splice or 1712 Prochazka kickback"],
                },
            },
            "cause_and_effect": "Beat 301 armed Barta's continuity echo -> Because Helena, Camille, Ingrid, Beatrice, and unbought Harriet Hollis land in Prague and Harriet refuses Gruber's money right in front of Havlicek and Kolarova -> Havlicek denies Barta's screening grab and sets Friday dusk's Alpine technical check on Vladislav Terrace.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Warm up to Katarina upon seeing snowy Prague and accept a nice hotel room.",
                    "original_chosen_reaction": "Tell Alois Gruber to keep his Viennese key in his pocket, clutch her scuffed King Street thermos, and stay proudly unbought.",
                    "new_light_reframe": "Visibly shakes Tomas Havlicek's three-century doctrine of mortal frailty without a single speech.",
                    "voice_fingerprint_check": "Unmistakable salty Charleston grit.",
                },
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Stay stiffly hostile regardless of evidence.",
                    "original_chosen_reaction": "Acknowledge openly that Harriet Hollis just answered half of Prague's doubts before stepping indoors, then deny Barta's screening grab cleanly.",
                    "new_light_reframe": "Elevates Havlicek into a worthy, deeply human-feeling constitutional arbiter.",
                    "voice_fingerprint_check": "Austere, principled Bohemian jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Warm, quiet awe watching Savannah, New Orleans, Charleston, Vienna, and Geneva stand openly together in Prague sunlight.",
                    "whole_life_pressure": "March glare reflecting off snow cobbles as she slips Helena a crisp copy of Exception Two's exact wording.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire brooch bright against winter wool beside Harriet Hollis's scuffed steel thermos and Camille's mahogany case.",
                        "hearing": "Havlicek denying Barta's screening petition across the stone courtyard.",
                        "touch_and_kinesthetics": "Cold Prague sun warming her Beat 59 scarred hand.",
                        "smell": "Snow-fresh air, wool coats, and faint roasted chestnuts down the lane.",
                        "taste": "Crisp March frost.",
                    },
                    "triggered_memories": ["Beat 1's Forsyth balcony when she carried Helena's stolen brooch alone in the dark."],
                    "emotions": {"surface_emotion": "luminous_grounded_calm", "hidden_underlying_emotion": "deep_unspoken_love_for_the_chosen_circle_around_her"},
                    "needs": ["Keep everyone rested and briefed before Thursday night's full Swiss arrival and Friday dusk's Alpine wire test"],
                    "intentions": "Walk Helena, Camille, Ingrid, and Beatrice over to Mala Strana while respecting Harriet Hollis's independent pension booking.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet joy seeing Helena, Camille, and Ingrid safely across the Atlantic under bright Bohemian sky.",
                    "whole_life_pressure": "Lifting Ingrid Steiner's heavy beechwood board case gently off the coach rack before she insists on carrying it herself.",
                    "sensory_perceptions": {
                        "sight": "Harriet Hollis staring down Alois Gruber without blinking once.",
                        "hearing": "Henrik Lindholm setting Friday 7:50 PM on Vladislav Terrace for the Alpine audio check.",
                        "touch_and_kinesthetics": "Marcel's Beat 96 German-silver dividers clicking safely inside Helena's leather satchel.",
                        "smell": "Winter air and cedar coach trim.",
                        "taste": "Clean frost.",
                    },
                    "triggered_memories": ["Standing on Savannah's executive tarmac in January stepping legally toward Europe beside Katarina."],
                    "emotions": {"surface_emotion": "warm_steady_poise", "hidden_underlying_emotion": "fierce_pride_watching_harriet_earn_havliceks_respect"},
                    "needs": ["Hand Helena her full copy of Exception Two so all three of them hold the off-switch for Saturday"],
                    "intentions": "Escort the Southern delegation across Charles Bridge to Mala Strana.",
                    "internal_monologue": "Harriet Hollis took thirty seconds on Prague cobbles to shake Tomas Havlicek harder than five centuries of European arguments ever did. Four days to Vladislav Hall.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated jet-lagged clarity finally standing on the Bohemian cobbles where Katarina's five-century story began.",
                    "whole_life_pressure": "Adjusting to the five-hour EDT-to-CET gap while keeping her Bull Street vervain thermos tucked warm.",
                    "sensory_perceptions": {
                        "sight": "Gothic Prague arches towering above Katarina, Gabriel, and Celeste standing wholly unmasked.",
                        "hearing": "Harriet turning down Gruber's suite flatly without a hint of awe.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid against her scarf.",
                        "smell": "Cold stone and faint woodsmoke.",
                        "taste": "Warm lemon vervain.",
                    },
                    "triggered_memories": ["Standing on snowy Vienna cobbles beside Katarina in November wondering if Savannah would even survive."],
                    "emotions": {"surface_emotion": "bright_sovereign_resolve", "hidden_underlying_emotion": "fierce_tenderness_seeing_katarina_at_peace_in_prague"},
                    "needs": ["Review Exception Two with Gabriel and Celeste and prepare her rotating-board opening statement for Saturday"],
                    "intentions": "Settle into Mala Strana and meet the full European bench on Vladislav Terrace Friday dusk.",
                    "internal_monologue": "Three harbors across an ocean, zero stolen pins, zero compelled minds, and Harriet Hollis still clutching her King Street thermos. Let Saturday come.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Six centuries of venomous aristocratic spite coiling inside double Austrian-Geneva iron.",
                    "whole_life_pressure": "Cold Alpine remand masonry numbing his wrists while Advocate Martin Zeman reads his sealed March 20 cross-examination notes through thick wire-mesh glass.",
                    "sensory_perceptions": {
                        "sight": "Both 1712 Exception One seals gleaming briefly inside Zeman's diplomatic leather pouch.",
                        "hearing": "Heavy Alpine vault bolts clicking behind Bernese remand guards.",
                        "touch_and_kinesthetics": "Double consecrated iron heavy across both wrists.",
                        "smell": "Cold granite, gun oil, and stale wool.",
                        "taste": "Bitter metallic chill.",
                    },
                    "triggered_memories": ["Katarina's Beat 59 scarred palm catching his iron wrist-ring across green Vienna marble in Beat 119."],
                    "emotions": {"surface_emotion": "glacial_predatory_patience", "hidden_underlying_emotion": "consuming_hatred_for_katarina_and_savannah"},
                    "needs": ["Test the live Alpine audio feed Friday dusk on Vladislav Terrace and unleash Barta's splice Saturday morning"],
                    "intentions": "Speak directly across Prague stone Friday at 7:50 PM CET to rattle every chair before Saturday's roll-call.",
                    "internal_monologue": "All of them gathered under one Bohemian roof: Katarina, Gabriel, Celeste, Helena, and South Carolina's proud little surveyor. Friday evening they hear my voice on Hradcany stone again; Saturday morning they bleed.",
                    "offscreen_activity": "Inside Geneva's deep Alpine remand wing, shackled Ludvik Kral finalizes his March 20 cross-examination script with Advocate Martin Zeman ahead of Friday dusk's mandatory audio check.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_302_script},
        "player_handoff": {
            "active_dilemma": "All four harbors and Geneva's moderate bench are converging on Prague stone for Saturday March 20, while Ondrej Barta and impeached Ludvik Kral stand poised behind Bylaw Four and the Alpine remand wire.",
            "prompt": "How do you spend the quiet Thursday night before Friday's final eve and Saturday's Series Finale Conclave beside Gabriel in Mala Strana?",
        },
    }

    # =========================================================================
    # BEAT 303: Mala Strana Inn Parlor - Before the Last Winter Bell (Intimacy #2)
    # =========================================================================
    move_303 = (
        "Advancing two days, twenty hours, and ten minutes to Thursday night, March 18, 2027 at "
        "10:50 PM CET inside our warm Mala Strana inn parlor thirty-five hours before Great "
        "Vladislav Hall opens, after Zurich's Verena von Hallwyl and Bern's Jakob Moser landed "
        "cleanly and Savannah's delegation turned in behind bolted shutters, I lay Gabriel's "
        "closed Beat 1 silver pocket watch beside Marcel's Bay Street flask, our signed Sunset "
        "Clause, and the cream Exception Two card on oak. Stepping straight into Gabriel's "
        "unhurried embrace with zero masks and zero velvet alibis left anywhere across two "
        "continents, I guide his warm palms inside my silk collar to meet slow kisses along jaw, "
        "throat, collarbone, and parted lips across our permanent scars in consenting adult "
        "parity, before fading cleanly to black into Friday morning at 7:40 AM CET as Helena and "
        "censured Celeste knock briskly at our oak door carrying Henrik Lindholm's pre-conclave "
        "schedule."
    )

    beat_303_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - NIGHT (THURSDAY, MAR 18, 2027 - 10:50 PM CET)\n\n"
        "Warm stove glow softens frosted casements beside Gabriel's Beat 1 watch, Marcel's flask, "
        "the Sunset Clause, and our cream Exception Two card. Gabriel eases wool softly past "
        "Katarina's pale-pink Beat 182 forearm scar, cupping her face. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "luminous_grounded_calm -> unarmored_whole_devotion_before_series_finale",
            },
            "Katarina met Gabriel in unguarded adult closeness on the eve of the final winter reckoning in Prague",
        )
        + "\n\nGABRIEL\n"
        "Look out across Charles Bridge lamps, Katarina: every harbor we walked through since "
        "November stands right here under the same Bohemian roof, wholly free, and nobody in "
        "this house owns a single secret escape ticket anymore. Leave Ludvik Kral's Alpine wire "
        "and Ondrej Barta's courtroom outside our latch tonight, love; tonight belongs solely to "
        "two people who stopped running.\n\n"
        "His lips linger along her jawline, neck, and collarbone as warm palms glide down her "
        "waist and hips beneath dark silk.\n\n"
        "GABRIEL\n"
        "Easy over your knitted Beat One-Nineteen left ribs and your healed Bayou forearm. Feel "
        "how steady and unhurried your breath turns against my parted lips tonight, Katarina "
        "Petrova: five centuries running from Prague ended in a room neither of us ever wants "
        "to leave. Stay warm right here against my skin until morning breaks over the Vltava, "
        "both of us carrying equal weight straight into daylight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "unshaken_steadiness -> radiant_unshielded_devotion_before_series_finale",
            },
            "Gabriel shared unhurried consenting closeness with Katarina on the threshold of March 20's Series Finale",
        )
        + "\n\nHer Beat 59 scarred palm rests warm across his silver rib line as slow kisses deepen "
        "in amber light.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. PRAGUE MALA STRANA INN PARLOR - MORNING (FRIDAY, MAR 19, 2027 - 7:40 AM CET / 2:40 AM EDT)\n\n"
        "Friday dawn stripes steaming coffee mugs as Helena and censured Celeste step briskly "
        "inside holding Lindholm's pre-conclave schedule.\n\n"
        "HELENA\n"
        "Twenty-six hours to Great Vladislav Hall, you two! Verena von Hallwyl and Jakob Moser "
        "cleared Geneva's morning roll-call beside Mathilde von Sternberg, Harriet Hollis "
        "already walked Charles Bridge at six sharp with her steel thermos checking her own "
        "notes, and Marcel wired that Savannah's whole circle is staying up live beside Forsyth "
        "Square's speaker! Camille and Ingrid are double-checking every brass seal before noon.\n\n"
        "CELESTE\n"
        "And Bern's engineers just locked the mandatory pre-conclave technical audio check on "
        "Hradcany's Vladislav Terrace for seven-fifty sharp tonight! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "emotional": "poised_parisian_sharpness -> braced_series_finale_eve_steel",
                "knowledge_gained": "european_full_quorum_assembled_and_kral_dusk_audio_test_set_750pm",
            },
            "Celeste confirmed Europe's full quorum assembled and Kral's 7:50 PM Vladislav Terrace audio check",
        )
        + "Every elder, every Swiss assessor, Neutral Observer Gruber, Ondrej Barta, AND Ludvik "
        "Kral's Alpine wire meet face-to-face at dusk before tomorrow's final bell."
    )

    beat_303 = {
        "turn_metadata": {
            "beat_id": 303,
            "scene_title": "Before the Last Winter Bell",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-03-19T06:40:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 7:40 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 days 20 hours 10 minutes",
            "calendar_check": "Advances monotonically +2d20h10m from Beat 302 (2027-03-16T10:30:00Z) across Thu Mar 18 night to Fri Mar 19, 2027 7:40 AM CET (2:40 AM EDT).",
            "why_cut_here": "Balances the second earned consensual adult intimacy beat cleanly with a crisp HBO fade-to-black straight into Friday morning's final 26-hour countdown to the Series Finale.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel anchor themselves in unshielded partnership before the final reckoning, then Helena and Celeste deliver the full-quorum timetable for tonight's dusk audio check.",
                    "what_if_they_fail": "Any lapse in cohesion before Saturday 10:00 AM CET gives Barta and Kral their opening.",
                    "why_now": "Full European quorum just landed and Friday dusk's mandatory Alpine wire check convenes in twelve hours.",
                },
                "value_charge_flip": "domestic_peace: luminous -> electric_finale_eve",
                "active_opposition_and_clock": "26 hours to Sat Mar 20 Great Vladislav Hall (333.92h / 360h on Vladislav Compact; 1409.17h / 1440h on 60-Day Appeal).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Everything built across 303 beats, from Forsyth Balcony's stolen brooch to a living non-dynastic legacy across four cities, now rests on one single Saturday morning roll-call.",
            "pressure_and_dilemma": "Must stand unshaken on Vladislav Terrace tonight when Ludvik Kral's voice returns to Hradcany stone for the first time since his Tybee impeachment.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "All three Series Finale triggers approach zero: 60-Day Prague Appeal (1409.17h / 1440h), 15-Day Vladislav Continuity Compact (333.92h / 360h), and armed trg_s5_barta_1712_continuity_audit_echo poised for Saturday.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
                include_barta_echo=True,
                barta_echo_status="active_latent",
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Hallwyl and Moser landed cleanly", "Harriet Hollis is walking Charles Bridge reviewing her own notes", "Savannah's circle stays live on speaker tonight"],
                    "falsely_believes": ["Tonight's 7:50 PM audio test is purely a dry technical line check"],
                    "hides": ["Quiet awe seeing how completely at peace Katarina and Gabriel look on the eve of Prague's final court"],
                    "must_not_know": ["What venomous opening salvo Ludvik Kral plans to drop during tonight's dusk audio check"],
                },
                "npc_celeste": {
                    "knows": ["Dvorakova's certified 1712 Exchequer Fee Receipt and splice log are dry and ready", "Every European seat is assembled in Prague"],
                    "falsely_believes": ["Ludvik Kral will stay mostly silent until Saturday morning's formal oath"],
                    "hides": ["Deep, sharp Parisian anticipation to close 1712 beside Katarina once and for all"],
                    "must_not_know": ["What exact personal knife Kral saved for Gabriel and Helena tomorrow"],
                },
            },
            "cause_and_effect": "Beat 302 united four harbors on Prague stone -> Because Zurich and Bern complete Europe's quorum overnight -> Helena and Celeste summon Katarina and Gabriel to Hradcany's Vladislav Terrace for Friday dusk's mandatory Alpine wire check.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Brood darkly over Barta's warning about Kral's personal strike.",
                    "original_chosen_reaction": "Acknowledge openly that five centuries of running ended in a room neither of them ever wants to leave, meeting Katarina with unhurried warmth and equal weight.",
                    "new_light_reframe": "Pays off the entire five-season emotional arc from Beat 1's untouched rye glass to unarmored belonging.",
                    "voice_fingerprint_check": "Warm, steady, unsentimental devotion.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Panic about facing Europe's highest court tomorrow.",
                    "original_chosen_reaction": "Report crisply on Hallwyl, Moser, Harriet's dawn walk, and Savannah's home-front speaker with sovereign poise.",
                    "new_light_reframe": "Shows Helena fully grown into the rotating mortal chair Clarisse envisioned.",
                    "voice_fingerprint_check": "Crisp, clear-eyed Bull Street leadership.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet clarity replacing five centuries of survivalist vigilance.",
                    "whole_life_pressure": "Warm coffee steam rising past her Beat 59 scarred palm beside the signed Sunset Clause.",
                    "sensory_perceptions": {
                        "sight": "Helena's steady smile and Celeste's crisp Geneva schedule catching Friday morning sun.",
                        "hearing": "Helena describing Harriet Hollis walking Charles Bridge at six sharp with her steel thermos.",
                        "touch_and_kinesthetics": "Linen sleeve soft over her healed Beat 182 right forearm.",
                        "smell": "Fresh Czech coffee and warm tiled-stove pine.",
                        "taste": "Rich dark roast.",
                    },
                    "triggered_memories": ["Beat 1's Forsyth balcony and how impossibly far away a home without fire escapes once seemed."],
                    "emotions": {"surface_emotion": "serene_unflinching_readiness", "hidden_underlying_emotion": "deep_wholeness_facing_the_final_curtain"},
                    "needs": ["Assemble beside the entire circle on Vladislav Terrace at 7:50 PM CET tonight"],
                    "intentions": "Step openly onto Hradcany's Vladislav Terrace at dusk and face Ludvik Kral's Alpine wire without flinching.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete quiet certainty standing beside Katarina on the threshold of the Series Finale.",
                    "whole_life_pressure": "Checking the dry seal on the cream Exception Two card and Marcel's Bay Street flask.",
                    "sensory_perceptions": {
                        "sight": "Katarina's luminous composure beside Helena and Celeste.",
                        "hearing": "Celeste announcing tonight's 7:50 PM Vladislav Terrace convergence.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch solid in his waistcoat.",
                        "smell": "Coffee and crisp wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Pouring neat rye on Forsyth balcony after five seasons of open daylight."],
                    "emotions": {"surface_emotion": "calm_grounded_strength", "hidden_underlying_emotion": "quiet_pride_walking_beside_katarina_into_history"},
                    "needs": ["Keep Exception Two dry and stand steady on Vladislav Terrace tonight"],
                    "intentions": "Walk up to Hradcany Castle with Katarina, Helena, Camille, Ingrid, Beatrice, and Celeste at dusk.",
                    "internal_monologue": "Every chair in Europe is in Prague tonight, every mortal at home is free, and not one velvet mask survives. Let Ludvik Kral speak across the wire; tomorrow we finish 1712.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor four-century poise knowing her 1712 eyewitness circle closes tomorrow morning.",
                    "whole_life_pressure": "Brushing faint Prague snow dust off her plain un-signeted Beat 120 sleeve.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Gabriel sharing one quiet glance across two coffee cups.",
                        "hearing": "Helena listing Savannah's home-front names.",
                        "touch_and_kinesthetics": "Certified 1712 Exchequer Fee Receipt and splice log locked safely inside her folio.",
                        "smell": "Czech coffee and woodsmoke.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Standing on Tybee Dock in November before deciding honesty beat four centuries of velvet."],
                    "emotions": {"surface_emotion": "crisp_parisian_steel", "hidden_underlying_emotion": "unsentimental_kinship_with_katarina_and_savannah"},
                    "needs": ["Hold Bern's wire check steady tonight and guard Exception Two for tomorrow morning"],
                    "intentions": "Stand beside Katarina on Vladislav Terrace at 7:50 PM CET.",
                    "internal_monologue": "Twenty-six hours until Great Vladislav Hall. My Paris bank breathes free, my censure stays spotless on my lapel, and Ondrej Barta has no idea what sits inside my leather folio.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled Bay Street chosen-family grit setting up Forsyth Square's transatlantic speaker beside Margot, Arthur, Owen, Raymond, and Lukas.",
                    "whole_life_pressure": "Testing the antique turntable needle and pouring hot Savannah cider ahead of Friday afternoon's 2:50 PM EDT live Prague terrace check-in.",
                    "sensory_perceptions": {
                        "sight": "Beat 64's two bolted brass threshold screws gleaming solid beside Camille's forged iron magnolia token.",
                        "hearing": "Bill Evans warming softly across Forsyth parlor while Arthur checks the encrypted line.",
                        "touch_and_kinesthetics": "Warm porcelain cider mug solid in his fingers.",
                        "smell": "Spiced Georgia cider and waxed pine.",
                        "taste": "Warm spiced apple.",
                    },
                    "triggered_memories": ["Handing Gabriel his clean Bay Street rye flask on Forsyth Balcony a month ago."],
                    "emotions": {"surface_emotion": "blunt_cheerful_pride", "hidden_underlying_emotion": "fierce_hope_to_welcome_everyone_home_clean"},
                    "needs": ["Keep Savannah's home-front wire crystal clear for Prague's dusk terrace convergence"],
                    "intentions": "Raise a mug beside Margot, Arthur, Owen, Raymond, and Lukas when Prague dials in at 2:50 PM EDT.",
                    "internal_monologue": "Look at this parlor: brass screws bolted tight, spring craft apprentices already scheduled on Bull Street, and not one bent mind between Tybee and Charles Bridge. Bring it home clean tomorrow, Katarina.",
                    "offscreen_activity": "Wholly uncompelled Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, and Lukas Steiner gather inside Forsyth Square parlor to link live onto Hradcany's Vladislav Terrace.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_303_script},
        "player_handoff": {
            "active_dilemma": "Only fourteen hours will remain after tonight's 7:50 PM CET dusk convergence on Hradcany's Vladislav Terrace, where every European seat, all four American harbors, Ondrej Barta, and Ludvik Kral's live Alpine wire meet for the first time.",
            "prompt": "How do you step onto snow-lit Hradcany Vladislav Terrace at dusk tonight to face the threshold of Saturday March 20's Series Finale?",
        },
    }

    # =========================================================================
    # BEAT 304: Hradcany Vladislav Terrace - Eve of the Final High Conclave (ACT III CURTAIN!)
    # =========================================================================
    move_304 = (
        "Advancing twelve hours and ten minutes to Friday evening, March 19, 2027 at 7:50 PM CET "
        "(2:50 PM EDT / 1:50 PM CDT), fourteen hours and ten minutes before Saturday March "
        "twentieth's Series Finale High Conclave opens inside Great Vladislav Hall, I step "
        "openly under my sole true legal name, Katarina Petrova, onto snow-lit Hradcany Vladislav "
        "Terrace overlooking all of Prague and the dark Vltava. Carrying all three permanent "
        "scars honest in lantern light beside Gabriel, Sovereign Eighth Peer Helena wearing her "
        "Beat 1 sapphire brooch, Dr. Camille Bouchard-Dupre, uncompelled Frau Ingrid Steiner, "
        "Magistrate Beatrice Moreau, wholly unbought Harriet Hollis, and censured Celeste with "
        "Savannah's home-front circle live on speaker, I rest my Beat 59 scarred palm on the "
        "frosted limestone parapet opposite Europe's entire assembled bench and Procurator Ondrej "
        "Barta as Bern's bronze Alpine remand speaker clicks live with impeached Ludvik Kral."
    )

    beat_304_script = (
        "EXT. PRAGUE HRADCANY VLADISLAV TERRACE - WINTER EVENING (FRIDAY, MAR 19, 2027 - 7:50 PM CET / 2:50 PM EDT / 1:50 PM CDT)\n\n"
        "Snow dust glitters over floodlit Charles Bridge. Along the south arch stand Katarina "
        "Petrova, Gabriel (Beat 1 silver watch, Marcel's flask), Helena (sapphire brooch), "
        "Camille, Ingrid Steiner, Beatrice Moreau, unbought Harriet Hollis, and censured Celeste "
        "beside Forsyth parlor's speaker. "
        + sc(
            "W",
            "location",
            "prague_vladislav_terrace",
            75,
            {
                "lighting": "amber_hradcany_iron_lanterns_over_snowlit_vltava",
                "atmosphere": "white_knuckle_eve_of_march_20_series_finale_high_conclave",
                "access_security": "full_european_quorum_and_four_harbors_converged_zero_mortals_compelled",
            },
            "All European High Seats, Hradcany's 1712 College, Neutral Observer Vienna, and Savannah-New Orleans-Charleston converged on Vladislav Terrace 14 hours before the Series Finale",
        )
        + "Opposite stand Havlicek, Kolarova, clear-headed Klara Dvorakova, Gruber, Lindholm, "
        "Sternberg, Hallwyl, Moser, and Procurator Ondrej Barta.\n\n"
        "MARCEL (V.O.)\n"
        "Two-fifty afternoon sunlight in Forsyth parlor, Katarina! Margot, Arthur, Owen, "
        "Raymond, and Lukas are raising cider right beside those bolted brass threshold screws "
        "and Camille's iron magnolia! Four full months since November, zero bent mortal minds, "
        "and Savannah stands whole behind every single one of you!\n\n"
        "HARRIET\n"
        "Put your flasks away and keep your eyes straight, everyone. Fourteen hours until ten "
        "o'clock sharp. Charleston's audit book is clean, my pension bill is paid out of South "
        "Carolina funds, and nobody in this castle owns one syllable of my testimony tomorrow.\n\n"
        "GRUBER\n"
        "Vienna confirms all three diplomatic seals intact and every corridor logged, Examiner "
        "Barta. Let Bern test the Alpine line cleanly.\n\n"
        "HAVLICEK\n"
        "Full continental quorum confirmed beneath Hradcany stone, Assessor Lindholm: Prague's "
        "1712 College, Lake Geneva, Zurich, Bern, House Sternberg, Neutral Observer Vienna, and "
        "all three living Atlantic harbors! Open the mandatory Alpine remand technical check.\n\n"
        "A metallic click cuts the winter hush beneath the east Gothic arch. Six hundred ten "
        "years of icy Bohemian venom crack straight across snowy Prague stone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            50,
            {
                "emotional": "broken_spiteful_defeat -> glacial_series_finale_challenge_over_alpine_wire",
                "knowledge_gained": "connected_live_from_alpine_iron_to_hradcany_vladislav_terrace",
            },
            "Impeached Ludvik Kral's voice returned live across Hradcany stone via Bern's Alpine remand wire",
        )
        + "\n\nKRAL (V.O.)\n"
        "Good evening, Prague, Lake Geneva, Savannah, New Orleans, and South Carolina's proud "
        "little wharf surveyor! How moving to hear Katarina Petrova standing openly beneath St. "
        "Vitus spires three hundred fifteen winters after she fled our ice! "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "prague_vladislav_terrace",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "unarmored_whole_devotion_before_series_finale -> poised_unmasked_series_finale_threshold",
            },
            "Katarina Petrova closed Season 5 Act III wholly unmasked on Hradcany Vladislav Terrace 14 hours before March 20's Series Finale",
        )
        + "Do sleep deeply tonight, Celeste, Gabriel, Helena, and Dean Havlicek! Tomorrow at ten "
        "sharp inside Great Vladislav Hall, Procurator Ondrej Barta and I put five centuries of "
        "immortal survival against your fragile mortal parchment for the final irreversible vote!\n\n"
        "Bern's engineer snaps the line silent as St. Vitus bells toll eight winter strokes and "
        "Gabriel clicks his Beat 1 watch shut beside Katarina's scarred palm.\n\n"
        "GABRIEL\n"
        "Fourteen hours to Great Vladislav Hall, Katarina Petrova. Zero masks, zero velvet "
        "alibis, and every living witness we earned standing shoulder to shoulder in snow. "
        "Tomorrow morning at ten sharp we finish 1712 forever.\n\n"
        "FADE OUT."
    )

    beat_304 = {
        "turn_metadata": {
            "beat_id": 304,
            "scene_title": "Eve of the Final High Conclave",
            "location_id": "prague_vladislav_terrace",
            "in_world_timestamp": "2027-03-19T18:50:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 7:50 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 10 minutes",
            "calendar_check": "Advances monotonically +12h10m from Beat 303 (2027-03-19T06:40:00Z) to Fri Mar 19, 2027 7:50 PM CET (2:50 PM EDT / 1:50 PM CDT), 14 hours 10 minutes before Sat Mar 20 10:00 AM CET.",
            "why_cut_here": "Closes Season 5 Act III on a white-knuckle Series Finale precipice: every faction across five seasons assembled on Hradcany Vladislav Terrace as impeached Ludvik Kral's live Alpine voice cracks across snowy Prague stone 14 hours before Saturday's Final High Conclave.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Every European seat, Hradcany's 1712 College, all three Southern harbors, Procurator Barta, and chained Ludvik Kral lock onto Saturday 10:00 AM CET inside Great Vladislav Hall for the irreversible final verdict.",
                    "what_if_they_fail": "Fifty-year Hradcany probationary regency crushes non-dynastic public craft succession across Savannah and New Orleans and hands Europe back to hardline shadow vetoes.",
                    "why_now": "Eight o'clock bells ring over St. Vitus exactly 14 hours before Great Vladislav Hall opens on Saturday, March 20, 2027.",
                },
                "value_charge_flip": "stakes: five_seasons_built -> ultimate_series_finale_precipice",
                "active_opposition_and_clock": "EXACTLY 3 interlocked Series Finale triggers entering Chunk 22 (Beats 305-320): 60-Day Prague Appeal (1421.33h / 1440h), 15-Day Vladislav Continuity Compact (346.08h / 360h), and armed trg_s5_barta_1712_continuity_audit_echo.",
                "someone_behaves_badly": "Impeached Ludvik Kral hijacks a routine Bernese technical audio check to hurl icy 610-year-old venom across Hradcany stone at Katarina, Celeste, Helena, Gabriel, and Harriet Hollis.",
            },
            "core_problem": "Five seasons of choosing daylight craft, honest accountability, and clean belonging over hollow permanence now collide head-on with Europe's oldest founding charter inside Great Vladislav Hall tomorrow morning.",
            "pressure_and_dilemma": "Win Saturday March 20 wholly unmasked without bending a single innocent mortal, survive Kral's personal strike and Barta's Exception One seals, dissolve Barta cleanly via Exception Two, and let living mortals prove their craft outlives every founder forever.",
            "active_triggers_and_rules_audit": _s5_act3_audits(
                "Season 5 Act III closes poised 14h10m before Sat Mar 20's Series Finale with EXACTLY 3 active triggers: trg_s5_prague_1712_founding_charter_appeal (1421.33h / 1440h), trg_s5_vladislav_1712_quorum_continuity_compact (346.08h / 360h), and armed trg_s5_barta_1712_continuity_audit_echo.",
                include_vault_compact=False,
                include_cerny_echo=False,
                include_vladislav_compact=True,
                vladislav_compact_status="active_latent",
                include_barta_echo=True,
                barta_echo_status="active_latent",
            ),
            "who_knows_what": {
                "npc_ludvik_kral": {
                    "knows": ["Every rival and Southern witness stands assembled in Prague tonight", "Zeman holds both Exception One seals", "Barta installed the east-pillar Alpine splice"],
                    "falsely_believes": ["Neither Katarina nor Bern detected Barta's east-pillar splice or 1712 forty-ducat kickback"],
                    "hides": ["His final personal cross-examination strike saved for Gabriel and Helena tomorrow"],
                    "must_not_know": ["About trg_s5_barta_1712_continuity_audit_echo or Dvorakova's certified 1712 Exchequer receipt in Celeste's folio"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Full European quorum and all three Southern harbors are present on Prague stone", "Authentic brass-bound 1712 Annex Four rests intact under Klara Dvorakova's custody"],
                    "falsely_believes": ["Tomorrow's Great Vladislav Hall session will be a clean, albeit ferocious, constitutional debate"],
                    "hides": ["Quiet readiness to vote his conscience if living mortal craft endures tomorrow's fire"],
                    "must_not_know": ["About Barta's illegal east-pillar Alpine relay splice or 1712 Prochazka kickback"],
                },
            },
            "cause_and_effect": "Beat 303 brought the full quorum to Friday morning -> Because Bern opens the dusk technical audio check on Hradcany Vladislav Terrace before all four harbors and Europe's High Seats -> Impeached Ludvik Kral throws down the Series Finale gauntlet 14 hours before Great Vladislav Hall opens in Chunk 22 (Beats 305-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ludvik_kral",
                    "obvious_cliche_reaction": "Scream incoherently over the microphone like a broken cartoon villain.",
                    "original_chosen_reaction": "Deliver a razor-cold, courteous, chillingly lucid Bohemian greeting naming every key figure on the terrace before Bern cuts the toggle.",
                    "new_light_reframe": "Restores Kral's full terrifying Season 1-2 aristocratic menace right before the Series Finale.",
                    "voice_fingerprint_check": "Glacial 610-year-old Prague Arch-Prefect venom.",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Shiver nervously at the ominous castle atmosphere.",
                    "original_chosen_reaction": "Tell everyone briskly to put flasks away, reaffirm her self-paid pension bill, and remind the castle nobody owns one syllable of her testimony.",
                    "new_light_reframe": "Grounds the gothic summit in fierce, unmistakable American civic realism.",
                    "voice_fingerprint_check": "Blunt, unbought King Street grit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total unmasked stillness across five centuries of Prague stone, carrying zero disguises and zero regrets.",
                    "whole_life_pressure": "Eight slow St. Vitus cathedral bells vibrating softly through the frosted parapet beneath her Beat 59 scarred left palm.",
                    "sensory_perceptions": {
                        "sight": "Floodlit Prague sprawling beneath Hradcany Terrace beside Gabriel, Helena, Camille, Ingrid, Beatrice, Harriet, and Celeste.",
                        "hearing": "Ludvik Kral's cold Alpine voice cutting off cleanly right as St. Vitus bells begin to toll eight.",
                        "touch_and_kinesthetics": "Cold limestone rail steady under her scarred palm while snow dust brushes her wool collar.",
                        "smell": "Crisp March snow, iron lantern oil, and distant woodsmoke across the Vltava.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on Forsyth Square balcony in Beat 1 wearing Helena's stolen brooch, measured against standing wholly unmasked beneath St. Vitus spires 304 beats later."],
                    "emotions": {"surface_emotion": "luminous_unflinching_stillness", "hidden_underlying_emotion": "sovereign_readiness_for_the_final_curtain"},
                    "needs": ["Enter Great Vladislav Hall tomorrow at 10:00 AM CET beside every free witness and end Prague 1712 cleanly"],
                    "intentions": "Step into Chunk 22 (Series Finale, Beats 305-320) with all three active triggers and zero masks.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshakeable steadiness locking his Beat 1 silver pocket watch shut beside Katarina's hand.",
                    "whole_life_pressure": "Feeling the crisp edge of the cream Exception Two card inside his coat beside Marcel's Bay Street flask.",
                    "sensory_perceptions": {
                        "sight": "Procurator Ondrej Barta's thin frost smile across the terrace beside Alois Gruber's calm neutral gaze.",
                        "hearing": "Marcel's warm Bay Street cheer over Forsyth's speaker followed by eight bronze bells.",
                        "touch_and_kinesthetics": "Cold silver watch lid clicking solid beneath his thumb.",
                        "smell": "Winter snow and wet limestone.",
                        "taste": "Crisp March air.",
                    },
                    "triggered_memories": ["Snapping that exact silver pocket watch shut on Forsyth Balcony in Beat 1."],
                    "emotions": {"surface_emotion": "serene_unyielding_resolve", "hidden_underlying_emotion": "boundless_pride_standing_beside_katarina_in_prague"},
                    "needs": ["Guard Exception Two through tomorrow morning and meet Kral's final attack head-on"],
                    "intentions": "Walk beside Katarina into Great Vladislav Hall at ten sharp tomorrow.",
                    "internal_monologue": "Three hundred four beats from Forsyth iron to Hradcany stone, zero innocent minds bent, and every face we love standing free. Tomorrow at ten we finish it.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp four-century pride standing beside Katarina and Helena beneath St. Vitus spires with her Beat 120 censure intact.",
                    "whole_life_pressure": "Gripping her leather folio holding Dvorakova's certified 1712 Exchequer Fee Receipt and Vladislav splice log.",
                    "sensory_perceptions": {
                        "sight": "Milada Kolarova's granite silhouette across the terrace and Verena von Hallwyl nodding curtly beside Jakob Moser.",
                        "hearing": "Ludvik Kral's smooth Alpine menace dying on Bern's toggle.",
                        "touch_and_kinesthetics": "Plain Beat 120 lapel firm against winter wind.",
                        "smell": "Cold stone and sleet.",
                        "taste": "Dry winter frost.",
                    },
                    "triggered_memories": ["Standing in Prague's 1712 winter smoke watching Katarina flee across river ice."],
                    "emotions": {"surface_emotion": "ice_bright_parisian_steel", "hidden_underlying_emotion": "fierce_readiness_to_bury_kral_and_barta_together"},
                    "needs": ["Spring Dvorakova's certified copies and Exception Two on Barta inside Great Vladislav Hall tomorrow"],
                    "intentions": "Close 1712 cleanly beside Katarina, Gabriel, and Helena tomorrow morning.",
                    "internal_monologue": "Ludvik Kral still thinks iron and venom outlast daylight. Fourteen hours from now he discovers how wrong six centuries can be.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Bitter, wholly uncompelled four-century resentment waiting in his dark Carolinum study for Saturday's roll-call.",
                    "whole_life_pressure": "Watching St. Vitus bells shake snow off his narrow window sill while his iron belt loop hangs empty without Staromestska's keys.",
                    "sensory_perceptions": {
                        "sight": "Vladislav Terrace lanterns glowing golden high across the courtyard.",
                        "hearing": "Eight slow cathedral strokes echoing across Old Town.",
                        "touch_and_kinesthetics": "Empty iron key clip cold against his wool coat.",
                        "smell": "Cold stone and burnt candle wick.",
                        "taste": "Bitter winter air.",
                    },
                    "triggered_memories": ["Handing his 1712 iron vault keys onto oak before six cities two weeks ago."],
                    "emotions": {"surface_emotion": "glacial_spite", "hidden_underlying_emotion": "desperate_hope_that_barta_and_kral_avenge_him_tomorrow"},
                    "needs": ["Stand ready tomorrow to verify Exception One jointly with Kral's Alpine video"],
                    "intentions": "Take his minority elder seat inside Great Vladislav Hall Saturday morning at ten sharp.",
                    "internal_monologue": "Tomas took my vault keys, yet he forgot I already passed both 1712 Continuity seals straight to Zeman. Tomorrow Ondrej and Ludvik remind Savannah who founded Prague.",
                    "offscreen_activity": "Suspended Bursar Jaroslav Cerny prepares to attend Saturday's Final High Conclave in Great Vladislav Hall to trigger Barta's Exception One jointly with Ludvik Kral's Alpine video.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_304_script},
        "player_handoff": {
            "active_dilemma": "Season 5 Act III closes 14 hours before Saturday March 20, 2027's Series Finale High Conclave inside Great Vladislav Hall, with Europe's full High Seat quorum, Savannah, New Orleans, unbought Charleston, armed Procurator Ondrej Barta, and impeached Ludvik Kral's live Alpine wire all locked onto the final vote.",
            "prompt": "How do you step into Great Vladislav Hall tomorrow morning at 10:00 AM CET to face Kral's live cross-examination, spring and dissolve Barta's continuity echo cleanly, and settle five centuries of Prague 1712 forever?",
        },
    }

    return [
        (move_301, beat_301),
        (move_302, beat_302),
        (move_303, beat_303),
        (move_304, beat_304),
    ]


def build_chunk_21_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 5 Act III beats (Beats 289-304)."""
    return (
        _build_beats_289_to_292()
        + _build_beats_293_to_296()
        + _build_beats_297_to_300()
        + _build_beats_301_to_304()
    )


def _append_custom_chunk21_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Preserve all prior curated multi-hop QA items and append 7 new Beat 1->304
    Season 5 Act III multi-hop QA items covering Old Town Vault's 1848-NOV exposure,
    both clean trigger retirements, Annex Four Clause Seven, Procurator Ondrej Barta's
    unaging-photograph ambush & 1712 Prochazka kickback, unbought Harriet Hollis flying
    to Prague on Charleston's own voucher, and the Series Finale Eve launchpad."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                existing.append(json.loads(ln))

    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk21_items = [
        {
            "category": "prague_old_town_vault_1848_nov_exposure_and_cerny_echo_retirement_291_295",
            "target_entity": "trg_s5_cerny_old_town_vault_ledger_echo",
            "evidence_beats": [163, 280, 284, 285, 286, 291, 293, 294, 295],
            "question": (
                "Trace the complete Prague Old Town Vault showdown across Beats 291-295: how did "
                "Cerny's 1712 Candlelight-Only Vault Protocol backfire via wholly clear-headed "
                "Klara Dvorakova and uncompelled Pan Vaclav Novotny's 1848-NOV colophon, how did "
                "trg_s5_cerny_old_town_vault_ledger_echo fire and collide with Milada Kolarova's "
                "Exception One seals, and how did Exception Two dissolve Cerny cleanly to expired?"
            ),
            "ground_truth": {
                "candlelight_reversal": "When Cerny barred electric raking lamps under 1712 Conservation Statute Two (Beat 291), Neutral Observer Alois Gruber blocked Stransky's veiled threat against Celetna Street under Compact Exception One while uncompelled Klara Dvorakova noted that a low-angled 1712 beeswax taper throws sharper relief across pasteboard than electric lamps. Inside Staromestska Klenotnice on Thu Mar 4 (Beats 293-294), Dean Havlicek lowered one beeswax taper three inches beside the green silk endpaper of Cerny's '1712' outer roll, casting Vaclav Novotny's grandfather's blind-stamped '1848-NOV' colophon live beneath Henrik Lindholm's camera.",
                "firing_collision_and_expiration": "Katarina invoked 'Stara Mesta Nezapominaji' onto culpable 465yo Cerny, firing trg_s5_cerny_old_town_vault_ledger_echo live (Beat 294): Cerny unlocked the concealed floor coffer, lifted authentic Original Brass-Bound Hradcany 1712 Annex Four beneath Lindholm's lens, and confessed his Tuesday swap aloud before Arch-Notary Milada Kolarova (bound by 1712 statute) laid down Exception One (1712 Golden Bull Seal + Katarina's original 1712 Crimson Breakage Warrant) freezing him. In Beat 295, Gabriel and censured Celeste laid Ingrid Steiner's 1996 St. Vitus rubbing beside Novotny's 1848-NOV key and spoke Exception Two ('Vltava, St. Vitus, Four Petals Unbroken'), cleanly expiring Cerny's echo with zero residue as Havlicek stripped Cerny's iron keys and named Klara Dvorakova Interim Vault Warden.",
            },
        },
        {
            "category": "dual_prague_retirement_and_annex_four_clause_seven_reversal_295_296",
            "target_entity": "trg_s5_vladislav_1712_quorum_continuity_compact",
            "evidence_beats": [252, 269, 283, 295, 296],
            "question": (
                "Verify which two active Prague triggers retired cleanly to expired in Beats 295 "
                "and 296, what unseen Clause Seven Arch-Notary Milada Kolarova read from authentic "
                "brass-bound 1712 Annex Four, and what 15-day Series Finale compact all six cities "
                "co-entered on Fri Mar 5, 2027."
            ),
            "ground_truth": {
                "two_retired_triggers": [
                    "trg_s5_cerny_old_town_vault_ledger_echo (dissolved cleanly to expired via Exception Two in Beat 295)",
                    "trg_s5_prague_old_town_vault_dual_key_compact (satisfied and retired cleanly to expired at Beat 296, Fri Mar 5 9:45 AM CET, 15 minutes ahead of the 240h cutoff)",
                ],
                "clause_seven_and_vladislav_compact": "Turning the final brass clasp of authentic 1712 Annex Four in Beat 295, Milada Kolarova read unseen Clause Seven: non-dynastic craft succession vests in perpetuity ONLY after surviving Hradcany's Triple-Chamber Mortal-Continuity Stress Audit inside Great Vladislav Hall alongside the appellant independent of immortal shields. In Beat 296, six cities co-entered trg_s5_vladislav_1712_quorum_continuity_compact (360h / 15-day clock to Sat Mar 20, 2027), locking Exception One forfeiture for safe-conduct breach, mortal coercion, or Alpine video tampering against Exception Two's 50-year Hradcany probationary regency.",
            },
        },
        {
            "category": "katarina_1712_prochazka_glazier_family_and_barta_kickback_287_290_299",
            "target_entity": "npc_ondrej_barta",
            "evidence_beats": [20, 23, 60, 287, 290, 293, 297, 299],
            "question": (
                "Connect Katarina Petrova's 1712 Prague registry breakage (Beats 287, 290, 293) to "
                "culpable 410-year-old Procurator Ondrej Barta's Bylaw Four appointment (Beat 297) "
                "and Interim Vault Warden Klara Dvorakova's autonomous archival discovery (Beat 299)."
            ),
            "ground_truth": {
                "prochazka_1712_chain": "Katarina broke Hradcany's 1712 lock to burn a three-generation servitude warrant enslaving Master Glass-Gilder Jan Prochazka's mortal guild family, corroborated under 1712 oath by censured Celeste in Beat 293. After Havlicek suspended Cerny, Cerny's hardline minority elders used College Bylaw Four to appoint culpable 410-year-old Continuity Bureau head Procurator Ondrej Barta (co-author of the 1712 Prochazka warrant) as March 20's Senior Constitutional Examiner (Beat 297).",
                "dvorakova_autonomous_discovery": "Auditing Cerny's suspended vault stacks wholly uncompelled while still refusing Katarina's friendship (Beat 299), Interim Vault Warden Klara Dvorakova uncovered a suppressed 1712 Exchequer Fee Receipt proving Barta pocketed 40 Bohemian gold ducats in covert gilding kickbacks on the Prochazka warrant PLUS an off-docket work order showing Barta wired an unauthorized Alpine video relay splice behind Vladislav Hall's east stone pillar.",
            },
        },
        {
            "category": "stransky_beat_267_unaging_photograph_payoff_and_unbought_harriet_in_prague_267_297_298_302",
            "target_entity": "npc_harriet_hollis",
            "evidence_beats": [200, 238, 251, 261, 267, 274, 290, 297, 298, 302],
            "question": (
                "Explain how Bailiff Radek Stransky's Beat 267 parting question about unaging "
                "photographs paid off in Beats 297-298, and verify how wholly unbought Harriet "
                "Hollis preserved her exact Charleston independence upon arriving in Prague in Beat 302."
            ),
            "ground_truth": {
                "photograph_ambush_and_candor": "Neutral Observer Alois Gruber delivered Bern's decoded dispatch (Beat 297) exposing Barta and Ludvik Kral's plan to flash dated 1919 New Orleans, 1986 Charleston, and 2027 Savannah photographs of Katarina before Harriet Hollis on March 20 to shatter Charleston's civic audit through mortal panic. Rather than hiding the threat behind velvet, Katarina disclosed it flatly on Tuesday's four-city wire (Beat 298) while Helena anchored the charter firewall in Article Six's zero-immortal executive rule.",
                "unbought_harriet_in_prague": "Declaring dryly that she already noticed uncanny things since 1986 and audits ledgers rather than fairy tales, Harriet Hollis chose freely to fly to Prague on Charleston's own municipal audit voucher (Beat 298). Landing in Carolinum Courtyard on Tue Mar 16 (Beat 302) with her scuffed King Street thermos, Harriet flatly rejected Alois Gruber's Vienna-paid hotel suite, paid her own Mala Strana pension room, and reminded Katarina 'we stay square on the books, not friends,' visibly shaking Dean Tomas Havlicek's 1712 doubts and prompting him to deny Barta's closed-door exhibit-screening petition.",
            },
        },
        {
            "category": "barta_continuity_echo_open_cards_oath_and_zero_mortal_compulsion_304_beats",
            "target_entity": "trg_s5_barta_1712_continuity_audit_echo",
            "evidence_beats": [163, 285, 290, 299, 300, 301, 304],
            "question": (
                "Audit the planting of trg_s5_barta_1712_continuity_audit_echo (Beats 299-301), "
                "verifying Gabriel's enforcement of Beat 163's open-cards oath, the exact Exception "
                "One and Exception Two clauses, and zero innocent mortals compelled across all 304 beats."
            ),
            "ground_truth": {
                "open_cards_and_vysehrad_planting": "When Celeste slyly suggested skipping Savannah's open-cards wire in Beat 299, Gabriel shut her down immediately on Beat 163. On Fri Mar 12 (Beat 300) Katarina wrote Exception Two ('Prochazka, 1712, No Chains on Honest Craft') in black ink onto a cream card, read it aloud live onto Helena, Camille, Ingrid, and Beatrice's wire, and placed physical custody into Gabriel and Celeste's hands. At 6:00 PM CET on deserted Vysehrad Brick Casemate Gate after the 5:30 PM winter park lockup (Gabriel guaranteeing zero Czech mortals within four blocks), Katarina planted trg_s5_barta_1712_continuity_audit_echo strictly on culpable 410yo immortal Ondrej Barta on his 1712 motto 'Pravda Bez Prikras' (Beat 301), learning Cerny already smuggled Exception One (1712 Hradcany Continuity Seal + Original 1712 Servitude Charter Copy Two) into Advocate Martin Zeman's Alpine pouch.",
                "zero_mortal_compulsion_304_beats": "Zero innocent mortals were compelled across all 304 cumulative beats, including Pan Vaclav Novotny (verified by his notarized 22-euro shop receipt in Beat 290), Frau Ingrid Steiner, Harriet Hollis, Commissioner Eleanor Rutledge, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Dr. Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, Magistrate Beatrice Moreau, and Advocate Dr. Martin Zeman.",
            },
        },
        {
            "category": "season_5_act_3_intimacy_scars_censure_and_dst_calendar_integrity_289_304",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 59, 64, 119, 120, 182, 251, 292, 302, 303, 304],
            "question": (
                "Verify how Season 5 Act III (Beats 289-304) preserves every permanent scar, "
                "Celeste's Beat 120 censure, exact March 2027 US Daylight Saving timezone math, "
                "and 50/50 adult intimacy pacing (Beats 292 & 303)."
            ),
            "ground_truth": {
                "invariants_and_calendar": "Katarina Petrova stands solely under her true legal name carrying Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries his Beat 59 silver rib scar and Beat 1 closed silver watch; both hold permanent European/Atlantic safe-conduct and honor their wet-ink Immortal Advisory Sunset Clause; Celeste's 1919 Paris bank stays free with her Beat 120 Two-Year Enforcement Censure intact; and Beat 302 explicitly reflects Sunday March 14, 2027's US Daylight Saving shift (shifting Savannah/New Orleans from EST/CST to EDT/CDT, tightening the Prague gap from 6h to 5h).",
                "intimacy_pacing": "Beats 292 (Wed Mar 3 night -> FADE OUT/IN -> Thu Mar 4 dawn ahead of Old Town Vault) and 303 (Thu Mar 18 night -> FADE OUT/IN -> Fri Mar 19 dawn ahead of Vladislav Terrace) maintain 50% non-graphic soft-erotic adult prose and 50% crisp HBO fade-to-black with zero stock clichés and zero new rolling lexicon tics.",
            },
        },
        {
            "category": "series_finale_launchpad_three_active_triggers_and_vladislav_terrace_304",
            "target_entity": "prague_vladislav_terrace",
            "evidence_beats": [1, 60, 119, 252, 289, 296, 301, 304],
            "question": (
                "List the exact three active Season 5 triggers entering Chunk 22 (SERIES FINALE, "
                "Beats 305-320) at Beat 304 (Fri Mar 19, 2027 7:50 PM CET) and summarize the "
                "white-knuckle cliffhanger on Hradcany's Vladislav Terrace."
            ),
            "ground_truth": {
                "three_active_series_finale_triggers": [
                    "trg_s5_prague_1712_founding_charter_appeal (60-day / 1440h Final High Conclave Appeal; 1421.33h / 1440h elapsed, ~18h40m remaining)",
                    "trg_s5_vladislav_1712_quorum_continuity_compact (15-day / 360h Great Vladislav Hall Triple-Chamber Continuity Compact planted Beat 296; 346.08h / 360h elapsed, ~13h55m remaining)",
                    "trg_s5_barta_1712_continuity_audit_echo (armed conditional echo planted Beat 301 strictly on culpable 410yo immortal Procurator Ondrej Barta, with Exception Two 'Prochazka, 1712, No Chains on Honest Craft' held in ink by Gabriel, Celeste, and Helena, and Exception One smuggled to Kral's Alpine counsel)",
                ],
                "vladislav_terrace_cliffhanger": "Fourteen hours and ten minutes before Sat Mar 20's 10:00 AM CET Final High Conclave, every European High Seat (Lindholm, Sternberg, Hallwyl, Moser, Neutral Observer Gruber, Havlicek, Kolarova, Dvorakova, Barta) and all four American harbors (Savannah live on speaker plus Helena, Camille, Ingrid, Beatrice, Harriet Hollis, Celeste, Gabriel, and unmasked Katarina on stone) gather on snow-lit Vladislav Terrace as Bern opens the mandatory Alpine technical audio check and impeached Ludvik Kral's glacial 610-year-old voice cuts live across Hradcany stone from Austrian-Geneva iron challenging them all for tomorrow's final irreversible vote.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk21_items:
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


def _write_chunk_22_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_22_handoff.md launching the SERIES FINALE (Chunk 22, Beats 305-320)
    with a crisp Season 5 Act III Complete Ledger and deterministic Beat 304 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=22,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    finale_banner = """# SERIES FINALE Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Season 5 Act IV / Chunk 22, Beats 305-320)

## Season 5 Act III Complete Ledger (Beats 289-304 Settled - 304 Cumulative Beats!)
- **What Just Happened in Season 5 Act III (Fri Feb 26, 2027 10:15 AM CET -> Fri Mar 19, 2027 7:50 PM CET):**
  - **Kral's Alpine Video Motion & Cerny's Candlelight Ambush (Beats 289-292):** Inside Hradcany Carolinum Cloister (Fri Feb 26), Zurich remand counsel **Advocate Dr. Martin Zeman** won controlled live Alpine iron-vault video cross-examination for impeached **Ludvik Kral** on **Sat Mar 20, 2027**, while Senior Assessor **Henrik Lindholm** locked Old Town Vault unbolting to **Thu Mar 4, 2027 10:00 AM CET** (24h ahead of Fri Mar 5's compact expiry) (Beat 289). On Sunday Feb 28's four-city wire, **Frau Ingrid Steiner** defeated a Prague Celetna Street inquiry before unbought **Harriet Hollis** with uncompelled **Pan Vaclav Novotny's** notarized 22-euro shop receipt, while **Katarina** and **censured Celeste** openly named **Mistr Jan Prochazka's** 1712 Old Town glass-gilder family whom Katarina saved by burning Hradcany's servitude warrant (Beat 290). On Tue Mar 2, **Jaroslav Cerny** banned electric raking lamps under 1712 Conservation Statute Two while **Radek Stransky** dropped a veiled lease threat toward Celetna Street, only for **Neutral Observer Alois Gruber** to enforce Compact Exception One shielding Novotny and wholly clear-headed **Klara Dvorakova** to point out that a low-angled 1712 beeswax taper throws sharper relief across pasteboard than electric lamps (Beat 291). After an earned Mala Strana hearthlit night fading into Thursday dawn, Celeste delivered Geneva's midnight notice confirming Cerny formally summoned **Milada Kolarova's** Exception One 1712 seals into the vault (Beat 292).
  - **Prague Old Town Vault Climax & Dual Retirement (Beats 293-296):** Inside candlelit **Staromestska Klenotnice** beneath *"Stara Mesta Nezapominaji"* (Thu Mar 4, 10:00 AM CET), **Katarina** and **censured Celeste** entered sworn 1712 eyewitness testimony before six cities, after which **Cerny** unlocked the outer bronze display tray presenting an intact three-statute 1848 dummy roll demanding summary sunset (Beat 293). Having **Dr. Tomas Havlicek** lower a single beeswax taper three inches beside the green silk endpaper cast Pan Vaclav Novotny's grandfather's blind-stamped **`1848-NOV`** colophon live under Henrik Lindholm's camera; invoking *"Stara Mesta Nezapominaji"* fired **`trg_s5_cerny_old_town_vault_ledger_echo`** live, driving Cerny to unlock the concealed iron floor coffer, lift authentic **Original Brass-Bound Hradcany 1712 Annex Four** onto oak, and confess his swap before **Milada Kolarova** (bound by statute) laid down Exception One (**1712 Golden Bull Seal + Katarina's original 1712 Crimson Breakage Warrant**) freezing Cerny (Beat 294). **Gabriel** and **censured Celeste** laid Ingrid Steiner's 1996 St. Vitus rubbing beside Novotny's `1848-NOV` key and spoke Exception Two (**`"Vltava, St. Vitus, Four Petals Unbroken"`**), **retiring `trg_s5_cerny_old_town_vault_ledger_echo` cleanly to `expired`** with zero residue! Clear-headed **Klara Dvorakova** authenticated gutter four to 0.1mm, Havlicek suspended Cerny and named Dvorakova **Interim Vault Warden**, AND Kolarova turned the final brass clasp of authentic Annex Four to unveil **Clause Seven**: perpetual non-dynastic succession vests ONLY upon surviving Hradcany's **Triple-Chamber Mortal-Continuity Stress Audit** inside **Great Vladislav Hall** on Sat Mar 20 (Beat 295). On Fri Mar 5 (15m before expiry), Lake Geneva **retired `trg_s5_prague_old_town_vault_dual_key_compact` cleanly to `expired`** and all six cities co-entered 15-day **`trg_s5_vladislav_1712_quorum_continuity_compact`** (expiring Sat Mar 20 9:45 AM CET) right as Prague's hardline minority invoked Bylaw Four to name March 20's Senior Constitutional Examiner (Beat 296).
  - **Procurator Ondrej Barta, Unbought Harriet Hollis in Prague & Series Finale Eve (Beats 297-304):** Neutral Observer **Alois Gruber** delivered Bern's decoded remand dispatch naming culpable 410-year-old immortal **Procurator Ondrej Barta** (co-author of the 1712 Prochazka servitude warrant) as Senior Constitutional Examiner and exposing Barta + Kral's March 20 **unaging-photograph ambush** (paying off Stransky's Beat 267 question!) aimed at rattling unbought **Harriet Hollis** on live camera (Beat 297). Refusing velvet secrecy, Katarina disclosed the photograph threat flatly on Tuesday's four-city wire; after sharp friction between **Marcel** and **Margot**, **Helena** anchored the firewall in Article Six's zero-immortal executive session rule and wholly unbought **Harriet Hollis** chose autonomously to fly to Prague on Charleston's own municipal voucher (Beat 298). In Carolinum Gallery (Thu Mar 11), wholly clear-headed **Interim Vault Warden Klara Dvorakova** (still refusing personal friendship) handed Celeste certified copies of a suppressed **1712 Exchequer Fee Receipt** proving Barta took 40 gold ducats in gilding kickbacks on the Prochazka warrant PLUS an off-docket work order wiring an unauthorized **Alpine relay splice** behind Vladislav Hall's east stone pillar, along with Barta's 1712 motto (*"Pravda Bez Prikras"*) and solitary Friday 6:00 PM **Vysehrad Brick Casemate Gate** walk, while **Gabriel** shut down Celeste's shortcut to enforce Beat 163's open-cards oath (Beat 299). Honoring Beat 163 live on Savannah/New Orleans's wire (Fri Mar 12), Katarina handed Exception Two (**`"Prochazka, 1712, No Chains on Honest Craft"`**) in wet ink to **Gabriel** and **Celeste** just as **Milada Kolarova** warned of Barta's sole-screening petition (Beat 300). On deserted **Vysehrad Brick Casemate Gate** after 5:30 PM park lockup (zero Czech mortals within four blocks), Katarina planted **`trg_s5_barta_1712_continuity_audit_echo`** strictly on culpable 410yo immortal **Ondrej Barta**, learning Cerny already smuggled Exception One (**1712 Hradcany Continuity Seal + Original 1712 Servitude Charter Copy Two**) into Advocate Zeman's Alpine pouch and Kral saved a final personal strike for Gabriel and Helena (Beat 301). On Tue Mar 16 (reflecting Sun Mar 14's US DST shift to EDT/CDT), **Helena, Camille, Frau Ingrid Steiner, Beatrice Moreau, and unbought Harriet Hollis** landed openly in Prague, where Harriet bluntly refused Gruber's Vienna-paid hotel suite on Charleston's voucher, visibly shaking **Dr. Tomas Havlicek** into denying Barta's sole-screening petition (Beat 302). After an unmasked Mala Strana hearthlit night fading into Friday morning (Beat 303), Season 5 Act III closed white-knuckle on snow-lit **Hradcany Vladislav Terrace** (Fri Mar 19, 7:50 PM CET, 14h10m before Sat Mar 20's Series Finale!) with Europe's full High Seat quorum, all four Atlantic harbors, and Procurator Barta assembled as Bern opened its mandatory dusk technical audio check and **impeached Ludvik Kral's** icy 610-year-old voice cracked live across snowy Prague stone from Alpine iron (Beat 304)!

## Active Series Finale Triggers Entering Chunk 22 (Beats 305-320)
1. **`trg_s5_prague_1712_founding_charter_appeal` (60-Day / 1440h Clock):** Final High Conclave Appeal (~18h40m remaining to Sat Mar 20, 2027), uniting Prague's 1712 Founding College, Lake Geneva's High Seat, Neutral Observer Vienna, impeached Ludvik Kral's live Alpine video cross-examination, and Savannah/New Orleans/Charleston's living mortal custodians!
2. **`trg_s5_vladislav_1712_quorum_continuity_compact` (15-Day / 360h Clock):** Great Vladislav Hall Triple-Chamber Mortal-Continuity Compact (~13h55m remaining to Sat Mar 20, 2027 9:45 AM CET); Exception 1 = permanent standing forfeiture upon safe-conduct breach, mortal coercion, or Alpine video splicing; Exception 2 = 50-year Hradcany regency if living mortal custodians and Charleston's unbought civic auditor fail to prove self-governance independent of immortal shields.
3. **`trg_s5_barta_1712_continuity_audit_echo` (Armed Conditional Compulsion on Culpable 410yo Immortal Procurator Ondrej Barta):** Fires inside Great Vladislav Hall on March 20 if Barta attempts to bar Charleston's audit or feed Kral's unauthorized east-pillar Alpine splice onto the lens; Exception One = 1712 Hradcany Continuity Seal + Original 1712 Servitude Charter Copy Two (already smuggled by Cerny into Zeman's Alpine pouch!); Exception Two = `"Prochazka, 1712, No Chains on Honest Craft"` beside Klara Dvorakova's certified 1712 Exchequer Fee Receipt and original brass-bound 1712 Annex Four (held in ink by Gabriel, Celeste, and Helena!).
4. *(Cleanly retired to `expired` in Chunk 21: `trg_s5_cerny_old_town_vault_ledger_echo` at Beat 295 AND `trg_s5_prague_old_town_vault_dual_key_compact` at Beat 296!)*

## Permanent Costs, Scars & Hard Invariants Entering the SERIES FINALE (Beat 305-320)
- **Zero innocent mortals compelled across all 304 beats** (every mortal across Savannah, New Orleans, Charleston, Rotterdam, Antwerp, Geneva, Vienna, and Prague including Pan Vaclav Novotny, Frau Ingrid Steiner, Harriet Hollis, Eleanor Rutledge, Helena, Camille, Broussard, Marcel, Margot, Arthur, Owen, Raymond, Lukas, Beatrice, and Advocate Martin Zeman remains 100% uncompelled).
- **Katarina Petrova & Gabriel:** Standing openly on Hradcany stone under sole true legal names with irrevocable European safe-conduct and wet-ink Immortal Advisory Sunset Clause; Katarina carries Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries Beat 59 silver rib scar, Beat 1 closed silver watch, and Marcel's Bay Street flask.
- **Celeste de Montclair:** Freed 1919 Paris bank intact; **Beat 120 Two-Year Enforcement Censure stays scrupulously intact**; holds Dvorakova's certified 1712 Exchequer Fee Receipt & Vladislav splice log for March 20.
- **Harriet Hollis:** Physically in Prague on Charleston's own municipal audit travel voucher, carrying her scuffed steel King Street thermos, flatly refusing Alois Gruber's Vienna suite, staying squarely *"square on the books, not friends."*
- **All Sanctuaries & Endowments Permanently Inviolate & Self-Governing:** Bull Street 1790 Patent, Savannah's inaugural rotating mortal board, Camille's 1842 Gulf Sanctuary Annex & Tulane Ironwork Chair, 18,000 oz Bi-River Endowment, and Harriet Hollis's `$1,230,000` Charleston Marine Safety Fund stand untouched!

---

"""
    out_path.write_text(finale_banner + base_md, encoding="utf-8")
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
    if engine.beat_count != 288:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_20.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 288, (
        f"Expected Chunk 20 checkpoint at beat_count == 288, got beat_count == {engine.beat_count}."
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

    beats = build_chunk_21_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 21 (Beats 289-304), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_21_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=289):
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
        chunk_21_records.append(rec)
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

    # Write chunk_21_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_21_jsonl = OUT_DIR / "chunk_21_beats.jsonl"
    with chunk_21_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_21_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp Season 5 Act III chronicle summary for Chunk 21 (Beats 289-304)
    engine.arc_summaries.append({
        "chunk": 21,
        "beat_range": "289-304",
        "in_world_span": "2027-02-26T09:15:00Z -> 2027-03-19T18:50:00Z",
        "summary": (
            "Carolinum granted impeached Ludvik Kral controlled live Alpine video cross-examination "
            "for Sat Mar 20 while locking Staromestska Klenotnice's unbolting to Thu Mar 4 (Beat 289). "
            "Uncompelled Master Binder Vaclav Novotny's notarized 22-euro receipt cleared Harriet "
            "Hollis's Celetna Street audit while Katarina and Celeste named Mistr Jan Prochazka's "
            "1712 glazier family (Beat 290); Neutral Observer Alois Gruber blocked Stransky's "
            "Celetna threat and clear-headed Klara Dvorakova undercut Cerny's 1712 candlelight-only "
            "ban (Beat 291). Inside candlelit Old Town Vault (Beats 293-295), low beeswax flame "
            "exposed 1848-NOV beneath silk, firing trg_s5_cerny_old_town_vault_ledger_echo live to "
            "unseal authentic Original Brass-Bound 1712 Annex Four before Milada Kolarova tripped "
            "Exception One, after which Gabriel and censured Celeste spoke Exception Two ('Vltava, "
            "St. Vitus, Four Petals Unbroken') retiring Cerny cleanly to expired as Havlicek named "
            "Klara Dvorakova Interim Vault Warden and Kolarova unveiled Annex Four Clause Seven. On "
            "Fri Mar 5 Lake Geneva retired trg_s5_prague_old_town_vault_dual_key_compact to expired "
            "and co-entered 15-day trg_s5_vladislav_1712_quorum_continuity_compact (Beat 296). "
            "Gruber exposed hardline Bylaw Four Examiner Procurator Ondrej Barta (410) and Kral's "
            "March 20 unaging-photograph ambush (Beat 297), prompting unbought Harriet Hollis to fly "
            "to Prague on Charleston's voucher (Beats 298 & 302) while uncompelled Klara Dvorakova "
            "uncovered Barta's 1712 forty-ducat Prochazka kickback receipt and illegal east-pillar "
            "Vladislav Alpine splice (Beat 299). Honoring Beat 163's open-cards oath live (Beat 300), "
            "Katarina planted trg_s5_barta_1712_continuity_audit_echo strictly on culpable immortal "
            "Barta at deserted Vysehrad Gate (Beat 301), closing Act III white-knuckle on Hradcany's "
            "Vladislav Terrace 14 hours before Sat Mar 20's Series Finale as Ludvik Kral's Alpine "
            "wire clicked live across Prague stone (Beat 304)."
        ),
    })

    # Save deterministic cumulative checkpoint (304 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk21_qa(qa_path, preserved_curated)
    assert total_qa_items >= 820, f"Expected >= 820 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_22_handoff(engine, OUT_DIR / "chunk_22_handoff.md")

    chunk_21_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s5_prague_1712_founding_charter_appeal",
        "trg_s5_vladislav_1712_quorum_continuity_compact",
        "trg_s5_barta_1712_continuity_audit_echo",
    ], f"Unexpected active triggers at Beat 304: {active_triggers}"
    assert "trg_s5_cerny_old_town_vault_ledger_echo" in expired_triggers, (
        "Expected trg_s5_cerny_old_town_vault_ledger_echo to be cleanly expired!"
    )
    assert "trg_s5_prague_old_town_vault_dual_key_compact" in expired_triggers, (
        "Expected trg_s5_prague_old_town_vault_dual_key_compact to be cleanly expired!"
    )
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    summary = {
        "status": "SUCCESS",
        "season_5_act_3_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_21_visible_words": chunk_21_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "screenplay_en_dashes": sp_en_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "retired_chunk_21_triggers": [
            "trg_s5_cerny_old_town_vault_ledger_echo",
            "trg_s5_prague_old_town_vault_dual_key_compact",
        ],
        "planted_chunk_21_triggers": [
            "trg_s5_vladislav_1712_quorum_continuity_compact",
            "trg_s5_barta_1712_continuity_audit_echo",
        ],
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "chunk_21_beats_jsonl": str(chunk_21_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_22_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
