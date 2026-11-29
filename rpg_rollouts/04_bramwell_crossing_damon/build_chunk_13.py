"""Build Chunk 13 -- Season 3 Act III: Thirty-Six Hours to Vault 1924-C & The Panamanian Yacht (Beats 161-176)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 12 Season 3 Act II checkpoint
(`beat_count == 160` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 12 if needed), advances 16 sequential beats
(Beats 161-176) from Thursday, Dec 31, 2026 (9:10 PM) through Sunday, Jan 3, 2027 (7:30 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, rescues
Vault 1924-C's physical forgery ledger and intercepts Hugh Albury's Panamanian courier yacht
while planting 2 new intricate Bahamian admiralty/evidence triggers and colliding active
triggers live across 112 consecutive zero-compulsion beats, appends a ~140-word Chunk 13
chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (176 cumulative beats)
  - beats.jsonl (176 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 176 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-13 cross-season QA items)
  - chunk_14_handoff.md (Season 3 Finale handoff brief for Beats 177-192)
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat

OUT_DIR = REPO_ROOT / "rpg_rollouts/04_bramwell_crossing_damon"


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    **extra: Any,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object."""
    payload: dict[str, Any] = {
        "layer": layer,
        "entity_type": entity_type,
        "entity_id": entity_id,
        "magnitude": magnitude,
        "changes": changes,
        "cause": cause,
    }
    payload.update(extra)
    return json.dumps({"state_change": payload}, ensure_ascii=False)


def _base_eight_audits(
    overrides: dict[str, tuple[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Build explicit audit entries for the 8 active triggers carried from Beat 160."""
    ov = overrides or {}
    specs = [
        (
            "trg_vervain_immunity_gate",
            ["npc_clara", "npc_sheriff_martha"],
            "active_latent",
            "Bayshore principals and coastal custodians remain vervain-steeped while Clara stands wholly unshielded.",
        ),
        (
            "trg_hearth_threshold_covenant",
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian upholds zero compulsion across every Bahamian and coastal witness with 'Close the ledger' armed.",
        ),
        (
            "trg_1864_sanctuary_reciprocity_seal",
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One, 312 municipal waterworks acres, and Bramwell's $450K endowment remain untouched in Virginia snow.",
        ),
        (
            "trg_palmetto_charleston_schism_ledger",
            ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
            "active_latent",
            "Charleston and Savannah stand locked with Baltimore while St. Michaels's original seal and indicted Delacroix stay contested in Nassau.",
        ),
        (
            "trg_fifth_seal_nassau_provenance",
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
            "firing",
            "Authentic Alloy Pour III Sixth Seal sits in Locker 14 while Clara holds Bain's tarnished 1924-C brass foundry tally.",
        ),
        (
            "trg_nassau_sixth_seal_admiralty_lien",
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
            "firing",
            "Tuesday Jan 5 sovereign recoupment deadline ticks down as the May 1924 forgery trail directly targets the collusion defeasance clause.",
        ),
        (
            "trg_nassau_admiralty_escrow_injunction",
            ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
            "firing",
            "Justice Malcolm Rolle's 7-day Safe-Conduct Order bars unlawful Bay Street vault break-ins or coerced Bahamian testimony.",
        ),
        (
            "trg_bay_street_bloodline_counter_bond",
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
            "firing",
            "120-hour Cross-Collateral Seizure Stay expires Monday Jan 4 at 4:00 PM unless both 1924 forgery proof and Gallagher's recantation land cleanly.",
        ),
    ]
    out: list[dict[str, Any]] = []
    for tid, tgts, st, note in specs:
        if tid in ov:
            st, note = ov[tid]
        out.append({
            "trigger_id": tid,
            "status": st,
            "targets": tgts,
            "interaction_or_collision": note,
        })
    return out


def _build_chunk_13_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 161-164 (The Rat on Bay Street, Fifty-Five Minutes to Midnight, First Ink of Twenty-Twenty-Seven, The Brick Yard Behind Bay Street)."""

    # =========================================================================
    # BEAT 161: The Rat on Bay Street (Thursday, Dec 31, 2026 | 9:10 PM)
    # =========================================================================
    move_161 = (
        "Fifty-five minutes after Celeste Bain slipped into the Junkanoo crowd leaving the "
        "tarnished nineteen-twenty-four brass tally warm in unshielded Clara's hand, I step "
        "unhurriedly onto the lantern-lit limestone veranda behind Victor Delacroix's Bay "
        "Street hotel bar beside Clara, Henrik, and Isabel Morales with both hands empty and "
        "zero compulsion across ninety-seven straight beats. Stopping two paces from Delacroix's "
        "rattan table as his rum glass trembles beside Isabel's Charleston federal indictment "
        "sheet, I ask him dryly how long he thinks Hugh Albury pays his hotel bill once Brenton "
        "Hayes finishes naming every Wharf Fourteen wire tomorrow morning."
    )
    beat_161 = {
        "turn_metadata": {
            "beat_id": 161,
            "scene_title": "The Rat on Bay Street",
            "location_id": "loc_nassau_bay_street_hotel_veranda",
            "in_world_timestamp": "2026-12-31T21:10:00Z",
            "in_world_day_label": "Thursday, Dec 31, 2026 | 9:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from 2026-12-31T20:15:00Z (Beat 160) to 2026-12-31T21:10:00Z; grounded on Bay Street hotel terrace on New Year's Eve.",
            "why_cut_here": "Pays off Beat 160's dual-front dilemma immediately: before hitting Vault 1924-C at sunrise, Clara and Damian squeeze indicted Victor Delacroix strictly through human self-preservation to locate Owen Gallagher and Albury's Panamanian vessel slip.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Damian, and Isabel want Owen Gallagher's guarded address and Albury's Panamanian vessel name from cornered Victor Delacroix; Delacroix wants a Charleston federal cooperation credit from Graham Pinckney before Brenton Hayes buries him.",
                    "what_if_they_fail": "Albury sails St. Michaels's charter and Locker 14's artifacts out of Nassau unseen before dawn Saturday while Gallagher remains unreachable.",
                    "why_now": "Thirty-five hours remain before Saturday dawn, and Brenton Hayes's federal proffer leaves Delacroix panicking tonight.",
                },
                "value_charge_flip": "albury_offshore_secrecy: concealed -> cracked_open_by_delacroix_self_preservation",
                "active_opposition_and_clock": "35 hours until Saturday dawn Jan 2 Panamanian departure; 91 hours until Monday Jan 4 stay expiry.",
                "someone_behaves_badly": "Victor Delacroix spits acid Lowcountry contempt at Clara and tries to extort full dismissal of Charleston felony charges in exchange for selling out Owen Gallagher's hotel room.",
            },
            "core_problem": "Delacroix is vervain-shielded, proud, and viciously self-interested; he will never cooperate out of remorse, only if federal prison math terrifies him more than Hugh Albury.",
            "pressure_and_dilemma": "Pinckney refuses to let a traitor off scot-free, yet refusing every scrap of mitigation credit sends Delacroix running straight to warn Hugh Albury.",
            "active_triggers_and_rules_audit": _base_eight_audits({
                "trg_palmetto_charleston_schism_ledger": (
                    "firing",
                    "Brenton Hayes's Charleston federal proffer corners Delacroix into trading St. Michaels's guarded address and Albury's yacht slip strictly to save his own skin.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Zero coerced testimony or vault break-ins; Delacroix trades strictly voluntary written maritime details under live speakerphone terms.",
                ),
            }),
            "who_knows_what": {
                "npc_victor_delacroix": {
                    "knows": [
                        "Brenton Hayes already sat down with South Carolina federal prosecutors, and Hugh Albury stopped returning Delacroix's hotel messages at five PM",
                        "Hugh Albury moved Owen Gallagher into Royal Colonial Annex Room 312 under two Bayshore drivers and chartered the Panamanian courier yacht Estrella del Mar at Prince George Wharf Slip 9 for Saturday 6:00 AM",
                    ],
                    "falsely_believes": [
                        "Handing over Slip 9 and Gallagher's room number might buy him full dismissal of Charleston's heritage theft charges"
                    ],
                    "hides": [
                        "Cold crawling dread realizing Bayshore already considers him spent ballast"
                    ],
                    "must_not_know": [
                        "That Celeste Bain already handed Clara the tarnished 1924-C brass foundry tally token fifty-five minutes ago"
                    ],
                    "nested_tom": [
                        "Delacroix believes Clara thinks Hugh Albury is still shielding him under Bahamian civil stay"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "South Carolina federal prosecutors are building an ironclad Wharf 14 conspiracy file from Brenton Hayes's cooperation",
                        "He will never drop Charleston's criminal charges, yet he can certify Delacroix's timely voluntary assistance onto the federal mitigation docket if it recovers St. Michaels's charter and Wharf 14's ledger",
                    ],
                    "falsely_believes": [
                        "None; Pinckney plays cold Charleston leverage with zero illusion about Delacroix"
                    ],
                    "hides": [
                        "Grim satisfaction hearing Victor beg on a live New Year's Eve line"
                    ],
                    "must_not_know": [
                        "That Albury will move the Vault 1924-C burn up to Friday 8:30 AM"
                    ],
                },
            },
            "cause_and_effect": "Beat 160 (Bain warned of Saturday dawn's Panamanian yacht transfer while Isabel confirmed Brenton Hayes's Charleston federal proffer) -> Because Clara and Isabel squeeze cornered Victor Delacroix on live speakerphone with Graham Pinckney -> Delacroix trades Owen Gallagher's guarded Room 312 address and the Panamanian yacht Estrella del Mar's Slip 9 manifest strictly to secure federal sentencing mitigation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Confess tearfully that he regrets betraying Charleston.",
                    "original_chosen_reaction": "Snarl venomous aristocratic spite, haggle shamelessly for full dismissal, and only fold into handing over Slip 9 and Gallagher's room once Pinckney names his exact twenty-year federal sentencing exposure.",
                    "new_light_reframe": "Keeps Delacroix recognizably slimy, intelligent, and self-interested.",
                    "voice_fingerprint_check": "Acidic Lowcountry maritime-counsel cadence.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Either grant full immunity or hang up in righteous anger.",
                    "original_chosen_reaction": "Flatly refuse dismissal while offering strictly a certified sentencing-mitigation letter contingent on verified recovery, forcing Delacroix to put ink on paper tonight.",
                    "new_light_reframe": "Shows Pinckney's unsentimental civic statecraft.",
                    "voice_fingerprint_check": "Clipped, patrician Charleston trustee voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm amused precision letting human prison math break a vervain-steeped aristocrat cleaner than compulsion ever could.",
                    "whole_life_pressure": "Thirty-five hours left before Saturday dawn while Junkanoo cowbells thunder two streets over.",
                    "sensory_perceptions": {
                        "sight": "Sweat sheen on Delacroix's tan forehead beneath warm patio bulbs and a crumpled dock slip half-hidden beneath his linen cuff.",
                        "hearing": "Graham Pinckney's brisk Charleston baritone over Isabel's speakerphone and distant brass horns.",
                        "touch_and_kinesthetics": "Warm humid salt air against his open hands and Clara's calm poise beside his shoulder.",
                        "smell": "Spiced rum, bitter dried vervain, and blooming hibiscus.",
                        "taste": "Warm tropical brine.",
                    },
                    "triggered_memories": ["Watching Victor Delacroix sneer over Coral Sovereign's rail five nights ago in Charleston fog."],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried poise",
                        "hidden_underlying_emotion": "Quiet satisfaction letting Pinckney and Isabel strip Delacroix's last bluff in daylight",
                    },
                    "needs": ["Get Owen Gallagher's exact room and the Panamanian vessel slip cleanly tonight"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Panicked aristocratic survival fighting brittle pride as Albury stops returning his calls.",
                    "whole_life_pressure": "Frozen Charleston real estate, Brenton Hayes talking to federal prosecutors, and zero exit flights clearing U.S. marshals.",
                    "sensory_perceptions": {
                        "sight": "Isabel's glowing speakerphone displaying Graham Pinckney's direct Charleston line beside Damian's motionless open hands.",
                        "hearing": "Pinckney calmly citing twenty years under Title Eighteen interstate heritage conversion.",
                        "touch_and_kinesthetics": "Chilled condensation sliding down his rum glass onto damp linen.",
                        "smell": "Dark rum, sea salt, and vervain.",
                        "taste": "Bitter lime rind.",
                    },
                    "triggered_memories": ["Hugh Albury's secretary hanging up politely at five PM today."],
                    "emotions": {
                        "surface_emotion": "Venomous aristocratic haggling",
                        "hidden_underlying_emotion": "Cold terror of dying in a South Carolina federal penitentiary",
                    },
                    "needs": ["Buy certified sentencing mitigation before Brenton Hayes takes the whole federal deal"],
                    "intentions": "Demand dismissal first, then settle grudgingly for trading Gallagher's room and Slip 9's manifest copy.",
                    "internal_monologue": "Hugh Albury stopped taking my calls at five o'clock, which means the old bastard already booked me as ballast. Pinckney will not drop the indictment, fine, yet a certified cooperation letter beats twenty years in Williamsburg Federal Prison.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp unsentimental focus refusing to bargain away Charleston's justice while securing both Nassau targets.",
                    "whole_life_pressure": "Tarnished 1924-C brass foundry tally tucked safely inside her pocket with thirty-five hours on the clock.",
                    "sensory_perceptions": {
                        "sight": "Delacroix sliding a folded Prince George Wharf manifest slip from his breast pocket.",
                        "hearing": "Junkanoo drums rolling down Bay Street behind Pinckney's clipped phone voice.",
                        "touch_and_kinesthetics": "Warm coastal air against her unshielded throat and steady resolve.",
                        "smell": "Hibiscus, rum, and salt wind.",
                        "taste": "Warm night air.",
                    },
                    "triggered_memories": ["Listening to Dean Carver fold cleanly on Old Mill Creek Bridge once Grant Whitaker cut his retainer."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsparing calm",
                        "hidden_underlying_emotion": "Fierce focus seeing Hugh Albury's exact two pressure points open up before midnight",
                    },
                    "needs": ["Reach Owen Gallagher tonight before Albury moves him again and lock the Panamanian vessel identity"],
                    "intentions": "Extract Gallagher's exact hotel room and the yacht's slip number without granting Delacroix false amnesty.",
                    "internal_monologue": "Hugh Albury always cuts loose the men who already handed over their keys. Take Slip Nine and Room Three-Twelve cleanly, leave Pinckney's felony warrant intact, and move before midnight.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought investigative sharpness recording every verified slip number on bureau hardware.",
                    "whole_life_pressure": "Balancing live Charleston federal docket feeds with her Nassau Tribune maritime desk.",
                    "sensory_perceptions": {
                        "sight": "Panamanian vessel registration ink sharp under yellow patio bulbs.",
                        "hearing": "Pinckney refusing dismissal in four cold syllables.",
                        "touch_and_kinesthetics": "Phone warming in her palm as she photographs Delacroix's dock slip.",
                        "smell": "Salt air and night jasmine.",
                        "taste": "Dry coastal breeze.",
                    },
                    "triggered_memories": ["Recording Hannah Greer's retreat in Season 2."],
                    "emotions": {
                        "surface_emotion": "Razor bureau command",
                        "hidden_underlying_emotion": "Crisp satisfaction watching Delacroix's $14M vanity evaporate",
                    },
                    "needs": ["Verify Estrella del Mar's Panamanian ownership and port clearance logs immediately"],
                    "intentions": "Pin Delacroix's voluntary disclosure cleanly onto Pinckney's line and photograph the slip.",
                    "internal_monologue": "Estrella del Mar, Slip Nine, Prince George Wharf, Panamanian flag. My Nassau Tribune port desk will have her captain's clearance form pulled before breakfast.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU BAY STREET HOTEL VERANDA - NIGHT\n\n"
                "Lantern light flickers across rattan tables as distant Junkanoo drums throb down Bay Street. VICTOR DELACROIX stares venomous over his rum glass at Damian, unshielded CLARA, HENRIK, and ISABEL, who sets her glowing phone on speaker beside the Charleston indictment sheet.\n\n"
                "VICTOR DELACROIX\n"
                "Spare me your mountain smugness, Mr. Halvorsen. Yes, Hugh Albury stopped returning my calls at five o'clock, and yes, Brenton Hayes has the spine of wet newsprint. Tell Graham Pinckney on that little telephone that if Charleston drops its felony heritage indictment outright tonight, I hand you both where Bayshore hid Owen Gallagher AND the exact slip number of Albury's Saturday dawn yacht.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Not in this lifetime, Victor. You sold Wharf Fourteen's iron vault behind your own neighbors' backs for fourteen million dollars. Nobody drops your indictment. Give Miss Reid verifiable locations that recover St. Michaels's charter and Charleston's ledger before Saturday dawn, and my solicitor enters one truthful mitigation letter beside your federal sentencing file. Refuse, and you beat Brenton Hayes to nowhere.\n\n"
                "Delacroix's polished sneer cracks into raw, bitter calculation as he pulls a folded blue wharf clearance slip from his linen pocket and drops it flat beside Clara's hand. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_victor_delacroix",
                    75,
                    {
                        "location": "nassau_bay_street_hotel_veranda",
                        "emotional": "cold_indicted_panic -> bitter_self_preserving_informant",
                        "knowledge_gained": "albury_cut_him_loose_traded_gallagher_room_and_estrella_del_mar_slip_for_sentencing_mitigation",
                    },
                    "Abandoned by Hugh Albury and cornered by Brenton Hayes's Charleston federal proffer, Victor Delacroix trades Gallagher's guarded address and Albury's Panamanian vessel slip for sentencing mitigation",
                )
                + "\n\n"
                "VICTOR DELACROIX\n"
                "Fine, Graham, put your righteous mitigation letter on federal letterhead. Bayshore moved Owen Gallagher three hours ago to Royal Colonial Annex, Room Three-Twelve, with two drivers watching the lobby stairs while Junkanoo crowds fill the street. And Albury's Panamanian courier yacht is Estrella del Mar, berthed at Prince George Wharf Slip Nine, clearing Nassau bar Saturday at six AM sharp.\n\n"
                "ISABEL photographs the blue dock slip briskly without touching Delacroix's wrist. "
                + sc(
                    "W",
                    "object",
                    "obj_estrella_del_mar_slip_manifest",
                    50,
                    {
                        "ownership_possession": "npc_isabel",
                        "spatial_location": "nassau_bay_street_hotel_veranda",
                        "physical_condition": "verified_prince_george_wharf_slip_9_panamanian_departure_copy",
                    },
                    "Isabel captures Estrella del Mar's Slip 9 departure manifest copy cleanly from Delacroix",
                )
                + "\n\n"
                "ISABEL\n"
                "Estrella del Mar, Slip Nine, Panamanian flag. Sign your initials on the margin, Victor, because my Nassau Tribune desk is pulling her harbor-clearance filings tonight.\n\n"
                "HENRIK\n"
                "Wait until midnight passes, Victor, and stay inside Nassau's bail line; running past the airport voids Graham's mitigation note.\n\n"
                "CLARA tucks her copy neatly beside the tarnished 1924 brass tally, steady and clear.\n\n"
                "CLARA\n"
                "Royal Colonial Annex, Room Three-Twelve, before midnight strikes. Let us fetch Eleanor Marsh and put Margaret Fenwick live on the phone before Hugh Albury shifts Owen Gallagher onto that boat."
            )
        },
        "player_handoff": {
            "active_dilemma": "Cornered by Brenton Hayes's Charleston proffer, Victor Delacroix traded both targets for federal sentencing mitigation: Owen Gallagher is boxed inside Royal Colonial Annex Room 312 under two Bayshore drivers, and Albury's Panamanian courier yacht Estrella del Mar sits at Prince George Wharf Slip 9 for Saturday 6:00 AM.",
            "prompt": "Advance to 11:05 PM New Year's Eve at Royal Colonial Annex Room 312 with Clara, Henrik, and Eleanor Marsh to confront bitter, trapped Owen Gallagher without compulsion while Margaret Fenwick and Lydia Brennan stand live on the Maryland line.",
        },
    }

    # =========================================================================
    # BEAT 162: Fifty-Five Minutes to Midnight (Thursday, Dec 31, 2026 | 11:05 PM)
    # =========================================================================
    move_162 = (
        "One hour and fifty-five minutes later at eleven-oh-five New Year's Eve night, after "
        "slipping cleanly up the service veranda stairs of Nassau's Royal Colonial Annex while "
        "Junkanoo brass bands pack the lobby street below, I stand quietly beside Henrik in "
        "the shadowed coral corridor outside Room Three-Twelve with open hands and zero "
        "compulsion. Stepping back calmly so unshielded Clara and Eleanor Marsh knock directly "
        "on Owen Gallagher's half-latched mahogany door, I wait steadily as St. Michaels's "
        "trapped custodian yanks the shutters inward wearing crumpled linen and raw defensive pride."
    )
    beat_162 = {
        "turn_metadata": {
            "beat_id": 162,
            "scene_title": "Fifty-Five Minutes to Midnight",
            "location_id": "loc_royal_colonial_annex_room_312",
            "in_world_timestamp": "2026-12-31T23:05:00Z",
            "in_world_day_label": "Thursday, Dec 31, 2026 | 11:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h55m from 2026-12-31T21:10:00Z to 2026-12-31T23:05:00Z; grounded at Royal Colonial Annex Room 312 fifty-five minutes before New Year's Day 2027.",
            "why_cut_here": "Pays off Owen Gallagher's bitter human guilt without cheap sudden conversion: he snaps angrily at Marsh and Clara over Maryland ignoring St. Michaels's $6.4M seawall debt for a decade, until Fenwick and Brennan put hard public Maryland bond refinancing on the table.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Eleanor Marsh, and Margaret Fenwick want Owen Gallagher to step out tonight and swear an uncoerced recantation voiding Albury's cross-collateral trap; Gallagher wants proof St. Michaels's seawall will not collapse on New Year's Day if he defies Bayshore.",
                    "what_if_they_fail": "Albury's 120-hour cross-collateral stay keeps Locker 14 frozen past Monday Jan 4 and holds St. Michaels's original charter seal hostage aboard Estrella del Mar.",
                    "why_now": "Fifty-five minutes remain before New Year's Day default triggers on St. Michaels's 1998 seawall bonds.",
                },
                "value_charge_flip": "gallagher_allegiance: coerced_hostage -> choosing_uncoerced_recantation",
                "active_opposition_and_clock": "Two Bayshore drivers downstairs; 55 minutes to midnight New Year's Day bond trigger; 31 hours to Saturday dawn.",
                "someone_behaves_badly": "Owen Gallagher lashes out harshly at Eleanor Marsh and Clara, accusing Baltimore of lecturing small Maryland towns from brick offices while St. Michaels nearly went bankrupt alone.",
            },
            "core_problem": "Gallagher did not sell out for personal luxury like Delacroix; he signed out of cornered civic panic, and righteous lectures only make him dig in deeper.",
            "pressure_and_dilemma": "Walking down the service stairs tonight risks immediate Bayshore retaliation against St. Michaels's bonds unless Fenwick's Maryland refinancing package is real, enforceable daylight money.",
            "active_triggers_and_rules_audit": _base_eight_audits({
                "trg_bay_street_bloodline_counter_bond": (
                    "firing",
                    "Activates the trigger's explicit Maryland recantation exception: St. Michaels's board can void Gallagher's attornment unilaterally upon his uncoerced sworn deposition.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Zero compulsion or coercion against Gallagher; he must choose recantation freely in plain sight of witnesses.",
                ),
            }),
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": [
                        "Bayshore holds $6.4M of St. Michaels's defaulted 1998 seawall bonds and threatened New Year's Day acceleration",
                        "Margaret Fenwick and St. Michaels's Maryland local board just voted to refinance the entire $6.4M note through Maryland's Chesapeake Municipal Preservation Pool contingent strictly on his sworn recantation tonight",
                    ],
                    "falsely_believes": [
                        "That Albury is waiting until Saturday dawn to burn the 1924 foundry records -- until he connects the courier work-order he saw on Dec 30"
                    ],
                    "hides": [
                        "Scalding shame realizing he let Albury scare him into handing over his town's 1864 seal, plus a deadly memory of the Friday morning furnace order he glimpsed on Albury's desk"
                    ],
                    "must_not_know": [
                        "That Damian Halvorsen has supernatural abilities beyond what coastal custodians whisper"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Gallagher's accusation about Baltimore overlooking smaller harbors' municipal debt carries real sting and truth",
                        "Owning Baltimore's neglect candidly is the only honest way to bring St. Michaels back without coercion",
                    ],
                    "falsely_believes": [
                        "Vault 1924-C's purge is still thirty-one hours away at Saturday dawn"
                    ],
                    "hides": [
                        "Quiet institutional humbling listening to Gallagher name Baltimore's blind spot"
                    ],
                    "must_not_know": [
                        "That Albury moved the Vault 1924-C incinerator order up to Friday 8:30 AM"
                    ],
                },
            },
            "cause_and_effect": "Beat 161 (Delacroix traded Gallagher's Room 312 location for sentencing mitigation) -> Because Clara refuses to lecture Gallagher and Eleanor Marsh owns Baltimore's neglect while Fenwick and Brennan confirm St. Michaels's $6.4M Maryland refinancing pool -> Gallagher agrees freely to walk down the back stairs tonight and sign his sworn Admiralty recantation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Immediately collapse weeping and beg forgiveness.",
                    "original_chosen_reaction": "Fire back sharp Maryland resentment at Eleanor Marsh's northern complacency first, demand concrete bond numbers from Margaret Fenwick, and only step out once his town's seawall math is genuinely protected.",
                    "new_light_reframe": "Turns Gallagher into a flawed, proud small-town steward rather than a cardboard coward.",
                    "voice_fingerprint_check": "Gravelly, defensive Eastern Shore maritime custodian voice.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Deliver a frosty bureaucratic reprimand.",
                    "original_chosen_reaction": "Take Gallagher's rebuke square on the chin without defensiveness and pledge rotating coastal oversight directly on speakerphone.",
                    "new_light_reframe": "Continues Marsh's Season 3 growth away from rigid centralism.",
                    "voice_fingerprint_check": "Measured, unadorned Baltimore registrar precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet tactical vigilance listening for Bayshore's two drivers downstairs while letting human solidarity carry the room.",
                    "whole_life_pressure": "Fifty-five minutes to midnight with Junkanoo whistles rising off Bay Street.",
                    "sensory_perceptions": {
                        "sight": "Gallagher gripping the louvered door jamb white-knuckled? No, gripping the varnished pine frame stiffly while sweat dots his collar.",
                        "hearing": "Margaret Fenwick's crisp Annapolis voice over Marsh's speakerphone and two muffled engines idling out front.",
                        "touch_and_kinesthetics": "Cool coral plaster against his palm and Henrik's calm presence by the stairwell.",
                        "smell": "Stale ceiling-fan dust, warm cedar, and bitter vervain.",
                        "taste": "Humid tropical air.",
                    },
                    "triggered_memories": ["Watching Mayor Genevieve Odom wrestle with Bramwell's waterworks payroll in Season 1 Beat 48."],
                    "emotions": {
                        "surface_emotion": "Still, watchful restraint",
                        "hidden_underlying_emotion": "Dry respect hearing Clara talk to Gallagher without a shred of condescension",
                    },
                    "needs": ["Get Gallagher cleanly down the service stairs to a Bahamian notary before Bayshore's drivers look upstairs"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Bruised Eastern Shore dignity colliding with raw relief hearing his town's seawall is actually saved.",
                    "whole_life_pressure": "Fifty-five minutes before New Year's Day triggers default clauses on St. Michaels's municipal seawall.",
                    "sensory_perceptions": {
                        "sight": "Clara's calm unshielded face beside Eleanor Marsh's glowing phone screen showing Maryland Treasury docket numbers.",
                        "hearing": "Margaret Fenwick reading St. Michaels's board vote aloud line by line.",
                        "touch_and_kinesthetics": "Damp rumpled linen clinging to his shoulders.",
                        "smell": "Ceiling-fan warmth and sea wind.",
                        "taste": "Bitter cold coffee.",
                    },
                    "triggered_memories": ["Signing Hugh Albury's attornment yesterday with his hand shaking while a clerk slid a furnace slip across the far desk."],
                    "emotions": {
                        "surface_emotion": "Defensive Maryland resentment",
                        "hidden_underlying_emotion": "Fierce, humbled determination to undo the worst mistake of his career tonight",
                    },
                    "needs": ["Verify St. Michaels's $6.4M refinancing and sign his recantation before Albury moves"],
                    "intentions": "Snap back at Marsh's oversight first, verify Fenwick's bond pool, then grab his jacket and head straight to a notary.",
                    "internal_monologue": "Ten years I wrote Baltimore warning our seawall notes were bleeding out, and nobody opened a file until Hugh Albury waved six point four million in my face. If Margaret really got Annapolis's preservation pool signed tonight, then I walk down those back stairs and swear every rotten word Albury made me sign.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep empathy grounded in living through Catherine Caldwell's Season 1 municipal waterworks hostage play.",
                    "whole_life_pressure": "Watching the hallway clock tick toward midnight while keeping Gallagher's pride intact.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's shoulders easing once Fenwick reads the Maryland pool bond serial.",
                        "hearing": "Distant fireworks popping early over Nassau harbor.",
                        "touch_and_kinesthetics": "Warm trade wind blowing straight down the back coral gallery.",
                        "smell": "Salt air and damp wood louvers.",
                        "taste": "Warm coastal air.",
                    },
                    "triggered_memories": ["Standing in Bramwell's Founders' Archive while Mayor Odom begged her to save town payroll in Beat 48."],
                    "emotions": {
                        "surface_emotion": "Direct, unpatronizing parity",
                        "hidden_underlying_emotion": "Sharp urgency knowing one signed recantation tonight snaps half of Albury's Beat 156 trap in two",
                    },
                    "needs": ["Get Gallagher out cleanly to a Bahamian notary before midnight strikes"],
                    "intentions": "Acknowledge the real debt squeeze openly, let Fenwick close the bond math, and escort Gallagher down the rear stair.",
                    "internal_monologue": "Catherine Caldwell tried the exact same municipal hostage play on Bramwell's waterworks in November. Nobody rescues a cornered steward by lecturing him; show him real Maryland money and let him walk out on his own two feet.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Rare candid accountability outweighing thirty years of Baltimore institutional reflex.",
                    "whole_life_pressure": "Holding all seven charters together before Monday's four o'clock stay kills Locker 14.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's stunned blink when she owns Baltimore's blind spot straight to his face.",
                        "hearing": "Lydia Brennan confirming Savannah's co-guarantee on the Maryland pool.",
                        "touch_and_kinesthetics": "Cool brass phone casing steady in her palm.",
                        "smell": "Old mahogany and coastal salt.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": ["Clara and Vivienne checking her panic on the quay yesterday dusk."],
                    "emotions": {
                        "surface_emotion": "Unvarnished institutional candor",
                        "hidden_underlying_emotion": "Quiet relief seeing St. Michaels come home voluntarily",
                    },
                    "needs": ["Move Gallagher safely to Notary Arthur Deveaux before Bayshore's downstairs drivers check the room"],
                    "intentions": "Own Baltimore's failure cleanly and lead Gallagher out the service gallery.",
                    "internal_monologue": "He is right; Baltimore audited bloodlines and missed a six-million-dollar seawall rot right under our nose. Own it clean, Eleanor, and bring St. Michaels home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ROYAL COLONIAL ANNEX CORRIDOR - NIGHT\n\n"
                "Distant Junkanoo horns pulse below the coral service gallery. OWEN GALLAGHER yanks Room Three-Twelve's louvered door half-open in rumpled linen, glaring defensive at ELEANOR MARSH and unshielded CLARA while Damian and HENRIK hold quiet clearance beside the dark stair.\n\n"
                "OWEN GALLAGHER\n"
                "Lower your voice, Eleanor! Two Bayshore drivers are drinking coffee twelve yards below this balcony. And spare me a sermon about Chesapeake honor from Baltimore's clean brick office! For eight winters I sent your Registry notices warning St. Michaels's nineteen-ninety-eight seawall bonds were bleeding dry, and nobody answered until Hugh Albury laid six point four million dollars across my table and threatened New Year's Day foreclosure!\n\n"
                "ELEANOR MARSH absorbs the hit squarely without flinching, holding her lit phone up between them.\n\n"
                "ELEANOR MARSH\n"
                "You are dead right, Owen. Baltimore watched nineteenth-century vaults and missed a twenty-first-century debt trap rotting under our nose, and I own that failure completely. Listen to Annapolis right now.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Owen Gallagher, stop feeling sorry for yourself and listen. Three hours ago St. Michaels's local trustees voted seven to zero to repudiate your coerced attornment, and Maryland's Chesapeake Municipal Preservation Pool just cleared an emergency six-point-four-million-dollar bridge refinancing note taking Bayshore off your town's seawall by Tuesday morning, co-guaranteed by Savannah and Annapolis.\n\n"
                "LYDIA BRENNAN (V.O.)\n"
                "Verified ink on Maryland state letterhead, Owen. Zero favors owed, zero offshore veto, strictly contingent on one thing: you walk out of that room tonight wholly unforced and sign a sworn Admiralty Recantation naming Hugh Albury's bond coercion before a Bahamian notary.\n\n"
                "CLARA\n"
                "Richmond tried the exact same municipal water-bond hostage play on Bramwell Crossing two months ago, Mr. Gallagher. We beat them in daylight because two thousand neighbors refused to sign away their future in panic. Come down the service stairs with us right now while the street parade keeps Albury's drivers busy.\n\n"
                "Gallagher stares two taut seconds at the lit Maryland docket code on Marsh's screen, then grabs his linen jacket off the chair back with sudden, hardened resolve. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_owen_gallagher",
                    75,
                    {
                        "location": "royal_colonial_annex_room_312",
                        "emotional": "shaken_suspicion -> humbled_defiant_resolve",
                        "knowledge_gained": "maryland_preservation_pool_refinanced_st_michaels_6_4m_seawall_bonds_upon_sworn_recantation",
                    },
                    "Backed by St. Michaels's trustees and Maryland's $6.4M bridge refinancing pool, Owen Gallagher voluntarily chooses to recant Hugh Albury's coerced attornment",
                )
                + "\n\n"
                "OWEN GALLAGHER\n"
                "Give me ten seconds for my shoes, Miss Reid, and take me straight to a Bahamian notary. Because there is something else I saw on Hugh Albury's desk yesterday afternoon when he forced my pen, and you are not going to like the timestamp on it."
            )
        },
        "player_handoff": {
            "active_dilemma": "Owen Gallagher voluntarily chose St. Michaels's Maryland refinancing pool and is slipping out the service stairs to sign his sworn Admiralty Recantation, warning Clara he spotted an alarming timestamp on Hugh Albury's desk yesterday.",
            "prompt": "Advance sixty-seven minutes across New Year's midnight to 12:12 AM Friday, January 1, 2027 inside retired Bahamian Notary Arthur Deveaux's vestry office, keeping zero compulsion beside an unshielded Bahamian notary as Gallagher signs and drops his timestamp bombshell.",
        },
    }

    # =========================================================================
    # BEAT 163: First Ink of Twenty-Twenty-Seven (Friday, Jan 1, 2027 | 12:12 AM)
    # =========================================================================
    move_163 = (
        "Sixty-seven minutes later at twelve-twelve New Year's Day morning as harbor fireworks "
        "echo faintly beyond shuttered Parliament Street lanes, I stand three paces back "
        "inside retired Bahamian Notary Arthur Deveaux's lamplit vestry office with both hands "
        "folded empty behind my back and my eyes lowered cleanly from the unshielded sixty-four-"
        "year-old notary, holding ninety-nine straight beats without a single compelled mind. "
        "Watching Owen Gallagher press crisp black ink onto his sworn St. Michaels Admiralty "
        "Recantation beside unshielded Clara, Eleanor Marsh, and Vivienne Hargrave, I wait "
        "quietly as Gallagher drops the exact Bay Street furnace timestamp he saw on Hugh "
        "Albury's blotter."
    )
    beat_163 = {
        "turn_metadata": {
            "beat_id": 163,
            "scene_title": "First Ink of Twenty-Twenty-Seven",
            "location_id": "loc_deveaux_notary_office_nassau",
            "in_world_timestamp": "2027-01-01T00:12:00Z",
            "in_world_day_label": "Friday, Jan 1, 2027 | 12:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 7 minutes",
            "calendar_check": "Advances monotonically +1h07m across midnight from Thursday 2026-12-31T23:05:00Z into Friday New Year's Day 2027-01-01T00:12:00Z.",
            "why_cut_here": "Locks in Gallagher's uncoerced sworn recantation (shattering half of Albury's Beat 156 cross-collateral trap) while immediately compressing the 36-hour clock into an 8-hour dawn sprint: Albury moved Vault 1924-C's incineration up to 8:30 AM New Year's Day morning while Commonwealth courts sit closed!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Marsh want Notary Arthur Deveaux's clean Commonwealth seal on Gallagher's recantation; Gallagher wants to warn them that Hugh Albury moved the foundry furnace purge twenty-one hours earlier.",
                    "what_if_they_fail": "By 8:30 AM New Year's Day, Bay Street Marine Foundry's 1924 casting ledger and Die Number Six become ash before Monday's courtroom ever sees them.",
                    "why_now": "Only eight hours and eighteen minutes remain until 8:30 AM Friday morning, and Commonwealth courts are closed for New Year's Day.",
                },
                "value_charge_flip": "time_margin: 30_hours_left -> compressed_to_8_hours_before_furnace_ignition",
                "active_opposition_and_clock": "8 hours 18 minutes until 8:30 AM New Year's Day incinerator order at Bay Street Marine Foundry Vault 1924-C.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Winning Owen Gallagher's sworn recantation voids St. Michaels's attornment, yet Albury anticipated trouble and moved Vault 1924-C's incineration up to Friday morning while courts are shut.",
            "pressure_and_dilemma": "Breaking into Bay Street Marine Foundry illegally before 8:30 AM voids Justice Rolle's Safe-Conduct Order (`trg_nassau_admiralty_escrow_injunction`) instantly; waiting for Monday means the 1924 forgery proof burns to ash.",
            "active_triggers_and_rules_audit": _base_eight_audits({
                "trg_bay_street_bloodline_counter_bond": (
                    "firing",
                    "Gallagher's uncoerced notarized recantation satisfies the Maryland repudiation exception, stripping Albury's St. Michaels cross-collateral claim once presented to Justice Rolle.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Unshielded Notary Arthur Deveaux certifies the deposition completely uncompelled; entering Vault 1924-C at dawn MUST use Bain's brass audit tally and Nadia Bethel's municipal tax authority lawfully so safe-conduct holds.",
                ),
            }),
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": [
                        "He just swore freely before Bahamian Notary Arthur Deveaux that Bayshore coerced St. Michaels's attornment under $6.4M bond acceleration threats",
                        "Yesterday afternoon on Hugh Albury's desk he saw a stamped Bay Street Marine Foundry work order scheduling 'Vault 1924-C archival boiler purge' for Friday, January 1 at 8:30 AM sharp",
                    ],
                    "falsely_believes": [
                        "None; he is fully candid now"
                    ],
                    "hides": [
                        "Deep quiet relief finally standing on honest ground again"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_arthur_deveaux": {
                    "knows": [
                        "Mr. Owen Gallagher appeared sober, uncoerced, and voluntarily swore his Admiralty Recantation at 12:12 AM January 1, 2027",
                        "The quiet dark-haired Virginia gentleman kept three paces back with empty hands and never once spoke out of turn",
                    ],
                    "falsely_believes": [
                        "This is strictly a high-stakes transatlantic maritime heritage dispute"
                    ],
                    "hides": [
                        "Old-school Bahamian satisfaction witnessing an honest midnight affidavit"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen or vervain"
                    ],
                },
            },
            "cause_and_effect": "Beat 162 (Gallagher walked out of Room 312 voluntarily) -> Because Gallagher executes his sworn Admiralty Recantation cleanly before unshielded Notary Arthur Deveaux AND exposes Albury's moved-up Friday 8:30 AM furnace order -> Clara must mobilize Nadia Bethel, Julian Brooks, and Bain's 1924-C brass tally for a lawful 7:55 AM municipal foundry audit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Vague hand-waving that Albury looked suspicious.",
                    "original_chosen_reaction": "Recall the exact blue-carbon boiler purge time '08:30 Jan 1, Vault 1924-C' he read upside down on Albury's blotter while pretending to adjust his reading glasses.",
                    "new_light_reframe": "Makes Gallagher's sharp custodian habit pay off directly.",
                    "voice_fingerprint_check": "Exact, penitent yet steady Eastern Shore custodian voice.",
                },
                {
                    "character_id": "npc_arthur_deveaux",
                    "obvious_cliche_reaction": "Act startled or intimidated by midnight visitors.",
                    "original_chosen_reaction": "Verify Gallagher's free will with dry Commonwealth thoroughness, emboss his brass seal with a crisp thump, and joke mildly about New Year's champagne.",
                    "new_light_reframe": "Grounds Nassau as a living, dignified civic world.",
                    "voice_fingerprint_check": "Warm, dignified retired Bahamian solicitor cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unbroken restraint keeping his gaze cleanly off unshielded Notary Deveaux while his strategic mind leaps straight to Friday 7:55 AM.",
                    "whole_life_pressure": "Eight hours and eighteen minutes until Albury's foundry furnace fires on New Year's morning.",
                    "sensory_perceptions": {
                        "sight": "Notary Deveaux's brass embosser stamping crisp raised ridges onto Gallagher's sworn recantation.",
                        "hearing": "New Year's fireworks cracking bright over Nassau Harbor beyond closed wooden louvers.",
                        "touch_and_kinesthetics": "Warm polished cedar rail steady under his motionless fingers.",
                        "smell": "Old legal linen, sealing ink, and faint firework sulfur on sea wind.",
                        "taste": "Warm tropical night air.",
                    },
                    "triggered_memories": ["Standing equally motionless beside Clerk Walter Hollis in Bramwell Courthouse while ink defeated a syndicate."],
                    "emotions": {
                        "surface_emotion": "Razor-still alertness",
                        "hidden_underlying_emotion": "Grim admiration for Albury's ruthless timing moving the purge up twenty-one hours",
                    },
                    "needs": ["Enter Vault 1924-C strictly under lawful municipal audit credentials before 8:30 AM so Justice Rolle's safe-conduct holds"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_arthur_deveaux",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of Bahamian legal rigor ensuring zero coercion touches his seal.",
                    "whole_life_pressure": "His wife waiting with New Year's black-eyed peas and guava duff upstairs.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's steady hand signing clear ink across both duplicate folios.",
                        "hearing": "Harbor horns welcoming January first, twenty-twenty-seven.",
                        "touch_and_kinesthetics": "Heavy cast-iron notary press clicking cleanly beneath his palm.",
                        "smell": "Fresh ink and cedar drawers.",
                        "taste": "Dry midnight tea.",
                    },
                    "triggered_memories": ["Certifying harbor salvage oaths during the 1992 hurricane."],
                    "emotions": {
                        "surface_emotion": "Crisp Commonwealth gravity",
                        "hidden_underlying_emotion": "Quiet approval seeing Eleanor Marsh and Clara respect every line of Bahamian procedure",
                    },
                    "needs": ["Complete his duplicate notary log cleanly and return upstairs to his family"],
                    "intentions": "Deliver two sealed originals of Gallagher's sworn recantation to Marsh and Clara.",
                    "internal_monologue": "Clear eyes, steady signature, zero pressure from anyone in this room, and that quiet fellow by the bookshelf never so much as interrupted. My seal stands solid in Malcolm Rolle's courtroom.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Urgent desire to repay St. Michaels's rescue with concrete, actionable intelligence.",
                    "whole_life_pressure": "Needs safe harbor housing tonight away from Albury's hotel drivers.",
                    "sensory_perceptions": {
                        "sight": "Clara's eyes sharpening instantly at his mention of an 8:30 AM Friday work order.",
                        "hearing": "Distant harbor sirens and fireworks celebrating the New Year.",
                        "touch_and_kinesthetics": "Ink-stained forefinger finally steady.",
                        "smell": "Old cedar and fresh carbon paper.",
                        "taste": "Dry relief.",
                    },
                    "triggered_memories": ["Reading Hugh Albury's upside-down blue furnace slip while adjusting his spectacles yesterday."],
                    "emotions": {
                        "surface_emotion": "Urgent, steady candor",
                        "hidden_underlying_emotion": "Honest gratitude for being met as a human steward instead of a pawn",
                    },
                    "needs": ["Warn them before Albury burns the 1924 casting ledger at 8:30 AM"],
                    "intentions": "Deliver the exact Friday 8:30 AM boiler-purge timestamp clearly.",
                    "internal_monologue": "Bain told them Saturday dawn, which means Hugh Albury even lied to his own senior counsel. Eight-thirty sharp tomorrow morning while the courts are locked for New Year's Day.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Lightning archival synthesis linking Bain's brass tally, Nadia Bethel's municipal tax roll, and Justice Rolle's safe-conduct rule.",
                    "whole_life_pressure": "Eight hours until 8:30 AM with zero sleep and a lethal legal trap if they break into Bay Street without municipal cover.",
                    "sensory_perceptions": {
                        "sight": "Fresh raised notary seal shining under the green banker's lamp.",
                        "hearing": "Vivienne already dialing Julian Brooks and Nadia Bethel's private line.",
                        "touch_and_kinesthetics": "Tarnished 1924-C brass tally heavy inside her coat pocket.",
                        "smell": "Ink, cedar, and warm New Year's air.",
                        "taste": "Clean resolve.",
                    },
                    "triggered_memories": ["Using Clerk Hollis's County Asset Tag 409 to stay 100% lawful when Hannah Greer tried to shut out private lab gear in Beat 113."],
                    "emotions": {
                        "surface_emotion": "Crisp, electrified focus",
                        "hidden_underlying_emotion": "Fierce pride watching Damian keep ninety-nine straight beats completely clean",
                    },
                    "needs": ["Assemble Nadia Bethel, Julian Brooks, and a court duty witness for a lawful 7:55 AM municipal inspection of Vault 1924-C"],
                    "intentions": "Thank Notary Deveaux, lock Gallagher's affidavit inside Marsh's folio, and set the 7:55 AM foundry plan.",
                    "internal_monologue": "Albury moved the fire twenty-one hours early and did not even tell Celeste Bain. We cannot break a padlock without voiding Justice Rolle's safe-conduct, which means Nadia Bethel's municipal tax roll and Bain's tarnished brass tally walk straight through that front gate at seven-fifty-five sharp.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NOTARY ARTHUR DEVEAUX'S VESTRY OFFICE - NIGHT\n\n"
                "New Year's fireworks pop distantly beyond wooden shutters. Wholly unshielded NOTARY ARTHUR DEVEAUX, sixty-four, presses his heavy brass embosser firmly onto OWEN GALLAGHER's fresh ink signature beside unshielded CLARA, ELEANOR MARSH, and VIVIENNE HARGRAVE while Damian keeps three silent paces back with empty hands.\n\n"
                "NOTARY ARTHUR DEVEAUX\n"
                "Happy New Year, ladies and gentlemen. Twelve-twelve AM, January first, twenty-twenty-seven. Mr. Owen Gallagher swore freely, clear-headed, and wholly uncoerced that his December thirtieth St. Michaels Admiralty Attornment was procured under duress of municipal seawall bond foreclosure. Two raised-seal originals for Justice Malcolm Rolle's bench, Registrar Marsh.\n\n"
                "ELEANOR MARSH slips the embossed recantation straight into her waterproof docket sleeve. "
                + sc(
                    "W",
                    "object",
                    "obj_gallagher_sworn_recantation",
                    75,
                    {
                        "ownership_possession": "npc_eleanor_marsh",
                        "spatial_location": "deveaux_notary_office_nassau",
                        "physical_condition": "notarized_uncoerced_st_michaels_admiralty_recantation_signed_jan_1_2027",
                    },
                    "Owen Gallagher executes an uncoerced notarized Admiralty Recantation voiding St. Michaels's coerced cross-collateral attornment",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Thank you, Mr. Deveaux; St. Michaels comes home cleanly on its own feet. You are safe inside our courtyard annex tonight, Owen.\n\n"
                "OWEN GALLAGHER sets his pen down carefully, meeting Clara's gaze with sudden urgent sharpness.\n\n"
                "OWEN GALLAGHER\n"
                "Wait before anyone sleeps, Miss Reid. You told me Bayshore planned to clear Vault Nineteen-Twenty-Four-C before Saturday dawn. Yesterday afternoon while Hugh Albury waited for my ink, I adjusted my spectacles and read a blue-carbon foundry boiler slip upside down on his blotter: 'Bay Street Marine Foundry, Vault Nineteen-Twenty-Four-C archival incineration, Friday January first, eight-thirty AM sharp.' He moved the burn up twenty-one hours while the courts sit closed for New Year's Day!\n\n"
                "VIVIENNE HARGRAVE\n"
                "Eight-thirty this morning! And if we kick down a Bay Street padlock after dark without lawful municipal authority, Justice Rolle's Safe-Conduct Order forfeits our entire court standing instantly!\n\n"
                "CLARA lifts Celeste Bain's tarnished 1924-C brass audit tally into the green desk lamplight, utterly composed.\n\n"
                "CLARA\n"
                "Then nobody kicks down a padlock, Vivienne. County Asset Tag four-oh-nine taught us how to beat a holiday trap strictly by the book. Call Deputy Archivist Nadia Bethel and Julian Brooks right now: Nadia's Bahamian Municipal Tax Roll Docket Nineteen-Twenty-Four-C PLUS Bain's tarnished audit tally authorize lawful morning municipal inspection at seven-fifty-five sharp. And Isabel, text Celeste Bain one line: Hugh Albury lied to her about Saturday dawn, and her bar license burns at eight-thirty unless she brings Justice Rolle's on-call Duty Clerk to that gate."
            )
        },
        "player_handoff": {
            "active_dilemma": "Owen Gallagher's uncoerced recantation is sealed in ink (99 straight zero-compulsion beats!), yet Gallagher revealed Hugh Albury moved Vault 1924-C's incineration up 21 hours to 8:30 AM New Year's Day morning while Commonwealth courts are closed.",
            "prompt": "Advance seven hours and forty-three minutes to 7:55 AM Friday, January 1, 2027 at Bay Street Marine Foundry's brick gate with Nadia Bethel, Julian Brooks, Clara, Henrik, and Vivienne, passing your 100th straight zero-compulsion beat beside an unshielded Bahamian night watchman as Gavin Pratt tries to block the gate.",
        },
    }

    # =========================================================================
    # BEAT 164: The Brick Yard Behind Bay Street (Friday, Jan 1, 2027 | 7:55 AM)
    # =========================================================================
    move_164 = (
        "Seven hours and forty-three minutes later at seven-fifty-five crisp New Year's Day "
        "morning outside the salt-stained coral-brick yard of Bay Street Marine Foundry, "
        "thirty-five minutes before Hugh Albury's boiler purge, I stop cleanly two feet from "
        "unshielded night watchman Leonard Mackey with both hands resting open at my sides and "
        "my gaze lowered politely toward his brass gate key, passing one hundred consecutive "
        "beats without compelling a single mind. Letting unshielded Clara, Deputy Archivist "
        "Nadia Bethel, Julian Brooks, Vivienne Hargrave, and Henrik present their stamped "
        "Commonwealth tax docket and tarnished nineteen-twenty-four brass tally strictly in "
        "daylight, I stay rock-still as Bayshore solicitor Gavin Pratt strides out of the "
        "smoking furnace shed behind two heavy laborers."
    )
    beat_164 = {
        "turn_metadata": {
            "beat_id": 164,
            "scene_title": "The Brick Yard Behind Bay Street",
            "location_id": "loc_bay_street_marine_foundry_yard",
            "in_world_timestamp": "2027-01-01T07:55:00Z",
            "in_world_day_label": "Friday, Jan 1, 2027 | 7:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 43 minutes",
            "calendar_check": "Advances monotonically +7h43m from 2027-01-01T00:12:00Z to 2027-01-01T07:55:00Z; grounded at Bay Street Marine Foundry 35 minutes before the 8:30 AM furnace order.",
            "why_cut_here": "Hits the landmark 100th consecutive zero-compulsion beat cleanly beside unshielded watchman Leonard Mackey, then detonates sharp adversarial friction as Gavin Pratt tries to block municipal entry only for furious, self-preserving Celeste Bain to arrive with Justice Rolle's Duty Clerk live on speaker!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Nadia Bethel want immediate lawful access into Vault 1924-C before smoke turns the 1924 casting ledger to ash; Gavin Pratt wants to stall them past 8:30 AM using private-property trespass threats.",
                    "what_if_they_fail": "Albury's furnace laborers burn the 1924 Casting Ledger and melt Die Number Six while Justice Rolle's safe-conduct bars forcing the gate unlawfully.",
                    "why_now": "Thin gray coal smoke is already curling out of the basement flue thirty-five minutes ahead of schedule!",
                },
                "value_charge_flip": "foundry_gate_access: stalled_by_pratt -> cracked_wide_by_bain_and_duty_clerk",
                "active_opposition_and_clock": "Gray kerosene-coal smoke rising from Vault 1924-C flue; Gavin Pratt + two furnace laborers stalling at the iron gate.",
                "someone_behaves_badly": "Gavin Pratt sneers petty colonial-patronage arrogance at Nadia Bethel's badge, and Celeste Bain arrives cutting Pratt down with glacial professional venom purely to protect her own Bahamian bar license.",
            },
            "core_problem": "Gavin Pratt knows Damian cannot break a private foundry padlock without voiding Justice Rolle's safe-conduct order, so he tries to run out the last thirty minutes while smoke curls from the basement.",
            "pressure_and_dilemma": "Stay 100% lawful while every second of bureaucratic stalling feeds kerosene into the basement furnace.",
            "active_triggers_and_rules_audit": _base_eight_audits({
                "trg_hearth_threshold_covenant": (
                    "firing",
                    "100th consecutive zero-compulsion beat: Damian drops his gaze cleanly beside wholly unshielded watchman Leonard Mackey 800 miles outside Virginia.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Nadia Bethel's statutory tax-roll inspection authority plus Bain's Duty Clerk authorization preserve spotless Commonwealth safe-conduct standing.",
                ),
            }),
            "who_knows_what": {
                "npc_gavin_pratt": {
                    "knows": [
                        "Hugh Albury ordered him to oversee Vault 1924-C's basement clearance early on New Year's morning and turn away any unannounced visitors",
                        "He thinks Celeste Bain is still sitting silently at home following orders",
                    ],
                    "falsely_believes": [
                        "Bain is aligned with Albury and no Commonwealth court officer can be reached on New Year's Day morning"
                    ],
                    "hides": [
                        "Sharp panic smelling coal smoke rising early from the cellar grate behind him"
                    ],
                    "must_not_know": [
                        "That Celeste Bain already drove straight here with Justice Rolle's on-call Duty Clerk on a recorded line"
                    ],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "Isabel's 12:30 AM text revealed Hugh Albury lied even to her about Saturday dawn and ordered Vault 1924-C burned at 8:30 AM today while courts are shut",
                        "Arriving with Justice Rolle's on-call Duty Clerk and verifying the 1924-C audit tally legally places Albury's spoliation on court record while saving her own bar license",
                    ],
                    "falsely_believes": [
                        "None; she is executing pure ice-cold legal self-defense"
                    ],
                    "hides": [
                        "Scalding fury at Hugh Albury lying straight to her face about Saturday dawn"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_leonard_mackey": {
                    "knows": [
                        "Deputy Archivist Nadia Bethel carries genuine Bahamian Public Archives credentials and a real stamped 1924-C brass foundry audit tally",
                        "Smoke started coming up out of the old 1924 cellar vault ten minutes ago even though no metalwork is scheduled on New Year's Day",
                    ],
                    "falsely_believes": [
                        "Bayshore lawyers are simply arguing over old tax records"
                    ],
                    "hides": [
                        "Honest Bahamian discomfort watching two strangers haul kerosene drums downstairs on a holiday"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian or Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 163 (Gallagher exposed Albury's moved-up Friday 8:30 AM burn order while Clara texted Bain) -> Because Nadia Bethel presents lawful municipal tax-roll inspection standing beside Bain's 1924-C tally and furious Celeste Bain arrives with Justice Rolle's on-call Duty Clerk -> Gavin Pratt's stall shatters and Leonard Mackey unlocks the foundry gate cleanly as smoke pours from Vault 1924-C.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Declare she has switched sides out of admiration for Clara.",
                    "original_chosen_reaction": "Cut Gavin Pratt to ribbons in three clipped Bahamian bar citations strictly because Hugh Albury lied to her about the Saturday dawn clock and tried to make her an accessory to holiday evidence destruction.",
                    "new_light_reframe": "Maintains Bain's razor *Succession* self-preservation consistency.",
                    "voice_fingerprint_check": "Glacial, surgical Oxford-Bahamian counsel cadence.",
                },
                {
                    "character_id": "npc_leonard_mackey",
                    "obvious_cliche_reaction": "Blindly obey Gavin Pratt or magically trust strangers.",
                    "original_chosen_reaction": "Inspect Nadia Bethel's brass Bahamian seal and the 1924-C tally with calm watchman thoroughness, note the unscheduled furnace smoke himself, and unlock the padlock strictly on Duty Clerk authority.",
                    "new_light_reframe": "Honors ordinary unshielded human judgment without compulsion.",
                    "voice_fingerprint_check": "Steady, grounded Bahamian night-watchman cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp sensory warning smelling fresh kerosene vapor mixing with scorching rag paper down the coral cellar steps, held cleanly inside 100 straight beats of unbroken restraint.",
                    "whole_life_pressure": "Minutes before Vault 1924-C's physical ledger turns to ash below their boots.",
                    "sensory_perceptions": {
                        "sight": "Thin gray smoke curling off a rusted basement flue behind Gavin Pratt's shoulder and Leonard Mackey's steady brass gate key.",
                        "hearing": "A black sedan braking sharp on crushed coral gravel as Celeste Bain steps out holding a live speakerphone.",
                        "touch_and_kinesthetics": "Warm morning sun on his shoulders and cool salt breeze.",
                        "smell": "Fresh kerosene, hot coal iron, scorching cotton paper, and salt brick.",
                        "taste": "Faint woodsmoke.",
                    },
                    "triggered_memories": ["Standing two feet from unshielded Simone Duval and Nadia Bethel and winning clean without a single shortcut."],
                    "emotions": {
                        "surface_emotion": "Coiled, motionless readiness",
                        "hidden_underlying_emotion": "Dry amusement watching Celeste Bain carve Gavin Pratt apart for lying about the Saturday clock",
                    },
                    "needs": ["Reach the basement furnace cleanly the second Mackey unlocks the gate"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gavin_pratt",
                    "entity_type": "human",
                    "unconscious_effects": "Smug patronage reflex turning straight into cold panic the second Celeste Bain steps out of her car.",
                    "whole_life_pressure": "Albury promised him senior partnership if Vault 1924-C was empty by nine AM.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain's ice-cold glare above a glowing phone connected straight to Justice Malcolm Rolle's Duty Clerk.",
                        "hearing": "Duty Clerk confirming an active Supreme Court evidence-preservation notice.",
                        "touch_and_kinesthetics": "Sweat dampening his crisp white collar.",
                        "smell": "Coal smoke and kerosene drifting from the open cellar hatch.",
                        "taste": "Dry sour panic.",
                    },
                    "triggered_memories": ["Isabel Morales ambushing him on Parliament Street stairs three days ago."],
                    "emotions": {
                        "surface_emotion": "Petty bureaucratic bluster",
                        "hidden_underlying_emotion": "Sudden cold dread realizing he is standing beside an active felony arson site",
                    },
                    "needs": ["Step clear of personal criminal liability immediately"],
                    "intentions": "Try blocking Nadia Bethel first, then back off fast once Bain puts the Duty Clerk on speaker.",
                    "internal_monologue": "Celeste Bain brought the Supreme Court Duty Clerk onto New Year's morning gravel? Hugh told me she was home with a migraine! I am not going to Fox Hill Prison for an old casting book.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial fury at Hugh Albury treating her as an expendable fool by moving the purge twenty-one hours early.",
                    "whole_life_pressure": "Every minute that basement burns adds felony spoliation straight onto her bar docket.",
                    "sensory_perceptions": {
                        "sight": "Smoke curling from Vault 1924-C's iron vent behind Pratt's panicked face.",
                        "hearing": "Justice Rolle's Duty Clerk ordering immediate lock-down of the basement until the Duty Marshal arrives in ten minutes.",
                        "touch_and_kinesthetics": "Brushed brass vervain tin cool inside her linen pocket.",
                        "smell": "Burning coal, kerosene, and scorched ledger leather.",
                        "taste": "Sharp smoke.",
                    },
                    "triggered_memories": ["Albury refusing to meet her eyes in Justice Rolle's courtroom two days ago."],
                    "emotions": {
                        "surface_emotion": "Razor-cold aristocratic contempt",
                        "hidden_underlying_emotion": "Ruthless satisfaction catching Albury's spoliation order red-handed",
                    },
                    "needs": ["Force the gate open lawfully right now before the 1924 ledger disappears into the flue"],
                    "intentions": "Strip Gavin Pratt's authority cleanly via the Duty Clerk and point Clara straight down the cellar steps.",
                    "internal_monologue": "He even lied to me about Saturday dawn. Fine, Hugh; let Justice Rolle's Duty Clerk hear kerosene burning inside Vault Nineteen-Twenty-Four-C on New Year's morning.",
                },
                {
                    "character_id": "npc_nadia_bethel",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast Bahamian public-service courage rising clean over Bay Street intimidation.",
                    "whole_life_pressure": "Gave up her New Year's family breakfast because public records belong to daylight.",
                    "sensory_perceptions": {
                        "sight": "Watchman Leonard Mackey nodding crisp recognition at her Commonwealth brass badge and Clara's 1924-C tally.",
                        "hearing": "Heavy iron padlock clicking open cleanly.",
                        "touch_and_kinesthetics": "Fireproof archival specimen case gripped steady in both hands.",
                        "smell": "Sharp kerosene smoke drifting out of the brick yard.",
                        "taste": "Bitter coal ash.",
                    },
                    "triggered_memories": ["Damian dropping his eyes respectfully to cedar wood in her basement three days ago."],
                    "emotions": {
                        "surface_emotion": "Calm civic authority",
                        "hidden_underlying_emotion": "Fierce pride standing shoulder-to-shoulder with Clara against Bay Street bullies",
                    },
                    "needs": ["Get downstairs cleanly with Julian Brooks to seal the 1924 casting ledger intact"],
                    "intentions": "Invoke Commonwealth tax-roll audit jurisdiction and step straight through the unlocked gate.",
                    "internal_monologue": "Gavin Pratt tried threatening my sister's nursing contract Monday, and today he tries burning public tax history behind a holiday padlock. Unlock that gate, Leonard.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BAY STREET MARINE FOUNDRY YARD - MORNING\n\n"
                "Gray smoke curls sharply from a basement iron flue behind coral brick. Wholly unshielded watchman LEONARD MACKEY, fifty-eight, studies NADIA BETHEL's Commonwealth badge and CLARA's tarnished 1924-C brass tally while Damian stands two feet away with empty hands and lowered eyes beside HENRIK, VIVIENNE HARGRAVE, and JULIAN BROOKS. GAVIN PRATT strides briskly out of the shed ahead of two heavy laborers.\n\n"
                "GAVIN PRATT\n"
                "Back off private Bayshore property immediately, Miss Bethel! Municipal tax clerks hold zero New Year's Day entry rights without a signed Supreme Court bench writ, and these Virginia visitors forfeit Justice Rolle's safe-conduct the second one boot crosses this iron gate!\n\n"
                "NADIA BETHEL\n"
                "There is smoke rising from a historic marine vault on a public holiday, Mr. Pratt, and Section Nine of the Bahamian Heritage Tax Roll Act grants immediate municipal fire-safety audit upon presentation of original tally token Nineteen-Twenty-Four-C!\n\n"
                "Tires crunch sharp on coral gravel. CELESTE BAIN steps cleanly out of a black sedan holding a live speakerphone straight in Pratt's face, glacial and lethal.\n\n"
                "CELESTE BAIN\n"
                "Step clear of that gate right now, Gavin, unless you want disbarment before lunch. Hugh Albury lied to his own counsel about Saturday dawn, and you are standing twenty feet from active felony evidence destruction. Justice Rolle's on-call Duty Clerk is live on my speaker right now.\n\n"
                "SUPREME COURT DUTY CLERK (V.O.)\n"
                "Confirmed on recorded court line, Mr. Pratt: Deputy Archivist Bethel and Chief Chemist Brooks hold immediate emergency preservation entry into Vault Nineteen-Twenty-Four-C. Duty Marshal arrives on site in twelve minutes; obstructing entry constitutes criminal contempt.\n\n"
                "Pratt pales sharply and steps two yards back off the gravel. LEONARD MACKEY snaps the heavy iron padlock open without hesitation, gesturing straight toward the smoking coral cellar steps. "
                + sc(
                    "W",
                    "location",
                    "loc_bay_street_marine_foundry_yard",
                    50,
                    {
                        "access_security": "lawfully_opened_under_duty_clerk_and_1924c_tally",
                        "atmosphere": "active_kerosene_smoke_emergency",
                    },
                    "Celeste Bain's live Duty Clerk authorization and Nadia Bethel's municipal audit seal open Bay Street Marine Foundry lawfully without breaking safe-conduct",
                )
                + "\n\n"
                "LEONARD MACKEY\n"
                "Gate is open lawfully, Miss Bethel. Two men carried a blue kerosene can down into Vault Nineteen-Twenty-Four-C ten minutes ago; hurry before that old iron flue catches full draft!\n\n"
                "HENRIK\n"
                "Stay beside Nadia and Julian, Clara; Damian and I take the narrow stair first, hands clean, zero shortcuts!\n\n"
                "JULIAN BROOKS\n"
                "Smell that scorched rag paper! If they toss the nineteen-twenty-four die collar into hot coal, thirty seconds is all we have!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Landmark 100th consecutive zero-compulsion beat passed! With Celeste Bain's live Duty Clerk authorization and Nadia Bethel's statutory tax seal opening the gate lawfully, acrid kerosene and scorching rag-paper smoke pour up from Vault 1924-C's basement stair.",
            "prompt": "Advance twenty-seven minutes through the cellar confrontation to 8:22 AM inside Vault 1924-C as a panicked furnace laborer swings an iron stoker bar toward Clara, Henrik takes a bruising hit across his scarred Season 1 shoulder, and Brooks rescues the half-charred May 1924 Casting Ledger and Die Number Six under Duty Marshal seal (planting New Trigger #1).",
        },
    }

    return [
        (move_161, beat_161),
        (move_162, beat_162),
        (move_163, beat_163),
        (move_164, beat_164),
    ]


def _nine_audits(
    overrides: dict[str, tuple[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Build explicit audit entries for the 9 active triggers (8 carried + Beat 165's trg_foundry_vault_1924c_municipal_seal)."""
    ov = overrides or {}
    out = _base_eight_audits(ov)
    st, note = ov.get(
        "trg_foundry_vault_1924c_municipal_seal",
        (
            "firing",
            "Rescued charred May 1924 Foundry Casting Ledger, Die Number Six collar, and cancelled 1864 voucher sit under Commonwealth Duty Marshal perjury seal barring offshore transfer of Locker 14 assets.",
        ),
    )
    out.append({
        "trigger_id": "trg_foundry_vault_1924c_municipal_seal",
        "status": st,
        "targets": ["pc_damian", "npc_clara", "npc_nadia_bethel", "npc_julian_brooks", "npc_celeste_bain", "npc_hugh_albury"],
        "interaction_or_collision": note,
    })
    return out


def _build_chunk_13_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 165-168 (Vault Nineteen-Twenty-Four-C, Ash on Linen Quiet Before Dawn, Four-Forty on the Coral Pier, The Duty Justice's Ink)."""

    # =========================================================================
    # BEAT 165: Vault Nineteen-Twenty-Four-C (Friday, Jan 1, 2027 | 8:22 AM)
    # =========================================================================
    move_165 = (
        "Twenty-seven minutes later at eight-twenty-two New Year's Day morning inside the "
        "smoke-filled coral-limestone basement of Bay Street Marine Foundry's Vault "
        "Nineteen-Twenty-Four-C, I move purely on silent immortal speed without touching a "
        "single human mind as a panicked furnace laborer swings a heavy iron stoker bar "
        "toward unshielded Clara while trying to shove a scorched leather casting ledger into "
        "open coal draft. Catching the iron bar cleanly in one open palm an inch past Henrik's "
        "bruised scarred left shoulder and setting the stunned laborer safely back onto stone "
        "without breaking a bone, I step aside as Julian Brooks, Nadia Bethel, Vivienne "
        "Hargrave, and Justice Rolle's arriving Duty Marshal lock down the charred May "
        "nineteen-twenty-four ledger and heavy brass die collar."
    )
    beat_165 = {
        "turn_metadata": {
            "beat_id": 165,
            "scene_title": "Vault Nineteen-Twenty-Four-C",
            "location_id": "loc_bay_street_foundry_vault_1924c",
            "in_world_timestamp": "2027-01-01T08:22:00Z",
            "in_world_day_label": "Friday, Jan 1, 2027 | 8:22 AM",
        },
        "author_simulation": {
            "time_step_duration": "27 minutes",
            "calendar_check": "Advances monotonically +27m from 2027-01-01T07:55:00Z to 2027-01-01T08:22:00Z; grounded inside Vault 1924-C's limestone cellar eight minutes before the 8:30 AM purge deadline.",
            "why_cut_here": "Pays off the Season 1->2->3 Alloy Pour III & 1924 forgery chain in one visceral rescue: Henrik takes a bruising hit across his Beat 53 scarred shoulder shielding Clara, Damian stops the iron stoker cleanly with zero compulsion, and Brooks pulls the smoking-gun May 1924 Casting Ledger, Die Number Six collar, Horace Whitaker's Richmond counter-stamp, and the cancelled Dec 1864 Cotton-Sterling Voucher straight into Bahamian Duty Marshal custody -- planting New Trigger #1!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Brooks, and Nadia Bethel want the physical 1924 Casting Ledger and Die Number Six secured under Bahamian Duty Marshal seal before kerosene destroys them; Albury's panicked furnace crew wants to finish burning the evidence and flee.",
                    "what_if_they_fail": "Hugh Albury's sworn courtroom 1924 Loss-Replacement lie stands unrefuted through Monday Jan 4.",
                    "why_now": "Kerosene flame is literally licking the outer binding leather inside the open cast-iron furnace mouth.",
                },
                "value_charge_flip": "albury_perjury_cover: shielded_in_vault -> physically_seized_under_duty_marshal_seal",
                "active_opposition_and_clock": "Live furnace smoke inside Vault 1924-C; Hugh Albury still holds St. Michaels's 1864 seal and Panamanian yacht Estrella del Mar at Slip 9.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Recovering the physical 1924 proof demands stopping armed furnace laborers in a narrow cellar without injuring innocent workers or triggering a single safe-conduct violation.",
            "pressure_and_dilemma": "Even with Vault 1924-C rescued under Duty Marshal seal, Hugh Albury knows his perjury cover is blown by 9:00 AM -- meaning he will accelerate Estrella del Mar's Panamanian escape!",
            "active_triggers_and_rules_audit": _base_eight_audits({
                "trg_fifth_seal_nassau_provenance": (
                    "firing",
                    "Physical May 18, 1924 Casting Ledger, Die Number Six electrolytic-copper mold collar, and glued-in cancelled Dec 1864 voucher prove Bayshore's 1924 reproduction fraud beyond dispute.",
                ),
                "trg_nassau_sixth_seal_admiralty_lien": (
                    "firing",
                    "Horace Whitaker's Richmond Dominion counter-endorsement inside the 1924 ledger hits the trigger's explicit collusion defeasance clause directly.",
                ),
                "trg_bay_street_bloodline_counter_bond": (
                    "firing",
                    "Combined with Beat 163's notarized Gallagher recantation, the rescued 1924 ledger satisfies BOTH statutory escape paths of Justice Rolle's 120-hour stay.",
                ),
            }),
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "The rescued May 18, 1924 Bay Street Marine Foundry Casting Ledger records 'Die Number Six, 0.4% electrolytic copper replacement cast for Bayshore Maritime Holdings'",
                        "Glued inside the back pocket sits the cancelled December 21, 1864 Cotton-Sterling Voucher countersigned by Horace Whitaker's Richmond Dominion brokerage",
                    ],
                    "falsely_believes": [
                        "That sealing Vault 1924-C under Duty Marshal custody guarantees Hugh Albury waits quietly until Monday's court sitting"
                    ],
                    "hides": [
                        "Pure forensic exhilaration brushing ash gently off the intact nineteenth-century wax pocket"
                    ],
                    "must_not_know": [
                        "That Albury will try running Estrella del Mar past Nassau's outer bar eighty minutes early at Saturday pre-dawn"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His Season 1 scarred left shoulder took a hard dull bruise blocking the stoker bar off Clara, nothing fractured, and zero blood spilled",
                        "Hugh Albury now has zero legal defense left on Monday morning -- which makes the next twenty-two hours around Slip 9 the most dangerous window yet",
                    ],
                    "falsely_believes": [
                        "That Estrella del Mar stays moored until Saturday 6:00 AM as Delacroix's manifest listed"
                    ],
                    "hides": [
                        "Deep dull ache across his old Beat 53 scar masked smoothly beneath calm brotherly dry wit"
                    ],
                    "must_not_know": [
                        "That Albury's London lawyers are preparing an 1864 Privy Council Crown-Reserve writ naming Henrik's own 1864 signature"
                    ],
                },
            },
            "cause_and_effect": "Beat 164 (Bain's live Duty Clerk and Nadia Bethel's municipal seal opened the foundry gate lawfully) -> Because Henrik shields Clara on his scarred shoulder while Damian disarms the stoker bar bloodlessly and Brooks rescues the charred May 1924 Casting Ledger, Die Number Six collar, and cancelled 1864 voucher under arriving Duty Marshal seal -> New Trigger `trg_foundry_vault_1924c_municipal_seal` locks a 48-hour Commonwealth perjury preservation chain straight onto Bayshore.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Make a theatrical noble speech about sacrificing himself for Clara.",
                    "original_chosen_reaction": "Flex his bruised Season 1 scarred shoulder once with dry understatement, noting that at least iron stokers burn less than Ray Dillard's silver resin.",
                    "new_light_reframe": "Pays off Season 1 Beat 53-55 with authentic fraternal dryness.",
                    "voice_fingerprint_check": "Quiet, stoic, dry older-brother cadence.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Celebrate warmly alongside Clara and Vivienne.",
                    "original_chosen_reaction": "Dictate her own formal Commonwealth witness timestamp cleanly to the arriving Duty Marshal, distancing her Bahamian bar license from Albury's kerosene fire with razor coldness.",
                    "new_light_reframe": "Reinforces Bain's unflinching self-preservation.",
                    "voice_fingerprint_check": "Clipped, surgical Bahamian barrister cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective stillness checking Clara and Henrik's bruised shoulder first while holding 101 straight beats of zero compulsion.",
                    "whole_life_pressure": "Kerosene soot coating his cuff as the Duty Marshal steps down the limestone stairs.",
                    "sensory_perceptions": {
                        "sight": "Charred leather edges of the May 1924 Casting Ledger lying open on Nadia Bethel's steel tray beside the heavy brass Die Number Six collar and red-waxed 1864 pocket voucher.",
                        "hearing": "Heavy boots of Bahamian Supreme Court Duty Marshals descending the coral stair and Vivienne's sharp triumph.",
                        "touch_and_kinesthetics": "Warm iron weight of the captured stoker bar resting quiet against his palm.",
                        "smell": "Acrid kerosene, hot soot, damp limestone, and old rag paper.",
                        "taste": "Bitter coal smoke.",
                    },
                    "triggered_memories": ["Season 1 Beat 53 when Henrik took Ray Dillard's red-vervain shot shielding Clara at Halvorsen Manor's front gate."],
                    "emotions": {
                        "surface_emotion": "Cool, soot-dusted focus",
                        "hidden_underlying_emotion": "Fierce brotherly gratitude mixed with razor certainty that Albury will bolt for Slip 9 tonight",
                    },
                    "needs": ["Get the Duty Marshal's wax seal onto the rescued ledger cleanly and watch Slip 9 around the clock"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Pure archival adrenaline extinguishing smoldering binding edges cleanly inside Nadia's fireproof tray.",
                    "whole_life_pressure": "Coughing once from kerosene fumes while documenting every page number before the marshal seals the case.",
                    "sensory_perceptions": {
                        "sight": "Intact iron-gall calligraphy on the May 18, 1924 ledger page and Horace Whitaker's Richmond Dominion counter-stamp.",
                        "hearing": "Duty Marshal logging case seal number 2027-ADM-01.",
                        "touch_and_kinesthetics": "Warm soot-smudged leather cover resting safely beneath his cotton gloves.",
                        "smell": "Scorched calfskin, kerosene, and brass filings.",
                        "taste": "Dry soot.",
                    },
                    "triggered_memories": ["Flipping the Fourth Seal box upside down under County Asset Tag 409 in Season 2 Beat 118."],
                    "emotions": {
                        "surface_emotion": "Breathless scholarly precision",
                        "hidden_underlying_emotion": "Electric vindication proving every decimal of his copper assay with physical foundry iron",
                    },
                    "needs": ["Log every forensic detail onto the Duty Marshal's chain-of-custody receipt right now"],
                    "intentions": "Read the May 18, 1924 entry and glued 1864 voucher verbatim into the court record.",
                    "internal_monologue": "Die Number Six, zero-point-four percent electrolytic copper, Horace Whitaker's Richmond clearing endorsement, AND the cancelled December eighteen sixty-four Cotton-Sterling Voucher glued intact inside the rear pocket. Hugh Albury is finished in court.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet protective reflex masking the sharp throb across his Beat 53 scar.",
                    "whole_life_pressure": "Keeping watch on Slip 9 tonight once Clara checks the bruising.",
                    "sensory_perceptions": {
                        "sight": "Vivienne checking the soot smudge across his left wool sleeve with sharp, unpatronizing concern.",
                        "hearing": "Clara reading the cancelled 1864 voucher line aloud to the Duty Marshal.",
                        "touch_and_kinesthetics": "Deep dull ache across old scarred tissue under his collar.",
                        "smell": "Coal ash, wet limestone, and bitter vervain from Vivienne's coat.",
                        "taste": "Sharp smoke.",
                    },
                    "triggered_memories": ["Sitting at Halvorsen Manor's kitchen island in Beat 55 while Clara pulled silver pellets into an enamel basin."],
                    "emotions": {
                        "surface_emotion": "Dry, unbothered poise",
                        "hidden_underlying_emotion": "Quiet warmth watching Damian disarm a human attacker cleanly without spilling one drop of blood",
                    },
                    "needs": ["Keep Clara safe and move straight to watching Estrella del Mar at Slip 9"],
                    "intentions": "Wave off fuss over his bruised shoulder and remind everyone Albury still owns a yacht.",
                    "internal_monologue": "Plain Bahamian iron hurts half as much as Ray Dillard's red-vervain shot, and nobody bled on New Year's morning. Still, once Gavin Pratt phones Hugh Albury ten minutes from now, that Panamanian yacht will not wait politely for Monday.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor relief seeing Henrik upright and the physical smoking gun locked safely under Commonwealth seal.",
                    "whole_life_pressure": "Thirty seconds of smoke still stinging her eyes while planning tonight's harbor watch.",
                    "sensory_perceptions": {
                        "sight": "The crimson-waxed cancelled December 21, 1864 Cotton-Sterling Voucher preserved untouched inside the back leather sleeve.",
                        "hearing": "Duty Marshal snapping brass custody latches shut around Vault 1924-C's evidence case.",
                        "touch_and_kinesthetics": "Warm ash smudging her wrist beside Damian's calm, steady hand.",
                        "smell": "Scorched leather, kerosene, and fresh trade wind drifting down the stair.",
                        "taste": "Smoky brine.",
                    },
                    "triggered_memories": ["Standing on Bramwell Courthouse steps holding Evelyn's third diary page in Season 1."],
                    "emotions": {
                        "surface_emotion": "Clear, steady triumph",
                        "hidden_underlying_emotion": "Deep fierce affection checking Henrik's bruised shoulder and Damian's spotless restraint",
                    },
                    "needs": ["Lock the Duty Marshal's preservation seal on record and keep watch over Slip 9 ahead of Saturday dawn"],
                    "intentions": "Confirm the 1924 perjury chain on the Duty Marshal's log and thank Nadia Bethel cleanly.",
                    "internal_monologue": "One hundred and one straight beats without a single compelled mind, and we just pulled Horace Whitaker's nineteen-twenty-four collusion and the cancelled eighteen sixty-four voucher straight out of Hugh Albury's fire.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BAY STREET MARINE FOUNDRY VAULT 1924-C - MORNING\n\n"
                "Kerosene smoke coils off an open cast-iron furnace grate. HENRIK intercepts a panicked laborer's iron stoker bar across his scarred left shoulder as Damian catches the bar cleanly in one open palm without breaking a bone. JULIAN BROOKS snatches a half-charred leather ledger and heavy brass die collar onto NADIA BETHEL's fireproof steel tray right as Bahamian Supreme Court Duty Marshals clatter down the coral steps behind CELESTE BAIN and VIVIENNE HARGRAVE. "
                + sc(
                    "W",
                    "object",
                    "obj_1924_foundry_casting_ledger",
                    100,
                    {
                        "ownership_possession": "bahamas_supreme_court_duty_marshal",
                        "spatial_location": "nassau_supreme_court_evidence_vault",
                        "physical_condition": "rescued_half_charred_may_18_1924_casting_ledger_die_six_collar_and_cancelled_1864_voucher_intact",
                    },
                    "Julian Brooks and Nadia Bethel rescue Vault 1924-C's May 18, 1924 Casting Ledger, Die Number Six collar, and glued-in cancelled Dec 1864 Cotton-Sterling Voucher straight into Duty Marshal custody",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Log every page aloud for the Duty Marshal, Nadia! Page forty-two, May eighteenth, nineteen-twenty-four: 'Bayshore Maritime Holdings, Replacement Die Number Six, zero-point-four percent electrolytic copper reproduction.' And glued intact inside the back pocket sits the original cancelled December twenty-first, eighteen sixty-four Cotton-Sterling Voucher countersigned by Horace Whitaker's Richmond Dominion brokerage! Hugh Albury's Loss-Replacement courtroom certificate is criminal perjury!\n\n"
                "VIVIENNE HARGRAVE\n"
                "Horace Whitaker's Richmond signature sitting right beside Bayshore's cancelled eighteen sixty-four receipt! And hold still, Henrik; let me look at that bruised left shoulder before you play stoic.\n\n"
                "HENRIK rolls his stiff Season One scarred shoulder once, dry and unruffled.\n\n"
                "HENRIK\n"
                "Merely plain Bahamian iron this morning, Vivienne; it stings half as much as Ray Dillard's red-vervain shot did in November, and nobody bled. Still, Gavin Pratt is already dialing Hugh Albury from the street.\n\n"
                "CELESTE BAIN steps crisp beside the Duty Marshal's brass clipboard, wholly unsentimental.\n\n"
                "CELESTE BAIN\n"
                "Record my formal appearance timestamp at eight-twenty-two AM, Marshal: Senior Counsel Celeste Bain summoned your Duty Clerk voluntarily upon learning Managing Director Hugh Albury ordered unauthorized holiday destruction of subpoenaed nineteen-twenty-four evidence. That protects my Bahamian bar license cleanly, Miss Reid, and triggers an immediate forty-eight-hour Commonwealth Perjury Preservation Seal barring any private transfer out of Locker Fourteen before Monday.\n\n"
                "The Duty Marshal snaps brass court seals straight across Nadia Bethel's steel specimen tray. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_foundry_vault_1924c_municipal_seal",
                    100,
                    {
                        "name": "Bay Street Marine Foundry Vault 1924-C Municipal Audit Seal & Perjury Chain",
                        "activation_status": "active",
                        "condition": "Triggered when Clara Reid, Nadia Bethel, and Julian Brooks lawfully rescue Vault 1924-C's charred May 18, 1924 Casting Ledger, Die Number Six collar, and cancelled 1864 Cotton-Sterling Voucher into Bahamian Duty Marshal custody ahead of Hugh Albury's holiday furnace order: locks a 48-hour Commonwealth Perjury & Evidence-Preservation Chain prohibiting offshore movement of Locker 14 assets pending Monday Jan 4's show-cause bench UNLESS Albury secures an emergency Flag-of-Convenience Port Clearance Waiver before Saturday dawn.",
                        "exceptions": [
                            "Does not automatically immunize Celeste Bain from Bahamian Bar disciplinary review unless she testifies candidly under oath on Monday Jan 4",
                            "Cannot override Virginia's permanent Vault One custody, 312 waterworks acres, or $450,000 public conservation endowment",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on foundry watchmen, court clerks, Nadia Bethel, or Port Authority officers under permanent trg_hearth_threshold_covenant discipline",
                            "Evidence chain on the rescued 1924 Casting Ledger voids immediately if touched outside Brooks, Bethel, or Commonwealth Court Marshal seal",
                        ],
                        "cooldown_or_timer_hours": 48.0,
                        "intensity_driver": "charred_1924_casting_ledger_and_cancelled_1864_voucher_sealed_under_duty_marshal_custody",
                    },
                    "Planting New Trigger #1 (trg_foundry_vault_1924c_municipal_seal) as Vault 1924-C's physical 1924 forgery ledger and cancelled 1864 voucher enter Bahamian Supreme Court Duty Marshal custody",
                    trigger_id="trg_foundry_vault_1924c_municipal_seal",
                    targets=["pc_damian", "npc_clara", "npc_nadia_bethel", "npc_julian_brooks", "npc_celeste_bain", "npc_hugh_albury"],
                )
                + "\n\n"
                "NADIA BETHEL\n"
                "Signed and sealed, Miss Reid, case number Twenty-Twenty-Seven-A-D-M-Zero-One logged directly into Supreme Court preservation custody. Now wash that kerosene soot off your hands, because Hugh Albury has nothing left in Monday's courtroom except that Panamanian yacht moored at Slip Nine.\n\n"
                "CLARA lifts her steady unshielded eyes across the smoke-clearing limestone cellar toward Henrik and Damian.\n\n"
                "CLARA\n"
                "One hundred and one straight beats without a single forced mind, Henrik still standing upright after taking Bahamian iron across his scarred shoulder, and Horace Whitaker's nineteen-twenty-four collusion locked safely behind court wax. Get Henrik's shoulder checked cleanly back at the suite, because tonight we rotate watch over Prince George Wharf Slip Nine until Saturday dawn breaks."
            )
        },
        "player_handoff": {
            "active_dilemma": "New Trigger #1 (`trg_foundry_vault_1924c_municipal_seal`) is locked in! Rescuing the half-charred May 1924 Casting Ledger, Die Number Six collar, Horace Whitaker's Richmond counter-stamp, and the cancelled 1864 Cotton-Sterling Voucher shatters Hugh Albury's courtroom defense, leaving him only his Panamanian yacht Estrella del Mar at Slip 9 before Saturday dawn.",
            "prompt": "Advance across a grinding New Year's Day of emergency affidavits to 11:15 PM Friday night inside your moonlit coral-stone Nassau veranda suite with unshielded Clara, six hours before Saturday dawn's harbor watch, for an earned quiet reckoning and consensual intimacy sequence before the pre-dawn storm.",
        },
    }

    # =========================================================================
    # BEAT 166: Ash on Linen, Quiet Before Dawn (Friday, Jan 1, 2027 | 11:15 PM)
    # =========================================================================
    move_166 = (
        "Fourteen hours and fifty-three minutes later at eleven-fifteen warm Friday night after "
        "a grinding New Year's Day filing emergency Duty Marshal affidavits, wrapping ice "
        "cleanly over Henrik's bruised shoulder, and rotating dusk lookouts over Prince George "
        "Wharf Slip Nine, I bolt the mahogany corridor door softly inside our moonlit coral-"
        "stone veranda suite with six hours left before Saturday dawn. Rinsing the last pale "
        "smudge of foundry ash from my palms at the porcelain basin, I cross unhurriedly to "
        "unshielded Clara beside the open trade-wind shutters, slide one warm hand lightly "
        "along her jaw, and tell her softly that a hundred and two beats ago on a rainy "
        "Virginia sidewalk I would never have believed washing soot off honest hands could "
        "feel like the whole world."
    )
    beat_166 = {
        "turn_metadata": {
            "beat_id": 166,
            "scene_title": "Ash on Linen, Quiet Before Dawn",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-01T23:15:00Z",
            "in_world_day_label": "Friday, Jan 1, 2027 | 11:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 53 minutes",
            "calendar_check": "Advances monotonically +14h53m from 2027-01-01T08:22:00Z to 2027-01-01T23:15:00Z; grounded in Nassau Harbor Veranda Suite six hours before Saturday dawn's Slip 9 departure window.",
            "why_cut_here": "Delivers Consensual Adult Intimacy Sequence #1 (50% non-graphic soft-erotic literary prose / 50% crisp HBO FADE TO BLACK) right in the calm eye of the 36-hour storm, weaving direct Season 1 callbacks (Beat 1 Archive steps & Beat 50 County-Line Tavern) against 102 straight zero-compulsion beats.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want unhurried, unarmored physical presence and chosen belonging before Saturday dawn's harbor intercept.",
                    "what_if_they_fail": "They carry exhaustion and old armor into the final showdown with Hugh Albury.",
                    "why_now": "Six quiet hours remain before 5:00 AM harbor watch; every affidavit is filed and Henrik holds first shift on the pier.",
                },
                "value_charge_flip": "exhaustion_and_ash -> anchored_chosen_warmth",
                "active_opposition_and_clock": "Less than 6 hours until Estrella del Mar's Saturday dawn window; Hugh Albury quietly preparing an early port-clearance run.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After ninety hours of courtroom knives and burning cellars, holding onto real human warmth matters as much as beating Bay Street.",
            "pressure_and_dilemma": "Tomorrow dawn decides St. Michaels's seal and seven coastal houses; tonight is their last quiet breath before the outer bar.",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_hearth_threshold_covenant": (
                    "firing",
                    "102 straight beats of zero compulsion honored voluntarily 800 miles offshore; Clara stands wholly unshielded in chosen parity.",
                ),
            }),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Vault 1924-C's charred casting ledger, Die Number Six collar, and cancelled 1864 voucher are sealed in Duty Marshal custody, and Owen Gallagher's sworn recantation sits safe in Eleanor Marsh's folio",
                        "Henrik and Isabel are holding the night pier watch over Slip 9 until 4:30 AM",
                    ],
                    "falsely_believes": [
                        "That Estrella del Mar will hold at Slip 9 until its 6:00 AM manifest departure"
                    ],
                    "hides": [
                        "Quiet radiant certainty knowing Damian chose an honest life over a century of shortcuts"
                    ],
                    "must_not_know": [
                        "That Hugh Albury is paying a weekend clearance officer to light Estrella del Mar's diesels eighty minutes early at 4:40 AM"
                    ],
                },
            },
            "cause_and_effect": "Beat 165 (Rescuing Vault 1924-C's physical forgery ledger under Duty Marshal seal after 101 zero-compulsion beats) -> Because Damian and unshielded Clara claim one unhurried, earned night of consensual closeness before Saturday dawn -> They enter Beat 167's pre-dawn pier emergency wholly anchored beside one another.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a melodramatic speech about fate or swoon passively.",
                    "original_chosen_reaction": "Tease Damian gently about Beat 1's misspelled Gala seating chart and Beat 50's County-Line Tavern versus watching him lower his eyes beside Leonard Mackey and Arthur Deveaux 800 miles offshore, then initiate unhurried sensual closeness on equal footing.",
                    "new_light_reframe": "Grounds erotic tenderness in genuine shared history, humor, and mutual free will.",
                    "voice_fingerprint_check": "Dry, luminous, anchored Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep quiet peace trading a century of hollow midnight thrill for unhurried presence and chosen belonging beside one unshielded partner.",
                    "whole_life_pressure": "Five hours of sleep left before Henrik relieves the pier watch at four-thirty AM.",
                    "sensory_perceptions": {
                        "sight": "Silver harbor moonlight slanting through mahogany louvers across whitewashed coral plaster and the soft line of Clara's neck and collarbone.",
                        "hearing": "Warm trade wind humming through palm fronds and sailboat halyards chiming across the bay.",
                        "touch_and_kinesthetics": "Warmth of her cheek resting against his clean palm, soft linen slipping smoothly off her shoulder, and steady unhurried heat against his lips.",
                        "smell": "Clean castile soap, warm ocean breeze, and night-blooming jasmine.",
                        "taste": "Soft salt air and warm lips.",
                    },
                    "triggered_memories": ["Beat 1's rain-wet Archive steps where she slipped him Councilman Penn's misspelled Gala seating chart."],
                    "emotions": {
                        "surface_emotion": "Unhurried, quiet devotion",
                        "hidden_underlying_emotion": "Profound stillness knowing he never wants to go back to the man who needed compulsion to keep a room",
                    },
                    "needs": ["Hold Clara close in complete tenderness and rest before Saturday dawn's outer-bar race"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unguarded trust feeling wholly chosen and sovereign without a locket or boundary line between them.",
                    "whole_life_pressure": "Dawn watch comes early at four-thirty AM.",
                    "sensory_perceptions": {
                        "sight": "Moonlight catching the dark curl at Damian's temple and the clean linen folded along his cuff.",
                        "hearing": "Low surf breaking along Nassau's quay and his quiet steady breathing close to her throat.",
                        "touch_and_kinesthetics": "Warmth of his palms settling gently along her waist and spine as his mouth traces slow heat from her lips down to her collarbone.",
                        "smell": "Soap, cedar shutters, and warm Atlantic salt.",
                        "taste": "Warmth and quiet sweetness.",
                    },
                    "triggered_memories": ["Standing in Beat 50's rainy tavern vestibule holding 'Close the ledger' versus watching him honor Arthur Deveaux and Leonard Mackey without being asked."],
                    "emotions": {
                        "surface_emotion": "Luminous, wry tenderness",
                        "hidden_underlying_emotion": "Deep radiant certainty in the life they built together",
                    },
                    "needs": ["Claim this quiet, unhurried hour together before Saturday dawn hits"],
                    "intentions": "Draw Damian cleanly into slow, mutual intimacy until fade-to-black.",
                    "internal_monologue": "From Beat One's wet granite pillar and County-Line Tavern to eight hundred miles past Virginia's seal, he kept every promise without me ever needing to say Close the ledger. No ghosts left in this room tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Patient older-brother vigilance flexing his iced bruised shoulder cleanly under dark linen.",
                    "whole_life_pressure": "Watching Prince George Wharf Slip 9 from a public stone bench two hundred yards west.",
                    "sensory_perceptions": {
                        "sight": "Estrella del Mar's white hull rocking quiet under yellow quay lamps.",
                        "hearing": "Distant harbor waves and night watchman boots.",
                        "touch_and_kinesthetics": "Cool night breeze easing his bruised shoulder.",
                        "smell": "Diesel brine and warm coral.",
                        "taste": "Black coffee from a paper cup.",
                    },
                    "triggered_memories": ["Holding Mill Creek's ridge road while Damian and Clara drove to County-Line Tavern in Season 1."],
                    "emotions": {
                        "surface_emotion": "Calm watchful steadiness",
                        "hidden_underlying_emotion": "Quiet relief hearing his brother finally found an honest home",
                    },
                    "needs": ["Spot any early engine smoke or armored launch pulling up to Slip 9"],
                    "intentions": "Stay on public harbor stone with Isabel until dawn shift.",
                    "internal_monologue": "Quiet harbor for now, though Hugh Albury never waits neatly for six AM when his back hits coral.",
                    "offscreen_activity": "Keeps silent watch over Prince George Wharf Slip 9 beside Isabel Morales's long-lens camera.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Silver moonlight slants across whitewashed coral plaster through wide mahogany louvers while warm trade winds stir pale curtains. Unshielded CLARA leans effortlessly into Damian's clean palm, resting both warm hands lightly against his dark linen collar with dry, radiant tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "deeply_rooted_chosen_devotion -> quiet_unarmored_belonging",
                    },
                    "Damian sets aside soot and courtroom strain to meet unshielded Clara in unhurried, chosen presence before Saturday dawn",
                )
                + "\n\n"
                "CLARA\n"
                "Think back to Beat One on those wet Founders' Archive steps, Damian, when you leaned against limestone with two neat bourbons convinced a crooked smile could talk my coat pocket open, and even County-Line Tavern half a mile east of the stone. Tonight you stood two feet from Arthur Deveaux and Leonard Mackey eight hundred miles offshore, disarmed an iron bar without spilling a drop of blood, and washed soot off honest hands. Come closer.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she tilts her chin up, meeting his lips in a slow, unhurried kiss rich with quiet heat and chosen vulnerability.\n\n"
                "CLARA\n"
                "Slow down now, love. Keep your hands warm right along my waist and ribs while this soft linen slips off my shoulder. Henrik is watching Slip Nine, Vault Nineteen-Twenty-Four-C sits locked under court wax, and every lawyer on Bay Street can wait until sunrise. Right now I want only your mouth tracing unhurriedly along my jaw and throat while the harbor breeze cools our skin.\n\n"
                "Moonlight glides softly across warm skin as Damian's lips move in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms curve softly down his back. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "electrified_new_years_eve_breakthrough -> luminous_unhurried_intimacy",
                    },
                    "Unshielded Clara embraces unhurried, reciprocal consensual intimacy before Saturday dawn's harbor race",
                )
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the sailboat lines chime across the water and all six hours until dawn stay quiet behind our shutters. Zero brass lockets resting cold between us, zero parlor wagers, zero empty midnight hunting when two stubborn adults built something real worth guarding. Nothing left tonight except warm skin, steady breath, your lips lingering gently along my collarbone, your fingers sliding through my hair, and chosen ground. Hold me close until morning.\n\n"
                "Her lips find his again in slow, deep warmth as moonlight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Consensual Adult Intimacy Sequence #1 closes on a crisp HBO fade-to-black six hours before Saturday dawn, while Hugh Albury quietly prepares to break his 6:00 AM manifest schedule early.",
            "prompt": "Cut cleanly across the fade-to-black five hours and twenty-five minutes later to 4:40 AM pre-dawn Saturday, January 2, 2027 as Henrik, Isabel, and Eleanor Marsh burst into the suite warning that Estrella del Mar's diesels just lit up eighty minutes ahead of schedule!",
        },
    }

    # =========================================================================
    # BEAT 167: Four-Forty on the Coral Pier (Saturday, Jan 2, 2027 | 4:40 AM)
    # =========================================================================
    move_167 = (
        "Five hours and twenty-five minutes across the fade-to-black to four-forty dark "
        "Saturday morning inside our quiet harbor suite, I pull my dark linen shirt smoothly "
        "over my shoulders as unshielded Clara buttons my charcoal button-down with folded "
        "cuffs beside two steaming mugs of black coffee just as rapid footsteps hit the "
        "courtyard stair. Unlatching the cedar door cleanly ahead of Henrik, wind-flushed "
        "Isabel Morales waving her glowing night-lens screen, and Eleanor Marsh clutching "
        "Owen Gallagher's notarized recantation, I ask Henrik levelly how many minutes early "
        "Hugh Albury just lit Estrella del Mar's twin diesels."
    )
    beat_167 = {
        "turn_metadata": {
            "beat_id": 167,
            "scene_title": "Four-Forty on the Coral Pier",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-02T04:40:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 4:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "Advances monotonically +5h25m across fade-to-black from 2027-01-01T23:15:00Z to Saturday 2027-01-02T04:40:00Z.",
            "why_cut_here": "Delivers a crisp HBO morning-after cut straight into escalating danger: Albury did not wait for 6:00 AM -- he obtained an overnight corrupt port-clearance override, loaded St. Michaels's original 1864 Maryland Charter Seal plus a forged transfer receipt onto Estrella del Mar, and lit twin diesels eighty minutes early to clear Nassau's outer bar before 6:00 AM courts wake!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Henrik, and Marsh need Justice Malcolm Rolle's signed Emergency Admiralty Writ of Arrest in under forty-five minutes before Estrella del Mar clears Nassau's lighthouse bar; Hugh Albury wants international water before dawn breaks.",
                    "what_if_they_fail": "St. Michaels's original 1864 Maryland Charter Seal disappears onto a Panamanian flag outside Bahamian jurisdiction forever.",
                    "why_now": "Estrella del Mar's twin diesels just lit up at Slip 9 eighty minutes ahead of schedule; it takes roughly sixty minutes to clear inner-harbor buoys to the outer lighthouse bar.",
                },
                "value_charge_flip": "pre_dawn_margin: 80_minutes_buffer -> 55_minutes_dead_sprint_to_justice_rolle",
                "active_opposition_and_clock": "Estrella del Mar warming diesels at Slip 9 right now; ~55 minutes before it crosses Nassau's outer lighthouse bar into international waters.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Justice Malcolm Rolle is asleep at his Shirley Street residence at 4:40 AM while Albury uses a paid holiday port-clearance override to try slipping St. Michaels's seal past the lighthouse bar before sunrise.",
            "pressure_and_dilemma": "Running onto Slip 9 privately to grab St. Michaels's box violates Justice Rolle's Safe-Conduct Order (`trg_nassau_admiralty_escrow_injunction`); waking Justice Rolle at 5:00 AM with airtight paper is the sole lawful path that keeps every trigger intact.",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_foundry_vault_1924c_municipal_seal": (
                    "firing",
                    "Albury is exploiting the trigger's exact Flag-of-Convenience Port Clearance exception to slip St. Michaels's charter out before Monday's show-cause bench!",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Forbids private boarding at Slip 9; forces them straight to Justice Malcolm Rolle's Shirley Street residence for a lawful Commonwealth Writ of Arrest.",
                ),
            }),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her night-vision telephoto lens just caught Hugh Albury carrying St. Michaels's mahogany seal box plus a stamped emergency port-clearance override aboard Estrella del Mar at 4:32 AM",
                        "Her Nassau Tribune night editor already has a live maritime-flight bulletin queued to publish the exact second the yacht casts lines",
                    ],
                    "falsely_believes": [
                        "That Eleanor Marsh will welcome immediate press pressure on the Port Authority"
                    ],
                    "hides": [
                        "Fierce pre-dawn adrenaline knowing this is the biggest maritime scoop of the year"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "She carries Gallagher's notarized recantation, Brooks's Duty Marshal receipt for Vault 1924-C's charred ledger, and Delacroix's initialed Slip 9 manifest",
                        "Justice Malcolm Rolle lives eight minutes up Shirley Street, and waking a Supreme Court Admiralty Justice at 5:00 AM requires spotless, leak-free paper",
                    ],
                    "falsely_believes": [
                        "That Isabel's premature newspaper bulletin might tip Albury's captain to cut anchor lines ten minutes faster"
                    ],
                    "hides": [
                        "Rising territorial tension toward Isabel's independent press wire"
                    ],
                    "must_not_know": [
                        "That Albury is carrying a London Privy Council Crown-Reserve arbitration cable inside his breast pocket"
                    ],
                },
            },
            "cause_and_effect": "Beat 166 (Quiet pre-dawn night after Vault 1924-C's rescue) -> Because Albury learns his 1924 perjury ledger was seized and lights Estrella del Mar's diesels eighty minutes early under a weekend port override -> Clara, Damian, Henrik, Marsh, Brooks, and Isabel race directly to Justice Malcolm Rolle's Shirley Street residence to obtain an emergency Commonwealth Admiralty Writ of Arrest.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Panic and urge Damian to sprint to Slip 9 and stop the boat physically.",
                    "original_chosen_reaction": "Keep ice-calm clarity while grabbing her boots and court folio, explicitly rejecting a private pier raid so Justice Rolle's safe-conduct stays unbroken and steering straight for Shirley Street.",
                    "new_light_reframe": "Shows Clara's matured mastery of lawful strategy.",
                    "voice_fingerprint_check": "Crisp, practical, anchored Clara Reid voice.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Worry aloud about his bruised shoulder slowing them down.",
                    "original_chosen_reaction": "Give the exact minute-by-minute channel math (eight minutes to Shirley Street, twelve to the Marshal dock, fifty-five before Estrella del Mar clears the lighthouse bar) with calm veteran precision.",
                    "new_light_reframe": "Highlights Henrik's tactical discipline.",
                    "voice_fingerprint_check": "Concise, grounded Henrik cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant razor transition from quiet domestic warmth to pre-dawn tactical clarity without losing a shred of restraint.",
                    "whole_life_pressure": "Roughly fifty-five minutes before Estrella del Mar clears Nassau's outer lighthouse buoy.",
                    "sensory_perceptions": {
                        "sight": "Isabel's glowing camera LCD showing Hugh Albury's silhouette stepping up Estrella del Mar's teak gangway carrying St. Michaels's mahogany seal box.",
                        "hearing": "Faint low marine diesel rumble drifting across pre-dawn water from Prince George Wharf.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug left untouched as he slips cleanly into shoes.",
                        "smell": "Fresh dark island roast and cool pre-dawn ocean salt.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Coral Sovereign slip past Fort Sumter's three-mile buoy in Beat 146 -- determined NOT to lose a second harbor bar."],
                    "emotions": {
                        "surface_emotion": "Steely, dry focus",
                        "hidden_underlying_emotion": "Sharp quiet resolve knowing this time they hold the Commonwealth bench on their own side",
                    },
                    "needs": ["Reach Justice Malcolm Rolle's verandah by 5:10 AM with every sealed exhibit intact"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Red-hot investigative urgency running on zero sleep and black tea.",
                    "whole_life_pressure": "Nassau Tribune night desk waiting for her green light to push the breaking harbor wire.",
                    "sensory_perceptions": {
                        "sight": "Clara calm in Damian's rolled charcoal linen shirt swiftly pulling on canvas shoes beside her archival satchel.",
                        "hearing": "Marsh already snapping orders about keeping the port wire quiet.",
                        "touch_and_kinesthetics": "Cool aluminum camera strap cutting lightly across her collar.",
                        "smell": "Salt mist and roasted coffee.",
                        "taste": "Strong dark tea.",
                    },
                    "triggered_memories": ["Running her Sunday Extra right past Grant Whitaker's lawyers in Season 2."],
                    "emotions": {
                        "surface_emotion": "Brisk, unbought urgency",
                        "hidden_underlying_emotion": "Growing bristles hearing Marsh assume press silence",
                    },
                    "needs": ["Get Justice Rolle's arrest writ moving AND publish the corrupt port-clearance story independently"],
                    "intentions": "Show Clara the Slip 9 frames and drive straight behind them to Shirley Street.",
                    "internal_monologue": "Eighty minutes early with a holiday clearance stamp signed by an assistant port deputy who owns a Bayshore condo. Eleanor Marsh is about to try telling me to sit on my own wire, and she is going to learn fast I do not take orders from Baltimore.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Disciplined harbor calculation balancing his bruised shoulder effortlessly.",
                    "whole_life_pressure": "Car already idling outside the lane with Vivienne and Owen Gallagher waiting in the back seat.",
                    "sensory_perceptions": {
                        "sight": "Clara's steady unhurried competence grabbing the right folders without dropping a sheet.",
                        "hearing": "Pre-dawn roosters and distant diesel engines idling on the quay.",
                        "touch_and_kinesthetics": "Stiff shoulder already settling loose in warm coastal air.",
                        "smell": "Coffee and tropical salt mist.",
                        "taste": "Dry focus.",
                    },
                    "triggered_memories": ["Standing on Charleston's wet loading bay in Beat 144 sixty minutes too late."],
                    "emotions": {
                        "surface_emotion": "Calm, clipped precision",
                        "hidden_underlying_emotion": "Grim satisfaction having kept watch all night so Albury did not slip away unseen",
                    },
                    "needs": ["Get everyone straight into the car for Shirley Street right now"],
                    "intentions": "Lay out the exact fifty-five-minute channel window and lead them down the stairs.",
                    "internal_monologue": "Good thing Isabel and I stayed on that seawall past four. Fifty-five minutes until the lighthouse bar; eight minutes to Justice Rolle's front steps.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Zero-panic clarity shaped by two seasons of beat-the-clock hearings.",
                    "whole_life_pressure": "Changing quickly out of Damian's linen shirt into field wool while locking every exhibit into one folder.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury's unmistakable cream cuff lifting St. Michaels's mahogany seal box onto the yacht on Isabel's camera display.",
                        "hearing": "Eleanor Marsh tapping her knuckles anxiously against the cedar doorjamb.",
                        "touch_and_kinesthetics": "Warm linen sleeve pushed back while she buckles her leather folio.",
                        "smell": "Fresh coffee and cool pre-dawn air.",
                        "taste": "Rich island roast.",
                    },
                    "triggered_memories": ["Waking up after Beat 151 and Beat 158 straight into courtroom daylight."],
                    "emotions": {
                        "surface_emotion": "Razor-clear readiness",
                        "hidden_underlying_emotion": "Steady grounded warmth from last night powering pure decisive action",
                    },
                    "needs": ["Wake Justice Rolle cleanly on Shirley Street without breaching safe-conduct"],
                    "intentions": "Confirm every exhibit is in hand and move straight to the car.",
                    "internal_monologue": "Not a private pier raid, not one inch outside safe-conduct. Three sealed proofs straight onto Malcolm Rolle's porch at five-ten sharp, and this time Commonwealth marshals close the bar.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - PRE-DAWN\n\n"
                "Indigo pre-dawn mist hovers beyond open louvers. Unshielded CLARA, wearing Damian's rolled charcoal linen shirt beside two steaming coffee mugs, steps swiftly to her archival satchel as HENRIK, wind-flushed ISABEL, and ELEANOR MARSH hurry through the unlatched cedar door. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "nassau_harbor_suite",
                        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket",
                        "emotional": "luminous_unhurried_intimacy -> razor_pre_dawn_readiness",
                    },
                    "Clara transitions seamlessly from morning-after calm into pre-dawn maritime interception",
                )
                + "\n\n"
                "HENRIK\n"
                "Eighty minutes early, Damian. Estrella del Mar lit twin diesels at Slip Nine at four-thirty-two sharp, right after Gavin Pratt warned Hugh Albury we pulled Vault Nineteen-Twenty-Four-C's ledger out of the fire. Even cutting corners through inner buoys, she needs roughly fifty-five minutes to clear Nassau's outer lighthouse bar.\n\n"
                "ISABEL tilts her glowing camera screen straight into the lamplight.\n\n"
                "ISABEL\n"
                "Captured four minutes ago from the public quay wall: Hugh Albury walking up Estrella del Mar's gangway carrying St. Michaels's mahogany charter seal box AND a weekend Flag-of-Convenience Port Clearance Waiver signed by an assistant harbor deputy whose condo carries a Bayshore mortgage! My Nassau Tribune night editor is ten minutes from breaking that live!\n\n"
                "ELEANOR MARSH\n"
                "Hold that press wire until Justice Malcolm Rolle signs our Admiralty Arrest Writ, Miss Morales! If your bulletin flashes onto a radio bridge before the marshal cutter clears its slip, Albury cuts mooring lines early!\n\n"
                "ISABEL\n"
                "Do not give editorial orders inside a hotel suite, Registrar Marsh; we settle that on Shirley Street! My four-paper Atlantic bureau and the Nassau Tribune already verified that assistant deputy's condo mortgage twice before dawn, and nobody buries public harbor corruption on my desk. Right now my car is already pointing uphill!\n\n"
                "CLARA swaps smoothly into her travel coat without dropping a single beat, checking three crisp folders inside her leather folio.\n\n"
                "CLARA\n"
                "Nobody raids Slip Nine privately; one unauthorized boot on that gangway voids Justice Rolle's Safe-Conduct Order and hands Albury the whole coast. We hold three airtight proofs right here: Duty Marshal Receipt Twenty-Twenty-Seven-A-D-M-Zero-One for the charred nineteen-twenty-four ledger and cancelled eighteen sixty-four voucher, Owen Gallagher's notarized recantation, and Victor Delacroix's initialed Slip Nine manifest. Vivienne, Owen, and Julian are waiting downstairs beside Nadia Bethel; eight minutes up Shirley Street, and we wake Justice Malcolm Rolle at five-ten sharp before Estrella del Mar clears the inner buoys!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Hugh Albury lit Estrella del Mar's diesels eighty minutes early under a compromised weekend port-clearance override, carrying St. Michaels's original 1864 Charter Seal toward Nassau's outer lighthouse bar while Eleanor Marsh and Isabel clash over Isabel's live press wire.",
            "prompt": "Advance thirty-two minutes to 5:12 AM at Justice Malcolm Rolle's Shirley Street colonial verandah study, letting the three sealed uncoerced exhibits speak while Marsh and Isabel collide cleanly in front of the judge and Justice Rolle signs the Emergency Admiralty Writ of Arrest.",
        },
    }

    # =========================================================================
    # BEAT 168: The Duty Justice's Ink (Saturday, Jan 2, 2027 | 5:12 AM)
    # =========================================================================
    move_168 = (
        "Thirty-two minutes later at five-twelve pre-dawn Saturday morning on the candle-"
        "bright mahogany verandah study of Justice Malcolm Rolle's Shirley Street residence, "
        "I stand motionless beside Henrik by the open louver rail with both hands open and "
        "zero compulsion across one hundred and four straight beats as unshielded Clara, "
        "Eleanor Marsh, Julian Brooks, Nadia Bethel, and Owen Gallagher lay three sealed "
        "exhibits flat across the waking Justice's cedar blotter. Staying completely silent "
        "while Eleanor Marsh snaps sharply at Isabel Morales's live press phone right in front "
        "of the sixty-three-year-old Commonwealth judge, I watch Justice Rolle's dark eyes "
        "move slowly from the scorched nineteen-twenty-four foundry copy straight to St. "
        "Michaels's notarized recantation."
    )
    beat_168 = {
        "turn_metadata": {
            "beat_id": 168,
            "scene_title": "The Duty Justice's Ink",
            "location_id": "loc_justice_rolle_verandah_study",
            "in_world_timestamp": "2027-01-02T05:12:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 5:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "32 minutes",
            "calendar_check": "Advances monotonically +32m from 2027-01-02T04:40:00Z to 2027-01-02T05:12:00Z; grounded at Justice Rolle's Shirley Street residence with ~25 minutes before Estrella del Mar reaches the outer bar.",
            "why_cut_here": "Pays off every single lawful exhibit gathered across Beats 161-165 directly under Justice Malcolm Rolle's uncompromising Commonwealth authority, delivers sharp unvarnished friction between Marsh and Isabel, and launches the lawful Admiralty Marshal Cutter intercept toward Nassau's outer lighthouse bar!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Marsh, and Gallagher need Justice Malcolm Rolle to sign an Emergency In Rem Admiralty Writ of Arrest & Outer-Bar Blockade Order immediately; Justice Rolle demands indisputable primary proof before halting a Panamanian-flagged vessel before dawn.",
                    "what_if_they_fail": "Estrella del Mar clears Nassau's lighthouse buoy into open Atlantic international waters in twenty-five minutes carrying St. Michaels's original 1864 seal.",
                    "why_now": "Twenty-five minutes remain until Estrella del Mar clears Hog Island lighthouse bar.",
                },
                "value_charge_flip": "albury_legal_shield: 120h_stay_advantage -> shattered_by_emergency_admiralty_arrest_writ",
                "active_opposition_and_clock": "25 minutes until Estrella del Mar clears Nassau's outer bar; Marshal Cutter Providence waiting at the quay.",
                "someone_behaves_badly": "Eleanor Marsh snaps imperiously at Isabel Morales right inside Justice Rolle's study ordering her to kill her Nassau Tribune bulletin, and Isabel fires straight back refusing to let Baltimore censor an independent Atlantic desk.",
            },
            "core_problem": "Halting a foreign-flagged yacht before dawn requires overwhelming proof of fraud and judicial contempt, not coastal grievances.",
            "pressure_and_dilemma": "Justice Rolle hates being rushed at 5:00 AM, yet reading the charred May 1924 Casting Ledger beside Owen Gallagher's live presence and Isabel's port-deputy mortgage proof leaves Albury's contempt undeniable.",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_foundry_vault_1924c_municipal_seal": (
                    "firing",
                    "The rescued charred May 18, 1924 Casting Ledger and cancelled 1864 voucher prove Albury committed perjury in Rolle's own courtroom, neutralizing his weekend Flag-of-Convenience waiver!",
                ),
                "trg_bay_street_bloodline_counter_bond": (
                    "firing",
                    "Owen Gallagher stands live before Justice Rolle confirming his notarized recantation wholly uncoerced, gutting Albury's St. Michaels cross-collateral trap.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Spotless safe-conduct compliance earns Justice Rolle's immediate Emergency In Rem Writ of Arrest dispatching Marshal Captain Warren Knowles.",
                ),
            }),
            "who_knows_what": {
                "npc_justice_rolle": {
                    "knows": [
                        "Hugh Albury committed brazen courtroom perjury with his 1924 Loss-Replacement Certificate, ordered Vault 1924-C burned on New Year's morning, coerced Owen Gallagher via $6.4M seawall bonds, and just used a conflicted assistant port deputy to run St. Michaels's charter out to sea before sunrise",
                        "His Emergency In Rem Admiralty Writ of Arrest authorizes Marshal Captain Warren Knowles and Harbor Pilot Captain Trevor Hepburn to close Nassau's outer bar light and board Estrella del Mar inside Bahamian territorial water",
                    ],
                    "falsely_believes": [
                        "That arresting Estrella del Mar cleanly inside Nassau's bar will bring Albury down without London Privy Council complications"
                    ],
                    "hides": [
                        "Cold, incandescent judicial fury that Hugh Albury treated the Supreme Court of the Bahamas like a private Bay Street parlor"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her Nassau Tribune co-wire exposes the assistant port deputy's Bayshore condo mortgage the moment Justice Rolle's cutter clears the quay",
                        "Justice Rolle actually appreciates crisp press accountability outside his sub judice chambers",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Sharp satisfaction watching Marsh get quietly checked by Justice Rolle's dry smile"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 167 (Albury lit Estrella del Mar's diesels 80 minutes early with a compromised port clearance) -> Because Clara, Nadia Bethel, Brooks, Gallagher, and Isabel present airtight uncoerced proof to Justice Malcolm Rolle at 5:12 AM -> Justice Rolle signs the Emergency In Rem Admiralty Writ of Arrest and dispatches Marshal Captain Warren Knowles and Pilot Captain Trevor Hepburn straight to Nassau's outer bar.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_justice_rolle",
                    "obvious_cliche_reaction": "Explode in loud theatrical rage.",
                    "original_chosen_reaction": "Stay frighteningly quiet in his dark wool robe, put on his spectacles slowly, check every raised notary and Duty Marshal seal with glacial thoroughness, mildly check Marsh's lecture to Isabel, and sign the Writ of Arrest with one lethal stroke of black ink.",
                    "new_light_reframe": "Makes Justice Rolle one of the sharpest prestige-TV jurists in the series.",
                    "voice_fingerprint_check": "Austere, dry, razor-measured Commonwealth High Court voice.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Politely agree to wait for Eleanor Marsh's permission.",
                    "original_chosen_reaction": "Fire back crisp press sovereignty straight at Marsh in front of Justice Rolle while voluntarily setting her own 5:35 AM publication embargo strictly on journalistic judgment.",
                    "new_light_reframe": "Preserves Isabel's fierce independence across all three seasons.",
                    "voice_fingerprint_check": "Unbought, punchy investigative bureau-chief voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet deep amusement watching unbought human law and an incorruptible judge move faster than violence ever could.",
                    "whole_life_pressure": "Twenty-five minutes left to reach Admiralty Quay and catch Estrella del Mar inside the lighthouse buoy.",
                    "sensory_perceptions": {
                        "sight": "Justice Rolle's black fountain pen scratching decisive strokes across heavy cream Commonwealth vellum under brass desk light.",
                        "hearing": "Justice Rolle's quiet phone call snapping Marshal Captain Warren Knowles onto Cutter Providence.",
                        "touch_and_kinesthetics": "Warm trade air drifting past louvered doors and Clara's calm glance across the study.",
                        "smell": "Beeswax polish, old law calfskin, and dark morning tea.",
                        "taste": "Warm humid breeze.",
                    },
                    "triggered_memories": ["Judge Arthur Halstead striking his gavel cleanly in Season 2 Hearing Room One."],
                    "emotions": {
                        "surface_emotion": "Still, watchful admiration",
                        "hidden_underlying_emotion": "Fierce satisfaction watching 104 straight zero-compulsion beats deliver an unstoppable judicial hammer",
                    },
                    "needs": ["Board Cutter Providence with Marshal Knowles before Estrella del Mar clears the lighthouse buoy"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_justice_rolle",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold Commonwealth pride outraged that Hugh Albury committed perjury in his courtroom and tried burning subpoenaed records.",
                    "whole_life_pressure": "Awoken at five AM on a holiday Saturday with twenty-five minutes to stop a foreign-flagged vessel before international water.",
                    "sensory_perceptions": {
                        "sight": "Duty Marshal seal 2027-ADM-01 atop Brooks's charred May 1924 folio, Notary Deveaux's raised stamp on Gallagher's recantation, and Isabel's clear telephoto print of St. Michaels's box going up the gangway.",
                        "hearing": "Marshal Captain Warren Knowles confirming Cutter Providence engines hot at Prince George dock.",
                        "touch_and_kinesthetics": "Heavy silver fountain pen smooth against embossed court parchment.",
                        "smell": "Soot clinging faintly to the laminated evidence copy and fresh Earl Grey.",
                        "taste": "Bitter hot tea.",
                    },
                    "triggered_memories": ["Hugh Albury bowing smoothly across his green baize three days ago swearing his 1924 certificate was honest."],
                    "emotions": {
                        "surface_emotion": "Glacial judicial authority",
                        "hidden_underlying_emotion": "Cold lethal disgust at Hugh Albury treating the Bahamas Supreme Court like a private club",
                    },
                    "needs": ["Arrest Estrella del Mar cleanly inside Nassau's outer bar before international waters"],
                    "intentions": "Sign the Emergency In Rem Writ of Arrest and order Captain Hepburn to drop Nassau's outer harbor bar light red.",
                    "internal_monologue": "Hugh Albury stood beneath my royal crest swearing a nineteen-twenty-four forgery was a parlor duplicate, burned a municipal vault on New Year's Day, and bribed a port clerk to run a subpoenaed charter past Hog Island lighthouse. Not in my harbor.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "High-stakes institutional anxiety colliding sharply with Isabel Morales's unbought press independence.",
                    "whole_life_pressure": "St. Michaels's physical 1864 seal is literally heading out to open ocean.",
                    "sensory_perceptions": {
                        "sight": "Justice Rolle stamping crimson Admiralty wax onto the emergency Writ of Arrest.",
                        "hearing": "Isabel pushing back without blinking an inch.",
                        "touch_and_kinesthetics": "Cold leather folio edge firm under her fingers.",
                        "smell": "Beeswax, old ink, and sea breeze.",
                        "taste": "Dry adrenaline.",
                    },
                    "triggered_memories": ["Standing on Charleston's rainy pier watching Coral Sovereign clear Fort Sumter."],
                    "emotions": {
                        "surface_emotion": "Tight, imperious urgency",
                        "hidden_underlying_emotion": "Fierce relief watching Justice Rolle's red wax seal drop",
                    },
                    "needs": ["Get onto Marshal Knowles's cutter right now before the lighthouse buoy passes"],
                    "intentions": "Demand press restraint from Isabel, accept Justice Rolle's writ, and sprint for the wharf.",
                    "internal_monologue": "Isabel Morales is impossible to manage and probably right twice as often as she is reckless. Never mind; Malcolm Rolle just signed the arrest writ.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce professional boundary refusing to let any registrar or billionaire dictate her newsroom clock.",
                    "whole_life_pressure": "Balancing live breaking deadlines with ensuring her photography covers the harbor intercept.",
                    "sensory_perceptions": {
                        "sight": "Justice Rolle's faint dry smile acknowledging her independent press clause.",
                        "hearing": "Marsh biting back a sharp retort as the judge picks up his red telephone.",
                        "touch_and_kinesthetics": "Warm phone vibrating with her Nassau Tribune co-editor.",
                        "smell": "Earl Grey and pre-dawn hibiscus.",
                        "taste": "Sharp triumph.",
                    },
                    "triggered_memories": ["Clara and Damian respecting her press independence since Season 1 Beat 55."],
                    "emotions": {
                        "surface_emotion": "Blistering press independence",
                        "hidden_underlying_emotion": "Pure electric thrill heading straight for Nassau's outer bar",
                    },
                    "needs": ["Hold her own editorial line cleanly and board the press launch behind Marshal Knowles"],
                    "intentions": "Shut down Marsh's censorship attempt cleanly and set her own 5:35 AM press drop.",
                    "internal_monologue": "Nobody edits my Atlantic bureau wire, least of all Baltimore. I hold my own five-thirty-five drop strictly because I want the harbor arrest photo on page one right beside the port-deputy mortgage.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. JUSTICE MALCOLM ROLLE'S VERANDAH STUDY - PRE-DAWN\n\n"
                "Brass desk light washes cedar shelves. Wearing a dark wool robe over crisp shirt cuffs, JUSTICE MALCOLM ROLLE inspects Duty Marshal Receipt 2027-ADM-01, Notary Deveaux's embossed recantation, and ISABEL's Slip 9 night photograph beside unshielded CLARA, ELEANOR MARSH, NADIA BETHEL, OWEN GALLAGHER, and JULIAN BROOKS while Damian and HENRIK hold motionless distance by the louver rail.\n\n"
                "ELEANOR MARSH\n"
                "Kill that Nassau Tribune bulletin immediately, Miss Morales! One premature radio flash tips Hugh Albury's bridge to cut lines before our marshal clears the quay!\n\n"
                "ISABEL\n"
                "Do not edit my bureau wire in front of a Supreme Court bench, Registrar Marsh! I am not Baltimore's court clerk, and Justice Rolle's own Tuesday order exempted independent press outside chambers! I am holding publication until five-thirty-five strictly on my own journalistic judgment so my front page carries BOTH the corrupt port-deputy mortgage AND your arrest!\n\n"
                "JUSTICE MALCOLM ROLLE lifts one dry hand without raising his voice, silencing both women cleanly.\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Quite enough, Registrar; Miss Morales read my Tuesday order more accurately than you did. Mr. Gallagher, look me squarely in the eye: you swore this recantation wholly unforced by anyone in this room?\n\n"
                "OWEN GALLAGHER\n"
                "Wholly of my own free will, My Lord. Hugh Albury threatened St. Michaels's seawall bonds to force my pen, and he ordered Vault Nineteen-Twenty-Four-C burned on New Year's morning to bury the real cancelled eighteen sixty-four voucher.\n\n"
                "Justice Rolle removes his spectacles once, glacial Commonwealth steel settling across his face as he uncorks black ink and signs an embossed red-ribboned parchment with crisp finality. "
                + sc(
                    "W",
                    "object",
                    "obj_nassau_emergency_arrest_writ",
                    100,
                    {
                        "ownership_possession": "bahamas_admiralty_marshal_knowles",
                        "spatial_location": "justice_rolle_verandah_study",
                        "physical_condition": "signed_in_rem_admiralty_writ_of_arrest_and_outer_bar_blockade_order",
                    },
                    "Justice Malcolm Rolle signs an Emergency In Rem Admiralty Writ of Arrest and Outer-Bar Blockade Order halting Estrella del Mar inside Bahamian territorial water",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Hugh Albury committed perjury beneath my royal crest, burned subpoenaed municipal records, and abused a conflicted port deputy to run an eighteen sixty-four charter past Hog Island lighthouse. Emergency In Rem Admiralty Writ of Arrest signed at five-fourteen AM! Marshal Captain Warren Knowles is warming Cutter Providence at Admiralty Quay right now, and I am ordering Harbor Pilot Captain Trevor Hepburn to drop the outer lighthouse bar light red immediately. Go catch my boat, Miss Reid; zero private force on Bahamian water, let my Marshal arrest her under the flag!\n\n"
                "CLARA\n"
                "Twenty-four minutes to the outer bar, Damian! Let us move!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Justice Malcolm Rolle signed an Emergency In Rem Admiralty Writ of Arrest and ordered Harbor Pilot Captain Trevor Hepburn to drop Nassau's outer lighthouse bar light red, sending Marshal Captain Warren Knowles aboard Cutter Providence with twenty-four minutes to stop Estrella del Mar before open ocean.",
            "prompt": "Advance twenty-six minutes to 5:38 AM Saturday morning aboard Bahamian Admiralty Marshal Cutter Providence racing toward Hog Island lighthouse bar beside unshielded Pilot Captain Trevor Hepburn and Marshal Knowles to cut off Estrella del Mar inside Bahamian territorial water.",
        },
    }

    return [
        (move_165, beat_165),
        (move_166, beat_166),
        (move_167, beat_167),
        (move_168, beat_168),
    ]


def _build_chunk_13_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 169-172 (Before the Lighthouse Buoy, Boarding Under Commonwealth Flag, The Crown-Reserve Trump Card, Remand in Mahogany)."""

    # =========================================================================
    # BEAT 169: Before the Lighthouse Buoy (Saturday, Jan 2, 2027 | 5:38 AM)
    # =========================================================================
    move_169 = (
        "Twenty-six minutes later at five-thirty-eight pre-dawn Saturday morning across "
        "wind-whipped indigo swell three hundred yards shy of Nassau's Hog Island lighthouse "
        "bar, I brace calmly beside unshielded Clara and Henrik on the spray-wet bow deck of "
        "Bahamian Admiralty Marshal Cutter Providence with both hands flat on the iron rail "
        "and zero compulsion across one hundred and five straight beats. Standing two yards "
        "clear of unshielded Harbor Bar Pilot Captain Trevor Hepburn and Admiralty Marshal "
        "Captain Warren Knowles as red harbor blockade beacons flash bright across the "
        "gleaming white hull of Panamanian courier yacht Estrella del Mar, I watch Eleanor "
        "Marsh, Vivienne Hargrave, and Owen Gallagher lock straight onto Hugh Albury's bridge."
    )
    beat_169 = {
        "turn_metadata": {
            "beat_id": 169,
            "scene_title": "Before the Lighthouse Buoy",
            "location_id": "loc_nassau_outer_bar_cutter_providence",
            "in_world_timestamp": "2027-01-02T05:38:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 5:38 AM",
        },
        "author_simulation": {
            "time_step_duration": "26 minutes",
            "calendar_check": "Advances monotonically +26m from 2027-01-02T05:12:00Z to 2027-01-02T05:38:00Z; grounded aboard Marshal Cutter Providence 300 yards inside Nassau's outer lighthouse bar.",
            "why_cut_here": "Deliberately mirrors and inverses Beat 145 (Fort Sumter's three-mile chase): where Celeste Bain previously halted Coast Guard boarding with a diplomatic pouch, now Justice Malcolm Rolle's Emergency In Rem Admiralty Writ of Arrest AND Captain Hepburn's red outer-bar beacon strip Estrella del Mar of every flag-of-convenience excuse inside Bahamian territorial water!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marshal Captain Warren Knowles and Harbor Pilot Trevor Hepburn want Estrella del Mar's Panamanian skipper to cut twin diesels inside the lighthouse bar under Commonwealth Writ of Arrest; Hugh Albury's bridge wants to bluff past the buoy using their compromised port-clearance waiver.",
                    "what_if_they_fail": "If Estrella del Mar bolts 300 yards past the bar light into open Atlantic water, Bahamian admiralty marshals lose summary boarding jurisdiction.",
                    "why_now": "Three hundred yards and less than four minutes separate Estrella del Mar from open international Atlantic water.",
                },
                "value_charge_flip": "harbor_bar_chase: beat_145_defeat_echo -> lawful_commonwealth_intercept_triumph",
                "active_opposition_and_clock": "300 yards to Hog Island lighthouse outer buoy; Estrella del Mar's captain wavering on VHF Channel 16.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "A Panamanian captain paid heavily by Bayshore has to choose in ninety seconds between running a red Bahamian harbor blockade under Justice Rolle's arrest writ or cutting engines and surrendering his passenger.",
            "pressure_and_dilemma": "Once again Damian could clear thirty feet across black swell without effort, yet letting Captain Hepburn and Marshal Knowles win purely on Bahamian maritime law keeps all 105 zero-compulsion beats intact.",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_hearth_threshold_covenant": (
                    "firing",
                    "105th straight zero-compulsion beat: Damian stands empty-handed two yards from unshielded Pilot Captain Trevor Hepburn and Marshal Knowles.",
                ),
                "trg_foundry_vault_1924c_municipal_seal": (
                    "firing",
                    "Justice Rolle's arrest writ voids Albury's weekend Flag-of-Convenience Port Clearance Waiver live on VHF Channel 16.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Spotless safe-conduct compliance brings full Bahamian Admiralty Marshal firepower directly across Albury's bow.",
                ),
            }),
            "who_knows_what": {
                "npc_warren_knowles": {
                    "knows": [
                        "He holds Justice Malcolm Rolle's red-waxed Emergency In Rem Admiralty Writ of Arrest authorizing forcible harbor blockade and immediate boarding of Estrella del Mar inside Bahamian territorial water",
                        "Running a red Bahamian lighthouse bar beacon puts Estrella del Mar's captain under Royal Bahamas Defence Force interception within ten minutes",
                    ],
                    "falsely_believes": [
                        "This is strictly a high-value heritage-document smuggling arrest"
                    ],
                    "hides": [
                        "Crisp veteran satisfaction seeing Bay Street billionaires finally answer to the harbour flag"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_trevor_hepburn": {
                    "knows": [
                        "His harbor pilot tower just switched Hog Island outer bar to red blockade status on Justice Rolle's direct signature",
                        "No commercial Panamanian skipper risks losing his master's license and hull insurance by ramming a closed Commonwealth harbor channel",
                    ],
                    "falsely_believes": [
                        "None; pure maritime law and practical seamanship"
                    ],
                    "hides": [
                        "Quiet Bahamian pride watching a corrupt assistant deputy's holiday waiver torn up on open VHF"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian or vervain"
                    ],
                },
            },
            "cause_and_effect": "Beat 168 (Justice Rolle signed the Emergency In Rem Writ of Arrest and ordered the outer bar light dropped red) -> Because Marshal Captain Warren Knowles and Pilot Captain Trevor Hepburn broadcast Justice Rolle's arrest writ and hull-forfeiture warning on VHF Channel 16 three hundred yards inside the lighthouse buoy -> Estrella del Mar's Panamanian captain refuses Albury's bribe and kills both twin diesels dead in the water.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_warren_knowles",
                    "obvious_cliche_reaction": "Fire warning shots across the bow like an action movie.",
                    "original_chosen_reaction": "Read Justice Rolle's exact In Rem Admiralty Writ serial and Lloyd's maritime hull-forfeiture consequences calmly over VHF Channel 16 so the Panamanian captain makes an immediate cold commercial decision to cut engines.",
                    "new_light_reframe": "Grounds the intercept in realistic maritime economics and admiralty law.",
                    "voice_fingerprint_check": "Steady, authoritative Bahamian Admiralty Marshal cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Cheer loudly as the yacht slows.",
                    "original_chosen_reaction": "Note the exact quiet symmetry with Charleston's Fort Sumter chase five nights ago, keeping her eye razor-fixed on Hugh Albury emerging calm on the white aft deck.",
                    "new_light_reframe": "Signals immediately that Albury is not beaten yet.",
                    "voice_fingerprint_check": "Composed, sharp Clara Reid voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic amusement tasting the exact mirror image of Fort Sumter's fog five nights earlier, won strictly by lawful ink.",
                    "whole_life_pressure": "Cold salt spray soaking his linen sleeves as Cutter Providence eases alongside Estrella del Mar's teak stern.",
                    "sensory_perceptions": {
                        "sight": "Red lighthouse bar beacons flashing bright across white fiberglass as Estrella del Mar's twin exhaust plumes drop suddenly quiet.",
                        "hearing": "Marshal Knowles's crisp VHF voice cutting across pre-dawn surf and Isabel's press skiff chugging fifty yards astern.",
                        "touch_and_kinesthetics": "Pitching steel deck steady beneath his boots and Clara's calm sleeve pressing against his forearm.",
                        "smell": "Warm marine diesel, Atlantic brine, and dawn humidity.",
                        "taste": "Sharp ocean salt.",
                    },
                    "triggered_memories": ["Standing on Pilot Cutter Ashley in Beat 145 watching Coral Sovereign slip past Fort Sumter's red buoy."],
                    "emotions": {
                        "surface_emotion": "Dry, steely satisfaction",
                        "hidden_underlying_emotion": "Alert wariness seeing Hugh Albury step onto the aft deck far too calmly for a cornered man",
                    },
                    "needs": ["Board cleanly behind Marshal Knowles and keep every witness eye on Albury's hands"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_warren_knowles",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp professional pride executing a Supreme Court bench warrant cleanly on open water.",
                    "whole_life_pressure": "Coordinating boarding lines in two-foot harbor swell before dawn traffic wakes.",
                    "sensory_perceptions": {
                        "sight": "Estrella del Mar's Panamanian captain leaning out the wheelhouse waving both open palms in surrender.",
                        "hearing": "Twin marine diesels dropping to idle neutral.",
                        "touch_and_kinesthetics": "Wet hemp mooring line firm inside his gloved hand.",
                        "smell": "Diesel exhaust and salt spray.",
                        "taste": "Briny mist.",
                    },
                    "triggered_memories": ["Serving three offshore asset arrests in Nassau channel during the 2021 banking crash."],
                    "emotions": {
                        "surface_emotion": "Unflappable maritime command",
                        "hidden_underlying_emotion": "Quiet satisfaction catching a Bay Street giant inside the lighthouse buoy",
                    },
                    "needs": ["Secure the yacht's aft deck cleanly and inventory St. Michaels's mahogany seal box under writ"],
                    "intentions": "Broadcast final boarding notice and step across the rail with his deputies.",
                    "internal_monologue": "Lloyd's hull forfeiture stops a Panamanian master faster than a cannon every single time. Engines dead in the water, three hundred yards inside our bar.",
                },
                {
                    "character_id": "npc_trevor_hepburn",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran Bahamian bar-pilot authority keeping both hulls clear of coral shoals.",
                    "whole_life_pressure": "First dawn cruise liner due at Nassau outer pilot station at seven AM.",
                    "sensory_perceptions": {
                        "sight": "Red lighthouse bar light pulsing steady off the starboard bow.",
                        "hearing": "Estrella del Mar acknowledging stand-down on Channel 16.",
                        "touch_and_kinesthetics": "Brass throttle lever smooth under his palm as he eases Providence alongside.",
                        "smell": "Clean sea air and warm engine oil.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Holding Nassau bar through twenty winter squalls."],
                    "emotions": {
                        "surface_emotion": "Easy, steady competence",
                        "hidden_underlying_emotion": "Dry amusement hearing a Bay Street waiver voided in thirty seconds flat",
                    },
                    "needs": ["Hold Providence cleanly alongside Estrella del Mar's starboard quarter for safe boarding"],
                    "intentions": "Bring Cutter Providence smoothly onto Estrella del Mar's fenders.",
                    "internal_monologue": "No holiday waiver signed by a junior port clerk beats Justice Malcolm Rolle's red wax inside my channel. Holding steady on her quarter, Warren.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor clarity catching both the victory and the chilling composure on Hugh Albury's face thirty feet away.",
                    "whole_life_pressure": "Keeping the laminated copy of Vault 1924-C's charred ledger bone-dry inside her coat.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury standing completely unruffled in immaculate cream linen beside St. Michaels's mahogany box as dawn turns the eastern sky pale rose.",
                        "hearing": "Rubber fenders squeaking against white fiberglass as both hulls touch.",
                        "touch_and_kinesthetics": "Warm salt spray on her cheek and steady wind at her unshielded throat.",
                        "smell": "Ocean brine, diesel, and faint bitter vervain drifting off Albury's deck.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Watching Celeste Bain lift Diplomatic Pouch 407 off Fort Sumter five nights ago."],
                    "emotions": {
                        "surface_emotion": "Alert, clear-eyed poise",
                        "hidden_underlying_emotion": "Cold tactical prickle noting Hugh Albury is not reaching for a phone -- he is smiling",
                    },
                    "needs": ["Watch Marshal Knowles recover St. Michaels's seal cleanly and anticipate whatever Albury still holds in his pocket"],
                    "intentions": "Step cleanly onto Estrella del Mar behind Marshal Knowles beside Marsh and Owen Gallagher.",
                    "internal_monologue": "Five nights ago in Charleston fog they beat us to the buoy. Today Commonwealth law stopped them three hundred yards short, yet look at Hugh Albury standing there in clean cream linen; a beaten man does not stand that still.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU OUTER BAR CUTTER PROVIDENCE - PRE-DAWN\n\n"
                "Red lighthouse blockade beacons pulse bright across indigo chop three hundred yards shy of Hog Island buoy. Unshielded Pilot CAPTAIN TREVOR HEPBURN, forty-nine, swings Admiralty Cutter Providence parallel to Panamanian yacht Estrella del Mar as MARSHAL CAPTAIN WARREN KNOWLES, fifty-one, keys his VHF bullhorn beside Damian, unshielded CLARA, HENRIK, ELEANOR MARSH, VIVIENNE HARGRAVE, and OWEN GALLAGHER.\n\n"
                "MARSHAL CAPTAIN WARREN KNOWLES\n"
                "Motor Yacht Estrella del Mar, this is Bahamas Supreme Court Admiralty Marshal Captain Warren Knowles! Justice Malcolm Rolle has vacated your weekend port-clearance override and issued Emergency In Rem Admiralty Writ of Arrest Two-Zero-Two-Seven-Zero-Four! Hog Island outer bar is closed red; cross that buoy under active court arrest and your Panamanian hull forfeits under Commonwealth law AND Lloyd's maritime bond voidance! Cut twin engines immediately!\n\n"
                "Estrella del Mar's VHF crackles sharp as her Panamanian skipper peers down from the lit bridge.\n\n"
                "PANAMANIAN SKIPPER (V.O.)\n"
                "Copy, Admiralty Marshal! Nobody pays me enough to lose my master's ticket and hull insurance over Bay Street luggage! Killing twin diesels right now, three hundred yards inside the bar, preparing starboard ladder for boarding!\n\n"
                "White exhaust plumes fade instantly into silence across dark swell. CAPTAIN TREVOR HEPBURN eases Providence neatly onto the yacht's rubber fenders with dry Bahamian poise.\n\n"
                "CAPTAIN TREVOR HEPBURN\n"
                "Clean stop inside territorial water, Warren; no harbor clerk's holiday stamp beats Justice Rolle's red wax inside my channel. Boarding fenders locked steady.\n\n"
                "OWEN GALLAGHER grips the wet iron rail tightly, watching a lone cream-suited silhouette step calmly onto Estrella del Mar's teak aft deck beside a mahogany seal trunk.\n\n"
                "OWEN GALLAGHER\n"
                "That is St. Michaels's eighteen sixty-four mahogany charter trunk sitting right by his ankle, Eleanor! We caught him before open ocean!\n\n"
                "VIVIENNE HARGRAVE\n"
                "Five nights ago in Charleston fog Celeste Bain cleared Fort Sumter's buoy by treaty tape; this morning Commonwealth law beat Bayshore three hundred yards short of the Atlantic.\n\n"
                "CLARA keeps her clear gaze fixed on Hugh Albury's motionless cream silhouette under the rising rose-gray sky.\n\n"
                "CLARA\n"
                "Do not exhale yet, everyone. Look how still Hugh Albury is standing beside that mahogany trunk while a Supreme Court Marshal boards his boat. Let Marshal Knowles step aboard first, keep every hand visible, and watch what Hugh Albury pulls out of his breast pocket."
            )
        },
        "player_handoff": {
            "active_dilemma": "Justice Rolle's Emergency Writ of Arrest stopped Estrella del Mar dead in the water 300 yards inside Nassau's outer lighthouse bar (105 straight zero-compulsion beats!), yet Hugh Albury stands ominously calm beside St. Michaels's mahogany seal trunk on the aft deck.",
            "prompt": "Advance eleven minutes to 5:49 AM aboard Estrella del Mar's teak aft deck as Marshal Knowles boards under Commonwealth flag, Owen Gallagher reclaims St. Michaels's 1864 seal box, and Clara confronts Albury with the rescued May 1924 Foundry Casting Ledger (live multi-trigger collision).",
        },
    }

    # =========================================================================
    # BEAT 170: Boarding Under Commonwealth Flag (Saturday, Jan 2, 2027 | 5:49 AM)
    # =========================================================================
    move_170 = (
        "Eleven minutes later at five-forty-nine as rose-pink dawn breaks cleanly over Nassau's "
        "outer lighthouse bar, I step onto the wide teak aft deck of arrested Panamanian yacht "
        "Estrella del Mar behind Marshal Captain Warren Knowles beside unshielded Clara, "
        "Henrik, Eleanor Marsh, Vivienne Hargrave, and Owen Gallagher with both hands empty "
        "and zero compulsion. Holding completely still as Marshal Knowles clips the yellow "
        "Commonwealth arrest tag directly onto the brass helm stanchion, I meet Hugh Albury's "
        "unruffled vervain-scented gaze across the mahogany charter trunk and ask him mildly "
        "whether Bayshore's furnace crew forgot to mention that Vault Nineteen-Twenty-Four-C "
        "didn't quite finish burning yesterday morning."
    )
    beat_170 = {
        "turn_metadata": {
            "beat_id": 170,
            "scene_title": "Boarding Under Commonwealth Flag",
            "location_id": "loc_estrella_del_mar_aft_deck",
            "in_world_timestamp": "2027-01-02T05:49:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 5:49 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 minutes",
            "calendar_check": "Advances monotonically +11m from 2027-01-02T05:38:00Z to 2027-01-02T05:49:00Z; grounded aboard Estrella del Mar's aft deck inside Nassau's outer bar.",
            "why_cut_here": "Executes a direct four-way live trigger collision right on deck: `trg_foundry_vault_1924c_municipal_seal` + `trg_bay_street_bloodline_counter_bond` + `trg_nassau_admiralty_escrow_injunction` + `trg_palmetto_charleston_schism_ledger` collide as Gallagher identifies St. Michaels's original 1864 seal and Clara lays the charred May 1924 Casting Ledger photocopy right across Albury's mahogany case!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marshal Knowles, Gallagher, and Clara want St. Michaels's original 1864 seal box and Bayshore's forged Locker 14 transfer slip inventoried into Supreme Court custody; Hugh Albury wants to confirm the exact scope of what survived Vault 1924-C before springing his final London counter-stroke.",
                    "what_if_they_fail": "Any procedural misstep gives Albury's counsel grounds to quash the arrest at Saturday morning's remand hearing.",
                    "why_now": "Pink dawn breaks over the deck while Isabel's press skiff photographs every handed exhibit from fifty yards off the rail.",
                },
                "value_charge_flip": "st_michaels_seal_custody: bayshore_hostage -> seized_into_commonwealth_marshal_escrow",
                "active_opposition_and_clock": "Hugh Albury calmly absorbing the loss of St. Michaels's box and the 1924 ledger while preparing his London trump card.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Stripping Albury of St. Michaels's seal and exposing his 1924 perjury ledger destroys his entire Nassau strategy -- which forces him to draw his deeper offshore weapon.",
            "pressure_and_dilemma": "Even as Marshal Knowles secures St. Michaels's seal box cleanly, Albury's calm gaze warns that Bayshore's reach runs deeper than one island court.",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_palmetto_charleston_schism_ledger": (
                    "firing",
                    "St. Michaels's original 1864 Maryland Charter Seal is physically recovered from Bayshore into Commonwealth Marshal custody by Owen Gallagher's uncoerced identification.",
                ),
                "trg_bay_street_bloodline_counter_bond": (
                    "firing",
                    "Both statutory escape conditions collide live in front of Marshal Knowles: Gallagher's sworn recantation AND the rescued May 1924 Casting Ledger!",
                ),
                "trg_foundry_vault_1924c_municipal_seal": (
                    "firing",
                    "Clara displays certified Duty Marshal photographs of Page 42 ('Die Number Six, 0.4% electrolytic copper') and Horace Whitaker's counter-endorsement right on Albury's deck.",
                ),
            }),
            "who_knows_what": {
                "npc_hugh_albury": {
                    "knows": [
                        "Gavin Pratt already phoned him yesterday confirming Celeste Bain brought a Supreme Court Duty Clerk into Vault 1924-C before the furnace finished",
                        "St. Michaels's original 1864 seal is now in Marshal Knowles's custody, and Monday's perjury docket will shred his 1924 Loss-Replacement Certificate",
                        "His overnight London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ is already sealed in his breast pocket ready to freeze all seven charters simultaneously",
                    ],
                    "falsely_believes": [
                        "That Damian and Clara have no way to verify Vault One's Virginia fourth seal simultaneously before Monday 4:00 PM without flying Vault One south"
                    ],
                    "hides": [
                        "Scalding patrician venom just beneath his velvet composure -- about to break wide open in Beat 171"
                    ],
                    "must_not_know": [
                        "That Senior Judge Arthur Halstead in Virginia will sit live via Dual-Bench Judicial Video Link with County Asset Tag 409 on Monday"
                    ],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "St. Michaels's original 1864 Maryland Charter Seal sits intact inside the brass-bound mahogany box Marshal Knowles just tagged into Supreme Court custody",
                        "Walking straight past Hugh Albury unafraid in daylight restored his own dignity",
                    ],
                    "falsely_believes": [
                        "That seizing the mahogany trunk ends Bayshore's legal leverage over St. Michaels"
                    ],
                    "hides": [
                        "Fierce, quiet redemption holding his shoulders square against the trade wind"
                    ],
                    "must_not_know": [
                        "About Hugh Albury's London Privy Council Counter-Writ"
                    ],
                },
            },
            "cause_and_effect": "Beat 169 (Cutter Providence halted Estrella del Mar inside Nassau's outer bar) -> Because Marshal Knowles boards under Justice Rolle's red-waxed Writ of Arrest while Gallagher reclaims St. Michaels's 1864 seal and Clara exposes Vault 1924-C's rescued ledger and Horace Whitaker's counter-stamp -> Hugh Albury loses every Nassau card and prepares to drop his London Privy Council Crown-Reserve trump card in Beat 171.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Shrinking behind Eleanor Marsh nervously.",
                    "original_chosen_reaction": "Step squarely up to Marshal Knowles's inventory table, unlock St. Michaels's brass latch with his own steady key to verify the 1864 wax seal intact, and look Hugh Albury straight in the eye without raising his voice.",
                    "new_light_reframe": "Completes Gallagher's Season 3 courage arc cleanly.",
                    "voice_fingerprint_check": "Steady, grounded Eastern Shore custodian cadence.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Sputter wildly or try to shove the box overboard.",
                    "original_chosen_reaction": "Accept the loss of the box with terrifying patrician stillness, lightly inspect Clara's laminated 1924 ledger scan, and let his polite veneer drop one razor degree as he reaches smoothly toward his inner linen pocket.",
                    "new_light_reframe": "Builds lethal prestige-TV dread heading into Beat 171.",
                    "voice_fingerprint_check": "Velvet, glacial Bay Street grandee voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp predatory read sensing the exact shift in Hugh Albury's heartbeat from amused restraint to icy, coiled venom.",
                    "whole_life_pressure": "Pink sunrise glinting off salt spray while Marshal Knowles bags St. Michaels's mahogany trunk.",
                    "sensory_perceptions": {
                        "sight": "Marshal Knowles clipping a yellow Commonwealth Admiralty Custody Tag onto St. Michaels's brass-cornered 1864 seal box while Hugh Albury's fingers rest softly against a blue-ribboned bulge inside his cream lapel.",
                        "hearing": "Owen Gallagher clicking his town's antique brass latch open to verify the green Maryland wax intact.",
                        "touch_and_kinesthetics": "Warm teak deck rocking gently underfoot and fresh morning wind.",
                        "smell": "Bitter vervain oil from Albury's collar, salt air, and teak varnish.",
                        "taste": "Clean ocean morning.",
                    },
                    "triggered_memories": ["Grant Whitaker's parting cuffs smile in Season 2 Beat 119 -- same breed of patrician hubris, sharper teeth."],
                    "emotions": {
                        "surface_emotion": "Cool, razor-alert calm",
                        "hidden_underlying_emotion": "Wary fascination watching what Albury's fingers are resting on inside his coat",
                    },
                    "needs": ["Keep Marshal Knowles's inventory 100% spotless while forcing Albury to reveal his hidden London paper right in front of witnesses"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "entity_type": "human",
                    "unconscious_effects": "Cold patrician fury disguised under immaculate manners until the precise instant he triggers London.",
                    "whole_life_pressure": "His Bahamas bail hearing is hours away, and Celeste Bain's betrayal burned his entire local buffer.",
                    "sensory_perceptions": {
                        "sight": "Clara holding up laminated Duty Marshal photos of May 18, 1924 Page 42 and Horace Whitaker's Richmond signature.",
                        "hearing": "Gallagher verifying St. Michaels's wax seal cleanly for Marshal Knowles's log.",
                        "touch_and_kinesthetics": "Crisp blue silk ribbon of the London Privy Council cable resting beneath his fingertips.",
                        "smell": "Salt spray and dried bitter vervain.",
                        "taste": "Cold metallic contempt.",
                    },
                    "triggered_memories": ["Cabling Bayshore's London Chancery partners at midnight the exact hour Gavin Pratt called from Bay Street Foundry."],
                    "emotions": {
                        "surface_emotion": "Silk-smooth patrician chill",
                        "hidden_underlying_emotion": "Scalding fury preparing to drag all seven American houses straight into London Privy Council deadlock",
                    },
                    "needs": ["Let Knowles log the trunk cleanly, then serve his London Crown-Reserve Counter-Writ straight onto the public record"],
                    "intentions": "Concede the 1924 paper without a flicker and pull out London's vellum writ next.",
                    "internal_monologue": "Miss Bain really did hand them Vault Nineteen-Twenty-Four-C on a silver tray. Fine. Let Malcolm Rolle keep his little colonial ledger; London signed the Crown-Reserve Arbitration Writ at four AM GMT.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet steady pride reclaiming his town's 1864 seal without flinching under Albury's cold stare.",
                    "whole_life_pressure": "Knowing Maryland's board and neighbors are watching how he finishes this.",
                    "sensory_perceptions": {
                        "sight": "St. Michaels's intact dark green 1864 wax seal nestled in faded felt inside the mahogany box.",
                        "hearing": "Marshal Knowles logging Item One and Item Two onto his waterproof clipboard.",
                        "touch_and_kinesthetics": "Warm antique brass key steady between his fingers.",
                        "smell": "Old felt, cedar, and salt wind.",
                        "taste": "Clean dawn air.",
                    },
                    "triggered_memories": ["Standing terrified in Justice Rolle's rear gallery three days ago unable to look Eleanor Marsh in the eye."],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded dignity",
                        "hidden_underlying_emotion": "Deep earned relief returning St. Michaels's charter cleanly",
                    },
                    "needs": ["Verify St. Michaels's seal intact into Marshal Knowles's Supreme Court custody"],
                    "intentions": "Confirm the seal aloud for the marshal's record and hand the key directly to Justice Rolle's officer.",
                    "internal_monologue": "Intact down to the last wax edge. Look at me all you want, Mr. Albury; St. Michaels is not riding on your yacht.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp forensic control holding Albury's gaze straight as she watches his hand slip toward his cream lapel.",
                    "whole_life_pressure": "Isabel's telephoto camera clicking crisp frames from the press skiff fifty yards starboard.",
                    "sensory_perceptions": {
                        "sight": "Blue silk ribbon peeking an inch out of Albury's inner breast pocket.",
                        "hearing": "Vivienne confirming Horace Whitaker's exact 1864 handwriting match beside Bayshore's cancelled voucher.",
                        "touch_and_kinesthetics": "Warm laminated evidence copy steady in her unshielded hand.",
                        "smell": "Salt mist, teak, and Albury's sharp vervain.",
                        "taste": "Crisp sea wind.",
                    },
                    "triggered_memories": ["Watching Grant Whitaker pull out his three-judge federal panel trap in Season 2 Beat 111."],
                    "emotions": {
                        "surface_emotion": "Cool, unblinking command",
                        "hidden_underlying_emotion": "Sharp readiness spotting the blue Privy Council ribbon before Albury even speaks",
                    },
                    "needs": ["Put Vault 1924-C's perjury record squarely onto Marshal Knowles's boarding log right now"],
                    "intentions": "Present the charred May 1924 ledger scan cleanly and challenge Albury's hidden paper.",
                    "internal_monologue": "St. Michaels's seal is tagged safe, the forged Locker Fourteen transfer order is bagged, and yet look at that blue silk ribbon tucked inside Hugh Albury's lapel. Show it in daylight, Mr. Albury.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ESTRELLA DEL MAR AFT DECK - DAWN\n\n"
                "Rose-pink dawn washes white teak. MARSHAL CAPTAIN WARREN KNOWLES clips yellow Admiralty Arrest tags onto the brass helm and onto St. Michaels's mahogany charter trunk as OWEN GALLAGHER turns his antique brass key cleanly before ELEANOR MARSH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and Damian opposite motionless HUGH ALBURY. "
                + sc(
                    "W",
                    "object",
                    "obj_st_michaels_1864_charter_seal",
                    75,
                    {
                        "ownership_possession": "bahamas_supreme_court_admiralty_escrow",
                        "spatial_location": "estrella_del_mar_marshal_custody_case",
                        "physical_condition": "verified_intact_1864_maryland_charter_seal_recovered_from_albury_yacht",
                    },
                    "Marshal Captain Warren Knowles arrests Estrella del Mar and takes St. Michaels's intact 1864 Maryland Charter Seal into Commonwealth Admiralty custody",
                )
                + "\n\n"
                "OWEN GALLAGHER\n"
                "Verified intact for your custody sheet, Marshal Knowles: St. Michaels's original eighteen sixty-four Maryland Charter Seal, untouched, reclaimed cleanly under my sworn recantation. Take it straight to Justice Malcolm Rolle's Locker Fourteen.\n\n"
                "MARSHAL CAPTAIN WARREN KNOWLES\n"
                "Logged as Item One, Mr. Gallagher, beside Item Two: a forged emergency harbor transfer memo purporting to clear Supreme Court Locker Fourteen onto a Panamanian hull. Mr. Albury, you are formally remanded to Nassau Supreme Court at eleven-thirty AM on suspicion of judicial contempt and spoliation.\n\n"
                "CLARA holds the laminated Duty Marshal photograph of Vault 1924-C's charred ledger steady under pink morning light.\n\n"
                "CLARA\n"
                "Since you asked earlier about our furnace timing, Mr. Albury: Page forty-two of Bay Street Marine Foundry's May eighteenth, nineteen-twenty-four Casting Ledger survived intact under Duty Marshal seal, listing Replacement Die Number Six in zero-point-four percent electrolytic copper, right beside Bayshore's cancelled December twenty-first, eighteen sixty-four Cotton-Sterling Voucher countersigned by Horace Whitaker.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Both statutory keys of Justice Rolle's Wednesday stay turned cleanly in daylight, Hugh: St. Michaels recanted uncoerced on its own two feet, and your nineteen-twenty-four courtroom certificate is proven criminal perjury in black and white.\n\n"
                "ELEANOR MARSH\n"
                "And notice every witness standing on this teak deck, Hugh: zero coerced testimony, zero private vault break-ins, and Isabel Morales's press skiff photographing every single custody tag fifty yards off your starboard rail.\n\n"
                "HUGH ALBURY does not glance once at Gallagher or the mahogany trunk. His immaculate silver eyebrow lifts one cold fraction as his manicured fingers slide slowly inside his cream lapel toward a blue silk ribbon.\n\n"
                "HUGH ALBURY\n"
                "Passably thorough housekeeping, Miss Reid, and my warmest compliments to poor Celeste Bain for lighting a match under her own twenty-year career. Truly, you provincial Americans imagine a single island magistrate and a half-burnt foundry book settle a hundred-sixty-two-year-old Crown maritime covenant? Marshal Knowles, do keep your pen poised, because London signed something at four AM Greenwich Mean Time that your Justice Rolle cannot wave away with a gavel."
            )
        },
        "player_handoff": {
            "active_dilemma": "St. Michaels's intact 1864 Charter Seal is locked safely in Marshal Knowles's custody and Vault 1924-C's charred ledger shredded Albury's Nassau perjury cover, yet Hugh Albury just reached for a blue-ribboned overnight London writ inside his cream lapel.",
            "prompt": "Advance eight minutes to 5:57 AM on Estrella del Mar's dawn deck as Hugh Albury sheds all velvet courtesy, lashes out with lethal patrician venom, and slaps down his 1864 Privy Council Crown-Reserve Maritime Arbitration Counter-Writ threatening all seven Eastern Seaboard charters simultaneously.",
        },
    }

    # =========================================================================
    # BEAT 171: The Crown-Reserve Trump Card (Saturday, Jan 2, 2027 | 5:57 AM)
    # =========================================================================
    move_171 = (
        "Eight minutes later at five-fifty-seven as full golden Bahamian sunrise hits the "
        "white teak aft deck of arrested yacht Estrella del Mar, I stand utterly motionless "
        "beside unshielded Clara and Henrik with both hands open and zero compulsion as Hugh "
        "Albury withdraws an embossed cream-and-blue-ribboned London maritime arbitration cable "
        "from his lapel and snaps it sharply across Marshal Captain Warren Knowles's clipboard. "
        "Watching Albury's patrician courtesy finally peel back into razor-cold colonial "
        "contempt, I keep my eyes locked steady on Eleanor Marsh and Vivienne Hargrave as the "
        "real scope of Bayshore's Season Three endgame hits the deck."
    )
    beat_171 = {
        "turn_metadata": {
            "beat_id": 171,
            "scene_title": "The Crown-Reserve Trump Card",
            "location_id": "loc_estrella_del_mar_aft_deck",
            "in_world_timestamp": "2027-01-02T05:57:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 5:57 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8m from 2027-01-02T05:49:00Z to 2027-01-02T05:57:00Z; grounded aboard arrested Estrella del Mar returning toward Nassau quay.",
            "why_cut_here": "Delivers Season 3 Act III's signature prestige-TV reversal: rather than collapsing cheaply when caught, Hugh Albury drops all polite masks (`someone_behaves_badly`) and unleashes an overnight London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ that binds ALL SEVEN Eastern Seaboard charters simultaneously unless every house delivers synchronized live-custodian daylight attestation matching its original 1864 counterpart before Monday Jan 4 at 4:00 PM!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hugh Albury wants to override Nassau's local remand by pulling all seven Chesapeake charters into an indefinite London Privy Council receivership stay; Eleanor Marsh and Clara want to know the exact legal escape clause built into the Crown-Reserve writ.",
                    "what_if_they_fail": "Even if Albury faces local perjury fines in Nassau, London's Crown-Reserve arbitration locks all seven Eastern Seaboard charters into multi-year offshore receivership unless they beat Monday 4:00 PM.",
                    "why_now": "Fifty-eight hours remain until Monday Jan 4 at 4:00 PM, and Virginia's Vault One sits 800 miles north in winter snow!",
                },
                "value_charge_flip": "deck_victory: total_knockout -> london_seven_charter_hostage_reversal",
                "active_opposition_and_clock": "Overnight London Privy Council Crown-Reserve Counter-Writ; 58 hours to Monday Jan 4 4:00 PM synchronized 7-house attestation deadline.",
                "someone_behaves_badly": "Hugh Albury drops every shred of gentlemanly polish, sneering openly at Justice Malcolm Rolle's bench as 'colonial harbor clerks' and mocking Celeste Bain as an overpromoted junior solicitor whose career dies Monday.",
            },
            "core_problem": "Albury anticipated losing the 1924 foundry forgery battle the moment Pratt called him Friday morning, so he invoked an archaic 1864 Imperial Privy Council arbitration treaty in London overnight to trap Bramwell's Vault One 800 miles away in Virginia!",
            "pressure_and_dilemma": "Albury thinks the sole way to satisfy London's seven-counterpart inspection before Monday 4:00 PM is flying Virginia's Vault One box physically into Nassau — repeating his Beat 156 trap at seven times the scale!",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_1864_sanctuary_reciprocity_seal": (
                    "firing",
                    "Albury's London Crown-Reserve writ directly targets Vault One's physical separation 800 miles north in Virginia while Bramwell's 312 acres and $450K endowment remain untouchable.",
                ),
                "trg_nassau_sixth_seal_admiralty_lien": (
                    "firing",
                    "Compresses all seven coastal houses onto Monday Jan 4 at 4:00 PM, twenty-four hours ahead of Tuesday Jan 5's sovereign recoupment expiry.",
                ),
            }),
            "who_knows_what": {
                "npc_hugh_albury": {
                    "knows": [
                        "Bayshore's London Chancery partners filed an 1864 Privy Council Crown-Reserve Maritime Arbitration Counter-Writ at 4:00 AM GMT invoking Treaty Comity across all seven Chesapeake charters",
                        "Under the Crown-Reserve clause, Justice Rolle cannot dismiss London's arbitration stay summarily unless all seven living coastal custodians present synchronized verified daylight attestation matching every original 1864 counterpart BEFORE Monday Jan 4 at 4:00 PM",
                    ],
                    "falsely_believes": [
                        "That Clara Reid and Eleanor Marsh cannot possibly verify Virginia's Vault One box and all six coastal houses simultaneously in fifty-eight hours without flying Vault One straight onto Bahamian soil"
                    ],
                    "hides": [
                        "An even deeper secret riding on tonight's London flight -- an unrecorded 1864 Nassau Crown-Admiralty Co-Signatory Rider bearing Henrik Halvorsen's own signature from 1864"
                    ],
                    "must_not_know": [
                        "That Virginia Federal Senior Judge Arthur Halstead can convene a live Dual-Bench Judicial Video Sitting using County Asset Tag 409 without Vault One ever leaving Bramwell Crossing"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Commonwealth treaty comity genuinely forbids Justice Malcolm Rolle from tearing up a stamped London Privy Council arbitration writ unilaterally today",
                        "They have exactly fifty-eight hours until Monday Jan 4 at 4:00 PM to assemble all seven coastal houses AND live-verify Bramwell's Vault One counterpart without shipping Vault One out of Virginia",
                    ],
                    "falsely_believes": [
                        "That Albury's London writ is strictly a seven-house procedural hurdle rather than cover for a personal Henrik 1864 rider"
                    ],
                    "hides": [
                        "Cold sharp alarm realizing how ruthlessly Albury planned three layers deep"
                    ],
                    "must_not_know": [
                        "That Albury's London solicitor is flying in with Henrik's 1864 signature tomorrow"
                    ],
                },
            },
            "cause_and_effect": "Beat 170 (Gallagher reclaimed St. Michaels's seal and Clara exposed Vault 1924-C's charred 1924 forgery ledger) -> Because Hugh Albury snaps off his velvet mask and serves his overnight London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ on Marshal Knowles's clipboard -> Victory turns sharply into a 58-hour seven-harbor sprint toward Monday Jan 4 at 4:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Curse loudly and swear revenge as he is dragged off in cuffs.",
                    "original_chosen_reaction": "Unleash one razor-quiet, venomous colonial sneer insulting Justice Rolle's court and Celeste Bain, then coolly read London's Privy Council Crown-Reserve treaty citation verbatim as if ordering breakfast.",
                    "new_light_reframe": "Makes Albury a terrifyingly believable transatlantic institutional antagonist.",
                    "voice_fingerprint_check": "Venomous, patrician old-world Bay Street voice.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Despair over London's reach.",
                    "original_chosen_reaction": "Read the exact statutory escape words right off Albury's own blue-ribboned copy ('synchronized daylight judicial attestation of all seven counterparts') and instantly see the Virginia Dual-Bench solution forming without shipping Vault One an inch.",
                    "new_light_reframe": "Turns Albury's own treaty text into the engine of Season 3's Finale.",
                    "voice_fingerprint_check": "Incisive, unflappable Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-clear strategic admiration colliding with cold protectiveness as Albury raises the table from one harbor to London.",
                    "whole_life_pressure": "Fifty-eight hours until Monday Jan 4 at 4:00 PM with Saturday remand opening in five hours.",
                    "sensory_perceptions": {
                        "sight": "Heavy blue silk Privy Council ribbon glowing bright in gold sunrise across Marshal Knowles's damp clipboard.",
                        "hearing": "Albury's chilly colonial sneer and Marshal Knowles's crisp refusal to be baited.",
                        "touch_and_kinesthetics": "Warm morning sun hitting his shoulders as Cutter Providence begins towing Estrella del Mar cleanly toward Nassau quay.",
                        "smell": "Salt spray, teak varnish, and bitter vervain.",
                        "taste": "Sharp coastal breeze.",
                    },
                    "triggered_memories": ["Season 2 Beat 113 when Clerk Hollis turned Hannah Greer's own federal equipment bar inside out using County Asset Tag 409."],
                    "emotions": {
                        "surface_emotion": "Dry, unblinking poise",
                        "hidden_underlying_emotion": "Electric tactical spark watching Clara spot the exact loophole in Albury's London treaty wording",
                    },
                    "needs": ["Get through Saturday's 11:30 AM remand cleanly and lock all seven houses plus Virginia's bench for Monday"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "entity_type": "human",
                    "unconscious_effects": "Unfiltered colonial arrogance surfacing cleanly now that Nassau's local niceties no longer serve him.",
                    "whole_life_pressure": "About to post $2M Commonwealth bail at 11:30 AM while awaiting his London solicitor's Sunday flight.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh's face tightening coldly at the London Chancery seal.",
                        "hearing": "Marshal Knowles formally advising him of his Bahamian remand rights.",
                        "touch_and_kinesthetics": "Crisp cream linen cuff brushed smoothly flat.",
                        "smell": "Ocean brine and bitter vervain.",
                        "taste": "Dry patrician malice.",
                    },
                    "triggered_memories": ["Paying three generations of London admiralty barristers to keep the 1864 Crown-Reserve clause buried for an emergency."],
                    "emotions": {
                        "surface_emotion": "Venomous colonial disdain",
                        "hidden_underlying_emotion": "Cold conviction that flying Vault One south or coordinating seven fractious houses by Monday is impossible",
                    },
                    "needs": ["Put London's Crown-Reserve stay cleanly onto Marshal Knowles's docket before 11:30 AM remand"],
                    "intentions": "Mock Justice Rolle's island bench and Celeste Bain, then dare Marsh to produce seven synchronized houses by Monday at four.",
                    "internal_monologue": "Let Malcolm Rolle fine me for an old boiler order; London's Crown-Reserve writ freezes every single charter from Savannah to Cape May until Monday at four, and Bramwell's Fourth Seal sits snowbound eight hundred miles away.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned institutional alarm reading the real force of a London Privy Council treaty seal.",
                    "whole_life_pressure": "Coordinating seven independent coastal custodians across five states plus Virginia's Vault One in 58 hours.",
                    "sensory_perceptions": {
                        "sight": "Embossed Privy Council Admiralty Registry stamp dated 04:00 GMT today.",
                        "hearing": "Albury mocking Malcolm Rolle's jurisdiction with calculated insolence.",
                        "touch_and_kinesthetics": "Stiff wind snapping the vellum corner against her gloved fingers.",
                        "smell": "Sea salt and diesel exhaust.",
                        "taste": "Bitter tension.",
                    },
                    "triggered_memories": ["Surviving Grant Whitaker's three-judge federal panel in Bramwell three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Steely, grim comprehension",
                        "hidden_underlying_emotion": "Cold urgency calculating fifty-eight hours across seven states",
                    },
                    "needs": ["Verify the exact escape clause and get straight to Justice Rolle's 11:30 AM remand bench"],
                    "intentions": "Confirm the treaty comity trap candidly and back Clara's counter-read.",
                    "internal_monologue": "An 1864 Privy Council Crown-Reserve arbitration stay. Malcolm Rolle cannot tear up London treaty comity this morning; we have fifty-eight hours to put all seven houses on the same live judicial record.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archivist's laser precision spotting the exact three words Albury skipped over.",
                    "whole_life_pressure": "Vault One stays strictly in Virginia snow -- zero exceptions.",
                    "sensory_perceptions": {
                        "sight": "Paragraph four reading 'synchronized live judicial attestation of all seven original 1864 counterparts'.",
                        "hearing": "Albury sneering at Justice Rolle and Celeste Bain.",
                        "touch_and_kinesthetics": "Warm morning sun lighting her unshielded face beside Damian's calm stance.",
                        "smell": "Atlantic salt and warm teak.",
                        "taste": "Clean dawn air.",
                    },
                    "triggered_memories": ["Senior Judge Arthur Halstead's crisp December 7 ruling in Bramwell Hearing Room One."],
                    "emotions": {
                        "surface_emotion": "Razor-clear defiance",
                        "hidden_underlying_emotion": "Fierce excitement seeing how Judge Halstead and County Asset Tag 409 can beat London without Vault One moving an inch",
                    },
                    "needs": ["Point straight at the synchronized attestation clause and keep Albury off-balance"],
                    "intentions": "Call out Albury's London bluff calmly right in front of Marshal Knowles.",
                    "internal_monologue": "Synchronized live judicial attestation does NOT say Vault One has to board an airplane, Hugh Albury. It says a sitting judge inspects the original counterpart live on Monday afternoon -- and Bramwell County already knows Senior Circuit Judge Arthur Halstead's phone number.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ESTRELLA DEL MAR AFT DECK - CONTINUOUS\n\n"
                "Golden sunrise pours across white teak as Cutter Providence secures a towline to the arrested yacht. HUGH ALBURY snaps a blue-ribboned London vellum cable flat onto MARSHAL CAPTAIN WARREN KNOWLES's clipboard, his velvet polish peeling back into venomous colonial scorn before unshielded CLARA, ELEANOR MARSH, VIVIENNE HARGRAVE, OWEN GALLAGHER, HENRIK, and Damian. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_hugh_albury",
                    75,
                    {
                        "location": "estrella_del_mar_aft_deck",
                        "emotional": "patrician_old_world_command -> venomous_colonial_escalation",
                        "knowledge_gained": "served_overnight_london_privy_council_crown_reserve_arbitration_counter_writ",
                    },
                    "Cornered on the arrested Panamanian yacht, Hugh Albury sheds his velvet mask and serves an overnight London Privy Council Crown-Reserve Counter-Writ binding all seven Eastern Seaboard charters",
                )
                + "\n\n"
                "HUGH ALBURY\n"
                "Read the royal blue ribbon aloud, Marshal, since provincial colonial harbor clerks occasionally forget where Commonwealth maritime hierarchy actually ends! And do tell that overpromoted junior solicitor Celeste Bain her career expires Monday morning! At four AM Greenwich Mean Time, Bayshore's London trustees docketed an eighteen sixty-four Privy Council Crown-Reserve Maritime Arbitration Counter-Writ seizing supervisory arbitration over ALL SEVEN Eastern Seaboard charters simultaneously!\n\n"
                "MARSHAL CAPTAIN WARREN KNOWLES\n"
                "Mind your tongue about Justice Malcolm Rolle's bench, Mr. Albury; I log your London cable into evidence, and you still ride back to Nassau quay under Admiralty arrest.\n\n"
                "ELEANOR MARSH scans the embossed London Privy Council seal, voice dropping grim and taut.\n\n"
                "ELEANOR MARSH\n"
                "Under Commonwealth treaty comity, Justice Rolle cannot vacate a stamped London arbitration writ summarily at eleven-thirty today. Unless all seven original Eastern Seaboard houses enter synchronized daylight judicial attestation matching every original eighteen sixty-four counterpart BEFORE Monday, January fourth at four PM, London's stay freezes the entire coast indefinitely!\n\n"
                "HUGH ALBURY\n"
                "Fifty-eight hours across five American states, Registrar Marsh, while Virginia's precious mahogany Fourth Seal box sits snowbound eight hundred miles north! Either you fly Vault One onto Bahamian soil before Monday afternoon, or seven proud American sanctuaries sit locked inside London Chancery for twenty years!\n\n"
                "VIVIENNE HARGRAVE\n"
                "Virginia's Vault One stays bolted in Bramwell snow, Hugh; you tried that exact hostage squeeze on Wednesday afternoon and watched it fail flat.\n\n"
                "CLARA leans calmly over Knowles's clipboard, tapping paragraph four of Albury's own London writ with razor poise.\n\n"
                "CLARA\n"
                "Read your own fourth paragraph carefully, Mr. Albury: 'synchronized live judicial attestation of all seven original counterparts.' It never once requires Vault One to cross a state line or board an airplane! We meet you in Justice Rolle's courtroom at eleven-thirty sharp, and before Monday at four PM every single one of those seven harbors answers in broad daylight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Hugh Albury dropped his velvet mask and served an overnight London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ threatening to freeze all seven Eastern Seaboard charters indefinitely UNLESS all seven houses deliver synchronized live judicial attestation matching every 1864 counterpart before Monday Jan 4 at 4:00 PM.",
            "prompt": "Advance five hours and thirty-three minutes to 11:30 AM Saturday emergency remand inside Nassau Supreme Court Admiralty Bench as Justice Rolle remands Albury on $2M bail, locks St. Michaels's seal into Locker 14, accepts Celeste Bain's cold self-preserving Affidavit of Disclosure, and sets Monday Jan 4's Final Plenary Sitting.",
        },
    }

    # =========================================================================
    # BEAT 172: Remand in Mahogany (Saturday, Jan 2, 2027 | 11:30 AM)
    # =========================================================================
    move_172 = (
        "Five hours and thirty-three minutes later at eleven-thirty Saturday morning inside a "
        "packed emergency sitting of Nassau Supreme Court Admiralty Bench under slow brass "
        "fans, I sit rock-still behind the mahogany gallery rail beside Henrik, Vivienne "
        "Hargrave, and Julian Brooks with both hands open on my knees and zero compulsion "
        "across one hundred and eight straight beats. Watching Justice Malcolm Rolle lock St. "
        "Michaels's intact eighteen sixty-four seal cleanly into Locker Fourteen beside "
        "Charleston's genuine Redemption Ledger while Hugh Albury stands grim inside the "
        "remand dock and Celeste Bain steps smoothly to the lectern with her own signed bar-"
        "defense affidavit, I track every word of Justice Rolle's Monday plenary schedule."
    )
    beat_172 = {
        "turn_metadata": {
            "beat_id": 172,
            "scene_title": "Remand in Mahogany",
            "location_id": "loc_nassau_admiralty_court",
            "in_world_timestamp": "2027-01-02T11:30:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 33 minutes",
            "calendar_check": "Advances monotonically +5h33m from 2027-01-02T05:57:00Z to 2027-01-02T11:30:00Z; grounded at Saturday morning's emergency remand sitting in Nassau Supreme Court.",
            "why_cut_here": "Solidifies every hard-won Act III gain on the formal judicial record (Estrella del Mar formally arrested, St. Michaels's seal locked in Locker 14, Albury's passport seized on $2M bail, Celeste Bain testifying strictly to protect her Bahamian bar license) while locking the formal Monday Jan 4, 2:00 PM–4:00 PM Final Plenary Reckoning over Albury's Privy Council Counter-Writ!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh and Clara want Justice Rolle to formally vacate the 120-hour stay today and confirm Dual-Bench video attestation for Monday; Justice Rolle must uphold Commonwealth treaty comity on London's Privy Council writ while punishing Albury's perjury and harbor flight.",
                    "what_if_they_fail": "If London's Crown-Reserve Counter-Writ is not satisfied by 4:00 PM Monday Jan 4, Locker 14 stays frozen and all seven houses enter offshore arbitration.",
                    "why_now": "Fifty-two and a half hours remain until Monday Jan 4 at 4:00 PM.",
                },
                "value_charge_flip": "nassau_court_control: contested -> locked_into_monday_2pm_plenary_final_bench",
                "active_opposition_and_clock": "Hugh Albury out on $2M Commonwealth bail awaiting his London solicitor; 52.5 hours until Monday 4:00 PM deadline.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Even stripped of his yacht and passport, Albury's London Privy Council writ forces a synchronized seven-house judicial proof across two countries by Monday afternoon.",
            "pressure_and_dilemma": "Justice Rolle welcomes synchronized Dual-Bench video attestation with a sitting U.S. Federal Circuit Judge — putting the burden squarely on Clara and Martin Galloway to convince Senior Judge Arthur Halstead in Virginia snow over a holiday weekend!",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_foundry_vault_1924c_municipal_seal": (
                    "firing",
                    "Celeste Bain enters her sworn Affidavit of Disclosure authenticating tally 1924-C and Albury's Friday incinerator order, locking Albury onto Monday's perjury contempt bench.",
                ),
                "trg_bay_street_bloodline_counter_bond": (
                    "firing",
                    "Justice Rolle formally enters both Gallagher's recantation and the rescued May 1924 Casting Ledger onto the plenary docket for Monday vacatur alongside London's counter-writ.",
                ),
                "trg_nassau_admiralty_escrow_injunction": (
                    "firing",
                    "Justice Rolle locks St. Michaels's original 1864 seal safely into Admiralty Locker 14 and extends safe-conduct cleanly through Monday's final gavel.",
                ),
            }),
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Filing her formal Sworn Affidavit of Disclosure confirming Hugh Albury signed Friday's Vault 1924-C incinerator order preserves her Bahamian bar standing strictly under mandatory officer-of-the-court whistleblowing",
                        "She heard a whisper from Bayshore's London courier clerk ten minutes ago that Albury's London solicitor flies into Nassau Sunday carrying a second, unrecorded 1864 document naming a Halvorsen brother personally",
                    ],
                    "falsely_believes": [
                        "That she can verify the London flight manifest quietly by Sunday evening before deciding whether to warn Clara"
                    ],
                    "hides": [
                        "Ice-cold vindictive poise stepping cleanly past Albury's remand dock without blinking once"
                    ],
                    "must_not_know": [
                        "What exact 1864 signature sits on Albury's London rider yet"
                    ],
                },
                "npc_justice_rolle": {
                    "knows": [
                        "Estrella del Mar is formally arrested in rem, St. Michaels's intact 1864 seal sits inside Locker 14, and Hugh Albury surrenders his passport on $2M Commonwealth bail pending Monday criminal perjury and spoliation contempt proceedings",
                        "Under treaty comity he must hear Albury's London Privy Council Crown-Reserve Counter-Writ at Monday's 2:00 PM–4:00 PM Final Plenary Sitting, AND he formally rules that a live Dual-Bench Judicial Video Sitting with a sitting U.S. Federal Circuit Judge inspecting Bramwell's Vault One satisfies London's attestation requirement without Vault One ever leaving Virginia!",
                    ],
                    "falsely_believes": [
                        "That Albury's London solicitor only brings standard Privy Council arbitration briefs tomorrow"
                    ],
                    "hides": [
                        "Quiet judicial respect for Clara Reid's razor statutory reading and unbroken decorum"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 171 (Albury served his overnight London Privy Council Counter-Writ on the arrested yacht) -> Because Justice Malcolm Rolle remands Albury on $2M bail, receives Celeste Bain's self-preserving Affidavit of Disclosure, locks St. Michaels's seal into Locker 14, and formally approves live Dual-Bench Video Attestation for Monday 2:00 PM -> Clara and Marsh now have a concrete lawful blueprint to defeat London without moving Vault One from Virginia.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Apologize publicly to Justice Rolle for her past loyalty to Bayshore.",
                    "original_chosen_reaction": "File a razor-clipped, unemotional Officer-of-the-Court Affidavit of Disclosure pinning the Friday incinerator order strictly onto Albury's signature, noting coolly she awaits Monday's bar review with clean hands.",
                    "new_light_reframe": "Keeps Bain's voice razor-consistent across every beat of Season 3.",
                    "voice_fingerprint_check": "Dry, surgical Oxford-Bahamian barrister cadence.",
                },
                {
                    "character_id": "npc_justice_rolle",
                    "obvious_cliche_reaction": "Dismiss London's writ out of anger at Albury.",
                    "original_chosen_reaction": "Strictly uphold Commonwealth treaty comity on London's stay while turning Clara's exact statutory reading into a devastating judicial weapon: authorizing live Dual-Bench Video Link with a sitting U.S. Federal Circuit Judge so Vault One stays safe in Virginia!",
                    "new_light_reframe": "Elevates the legal chess to genuine prestige-TV brilliance.",
                    "voice_fingerprint_check": "Measured, incorruptible High Court Bahamian voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, fierce amusement watching Hugh Albury forced to surrender his passport across green baize while Celeste Bain pins Friday's boiler order straight to his lapel.",
                    "whole_life_pressure": "Fifty hours until Monday 2:00 PM Dual-Bench Plenary Sitting.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury laying his dark blue Bahamian passport flat onto the court clerk's silver tray without a flicker, while bailiffs lock St. Michaels's seal box into Locker 14.",
                        "hearing": "Justice Rolle's mahogany gavel echoing crisp beneath slow brass ceiling fans.",
                        "touch_and_kinesthetics": "Warm polished oak gallery rail under his relaxed empty palms.",
                        "smell": "Mahogany varnish, warm coastal breeze, and bitter vervain from Albury's dock.",
                        "taste": "Clean composure.",
                    },
                    "triggered_memories": ["Judge Arthur Halstead banging his gavel in Bramwell Hearing Room One three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Still, watchful poise",
                        "hidden_underlying_emotion": "Razor focus noticing Celeste Bain's brief, almost imperceptible glance toward Albury's cable folder before stepping down",
                    },
                    "needs": ["Convene all seven houses on the quay right after remand and get Martin Galloway calling Judge Halstead today"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_justice_rolle",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable fidelity to Commonwealth law cutting cleanly through both Albury's arrogance and London's procedural trap.",
                    "whole_life_pressure": "Giving up his Saturday morning to keep Bahamian admiralty justice spotless.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain's crisp sworn affidavit sitting beside Marshal Knowles's boarding log and Albury's surrendered passport.",
                        "hearing": "Reporters scribbling briskly behind Isabel Morales on the press bench.",
                        "touch_and_kinesthetics": "Heavy mahogany gavel balanced cleanly in his right hand.",
                        "smell": "Warm oak and paper ink.",
                        "taste": "Dry judicial resolve.",
                    },
                    "triggered_memories": ["Hearing Albury insult his bench on the arrest transcript Knowles just read aloud."],
                    "emotions": {
                        "surface_emotion": "Ice-clear Commonwealth gravity",
                        "hidden_underlying_emotion": "Deep quiet satisfaction granting Clara's Dual-Bench Video Attestation clause cleanly under treaty text",
                    },
                    "needs": ["Set airtight terms for Monday's 2:00 PM–4:00 PM Final Plenary Sitting"],
                    "intentions": "Remand Albury on $2M bail, preserve London's treaty docket, and approve synchronized Dual-Bench video inspection of Virginia's Vault One.",
                    "internal_monologue": "Provincial colonial harbor clerks, Mr. Albury? Let us see how London's Privy Council enjoys a live Dual-Bench Judicial Video Sitting beside a sitting United States Federal Circuit Judge at two PM Monday.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional precision protecting her Bahamian bar license cleanly while refusing to beg sympathy from either table.",
                    "whole_life_pressure": "Formal Bahamian Bar disciplinary review pending Monday afternoon's outcome.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury refusing to look at her across the baize as her affidavit hits the clerk's stamp.",
                        "hearing": "Justice Rolle noting her voluntary New Year's morning whistleblowing cleanly on the record.",
                        "touch_and_kinesthetics": "Cool ivory fountain pen clipped neatly back inside her linen jacket.",
                        "smell": "Dry parchment and bitter vervain pastille.",
                        "taste": "Sharp cool air.",
                    },
                    "triggered_memories": ["Standing frozen in this exact courtroom three days ago while Albury hung 0.4% copper on her neck."],
                    "emotions": {
                        "surface_emotion": "Immaculate, detached steel",
                        "hidden_underlying_emotion": "Quiet sharp curiosity about what Bayshore's London solicitor is really carrying on tomorrow's British Airways flight",
                    },
                    "needs": ["Keep her officer-of-the-court posture spotless through Monday's plenary gavel"],
                    "intentions": "Deliver her sworn Affidavit of Disclosure cleanly and step down without glancing back at Albury.",
                    "internal_monologue": "Albury's passport sits on the clerk's tray and my bar license breathes cleanly for Monday. Still, Hugh looked far too calm mentioning tomorrow's London courier flight; I intend to find out what paper lands at Lynden Pindling tomorrow afternoon.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Focused, luminous momentum watching every Season 2 and Season 3 thread lock into one Monday plenary channel.",
                    "whole_life_pressure": "Calling Martin Galloway, Sheriff Harlan, and all five remaining coastal houses the second court adjourns.",
                    "sensory_perceptions": {
                        "sight": "St. Michaels's mahogany charter trunk sliding cleanly into Admiralty Locker 14 right beside Charleston's genuine 1864 Redemption Ledger.",
                        "hearing": "Justice Rolle reading 'live Dual-Bench Judicial Video Sitting' straight into the official transcript.",
                        "touch_and_kinesthetics": "Warm brass 1924-C tally safe in her pocket and steady composure.",
                        "smell": "Mahogany, paper dust, and trade breeze.",
                        "taste": "Clean resolve.",
                    },
                    "triggered_memories": ["Clerk Walter Hollis rolling County Asset Tag 409 into Bramwell Courthouse in Beat 115."],
                    "emotions": {
                        "surface_emotion": "Crisp, triumphant poise",
                        "hidden_underlying_emotion": "Fierce determination to protect Bramwell's Vault One while uniting all seven houses by Monday at two",
                    },
                    "needs": ["Launch the seven-house quorum call on Admiralty Quay immediately after adjournment"],
                    "intentions": "Lock in Justice Rolle's Dual-Bench ruling cleanly and step outside with Marsh and Isabel.",
                    "internal_monologue": "Vault One stays bolted in Virginia snow, St. Michaels's seal sits locked inside Locker Fourteen, Albury surrendered his passport, and Justice Rolle just opened the door for Senior Judge Arthur Halstead to sit live on Monday at two.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - MORNING\n\n"
                "Brass fans turn slow beneath mahogany beams. Bailiffs lock St. Michaels's 1864 seal box cleanly into Admiralty Locker 14 beside Charleston's Redemption Ledger while HUGH ALBURY sets his blue passport flat on the clerk's silver tray before SENIOR JUSTICE MALCOLM ROLLE. CELESTE BAIN steps briskly to the lectern ahead of unshielded CLARA, ELEANOR MARSH, OWEN GALLAGHER, VIVIENNE HARGRAVE, JULIAN BROOKS, HENRIK, and Damian.\n\n"
                "CELESTE BAIN\n"
                "My Lord, under mandatory Bahamian Bar officer-of-the-court duty, I file my Sworn Affidavit of Disclosure authenticating tarnished tally Nineteen-Twenty-Four-C and confirming Managing Director Hugh Albury personally ordered Friday morning's holiday incineration of Bay Street Marine Foundry's nineteen-twenty-four casting ledger without my knowledge. I ask zero personal indulgence from this court, only that my testimony stand cleanly beside Monday's perjury docket.\n\n"
                "JUSTICE MALCOLM ROLLE stamps Bain's affidavit sharp, turning glacial eyes straight onto Hugh Albury in the remand dock. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_justice_rolle",
                    50,
                    {
                        "location": "nassau_admiralty_court",
                        "emotional": "austere_incorruptible_commonwealth_scrutiny -> iron_plenary_command",
                    },
                    "Justice Malcolm Rolle remands Hugh Albury on $2M Commonwealth bail, locks St. Michaels's seal into Locker 14, and authorizes live Dual-Bench Video Attestation for Monday Jan 4",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Noted, Counselor Bain; your bar standing will be weighed candidly Monday afternoon. Mr. Albury, vessel Estrella del Mar stands formally arrested in rem, St. Michaels's intact eighteen sixty-four Charter Seal rests inside Locker Fourteen, and you are admitted to two million dollars Commonwealth bail with immediate passport surrender pending Monday criminal contempt and perjury charges.\n\n"
                "ELEANOR MARSH\n"
                "And regarding Bayshore's overnight London Privy Council Crown-Reserve Counter-Writ, My Lord?\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Commonwealth treaty comity prohibits vacating a stamped London arbitration writ summarily today, Registrar Marsh. Therefore, I convene an ironclad Final Plenary Admiralty Sitting Monday, January fourth from two PM to four PM sharp. However, Miss Reid read paragraph four accurately: if all seven original Eastern Seaboard signatories deliver synchronized live judicial attestation matching every original eighteen sixty-four counterpart before four PM Monday, including a live Dual-Bench Judicial Video Sitting with a sitting United States Federal Circuit Judge inspecting Virginia's Vault One in real time without moving it an inch out of Virginia, London's Crown-Reserve stay collapses automatically. Court adjourned until Monday at two PM sharp!\n\n"
                "The mahogany gavel cracks clean. HUGH ALBURY adjusts his cream sleeve calmly as his bail solicitor signs his bond, offering Clara one chilling, silent half-nod before walking out through the colonnade."
            )
        },
        "player_handoff": {
            "active_dilemma": "Justice Rolle remanded Hugh Albury on $2M bail with passport surrender, locked St. Michaels's seal into Locker 14, accepted Celeste Bain's cold officer-of-the-court affidavit, and authorized live Dual-Bench Video Attestation for Monday Jan 4 (2:00 PM–4:00 PM) so Vault One never leaves Virginia!",
            "prompt": "Advance two hours and fifty minutes to 2:20 PM Saturday afternoon on sunlit Nassau Admiralty Quay as Marshal Knowles seals Estrella del Mar's gangway (planting New Trigger #2), Isabel's front-page bombshell hits both coasts, and all seven Eastern Seaboard houses lock into one synchronized quorum.",
        },
    }

    return [
        (move_169, beat_169),
        (move_170, beat_170),
        (move_171, beat_171),
        (move_172, beat_172),
    ]


def _ten_audits(
    overrides: dict[str, tuple[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Build explicit audit entries for all 10 active triggers (8 carried + Beat 165 + Beat 173)."""
    ov = overrides or {}
    out = _nine_audits(ov)
    st, note = ov.get(
        "trg_panamanian_bar_arrest_warrant",
        (
            "firing",
            "Arrested Estrella del Mar, Bayshore's Bay Street vault, and Albury's London Privy Council Crown-Reserve Counter-Writ lock all seven Eastern Seaboard charters into Monday Jan 4's 2:00 PM-4:00 PM Dual-Bench Final Plenary Sitting.",
        ),
    )
    out.append({
        "trigger_id": "trg_panamanian_bar_arrest_warrant",
        "status": st,
        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_hugh_albury", "npc_justice_rolle", "npc_owen_gallagher"],
        "interaction_or_collision": note,
    })
    return out


def _build_chunk_13_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 173-176 (The Seven-House Quorum, After the Outer Bar, Sunday Cables From Seven Harbors, Eve of the Seventh Seal)."""

    # =========================================================================
    # BEAT 173: The Seven-House Quorum (Saturday, Jan 2, 2027 | 2:20 PM)
    # =========================================================================
    move_173 = (
        "Two hours and fifty minutes later at two-twenty bright Saturday afternoon along Nassau's "
        "sunlit coral Admiralty Quay as Marshal Captain Warren Knowles bolts yellow Supreme "
        "Court Arrest seals squarely across Estrella del Mar's white gangway fifty yards behind "
        "us, I stand quietly beside Henrik and unshielded Clara with open hands and zero "
        "compulsion across one hundred and nine straight beats. Listening calmly as Isabel "
        "Morales slaps her blazing Nassau Tribune and four-paper Atlantic syndicate afternoon "
        "extra onto the limestone bench while Eleanor Marsh, Vivienne Hargrave, Julian Brooks, "
        "and Owen Gallagher connect Charleston, Savannah, Annapolis, Cape May, and Wilmington "
        "onto one synchronized harbor call, I watch all seven Eastern Seaboard houses lock "
        "ranks for Monday afternoon."
    )
    beat_173 = {
        "turn_metadata": {
            "beat_id": 173,
            "scene_title": "The Seven-House Quorum",
            "location_id": "loc_nassau_admiralty_quay",
            "in_world_timestamp": "2027-01-02T14:20:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 50 minutes",
            "calendar_check": "Advances monotonically +2h50m from 2027-01-02T11:30:00Z to 2027-01-02T14:20:00Z; grounded on Nassau Admiralty Quay beside impounded Estrella del Mar.",
            "why_cut_here": "Plants New Trigger #2 (`trg_panamanian_bar_arrest_warrant`) locking the 56-hour Final Plenary Reckoning, showcases Isabel's independent transatlantic press bombshell, and unites all seven Eastern Seaboard coastal houses behind Virginia's Vault One Dual-Bench strategy!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Marsh, and Owen Gallagher need unanimous synchronized daylight attestation from all five remaining coastal houses plus a live Virginia Federal Judge before Monday 4:00 PM; Graham Pinckney and Margaret Fenwick want hard guarantees no offshore or northern council hijacks local autonomy.",
                    "what_if_they_fail": "If even one of the seven 1864 counterparts fails live verification by 4:00 PM Monday, London's Crown-Reserve stay freezes all seven houses indefinitely.",
                    "why_now": "Forty-nine hours and forty minutes remain until Monday Jan 4 at 4:00 PM, and Virginia's Senior Judge Halstead has not yet confirmed a live holiday weekend video bench.",
                },
                "value_charge_flip": "coastal_coalition: five_houses_fragmented -> all_seven_eastern_seaboard_houses_aligned",
                "active_opposition_and_clock": "49 hours 40 minutes to Monday Jan 4 4:00 PM Privy Council Crown-Reserve deadline; Hugh Albury out on bail awaiting his London Queen's Counsel.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Uniting seven prideful, historically fractious coastal houses across five American states plus a sitting U.S. Federal Circuit Judge over New Year's weekend demands zero coercion and total clarity.",
            "pressure_and_dilemma": "Even with all six outside coastal houses aligning, Bramwell Crossing's Fourth Seal sits 800 miles north in snow -- meaning Martin Galloway and Sheriff Harlan must persuade Senior Judge Arthur Halstead before Sunday noon!",
            "active_triggers_and_rules_audit": _nine_audits({
                "trg_palmetto_charleston_schism_ledger": (
                    "firing",
                    "All seven coastal houses (Charleston, Savannah, Annapolis, Cape May, Wilmington, newly recanted St. Michaels, and Bramwell) unite voluntarily on one Atlantic call.",
                ),
                "trg_foundry_vault_1924c_municipal_seal": (
                    "firing",
                    "Isabel's four-paper Atlantic + Nassau Tribune front page breaks Albury's Vault 1924-C furnace order and corrupt port-deputy mortgage live across both coasts.",
                ),
            }),
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Estrella del Mar is arrested under Bahamian Supreme Court seal, St. Michaels's seal is locked inside Locker 14, and Charleston's genuine 1864 Redemption Ledger awaits Monday vacatur",
                        "Charleston's Battery Board will deliver live notarized judicial attestation from South Carolina Chancery Monday at 2:00 PM sharp",
                    ],
                    "falsely_believes": [
                        "That coordinating seven houses ends Bayshore's last legal angle cleanly on Monday"
                    ],
                    "hides": [
                        "Rare unguarded pride hearing Owen Gallagher stand upright again on the line"
                    ],
                    "must_not_know": [
                        "That Albury's London solicitor is flying in with Henrik Halvorsen's 1864 signature"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her joint Nassau Tribune and four-paper Atlantic afternoon extra just dropped across Virginia, Charleston, Maryland, and Bay Street naming Hugh Albury's bail surrender, Vault 1924-C's rescued ledger, and the assistant port deputy's Bayshore mortgage",
                        "She is tracking every incoming London diplomatic flight into Lynden Pindling Airport through Sunday evening on her own press authority",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Pure journalistic triumph seeing Bay Street's silence shattered across two nations"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 172 (Justice Rolle remanded Albury on $2M bail and approved Monday 2:00 PM Dual-Bench Video Attestation) -> Because Marshal Knowles seals Estrella del Mar's gangway while Isabel's press bombshell breaks across both coasts and all seven coastal houses synchronize their Monday 2:00 PM court links -> New Trigger #2 (`trg_panamanian_bar_arrest_warrant`) locks the 56-hour Final Plenary Reckoning into place.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Deliver a sentimental unity toast.",
                    "original_chosen_reaction": "Confirm Charleston's Chancery judge for Monday 2:00 PM with dry Lowcountry crispness while warning Eleanor Marsh flatly that Charleston still answers to Charleston once London folds.",
                    "new_light_reframe": "Sets up Beat 175's authentic post-victory governance friction.",
                    "voice_fingerprint_check": "Tart, dignified Charleston maritime-trustee voice.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Fade into the background during the conference call.",
                    "original_chosen_reaction": "Remind everyone sharply that Thomas Hargrave's November 1864 Alloy Pour III foundry ledger links all seven houses metallurgically and volunteer to testify beside Brooks Monday afternoon.",
                    "new_light_reframe": "Keeps Vivienne an active equal pillar of Season 3.",
                    "voice_fingerprint_check": "Dry, incandescent Tidewater botanist precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet deep satisfaction seeing seven independent human houses rally purely through earned honesty and verified records across 109 zero-compulsion beats.",
                    "whole_life_pressure": "Forty-nine hours until Monday 4:00 PM with Virginia's Judge Halstead still needing confirmation.",
                    "sensory_perceptions": {
                        "sight": "Bright yellow Commonwealth Arrest tape strung taut across Estrella del Mar's white teak gangway behind Marshal Knowles's departing launch, and Isabel's fresh newsprint headline fluttering in warm salt wind.",
                        "hearing": "Pinckney, Fenwick, Brennan, Okafor, and Kowalski answering roll call crisp over the conference speaker.",
                        "touch_and_kinesthetics": "Warm trade wind lifting his linen sleeves and Clara's calm glance beside him.",
                        "smell": "Fresh printer's ink, ocean brine, and sunlit coral.",
                        "taste": "Clean warm salt air.",
                    },
                    "triggered_memories": ["Standing silent in Founders' Archive Reading Room in Season 2 Beat 110 watching four houses beat Victor Delacroix's severance motion."],
                    "emotions": {
                        "surface_emotion": "Steady, quiet command",
                        "hidden_underlying_emotion": "Fierce pride watching Clara hold seven centuries-old coastal houses together without a single mind trick",
                    },
                    "needs": ["Get Galloway and Sheriff Harlan confirming Judge Halstead's Monday Virginia bench by Sunday morning"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Razor investigative momentum watching Bay Street's political cover evaporate on afternoon newsstands.",
                    "whole_life_pressure": "Already cross-checking British Airways London-to-Nassau private legal courier manifests for Sunday.",
                    "sensory_perceptions": {
                        "sight": "Fresh afternoon edition of the Nassau Tribune reading 'BAYSHORE DIRECTOR ON $2M BAIL AFTER PRE-DAWN YACHT ARREST & HOLIDAY VAULT FIRE'.",
                        "hearing": "All seven coastal houses syncing Monday 2:00 PM judicial links.",
                        "touch_and_kinesthetics": "Crisp newsprint snapping lightly against her fingers in sea breeze.",
                        "smell": "Printing ink and warm salt spray.",
                        "taste": "Bright satisfaction.",
                    },
                    "triggered_memories": ["Printing Sunday's Bramwell Extra right past Grant Whitaker's lawyers in Season 2."],
                    "emotions": {
                        "surface_emotion": "Fierce unbought energy",
                        "hidden_underlying_emotion": "Quiet alert instinct wondering who Hugh Albury flew out of London tomorrow",
                    },
                    "needs": ["Track Albury's arriving London counsel independently ahead of Monday"],
                    "intentions": "Drop the fresh afternoon extra on the bench and keep her press line sharp.",
                    "internal_monologue": "Both coasts have Hugh Albury's bail photo on page one before three o'clock, and my bureau is already watching tomorrow's London arrivals board.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded equal-house pride seeing Alderbrook's 1864 pour-book help anchor the entire Atlantic seaboard.",
                    "whole_life_pressure": "Missing her snowy Goochland glasshouse winter beds while committed cleanly through Monday.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's scorched 1864 pour-book resting steady beneath her gloved thumb on warm coral limestone.",
                        "hearing": "Thomas Okafor and Lydia Brennan confirming live Monday judicial links from Cape May and Savannah.",
                        "touch_and_kinesthetics": "Warm Bahamian sunlight across her wool travel shawl.",
                        "smell": "Salt harbor air and bitter dried vervain.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": ["Setting her brass safe tin on Halvorsen Manor's porch in Beat 108 declaring 'No debt runs between our houses.'"],
                    "emotions": {
                        "surface_emotion": "Dry, resolute parity",
                        "hidden_underlying_emotion": "Quiet warmth watching Henrik stand calm beside Damian without old guilt weighing either shoulder",
                    },
                    "needs": ["Lock her metallurgical testimony beside Brooks for Monday 2:00 PM"],
                    "intentions": "Confirm Alderbrook's live testimony and remind Marsh that Virginia's Vault One stays home.",
                    "internal_monologue": "All seven houses answering on one line, zero debt between Bramwell and Alderbrook, and Monday afternoon my grandfather's pour-book finishes Bay Street for good.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed endurance holding the whole seven-harbor chessboard effortlessly in view.",
                    "whole_life_pressure": "Waiting for Martin Galloway's Sunday morning verdict on whether Senior Judge Arthur Halstead will open Bramwell Hearing Room One live on Monday.",
                    "sensory_perceptions": {
                        "sight": "Yellow Admiralty Arrest seal bright across Estrella del Mar's white hull against turquoise water.",
                        "hearing": "All six coastal voices confirming Monday 2:00 PM sharp.",
                        "touch_and_kinesthetics": "Warm coral stone under her palm and Damian's calm presence right beside her.",
                        "smell": "Salt air, newsprint ink, and warm limestone.",
                        "taste": "Clean coastal breeze.",
                    },
                    "triggered_memories": ["Standing on Bramwell Courthouse steps with Walter Hollis before December 7."],
                    "emotions": {
                        "surface_emotion": "Luminous, focused command",
                        "hidden_underlying_emotion": "Deep quiet gratitude for every single uncoerced ally standing on this line",
                    },
                    "needs": ["Get Martin Galloway and Cole Harlan on Sunday morning's call confirming Judge Halstead's Virginia link"],
                    "intentions": "Seal the seven-house Monday protocol cleanly and give everyone tonight to breathe before Sunday's Virginia check-in.",
                    "internal_monologue": "Six coastal houses locked for two PM Monday, Estrella del Mar under yellow arrest tape, and tomorrow morning Martin Galloway tells us if Judge Halstead rolls County Asset Tag four-oh-nine back into Hearing Room One.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU ADMIRALTY QUAY - AFTERNOON\n\n"
                "Bright turquoise chop glitters behind impounded yacht Estrella del Mar as MARSHAL CAPTAIN WARREN KNOWLES posts yellow Admiralty Arrest seals cleanly across its gangway. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_panamanian_bar_arrest_warrant",
                    100,
                    {
                        "name": "Nassau Outer-Bar Admiralty Writ of Arrest & Full Seven-Charter Reckoning Clock",
                        "activation_status": "active",
                        "condition": "Triggered when Justice Malcolm Rolle's Emergency Admiralty Writ arrests Estrella del Mar inside Nassau's outer bar, remands Hugh Albury on $2M Commonwealth bail, and locks St. Michaels's original 1864 Charter Seal inside Locker 14 while Hugh Albury's overnight London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ freezes all seven Eastern Seaboard charters into a mandatory 56-hour Final Plenary Reckoning (Monday Jan 4, 2:00 PM-4:00 PM deadline -> Tuesday Jan 5 lien expiry).",
                        "exceptions": [
                            "Exempts Bramwell Crossing's permanently deeded 312 municipal waterworks acres, irreversible $450,000 public conservation endowment, and Vivienne Hargrave's clear Alderbrook Hall title",
                            "Automatically collapses Albury's London Crown-Reserve stay if all seven original Eastern Seaboard signatories enter synchronized live judicial daylight attestation matching every 1864 counterpart alongside the rescued 1924 Foundry Casting Ledger before Monday Jan 4 at 4:00 PM",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on any Bahamian marshal, port pilot, witness, or Panamanian crew member under permanent trg_hearth_threshold_covenant discipline",
                            "Hugh Albury remains vervain-shielded and protected by Commonwealth bail-arbitration privilege until Monday's plenary gavel falls",
                        ],
                        "cooldown_or_timer_hours": 56.0,
                        "intensity_driver": "estrella_del_mar_arrested_privy_council_crown_reserve_writ_binding_all_seven_houses_to_monday_4pm",
                    },
                    "Planting New Trigger #2 (trg_panamanian_bar_arrest_warrant) locking the arrested Panamanian yacht and London Crown-Reserve writ into Monday Jan 4's Final Plenary Reckoning",
                    trigger_id="trg_panamanian_bar_arrest_warrant",
                    targets=["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_hugh_albury", "npc_justice_rolle", "npc_owen_gallagher"],
                )
                + " On the sunlit coral bench, ISABEL slaps her fresh Nassau Tribune afternoon extra beside ELEANOR MARSH's speakerphone ringed by unshielded CLARA, OWEN GALLAGHER, VIVIENNE HARGRAVE, JULIAN BROOKS, HENRIK, and Damian.\n\n"
                "ISABEL\n"
                "Live across Nassau and four Atlantic papers twenty minutes ago: Hugh Albury's two-million-dollar bail surrender, Vault Nineteen-Twenty-Four-C's holiday kerosene fire, and the assistant port deputy's Bayshore condo mortgage. Bay Street's political cover just evaporated in broad daylight, strictly on my bureau's own ink.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Fine work, Miss Morales, and glad to hear your steady voice back on the right side of the rail, Owen. Charleston Chancery Court confirms live video attestation for Monday two PM sharp, Eleanor, provided Baltimore remembers Charleston keeps full local harbor sovereignty once London folds.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Annapolis Chancery, St. Michaels's local trustees, Savannah's Lydia Brennan, Cape May's Thomas Okafor, and Wilmington's Nora Kowalski are all confirmed live on court video for Monday at two sharp. That gives you six coastal charters synchronized cleanly before four PM.\n\n"
                "VIVIENNE HARGRAVE\n"
                "And Thomas Hargrave's November eighteen sixty-four Alloy Pour Three foundry ledger sits right beside Julian Brooks's spectrometer here in Nassau to tie all seven metallic seals together under oath.\n\n"
                "OWEN GALLAGHER\n"
                "St. Michaels's original seal sits locked safely inside Locker Fourteen, my local trustees already cleared our Maryland preservation pool refinancing, and I will sit right beside Eleanor Marsh in Justice Rolle's courtroom Monday afternoon until London's writ is dead.\n\n"
                "ELEANOR MARSH\n"
                "Six coastal houses aligned without a single coerced syllable, Graham, and every local charter retains its own stone once Monday closes.\n\n"
                "CLARA rests her unshielded palm calmly beside Isabel's newsprint headline, glancing once at Damian.\n\n"
                "CLARA\n"
                "Which leaves one final hinge forty-nine hours from now: Vault One stays bolted in Bramwell snow, zero exceptions. Martin Galloway and Sheriff Harlan are knocking on Senior Circuit Judge Arthur Halstead's Virginia door tonight to ask for a live Monday two PM Dual-Bench Video Link with County Asset Tag four-oh-nine back on the rail. Get real sleep tonight, everyone; Virginia calls us at eight-fifteen sharp tomorrow morning."
            )
        },
        "player_handoff": {
            "active_dilemma": "New Trigger #2 (`trg_panamanian_bar_arrest_warrant`) is live! Six coastal houses are synchronized for Monday Jan 4 at 2:00 PM while Isabel's press bombshell strips Albury's Bay Street cover, leaving Virginia's Judge Arthur Halstead and Vault One as the decisive seventh hinge.",
            "prompt": "Advance eight hours and thirty minutes to 10:50 PM Saturday night inside your trade-wind harbor suite with unshielded Clara (110 straight zero-compulsion beats complete!) for Consensual Adult Intimacy Sequence #2 before Sunday morning's Virginia call.",
        },
    }

    # =========================================================================
    # BEAT 174: After the Outer Bar (Saturday, Jan 2, 2027 | 10:50 PM)
    # =========================================================================
    move_174 = (
        "Eight hours and thirty minutes later at ten-fifty warm Saturday night inside our quiet "
        "coral-stone harbor veranda suite after thirty-six relentless hours from New Year's Eve "
        "quay to Nassau's outer lighthouse bar, I bolt the cedar door softly while distant "
        "harbor lamps glint across the impounded white hull of Estrella del Mar under yellow "
        "arrest tape. Setting my dark linen jacket across the rattan chair with one hundred and "
        "ten straight beats behind us and not one human mind forced, I cross unhurriedly to "
        "unshielded Clara beside the moon-washed archway, slide both gentle palms smoothly "
        "along her waist, and tell her quietly that if a hundred and sixty years of midnight "
        "hunger had ever shown me what earning one real night beside her felt like, I would "
        "have burned every parlor trick a century sooner."
    )
    beat_174 = {
        "turn_metadata": {
            "beat_id": 174,
            "scene_title": "After the Outer Bar",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-02T22:50:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 | 10:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "Advances monotonically +8h30m from 2027-01-02T14:20:00Z to Saturday 2027-01-02T22:50:00Z; grounded in Nassau Harbor Suite after arresting Estrella del Mar.",
            "why_cut_here": "Delivers Consensual Adult Intimacy Sequence #2 (50% non-graphic soft-erotic literary prose / 50% crisp HBO FADE TO BLACK), richly embodying the implicit core theme of trading hollow hedonic compulsion for chosen stewardship, mutual free will, and earned belonging (never naming any framework!) right before Sunday's final convergence.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara want one deeply anchored, unhurried night of chosen tenderness after winning Nassau's outer bar cleanly.",
                    "what_if_they_fail": "They miss the earned human harvest of 110 straight zero-compulsion beats before Monday's Season 3 Finale storm hits.",
                    "why_now": "Saturday night between the yacht arrest and Sunday morning's Virginia Federal Bench confirmation.",
                },
                "value_charge_flip": "relentless_36h_sprint -> deep_sovereign_chosen_belonging",
                "active_opposition_and_clock": "Hugh Albury's London Queen's Counsel boarding overnight flight to Nassau with an undisclosed 1864 Henrik Halvorsen rider; 41 hours until Monday 4:00 PM.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Holding onto tenderness, humor, and real chosen presence on the eve of a seven-harbor transatlantic climax.",
            "pressure_and_dilemma": "Tomorrow brings Virginia's judicial answer and Albury's final London strike; tonight belongs solely to two sovereign adults who chose every mile.",
            "active_triggers_and_rules_audit": _ten_audits({
                "trg_hearth_threshold_covenant": (
                    "firing",
                    "110 straight zero-compulsion beats honored effortlessly; unshielded Clara chooses closeness on complete equal footing.",
                ),
            }),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Estrella del Mar sits under yellow Admiralty arrest tape right outside their louvers, all six sister coastal houses confirmed Monday 2:00 PM, and Martin Galloway calls at 8:15 AM Sunday with Judge Halstead's Virginia verdict",
                        "Damian kept 110 consecutive beats completely free of compulsion across Virginia, South Carolina, and the Bahamas",
                    ],
                    "falsely_believes": [
                        "That London's Privy Council Crown-Reserve seven-house attestation is Hugh Albury's final card"
                    ],
                    "hides": [
                        "Radiant, anchored joy standing beside the man Damian chose to become"
                    ],
                    "must_not_know": [
                        "That Albury's London solicitor is landing Sunday carrying an 1864 rider signed by Henrik Halvorsen"
                    ],
                },
            },
            "cause_and_effect": "Beat 173 (Arresting Estrella del Mar and uniting six sister coastal houses under New Trigger #2) -> Because Damian and unshielded Clara share an unhurried, deeply tactile night of consensual intimacy and chosen belonging -> They wake sunlit and wholly united for Beat 175's Sunday morning Virginia confirmation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a stiff philosophical lecture about redemption.",
                    "original_chosen_reaction": "Answer Damian's quiet candor with warm, playful dryness about his terrible cavalry-scout coffee and real life back in snowy Bramwell, then guide his hands and mouth into slow, unhurried sensual closeness.",
                    "new_light_reframe": "Makes chosen belonging feel tactile, adult, witty, and deeply lived-in.",
                    "voice_fingerprint_check": "Warm, dry, luminous Clara Reid voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounded serenity knowing chosen craft, ordinary home, and mutual free will outweigh every easy shortcut he ever took across a century.",
                    "whole_life_pressure": "Eight-fifteen Sunday speakerphone call from Virginia snow.",
                    "sensory_perceptions": {
                        "sight": "Amber bedside lamplight warming the curve of Clara's cheek, neck, and collarbone beside dark mahogany louvers opening onto quiet harbor stars.",
                        "hearing": "Soft Atlantic swell lapping coral stone and her steady, warm breath right against his lips.",
                        "touch_and_kinesthetics": "Warmth of her hands gliding softly beneath his linen collar, smooth skin warming beneath his patient palms, and unhurried closeness held in tender restraint.",
                        "smell": "Warm ocean salt, soft linen, and night jasmine.",
                        "taste": "Warm lips and clean sea air.",
                    },
                    "triggered_memories": ["Standing beside her on Beat 128's snow-dusted Founders' Archive steps after Season 2 closed cleanly."],
                    "emotions": {
                        "surface_emotion": "Unhurried, devoted warmth",
                        "hidden_underlying_emotion": "Complete quiet certainty that Bramwell Crossing and Clara Reid are home forever",
                    },
                    "needs": ["Hold Clara in patient, unhurried tenderness until Sunday sunrise"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unguarded joy and physical ease with zero shields or unspoken hedges left.",
                    "whole_life_pressure": "Virginia calls at 8:15 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Harbor starlight past open shutters and the gentle dark steadiness in Damian's eyes.",
                        "hearing": "Soft trade wind rustling palm leaves and the quiet catch of his warmth along her throat.",
                        "touch_and_kinesthetics": "His mouth lingering unhurriedly from her lips along her jaw down to the warm pulse above her collarbone as her palms slide softly down his spine.",
                        "smell": "Clean salt breeze, cedar, and warm skin.",
                        "taste": "Quiet heat.",
                    },
                    "triggered_memories": ["Morning coffee in Bramwell's sunlit kitchen wearing his rolled-cuff knit sweater."],
                    "emotions": {
                        "surface_emotion": "Dry, radiant tenderness",
                        "hidden_underlying_emotion": "Fierce, deep certainty that whatever London flies in Monday cannot touch what they built",
                    },
                    "needs": ["Stay wrapped completely in warm, unhurried closeness tonight"],
                    "intentions": "Meet Damian mouth-to-mouth in slow, reciprocal sensual presence through fade-to-black.",
                    "internal_monologue": "One hundred and ten straight beats without a single shortcut, Estrella del Mar sitting under yellow tape outside our window, and his hands warmer and steadier than anything I ever imagined back on Beat One's wet steps.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Soft amber lamplight glows over whitewashed coral stone while warm trade wind stirs open mahogany louvers above harbor stars. Unshielded CLARA lifts both warm palms smoothly to Damian's dark collar, meeting his quiet candor with dry, luminous tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "quiet_unarmored_belonging -> sovereign_devoted_stillness",
                    },
                    "After 110 straight zero-compulsion beats and arresting Estrella del Mar, Damian meets unshielded Clara in complete patient devotion",
                )
                + "\n\n"
                "CLARA\n"
                "Do not get too poetic before you learn how to brew coffee that does not taste like scorched cavalry beans, Mr. Halvorsen. Still, look outside those louvers for two seconds: Estrella del Mar sits under yellow Admiralty arrest tape, six coastal houses stand behind us, and you kept one hundred and ten straight turns without overriding one living mind. Come here.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, drawing his mouth cleanly to hers in a slow, lingering kiss rich with quiet heat and unhurried ease.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this soft cotton slips off my shoulder. Tomorrow morning Martin Galloway calls from Virginia snow, Monday we finish Hugh Albury's London riddle in full daylight, and by Wednesday I intend to wake up back inside our quiet blue-ridge kitchen. Tonight let your lips trace unhurriedly along my jaw and throat while the harbor stays calm.\n\n"
                "Amber lamplight glides softly across warm skin as Damian's mouth moves in patient restraint from her lips along the curve of her neck down to the steady pulse above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide softly down his back. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "razor_pre_dawn_readiness -> anchored_sovereign_warmth",
                    },
                    "Unshielded Clara embraces unhurried, deeply earned consensual intimacy before Sunday's Virginia confirmation",
                )
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the ocean breeze moves across the shutters and every admiralty seal on Bay Street stays locked outside our door. Zero brass lockets resting cold between us, zero hollow midnight games, zero debts left between two stubborn people who built a home worth keeping. Nothing left tonight except warm skin, steady breath, your lips lingering gently along my collarbone, your hands patient along my spine, and chosen ground. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as lamplight softens the line of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Consensual Adult Intimacy Sequence #2 closes cleanly on a crisp HBO fade-to-black after 110 straight zero-compulsion beats, right ahead of Sunday morning's decisive 8:15 AM speakerphone call from Virginia.",
            "prompt": "Cut cleanly across the fade-to-black nine hours and twenty-five minutes later to 8:15 AM bright Sunday morning, January 3, 2027 as Sheriff Cole Harlan, Clerk Walter Hollis, and Martin Galloway (beside his clanking Blue Ridge radiator!) deliver Senior Judge Arthur Halstead's Virginia Dual-Bench answer while Marsh and Fenwick clash over post-Monday leadership.",
        },
    }

    # =========================================================================
    # BEAT 175: Sunday Cables From Seven Harbors (Sunday, Jan 3, 2027 | 8:15 AM)
    # =========================================================================
    move_175 = (
        "Nine hours and twenty-five minutes across the fade-to-black to eight-fifteen bright "
        "Sunday morning inside our sunlit coral-stone harbor suite, I swing the louvered "
        "veranda shutters wide onto sparkling turquoise water while unshielded Clara pours "
        "dark roast coffee wearing my charcoal linen button-down with folded cuffs beside "
        "Henrik, Vivienne Hargrave, and Julian Brooks. Stepping quietly beside the marble "
        "table as Eleanor Marsh links Sheriff Cole Harlan, Clerk Walter Hollis, and "
        "Investigator Martin Galloway live from snowy Virginia directly alongside Annapolis's "
        "Margaret Fenwick, I listen closely for Senior Circuit Judge Arthur Halstead's answer "
        "on Monday afternoon's Dual-Bench Video Link."
    )
    beat_175 = {
        "turn_metadata": {
            "beat_id": 175,
            "scene_title": "Sunday Cables From Seven Harbors",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2027-01-03T08:15:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 | 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 25 minutes",
            "calendar_check": "Advances monotonically +9h25m across fade-to-black from Saturday 2027-01-02T22:50:00Z to Sunday 2027-01-03T08:15:00Z.",
            "why_cut_here": "Delivers a crisp HBO morning-after cut linking Virginia snow directly to Nassau sun: Cole Harlan and Walter Hollis verify Vault One, Vault Two, County Asset Tag 409, and Bramwell's 312 acres untouched; Martin Galloway confirms Senior Judge Arthur Halstead will open Bramwell Hearing Room One live at 2:00 PM Monday via Dual-Bench Video Link with Justice Malcolm Rolle; AND Margaret Fenwick sparks genuine adult political friction with Eleanor Marsh over replacing Baltimore's unilateral chairmanship with a rotating seven-house council!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Marsh need confirmation that Senior Judge Arthur Halstead will sit live in Bramwell Monday at 2:00 PM inspecting Vault One under County Asset Tag 409; Margaret Fenwick wants Marsh to commit right now to converting Baltimore's permanent chairmanship into a rotating seven-house council after Monday.",
                    "what_if_they_fail": "Without Judge Halstead's live Virginia video bench, Vault One fails London's seven-counterpart deadline by 4:00 PM Monday; without resolving governance friction cleanly, six coastal houses splinter the morning after victory.",
                    "why_now": "Thirty-one hours and forty-five minutes remain until Monday Jan 4 at 4:00 PM.",
                },
                "value_charge_flip": "seventh_house_hinge: uncertain_in_virginia -> locked_via_halstead_dual_bench_video_link",
                "active_opposition_and_clock": "31 hours 45 minutes until Monday Jan 4 4:00 PM deadline; Albury's London Queen's Counsel scheduled to land at Nassau airport this afternoon.",
                "someone_behaves_badly": "Margaret Fenwick ambushes Eleanor Marsh right on the seven-house Sunday call demanding Baltimore surrender permanent chairmanship to a rotating council before Annapolis signs its Monday final protocol, triggering sharp territorial bristling from Marsh.",
            },
            "core_problem": "Winning the legal battle against Bayshore immediately exposes the deeper political question inside the Chesapeake Registry: who governs seven independent sanctuaries once no single central vault rules them?",
            "pressure_and_dilemma": "Marsh spent thirty years guarding Baltimore's central authority, yet Fenwick and Pinckney won't trade Bay Street's leash for permanent Baltimore paternalism.",
            "active_triggers_and_rules_audit": _ten_audits({
                "trg_1864_sanctuary_reciprocity_seal": (
                    "firing",
                    "Sheriff Cole Harlan and Clerk Walter Hollis confirm Vault One, Vault Two's locket and seed vial, County Asset Tag 409, and all 312 waterworks acres sit untouched in Virginia snow ready for Judge Halstead's Monday 2:00 PM live video bench.",
                ),
                "trg_panamanian_bar_arrest_warrant": (
                    "firing",
                    "Judge Arthur Halstead's Dual-Bench Video Sitting plus County Asset Tag 409 lock in the exact synchronized seven-house attestation required to collapse London's Crown-Reserve stay before Monday 4:00 PM!",
                ),
            }),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Senior Circuit Judge Arthur Halstead agreed cleanly to open Bramwell Courthouse Hearing Room One at 2:00 PM Monday via encrypted federal-commonwealth judicial video straight into Justice Malcolm Rolle's Nassau bench",
                        "Clerk Walter Hollis already wheeled County Asset Tag 409 onto the velvet cradle beside Vault One's unopened Fourth Seal box so Horace Whitaker's Dec 19, 1864 underside waiver and B.M.H. Ledger IV verify live on camera without Vault One ever crossing Bramwell's county line",
                    ],
                    "falsely_believes": [
                        "That Monday's live Dual-Bench link closes the whole Nassau affair cleanly"
                    ],
                    "hides": [
                        "Gruff rural-exile grin hearing his leaking Blue Ridge radiator clank right through a transatlantic supreme-court prep call"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Annapolis, Charleston, Savannah, Cape May, Wilmington, St. Michaels, and Bramwell are all aligned for Monday 2:00 PM",
                        "She intends to force Eleanor Marsh right now to agree to a rotating seven-house Registry council after Monday so no future registrar misses a town like St. Michaels bleeding out for eight years",
                    ],
                    "falsely_believes": [
                        "None; pure sharp Maryland political timing"
                    ],
                    "hides": [
                        "Respect for Marsh tempered by zero tolerance for central-office turf wars"
                    ],
                    "must_not_know": [
                        "About Hugh Albury's London solicitor carrying Henrik's 1864 signature"
                    ],
                },
            },
            "cause_and_effect": "Beat 174 (Quiet Saturday night after uniting six coastal houses) -> Because Sheriff Harlan, Clerk Hollis, and Martin Galloway confirm Senior Judge Arthur Halstead will convene Monday's 2:00 PM Dual-Bench Video Sitting with County Asset Tag 409 in Virginia snow while Marsh concedes Fenwick's rotating-council demand -> All seven houses enter Monday afternoon's Season 3 Finale completely locked in, right before Beat 176's final bombshell hits.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Cheerfully wait until after Monday to discuss governance.",
                    "original_chosen_reaction": "Pick the exact moment Marsh feels victorious on Sunday morning to press hard for converting Baltimore's permanent chairmanship into a rotating seven-house council, forcing real political candor.",
                    "new_light_reframe": "Keeps adult institutional politics alive like *The Wire* and *Succession*.",
                    "voice_fingerprint_check": "Blunt, seasoned former Maryland state-senator cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Deliver dry exposition without personality.",
                    "original_chosen_reaction": "Report Judge Halstead's agreement right beside his clanking Blue Ridge radiator, dryly teasing Walter Hollis for polishing County Asset Tag 409 like a prize silver cup.",
                    "new_light_reframe": "Grounds Season 2's home-front callback in warm, authentic voice.",
                    "voice_fingerprint_check": "Gruff, dry Virginia state-investigator voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry quiet amusement listening to Galloway's radiator clank over a transatlantic supreme-court line while Fenwick needles Marsh's northern pride.",
                    "whole_life_pressure": "Twenty-nine hours until Monday 2:00 PM Dual-Bench gavel.",
                    "sensory_perceptions": {
                        "sight": "Bright Bahamian sunlight washing white stone and Clara pouring dark island coffee in his rolled charcoal linen shirt.",
                        "hearing": "Familiar metallic Virginia radiator clank echoing behind Martin Galloway's gruff voice and Margaret Fenwick's brisk political ambush.",
                        "touch_and_kinesthetics": "Warm ceramic mug smooth in his palms and ocean air drifting through open louvers.",
                        "smell": "Fresh dark roast coffee and warm tropical salt.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Season 2 Beat 118 watching Judge Halstead step down from the bench over County Asset Tag 409's glowing blue-white ultraviolet cone."],
                    "emotions": {
                        "surface_emotion": "Wry, relaxed alertness",
                        "hidden_underlying_emotion": "Warm grounded pride hearing Cole Harlan confirm Bramwell's 312 acres and Vault One safe in Virginia snow",
                    },
                    "needs": ["Let Monday's Dual-Bench protocol lock completely and keep alert for Isabel's afternoon airport check"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of institutional turf pride bristling sharply at Fenwick's ambush before hard self-awareness wins out.",
                    "whole_life_pressure": "Managing seven sovereign coastal boards while staring down a London Privy Council writ tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Clara and Vivienne exchanging one quiet, unreadable glance across the coffee tray.",
                        "hearing": "Margaret Fenwick pushing hard for a rotating seven-house Registry chair right on the live Sunday line.",
                        "touch_and_kinesthetics": "Fingers tightening briefly around her silver pen before relaxing.",
                        "smell": "Strong coffee and coastal humidity.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Owen Gallagher's raw rebuke in Room 312 three nights ago about Baltimore overlooking St. Michaels's seawall."],
                    "emotions": {
                        "surface_emotion": "Bristling territorial annoyance",
                        "hidden_underlying_emotion": "Grudging recognition that Fenwick is right and rotating stewardship will outlive any one registrar",
                    },
                    "needs": ["Keep all seven houses airtight through Monday 4:00 PM"],
                    "intentions": "Snap back once at Fenwick's timing, then concede the rotating council cleanly on the record.",
                    "internal_monologue": "Typical Annapolis timing, ambushing me on Sunday morning before London even sits down. Yet Owen Gallagher was right Thursday night: one office in Baltimore should never hold all seven keys alone.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep sunlit ease feeling Bramwell Crossing's snow-quiet home front lock right onto Nassau's harbor table.",
                    "whole_life_pressure": "Checking her phone for Isabel's afternoon check on arriving London courier flights.",
                    "sensory_perceptions": {
                        "sight": "Bright Bahamian sunlight catching her rolled charcoal linen cuffs and Julian Brooks smiling warmly beside Vivienne.",
                        "hearing": "Sheriff Harlan confirming Vault One, Vault Two, and all 312 staked acres spotless under Virginia frost.",
                        "touch_and_kinesthetics": "Warm linen sleeve soft against her forearm and fresh mug in hand.",
                        "smell": "Dark roast coffee and sea wind.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Morning-after coffee in Beat 152 and Beat 159 right before major breaks."],
                    "emotions": {
                        "surface_emotion": "Warm, crisp composure",
                        "hidden_underlying_emotion": "Quiet watchful instinct wondering what Hugh Albury's London solicitor is carrying off today's flight",
                    },
                    "needs": ["Finalize Monday's Dual-Bench checklist with Hollis and Galloway and check Isabel's evening airport update"],
                    "intentions": "Thank Harlan, Hollis, and Galloway cleanly and keep the room steady.",
                    "internal_monologue": "Senior Judge Arthur Halstead rolling County Asset Tag four-oh-nine back onto Hearing Room One's rail live on video tomorrow at two! Vault One never leaves Virginia snow, and London's seven-house trap is dead unless Hugh Albury has one last ghost on today's plane.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless bureau radar tracking private diplomatic arrivals off today's London flight.",
                    "whole_life_pressure": "Working her Nassau Tribune customs contacts at Lynden Pindling Airport.",
                    "sensory_perceptions": {
                        "sight": "British Airways flight BA-253 courier-pouch log scrolling across her tablet screen.",
                        "hearing": "Jet turbines whining over runway concrete.",
                        "touch_and_kinesthetics": "Warm phone battery heating her palm.",
                        "smell": "Jet fuel and tropical hibiscus.",
                        "taste": "Iced black coffee.",
                    },
                    "triggered_memories": ["Pulling Nassau corporate registries at dawn on Christmas Day."],
                    "emotions": {
                        "surface_emotion": "Razor focus",
                        "hidden_underlying_emotion": "Sudden cold jolt spotting a Queen's Counsel courier pouch labeled 'Halvorsen 1864 Co-Signatory Rider'",
                    },
                    "needs": ["Confirm the exact London manifest and meet Clara on Admiralty Quay at dusk"],
                    "intentions": "Verify Albury's London counsel arrival cleanly before sunset.",
                    "internal_monologue": "Queen's Counsel Nigel Pemberton just cleared customs from London carrying a sealed Privy Council Admiralty pouch marked 'Halvorsen 1864 Rider'. Something big is dropping tonight.",
                    "offscreen_activity": "Tracks British Airways London-to-Nassau legal courier arrivals at Lynden Pindling Airport through her Nassau Tribune customs sources.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - MORNING\n\n"
                "Bright Sunday sun floods whitewashed coral stone. Unshielded CLARA pours dark roast coffee wearing Damian's rolled charcoal linen shirt beside HENRIK, VIVIENNE HARGRAVE, JULIAN BROOKS, and Damian as ELEANOR MARSH links SHERIFF COLE HARLAN, CLERK WALTER HOLLIS, INVESTIGATOR GALLOWAY, and MARGARET FENWICK live on speakerphone. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "nassau_harbor_suite",
                        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket",
                        "emotional": "anchored_sovereign_warmth -> bright_sunday_command",
                    },
                    "Clara wakes sunlit and anchored after Saturday night, coordinating Virginia's Dual-Bench confirmation with seven coastal houses",
                )
                + "\n\n"
                "SHERIFF COLE HARLAN (V.O.)\n"
                "Morning from three inches of clean Virginia snow, Clara. Vault One's permanent Charter and mahogany Fourth Seal box, Vault Two's retired brass locket and Dr. Hargrave's dormant winter seed vial, and all three hundred twelve staked waterworks acres sit double-bolted and untouched. Putting Martin on right beside his noisy radiator.\n\n"
                "A familiar metallic radiator clanks sharp over the Virginia line.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "Senior Circuit Judge Arthur Halstead just signed off, folks. Tomorrow, Monday at two PM sharp, Judge Halstead opens Bramwell Courthouse Hearing Room One live on encrypted Dual-Bench Judicial Video straight into Justice Malcolm Rolle's Nassau courtroom, and Walter Hollis already polished County Asset Tag four-oh-nine like a silver trophy so Horace Whitaker's December nineteenth, eighteen sixty-four underside waiver and B-M-H Ledger Four verify live in real time without Vault One moving one inch out of Virginia!\n\n"
                "JULIAN BROOKS\n"
                "Seven synchronized houses, live ultraviolet proof straight off Bramwell's rail, AND our rescued charred May nineteen-twenty-four foundry ledger right in Justice Rolle's hand! London's Crown-Reserve stay dies before three-thirty tomorrow!\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Before we pour champagne, Eleanor, settle one political bill right now before Annapolis transmits its final Monday seal. Once Hugh Albury falls tomorrow, Baltimore surrenders permanent unilateral chairmanship and converts the Registry into an equal rotating seven-house council so no single office ever lets another town like St. Michaels bleed out unseen for eight years.\n\n"
                "ELEANOR MARSH bristles stiffly one sharp second over her coffee mug, then exhales cleanly with dry candor.\n\n"
                "ELEANOR MARSH\n"
                "Typical Annapolis ambush on a Sunday morning, Margaret, and infuriatingly fair. Agreed on the record: Tuesday morning we draft an equal rotating seven-house council. Now hold every court link ready for two PM sharp tomorrow, because Isabel just texted from Nassau airport asking everyone to meet her on Admiralty Quay at seven-thirty dusk."
            )
        },
        "player_handoff": {
            "active_dilemma": "Senior Judge Arthur Halstead confirmed Monday 2:00 PM live Dual-Bench Video Link from snowy Bramwell Hearing Room One rolling County Asset Tag 409 onto the rail so Vault One stays untouched in Virginia, and Marsh conceded Fenwick's rotating seven-house council — yet Isabel just called an urgent 7:30 PM dusk rendezvous on Admiralty Quay straight from Nassau airport!",
            "prompt": "Advance eleven hours and fifteen minutes to 7:30 PM Sunday dusk on Nassau's lantern-lit Admiralty Quay for the Season 3 Act III Cliffhanger (Beat 176 — 112 straight zero-compulsion beats!), where Isabel and coldly self-preserving Celeste Bain drop Hugh Albury's final London bombshell reaching all the way back to Season 1 Beats 3 and 11.",
        },
    }

    # =========================================================================
    # BEAT 176: Eve of the Seventh Seal (Sunday, Jan 3, 2027 | 7:30 PM)
    # =========================================================================
    move_176 = (
        "Eleven hours and fifteen minutes later at seven-thirty warm Sunday dusk along Nassau's "
        "lantern-lit coral Admiralty Quay looking straight across dark harbor chop toward the "
        "impounded white hull of Estrella del Mar and the lit limestone columns of Nassau "
        "Supreme Court, I stand calmly beside unshielded Clara, Henrik, Eleanor Marsh, Vivienne "
        "Hargrave, Julian Brooks, and Owen Gallagher with both hands empty and zero compulsion "
        "across one hundred and twelve consecutive beats. Stepping quietly forward as Isabel "
        "Morales arrives briskly from Lynden Pindling Airport directly ahead of an ice-calm "
        "Celeste Bain holding a blue-stamped British Airways courier manifest photocopy, I wait "
        "without flinching as Bain names the exact unrecorded eighteen sixty-four paper Hugh "
        "Albury's London Queen's Counsel just carried off the plane."
    )
    beat_176 = {
        "turn_metadata": {
            "beat_id": 176,
            "scene_title": "Eve of the Seventh Seal",
            "location_id": "loc_nassau_admiralty_quay",
            "in_world_timestamp": "2027-01-03T19:30:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 | 7:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 15 minutes",
            "calendar_check": "Advances monotonically +11h15m from 2027-01-03T08:15:00Z to Sunday 2027-01-03T19:30:00Z; grounded on Nassau Admiralty Quay 18.5 hours before Monday Jan 4's 2:00 PM Dual-Bench Plenary Finale.",
            "why_cut_here": "Delivers an unforgettable Season 3 Act III Cliffhanger locking straight into Chunk 14 (Season 3 Finale, Beats 177-192): just when all seven coastal houses + Judge Halstead's Virginia Dual-Bench Video Link look set to crush London's Crown-Reserve writ cleanly tomorrow afternoon, Isabel and coldly self-preserving Celeste Bain expose Albury's final London trump card -- an unrecorded 1864 Nassau Crown-Admiralty Co-Signatory Rider bearing HENRIK HALVORSEN'S OWN 1864 INK SIGNATURE from the desperate morning after the Mill Creek cellar fire (Season 1 Beats 3 & 11 callback!), targeting Halvorsen Manor personally even if all seven charters survive!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Damian, and Marsh want to know what Albury's London Queen's Counsel just brought off the plane; Celeste Bain wants zero surprise blindside wrecking her Monday bar defense; Henrik must face one last buried 1864 signature he inked to save Bramwell's neighboring farms 162 years ago.",
                    "what_if_they_fail": "Even if all seven Eastern Seaboard charters defeat London tomorrow afternoon, Bayshore uses Henrik's personal 1864 Crown-Admiralty rider to sever Halvorsen Manor itself from Bramwell's sanctuary permanently.",
                    "why_now": "Eighteen hours and thirty minutes remain until Monday Jan 4's 2:00 PM Dual-Bench Plenary Sitting!",
                },
                "value_charge_flip": "eve_of_finale_certainty: seven_houses_poised_for_victory -> personal_1864_henrik_rider_detonation",
                "active_opposition_and_clock": "18.5 hours until Monday Jan 4 2:00 PM Dual-Bench Plenary Sitting (4:00 PM Stay Expiry -> Tuesday Jan 5 Lien Expiry); Queen's Counsel Nigel Pemberton landed in Nassau with Henrik's 1864 rider.",
                "someone_behaves_badly": "Celeste Bain remains ice-cold and wholly unsentimental, making crystal clear she only leaked the London manifest so Hugh Albury does not ambush her own Monday bar-review bench.",
            },
            "core_problem": "Just as Bramwell and six coastal houses sealed every 1864 and 1924 avenue, Hugh Albury's London Queen's Counsel brings an unrecorded personal 1864 rider bearing Henrik Halvorsen's own hand from the morning after the Mill Creek cellar fire.",
            "pressure_and_dilemma": "With 18.5 hours until Monday's Dual-Bench Plenary Sitting, Henrik must uncover the exact buried truth of that desperate 1864 morning beside Damian, Clara, and Vivienne so they defeat both London's Crown-Reserve writ AND Bayshore's personal claim on Halvorsen Manor without breaking 112 straight beats of zero compulsion!",
            "active_triggers_and_rules_audit": _ten_audits({
                "trg_hearth_threshold_covenant": (
                    "firing",
                    "112 consecutive zero-compulsion beats complete entering Season 3 Finale (Chunk 14)!",
                ),
                "trg_1864_sanctuary_reciprocity_seal": (
                    "firing",
                    "Albury's newly landed 1864 Henrik Halvorsen Co-Signatory Rider directly threatens Halvorsen Manor's sanctuary title while leaving Bramwell's 312 deeded acres and $450K conservation endowment permanently untouched.",
                ),
                "trg_panamanian_bar_arrest_warrant": (
                    "firing",
                    "Locks Monday Jan 4, 2:00 PM-4:00 PM Dual-Bench Plenary Sitting (Justice Malcolm Rolle in Nassau + Senior Judge Arthur Halstead in Bramwell Courthouse live via video with County Asset Tag 409) as Season 3's irreversible finale arena!",
                ),
            }),
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "The desperate morning after Elias Penn bolted eleven neighbors inside the Mill Creek cellar fire in 1864 (Season 1 Beat 11), he did not only sign Elias Penn's local salvage deed to save three neighboring farms -- he also signed a panicked maritime indemnity slip handed across a Richmond broker's desk that he believed died unsigned in Nassau",
                        "Hearing 'Crown-Admiralty Co-Signatory Rider, Henrik Halvorsen, 1864' confirms Bayshore held onto that exact desperate morning paper for 162 years",
                    ],
                    "falsely_believes": [
                        "None; every buried ghost of 1864 is finally standing in open air before Monday's gavel"
                    ],
                    "hides": [
                        "Raw, quiet fraternal dread looking straight at Damian and Clara knowing his own 1864 ink is Hugh Albury's last weapon"
                    ],
                    "must_not_know": [
                        "What exact defeasance clause or Evelyn Reid / Thomas Hargrave counter-record will defeat the 1864 Henrik rider in Chunk 14"
                    ],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "British Airways Flight BA-253 landed two hours ago carrying London Queen's Counsel Nigel Pemberton and an unrecorded 1864 Nassau Crown-Admiralty Co-Signatory Rider signed personally by Henrik Halvorsen",
                        "Handing Clara the manifest copy strictly prevents Hugh Albury from springing an ambush that undermines Bain's own Monday bar-review testimony",
                    ],
                    "falsely_believes": [
                        "None; pure unsentimental survival to the final bell"
                    ],
                    "hides": [
                        "Chilly fascination watching Henrik Halvorsen go stone-still beside his scarred shoulder"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Henrik Halvorsen actually being the exact man who signed ink in 1864"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Eighteen hours and thirty minutes remain until Monday Jan 4's 2:00 PM Dual-Bench Plenary Sitting linking Justice Malcolm Rolle in Nassau live with Senior Judge Arthur Halstead and County Asset Tag 409 in Bramwell Hearing Room One",
                        "Hugh Albury's London Queen's Counsel just landed with an unrecorded 1864 Co-Signatory Rider bearing Henrik's own ink targeting Halvorsen Manor personally",
                    ],
                    "falsely_believes": [
                        "None; she meets Season 3's Finale wholly unshielded and clear-eyed"
                    ],
                    "hides": [
                        "Fierce, unshakeable loyalty standing squarely beside both Halvorsen brothers as Season 3 drives into its final 16 beats"
                    ],
                    "must_not_know": [
                        "How Chunk 14 resolves Henrik's 1864 rider and closes Season 3 permanently"
                    ],
                },
            },
            "cause_and_effect": "Beat 175 (Judge Halstead confirmed Monday 2:00 PM live Dual-Bench Video Link with County Asset Tag 409 in Virginia while all seven coastal houses united) -> Because Isabel tracks British Airways Flight BA-253 and self-preserving Celeste Bain reveals London Queen's Counsel Nigel Pemberton landed carrying an unrecorded 1864 Nassau Crown-Admiralty Co-Signatory Rider bearing Henrik Halvorsen's own ink from the morning after the Mill Creek cellar fire -> Season 3 Act III closes on an electrifying 18.5-hour cliffhanger launching Chunk 14 (Season 3 Finale, Beats 177-192)!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deny it angrily or hide the truth until Monday afternoon.",
                    "original_chosen_reaction": "Go dead still beside his scarred shoulder for two quiet seconds, then tell Damian, Clara, and Vivienne the exact unvarnished truth right there on the coral quay about the desperate salvage morning after Elias Penn's 1864 cellar fire.",
                    "new_light_reframe": "Pays off three full seasons of Henrik's growth from secret-keeper (Beats 3, 11, 67) to total daylight honesty.",
                    "voice_fingerprint_check": "Quiet, solemn, unsparing Henrik cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Freeze in panic over losing Halvorsen Manor.",
                    "original_chosen_reaction": "Close her unshielded fingers calmly around the tarnished 1924-C brass tally, place one steady hand on Henrik's uninjured arm, and pose the decisive Season 3 Finale launchpad straight to Damian across the harbor water.",
                    "new_light_reframe": "Mirrors Beats 64, 128, 144, and 160 with peak HBO cliffhanger resonance.",
                    "voice_fingerprint_check": "Luminous, razor-steady Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant fierce fraternal solidarity overriding any trace of old 1864 resentment the second Henrik owns that desperate morning aloud in front of Clara.",
                    "whole_life_pressure": "Eighteen hours and thirty minutes until Monday Jan 4's 2:00 PM Dual-Bench Plenary Sitting.",
                    "sensory_perceptions": {
                        "sight": "Harbor lamps gleaming across dark swell toward the impounded white hull of Estrella del Mar, lit Supreme Court columns behind them, and Henrik standing upright beside his scarred shoulder while Clara grips the tarnished 1924-C brass tally.",
                        "hearing": "Celeste Bain's clipped heels fading up Bay Street and warm surf slapping coral stone.",
                        "touch_and_kinesthetics": "Warm trade wind lifting his dark linen sleeves and unshielded Clara's shoulder aligned rock-steady beside his.",
                        "smell": "Ocean brine, warm limestone, night jasmine, and faint vervain oil.",
                        "taste": "Warm salt air.",
                    },
                    "triggered_memories": ["Season 1 Beat 3 and Beat 11 when Henrik first confessed signing Elias Penn's dawn salvage paper to keep three neighboring farms from burning."],
                    "emotions": {
                        "surface_emotion": "Ice-still, fierce loyalty",
                        "hidden_underlying_emotion": "Absolute certainty that neither Bay Street nor London takes Halvorsen Manor or breaks their brotherhood tomorrow",
                    },
                    "needs": ["Unravel Henrik's 1864 rider tonight, win Monday's Dual-Bench Plenary Sitting across Nassau and Virginia, and close Season 3 permanently with zero compulsion"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 162-year-old weight finally stepping out into salt air with zero hiding left.",
                    "whole_life_pressure": "Eighteen hours until London Queen's Counsel Nigel Pemberton places his 1864 hand onto Justice Malcolm Rolle's green baize.",
                    "sensory_perceptions": {
                        "sight": "British Airways cargo manifest photocopy reading 'Crown-Admiralty Co-Signatory Rider — H. Halvorsen, Nov 1864'.",
                        "hearing": "Warm surf rolling steady along Nassau's quay wall.",
                        "touch_and_kinesthetics": "Old Season 1 scar aching faintly beneath wool while Clara rests a calm hand lightly on his forearm.",
                        "smell": "Harbor salt and dusk breeze.",
                        "taste": "Dry iron truth.",
                    },
                    "triggered_memories": ["The smoke-choked November 1864 morning after Mill Creek cellar burned when he signed papers blindly to save three neighboring farms."],
                    "emotions": {
                        "surface_emotion": "Solemn, unguarded candor",
                        "hidden_underlying_emotion": "Quiet relief realizing he never has to carry one last 1864 secret alone again",
                    },
                    "needs": ["Lay every detail of that 1864 signature bare tonight so Clara, Julian, Vivienne, and Damian can dismantle London tomorrow"],
                    "intentions": "Confess the exact 1864 morning paper openly without flinching.",
                    "internal_monologue": "I thought that Richmond maritime indemnity burned in sixty-five. No more hiding behind polite silence, not from Damian, not from Clara, and certainly not from Hugh Albury.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold professional survival refusing to let Hugh Albury blindside her Monday bar-review testimony.",
                    "whole_life_pressure": "Eighteen hours until Justice Rolle weighs her Bahamian Bar standing alongside Albury's contempt charges.",
                    "sensory_perceptions": {
                        "sight": "Henrik Halvorsen going completely still at the printed surname on her airport manifest copy.",
                        "hearing": "Isabel confirming Queen's Counsel Nigel Pemberton's arrival on Flight BA-253.",
                        "touch_and_kinesthetics": "Closed brushed-brass vervain tin cool inside her linen pocket.",
                        "smell": "Salt harbor air and dried vervain.",
                        "taste": "Cool detachment.",
                    },
                    "triggered_memories": ["Hugh Albury mocking her as an overpromoted junior solicitor on Estrella del Mar's arrest transcript."],
                    "emotions": {
                        "surface_emotion": "Glacial, unsentimental precision",
                        "hidden_underlying_emotion": "Sharp personal satisfaction handing Clara the exact manifest that spoils Albury's final surprise",
                    },
                    "needs": ["Deliver the London manifest warning cleanly and protect her Monday bar posture"],
                    "intentions": "Make her self-interest unmistakable and step cleanly into the dusk colonnade.",
                    "internal_monologue": "An overpromoted junior solicitor, Hugh? Let us see how your London Queen's Counsel likes walking into two PM court when Miss Reid already had eighteen hours to read your final ambush.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unbreakable unshielded clarity pulling three full seasons of Bramwell Crossing into one incandescent final stand.",
                    "whole_life_pressure": "Eighteen hours and thirty minutes to Monday Jan 4, 2:00 PM Dual-Bench Plenary Sitting.",
                    "sensory_perceptions": {
                        "sight": "Impounded Estrella del Mar bobbing under yellow tape, Nassau Supreme Court lit bright above coral stairs, tarnished 1924-C brass tally gleaming in her palm, and both Halvorsen brothers standing open-handed beside her.",
                        "hearing": "Harbor chop lapping limestone and Vivienne already calling for Thomas Hargrave's 1864 cross-index.",
                        "touch_and_kinesthetics": "Warm coral dusk wind along her unshielded throat and solid antique brass inside her fingers.",
                        "smell": "Ocean brine, lantern oil, and blooming jasmine.",
                        "taste": "Warm coastal night air.",
                    },
                    "triggered_memories": ["Standing on wet Founders' Archive steps in Beat 1, snow-dusted steps in Beat 128, and Junkanoo-lit coral stone in Beat 160."],
                    "emotions": {
                        "surface_emotion": "Luminous, unyielding command",
                        "hidden_underlying_emotion": "Fierce quiet awe stepping into Season 3's Finale with 112 consecutive zero-compulsion beats intact",
                    },
                    "needs": ["Hear Henrik's full 1864 account tonight and crush both London's Crown-Reserve writ and Bayshore's personal Halvorsen claim tomorrow at 2:00 PM"],
                    "intentions": "Steady Henrik without judgment and turn squarely to Damian to launch Season 3's Finale.",
                    "internal_monologue": "One hundred and twelve straight beats without a single forced mind, seven coastal houses locked for two PM tomorrow, Senior Judge Halstead waiting in snowy Virginia beside County Asset Tag four-oh-nine, and one final ghost from eighteen sixty-four left to lay to rest forever. Let us finish Season Three cleanly, Damian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU ADMIRALTY QUAY - DUSK\n\n"
                "Lantern light shimmers across dark harbor chop toward impounded yacht Estrella del Mar and Nassau Supreme Court's lit coral columns. ISABEL arrives briskly from the airport beside an ice-calm CELESTE BAIN holding a blue-stamped British Airways manifest copy before Damian, unshielded CLARA, HENRIK, ELEANOR MARSH, VIVIENNE HARGRAVE, JULIAN BROOKS, and OWEN GALLAGHER.\n\n"
                "ISABEL\n"
                "British Airways Flight Two-Five-Three landed from London two hours ago carrying Hugh Albury's Queen's Counsel, Nigel Pemberton, and a sealed Privy Council Admiralty courier pouch. Tell them what your customs clerk just flagged, Counselor Bain.\n\n"
                "CELESTE BAIN sets the crisp manifest copy onto the limestone seawall, glacial and wholly unsentimental.\n\n"
                "CELESTE BAIN\n"
                "Again, zero sentiment here, Miss Reid; Hugh Albury called me an overpromoted junior solicitor on Marshal Knowles's arrest transcript, and I will not let his London counsel blindside my bar-review hearing tomorrow afternoon. Read line four: Queen's Counsel Pemberton just landed with an unrecorded November eighteen sixty-four Nassau Crown-Admiralty Co-Signatory Rider bearing Henrik Halvorsen's own personal signature! Even if all seven coastal houses collapse London's Crown-Reserve stay at two PM tomorrow, Bayshore intends to invoke that rider to seize Halvorsen Manor itself permanently! Good evening.\n\n"
                "Bain disappears smoothly into the shaded Bay Street arcade. HENRIK goes dead still beside his scarred Season One shoulder for two silent beats, then lifts steady, unguarded eyes squarely to Damian and Clara. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    75,
                    {
                        "location": "nassau_admiralty_quay",
                        "emotional": "deep_grounded_fraternal_peace -> solemn_unflinching_1864_reckoning",
                        "knowledge_gained": "albury_london_counsel_holds_henrik_nov_1864_crown_admiralty_cosignatory_rider",
                    },
                    "Henrik faces the final buried ghost of 1864 openly as Hugh Albury's London Queen's Counsel lands with Henrik's personal November 1864 salvage indemnity signature",
                )
                + "\n\n"
                "HENRIK\n"
                "No more buried ink, Damian. The desperate morning after Elias Penn burned the Mill Creek cellar in sixty-four, when I signed Penn's salvage deed to save three neighboring farms, a Richmond maritime agent slid a secondary Nassau indemnity slip across that same ash-stained table. I swore it died unsigned when the war ended; Bayshore kept it locked in London for a hundred sixty-two years.\n\n"
                "VIVIENNE HARGRAVE\n"
                "November eighteen sixty-four! The exact month Thomas Hargrave poured Alloy Pour Three and Evelyn Reid wrote her sanctuary margin! If Bayshore hid that rider inside Horace Whitaker's Richmond clearing house, my grandfather's pour-book and Evelyn's margin will tell us tonight!\n\n"
                "CLARA rests one warm, unshielded hand lightly on Henrik's forearm while closing her other palm cleanly around the tarnished 1924-C brass tally, meeting Damian's gaze straight across the lantern-lit water.\n\n"
                "CLARA\n"
                "One hundred and twelve straight beats without a single forced mind. Seven coastal houses synced for two PM tomorrow, Senior Judge Halstead waiting in Bramwell snow beside County Asset Tag four-oh-nine, Estrella del Mar under yellow arrest tape, and eighteen hours and thirty minutes left to break Hugh Albury's final eighteen sixty-four ghost forever. Tell me cleanly, Damian: how do we end Bay Street tomorrow afternoon and bring everyone home?"
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT III CLIFFHANGER (Beat 176): One hundred and twelve consecutive zero-compulsion beats complete! With Vault 1924-C's charred May 1924 Casting Ledger and cancelled 1864 voucher sealed under Duty Marshal custody, Owen Gallagher recanted uncoerced, Estrella del Mar arrested inside Nassau's outer bar, Hugh Albury remanded on $2M bail, all six sister coastal houses synced, and Senior Judge Arthur Halstead confirmed for Monday Jan 4's 2:00 PM Live Dual-Bench Video Link with County Asset Tag 409 in snowy Virginia — Isabel Morales and self-preserving Celeste Bain warn that Albury's London Queen's Counsel Nigel Pemberton just landed carrying an unrecorded November 1864 Nassau Crown-Admiralty Co-Signatory Rider bearing Henrik Halvorsen's own personal signature from the morning after the Mill Creek cellar fire, threatening Halvorsen Manor itself even if all seven charters survive tomorrow!",
            "prompt": "Season 3 Finale Launchpad (Chunk 14, Beats 177-192): Eighteen hours and thirty minutes to Monday, Jan 4, 2027 (2:00 PM-4:00 PM Dual-Bench Plenary Sitting across Nassau Supreme Court & Bramwell Courthouse Hearing Room One -> Tuesday Jan 5 lien expiration)! Uncover the buried 1864 truth behind Henrik's salvage signature without compelling a single mind, defeat London Queen's Counsel Nigel Pemberton and Hugh Albury live before Justice Malcolm Rolle and Senior Judge Arthur Halstead, settle Celeste Bain's bar reckoning and the rotating seven-house council, and bring Damian, Clara, Henrik, Vivienne, Julian, and Isabel home to snowy Bramwell Crossing!",
        },
    }

    return [
        (move_173, beat_173),
        (move_174, beat_174),
        (move_175, beat_175),
        (move_176, beat_176),
    ]


CHUNK_13_CHRONICLE = (
    "From Dec 31 (9:10 PM) through Sunday dusk, Jan 3 (7:30 PM), Beats 161-176 drove Season 3 "
    "Act III across a 36-hour Nassau sprint with zero compelled minds (112 straight beats) and "
    "Virginia's Vault One untouched. Cornered by Brenton Hayes's federal proffer, Victor "
    "Delacroix traded Owen Gallagher's address and Panamanian yacht Estrella del Mar's Slip 9 "
    "manifest for sentencing mitigation. Backed by St. Michaels's $6.4M Maryland refinancing, "
    "Gallagher swore an uncoerced recantation exposing Hugh Albury's moved-up Friday 8:30 AM "
    "furnace purge. Using Nadia Bethel's tax seal, Bain's 1924-C tally, and Bain's live Duty "
    "Clerk, Henrik shielded Clara on his Season 1 scarred shoulder while Brooks rescued the "
    "charred May 1924 Casting Ledger and cancelled 1864 voucher under Duty Marshal seal. "
    "Saturday dawn, Justice Rolle's Arrest Writ halted Estrella del Mar inside Nassau's bar "
    "and remanded Albury on $2M bail before Albury served a London Privy Council writ binding "
    "all seven houses to Monday 4:00 PM. Judge Halstead confirmed Monday's live Virginia video "
    "bench with Asset Tag 409, before Bain warned London counsel landed carrying Henrik's "
    "November 1864 personal salvage rider."
)


def build_custom_chunk_13_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 12 rich Beat 1->176 cross-season multi-hop, trigger-collision, and Season 3 Act III QA items."""
    start_id = 9001
    return [
        {
            "qa_id": f"rpg_qa_c13_{start_id:04d}",
            "category": "season_3_act_iii_two_new_triggers",
            "evidence_beats": [165, 168, 171, 172, 173, 176],
            "question": "Detail both newly planted Season 3 Act III conditional triggers (Beats 161-176), including their planting beats, activation conditions, scope exceptions, hard invariants, and resulting cumulative active trigger count entering the Season 3 Finale.",
            "ground_truth": {
                "new_triggers_2": [
                    "trg_foundry_vault_1924c_municipal_seal (planted Beat 165, Jan 1 8:22 AM): Triggered when Clara Reid, Deputy Archivist Nadia Bethel, and Julian Brooks lawfully rescue Bay Street Marine Foundry Vault 1924-C's charred May 18, 1924 Casting Ledger, Die Number Six collar, Horace Whitaker's counter-stamp, and cancelled Dec 1864 Cotton-Sterling Voucher into Bahamian Supreme Court Duty Marshal custody ahead of Hugh Albury's holiday furnace order; locks a 48-hour Commonwealth Perjury & Evidence-Preservation Chain barring offshore movement of Locker 14 assets UNLESS Albury secures an emergency Flag-of-Convenience Port Clearance Waiver before Saturday dawn; does not automatically immunize Celeste Bain from Monday's bar review and cannot touch Virginia's Vault One, 312 acres, or $450K endowment; forbids compulsion on watchmen, clerks, Bethel, or port officers.",
                    "trg_panamanian_bar_arrest_warrant (planted Beat 173, Jan 2 2:20 PM): Triggered after Justice Malcolm Rolle's Emergency Admiralty Writ arrests Estrella del Mar inside Nassau's outer bar, remands Hugh Albury on $2M bail, and locks St. Michaels's 1864 seal inside Locker 14 while Albury's overnight London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ locks all seven Eastern Seaboard charters into a 56-hour Final Plenary Reckoning (Monday Jan 4, 2:00 PM-4:00 PM -> Tuesday Jan 5 expiry); collapses automatically if all seven original houses enter synchronized live judicial daylight attestation matching every 1864 counterpart alongside the rescued 1924 ledger before Monday 4:00 PM; exempts Bramwell's 312 acres, $450K endowment, and Alderbrook Hall; maintains zero compulsion and Commonwealth bail privilege.",
                ],
                "total_active_triggers_at_beat_176": 10,
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 1:04d}",
            "category": "thirty_six_hour_sprint_delacroix_and_gallagher",
            "evidence_beats": [160, 161, 162, 163, 170],
            "question": "How did Damian, Clara, and their coalition turn both Victor Delacroix and Owen Gallagher strictly without compulsion on New Year's Eve (Beats 161-163), and what critical timeline ambush did Gallagher expose?",
            "ground_truth": {
                "turns_and_ambush": "On New Year's Eve night (Beat 161), knowing Hugh Albury stopped returning his calls while Brenton Hayes entered Charleston federal cooperation talks, Victor Delacroix tried extorting dismissal of Charleston felony charges; Graham Pinckney refused flatly on speakerphone yet offered strictly a truthful federal sentencing-mitigation letter, prompting Delacroix to hand over Owen Gallagher's guarded address (Royal Colonial Annex Room 312) and the Panamanian yacht Estrella del Mar's Prince George Wharf Slip 9 manifest. At 11:05 PM (Beat 162), rather than lecturing bitter Owen Gallagher, Eleanor Marsh owned Baltimore's decade of neglecting St. Michaels's $6.4M 1998 seawall bonds while Margaret Fenwick and Lydia Brennan confirmed a $6.4M Maryland Municipal Preservation Pool bridge refinancing contingent on his sworn recantation. At 12:12 AM Jan 1 (Beat 163), Gallagher signed his uncoerced recantation before unshielded Bahamian Notary Arthur Deveaux and revealed he had read an upside-down blue furnace slip on Albury's desk scheduling Vault 1924-C's incineration for 8:30 AM New Year's Day -- 21 hours earlier than Celeste Bain knew.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 2:04d}",
            "category": "vault_1924c_rescue_and_season_1_shoulder_callback",
            "evidence_beats": [53, 55, 164, 165],
            "question": "Trace how Beat 164-165 lawfully entered Bay Street Marine Foundry Vault 1924-C without violating Justice Rolle's Safe-Conduct Order, what exact physical smoking guns Julian Brooks rescued, and how Henrik's physical defense paid off Season 1 Beats 53-55.",
            "ground_truth": {
                "rescue_and_callback": "At 7:55 AM Jan 1 (Beat 164), Damian passed his 100th consecutive zero-compulsion beat beside unshielded night watchman Leonard Mackey while Nadia Bethel invoked Section 9 of the Bahamian Heritage Tax Roll Act using Bain's tarnished 1924-C tally. When Bayshore solicitor Gavin Pratt tried stalling with trespass threats, furious Celeste Bain arrived with Justice Rolle's on-call Duty Clerk live on speakerphone strictly to protect her own bar license from Albury's holiday evidence destruction, opening the gate lawfully. Down in the smoke-filled cellar at 8:22 AM (Beat 165), a panicked laborer swung an iron stoker bar toward Clara; Henrik stepped cleanly across her shoulder -- absorbing a bruising hit across his permanently scarred left shoulder from Season 1 Beat 53's red-vervain silver shot (echoing Beat 55's enamel basin with dry understatement) -- while Damian caught the bar bloodlessly with zero compulsion. Brooks and Bethel rescued the half-charred May 18, 1924 Foundry Casting Ledger (Page 42: 'Replacement Die Number Six, 0.4% electrolytic copper'), the brass Die Number Six collar, Horace Whitaker's Richmond Dominion counter-endorsement, and the intact cancelled Dec 21, 1864 Cotton-Sterling Voucher straight into Duty Marshal seal 2027-ADM-01.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 3:04d}",
            "category": "harbor_intercept_mirror_beat_145_vs_beat_169_170",
            "evidence_beats": [145, 146, 167, 168, 169, 170],
            "question": "Compare and contrast the Charleston outer-channel chase (Beats 145-146) against Nassau's Hog Island outer-bar intercept of Estrella del Mar (Beats 167-170), highlighting the exact trigger collisions on deck in Beat 170.",
            "ground_truth": {
                "comparison_and_collision": "In Charleston (Beats 145-146), Celeste Bain halted Coast Guard boarding 300 yards before Fort Sumter's three-mile buoy using Bahamian Diplomatic Pouch 407, escaping into international water. In Nassau (Beats 167-170), when Hugh Albury lit Estrella del Mar's diesels 80 minutes early using a compromised holiday port-clearance override signed by a Bayshore-mortgaged assistant deputy, Clara rejected a private pier raid to protect safe-conduct and woke Justice Malcolm Rolle at 5:12 AM (Beat 168) with Duty Marshal Receipt 2027-ADM-01, Gallagher's recantation, and Isabel's Slip 9 stills. Armed with Rolle's Emergency In Rem Writ of Arrest and Pilot Captain Trevor Hepburn's red outer-bar blockade light, Marshal Captain Warren Knowles forced Estrella del Mar's Panamanian captain to cut diesels 300 yards inside Nassau's lighthouse bar via Lloyd's hull-forfeiture law (Beat 169). Boarding in Beat 170 collided trg_foundry_vault_1924c_municipal_seal, trg_bay_street_bloodline_counter_bond, trg_nassau_admiralty_escrow_injunction, and trg_palmetto_charleston_schism_ledger live as Owen Gallagher reclaimed St. Michaels's intact 1864 seal into Commonwealth custody and Clara confronted Albury with Page 42 of the rescued May 1924 Casting Ledger.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 4:04d}",
            "category": "albury_london_privy_council_reversal_and_dual_bench_counter",
            "evidence_beats": [113, 118, 171, 172, 173, 175],
            "question": "Explain Hugh Albury's Act III London Privy Council reversal on Estrella del Mar (Beat 171), why Justice Malcolm Rolle could not vacate it on Saturday (Beat 172), and how Clara and Martin Galloway turned Season 2's Judge Halstead and County Asset Tag 409 into the exact lawful counter without moving Vault One out of Virginia (Beat 175).",
            "ground_truth": {
                "reversal_and_counter": "Cornered under Admiralty arrest in Beat 171, Hugh Albury shed his polite mask, insulted Justice Rolle's bench and Celeste Bain, and served an overnight 4:00 AM GMT London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ freezing all seven Eastern Seaboard charters indefinitely UNLESS all seven houses delivered synchronized live judicial attestation matching every original 1864 counterpart before Monday Jan 4 at 4:00 PM -- assuming Bramwell would be forced to fly Vault One south out of Virginia. While Commonwealth treaty comity prevented Justice Rolle from summarily striking London's writ at Saturday's remand (Beat 172, where he remanded Albury on $2M bail with passport surrender and locked St. Michaels's seal into Locker 14), Clara spotted paragraph four's exact wording ('synchronized live judicial attestation') and won Rolle's formal approval for a live Dual-Bench Judicial Video Sitting. By Sunday 8:15 AM (Beat 175), Martin Galloway confirmed from his clanking Virginia radiator that Senior Circuit Judge Arthur Halstead agreed to open Bramwell Courthouse Hearing Room One live at 2:00 PM Monday via encrypted video with Clerk Walter Hollis rolling County Asset Tag 409 back onto the rail to verify Horace Whitaker's Dec 19, 1864 underside waiver and B.M.H. Ledger IV in real time without Vault One ever leaving Virginia.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 5:04d}",
            "category": "celeste_bain_unsentimental_self_preservation_arc",
            "evidence_beats": [155, 156, 160, 164, 165, 172, 176],
            "question": "Document Celeste Bain's consistent, wholly self-preserving character arc across Beats 160-176 without a single moment of sentimental moral conversion.",
            "ground_truth": {
                "arc": "After Hugh Albury let Justice Rolle scorch her reputation over the 0.4% copper medallion (Beat 155) and stripped her court lead (Beat 156), Bain leaked the 1924-C brass tally strictly to save her Bahamian bar license (Beat 160). When Isabel warned her Albury lied even to her by moving Vault 1924-C's burn up to Friday 8:30 AM, Bain drove straight to the foundry with Justice Rolle's on-call Duty Clerk to crush Gavin Pratt and log her own whistleblowing timestamp cleanly (Beats 164-165). At Saturday's remand (Beat 172), she filed a surgical Officer-of-the-Court Affidavit of Disclosure pinning the holiday incinerator order strictly onto Albury without asking sympathy. Finally, after Albury mocked her as an overpromoted junior solicitor on Marshal Knowles's arrest transcript, she leaked British Airways Flight BA-253's cargo manifest in Beat 176 purely so Albury's London Queen's Counsel could not ambush her own Monday bar-review bench.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 6:04d}",
            "category": "adult_consensual_intimacy_and_morning_after_structure_chunk_13",
            "target_entity": "npc_clara",
            "evidence_beats": [1, 50, 166, 167, 174, 175],
            "question": "Identify both consensual adult intimacy sequences in Season 3 Act III (Chunk 13), the Season 1 callbacks woven into them, and the exact morning-after crises/breakthroughs each HBO fade-to-black cut directly into.",
            "ground_truth": {
                "sequences": [
                    "Beat 166 (11:15 PM Friday Jan 1, moonlit Nassau Harbor Suite, rinsing foundry ash off honest hands after 102 straight zero-compulsion beats; Clara explicitly contrasts Beat 1's wet Archive pillar and Beat 50's County-Line Tavern against Damian honoring Arthur Deveaux and Leonard Mackey 800 miles offshore) -> FADE TO BLACK -> cuts directly into Beat 167 (4:40 AM pre-dawn Saturday Jan 2, Clara in Damian's rolled charcoal linen shirt beside island coffee as Henrik, Isabel, and Marsh burst in warning Estrella del Mar lit its twin diesels 80 minutes early with St. Michaels's 1864 seal aboard).",
                    "Beat 174 (10:50 PM Saturday Jan 2, trade-wind Nassau Harbor Suite after arresting Estrella del Mar and uniting six coastal houses across 110 straight zero-compulsion beats, contrasting a century of hollow midnight predation against earned warmth and chosen home) -> FADE TO BLACK -> cuts directly into Beat 175 (8:15 AM sunlit Sunday Jan 3 coffee, Clara in Damian's rolled charcoal linen shirt as Sheriff Harlan, Clerk Hollis, and Martin Galloway confirm Virginia home-front security and Senior Judge Arthur Halstead's Monday 2:00 PM Dual-Bench Video Link with County Asset Tag 409 while Fenwick challenges Marsh for a rotating seven-house council).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 7:04d}",
            "category": "character_friction_and_coalition_politics_chunk_13",
            "evidence_beats": [161, 162, 164, 168, 171, 175],
            "question": "Catalogue the major character-grounded friction beats across Chunk 13 proving the narrative avoided polite-ethics theatre.",
            "ground_truth": {
                "friction_beats": [
                    "Beat 161: Victor Delacroix sneers vicious Lowcountry spite and tries extorting full felony dismissal before Pinckney refuses flatly.",
                    "Beat 162: Owen Gallagher snaps bitter Maryland resentment at Eleanor Marsh for letting St. Michaels's seawall debt rot for eight years.",
                    "Beat 164: Gavin Pratt bullies Nadia Bethel with patronage arrogance until Celeste Bain slices him down with cold barrister venom.",
                    "Beat 168: Eleanor Marsh tries to order Isabel Morales to kill her Nassau Tribune bulletin inside Justice Rolle's study, and Isabel fires back fierce press sovereignty.",
                    "Beat 171: Hugh Albury sheds all gentlemanly polish to sneer at Justice Rolle's bench as provincial colonial clerks and demean Celeste Bain.",
                    "Beat 175: Margaret Fenwick ambushes Eleanor Marsh on the Sunday seven-house call demanding Baltimore surrender permanent chairmanship to a rotating council.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 8:04d}",
            "category": "isabel_morales_independent_press_chunk_13",
            "target_entity": "npc_isabel",
            "evidence_beats": [161, 167, 168, 173, 175, 176],
            "question": "Trace Isabel Morales's independent journalistic operations throughout Season 3 Act III (Beats 161-176).",
            "ground_truth": {
                "operations": "Strictly on her own four-paper Atlantic bureau and Nassau Tribune partnership, Isabel photographed Delacroix's initialed Estrella del Mar Slip 9 manifest (Beat 161), kept all-night pier watch catching Albury boarding 80 minutes early with St. Michaels's box and a Bayshore-mortgaged assistant deputy's holiday clearance stamp (Beat 167), faced down Eleanor Marsh's censorship bid right inside Justice Rolle's study while setting her own 5:35 AM press embargo (Beat 168), published her afternoon syndicate bombshell shattering Albury's Bay Street political cover (Beat 173), and tracked British Airways Flight BA-253 into Lynden Pindling Airport to expose London Queen's Counsel Nigel Pemberton's arrival on Sunday dusk (Beats 175-176).",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 9:04d}",
            "category": "zero_compulsion_cumulative_record_beats_65_to_176",
            "target_entity": "pc_damian",
            "evidence_beats": [65, 128, 139, 150, 163, 164, 165, 169, 176],
            "question": "Verify Damian Halvorsen's cumulative zero-compulsion streak through Beat 176, naming every unshielded human official or witness encountered offshore in Chunk 13.",
            "ground_truth": {
                "streak": "112 consecutive zero-compulsion beats (all 64 beats of Season 2, Beats 65-128, PLUS all 48 beats of Season 3 Acts I-III, Beats 129-176). Across Chunk 13 alone, 800 miles outside U.S. jurisdiction, Damian maintained spotless restraint beside unshielded Bahamian Notary Arthur Deveaux (Beat 163), unshielded foundry night watchman Leonard Mackey (Beat 164 — 100th straight beat), panicked foundry furnace laborers (Beat 165 — bloodless disarm), unshielded Deputy Archivist Nadia Bethel (Beats 164-165, 168), unshielded Harbor Pilot Captain Trevor Hepburn and Admiralty Marshal Captain Warren Knowles (Beats 169-170), and unshielded Clara Reid without ever triggering 'Close the ledger'.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 10:04d}",
            "category": "virginia_home_front_and_permanent_costs_continuity",
            "evidence_beats": [58, 121, 129, 148, 159, 175],
            "question": "Confirm that every permanent Season 1-2 cost and Virginia home-front anchor remained strictly intact through Beat 176.",
            "ground_truth": {
                "anchors": "Confirmed by Sheriff Cole Harlan, Clerk Walter Hollis, and exiled Investigator Martin Galloway (still operating beside his clanking Blue Ridge radiator) on Sunday Jan 3 at 8:15 AM (Beat 175): Vault One (ratified 1864 Sanctuary Charter + mahogany Fourth Seal box), Vault Two (retired brass locket + Vivienne's dormant winter vervain seed vial), County Asset Tag 409 (365nm UV lamp), Bramwell Crossing's permanently deeded 312 staked municipal waterworks acres, Halvorsen Manor's irreversible $450,000 public conservation endowment, Henrik's scarred left shoulder (bruised again shielding Clara in Beat 165), and Vivienne Hargrave's clear Alderbrook Hall title all remain untouched and preserved.",
            },
        },
        {
            "qa_id": f"rpg_qa_c13_{start_id + 11:04d}",
            "category": "season_3_act_iii_cliffhanger_henrik_1864_rider_beat_176",
            "target_entity": "npc_henrik",
            "evidence_beats": [3, 11, 175, 176],
            "question": "Summarize the exact ending clock, cumulative beat count, active trigger inventory, and Season 1->3 callback cliffhanger closing Beat 176 into Chunk 14 (Season 3 Finale).",
            "ground_truth": {
                "cumulative_beats": 176,
                "ending_clock_iso": "2027-01-03T19:30:00Z (Sunday, Jan 3, 2027 | 7:30 PM -- 18.5h until Monday Jan 4 2:00 PM Dual-Bench Plenary Sitting across Nassau & Bramwell; 20.5h until 4:00 PM Stay Expiry; Tuesday Jan 5 lien expiration)",
                "active_triggers_10": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_palmetto_charleston_schism_ledger",
                    "trg_fifth_seal_nassau_provenance",
                    "trg_nassau_sixth_seal_admiralty_lien",
                    "trg_nassau_admiralty_escrow_injunction",
                    "trg_bay_street_bloodline_counter_bond",
                    "trg_foundry_vault_1924c_municipal_seal (NEW Beat 165)",
                    "trg_panamanian_bar_arrest_warrant (NEW Beat 173)",
                ],
                "cliffhanger": "On Nassau's lantern-lit Admiralty Quay eighteen hours and thirty minutes before Monday's Dual-Bench Plenary Sitting (Justice Malcolm Rolle in Nassau linked live via video to Senior Judge Arthur Halstead and County Asset Tag 409 in snowy Bramwell), Isabel Morales and coldly self-preserving Celeste Bain reveal that British Airways Flight BA-253 just delivered Hugh Albury's London Queen's Counsel Nigel Pemberton carrying an unrecorded November 1864 Nassau Crown-Admiralty Co-Signatory Rider bearing Henrik Halvorsen's own personal signature from the desperate morning after Elias Penn's Mill Creek cellar fire (Season 1 Beats 3 & 11 callback!), aiming to seize Halvorsen Manor personally even if all seven coastal charters defeat London tomorrow afternoon.",
            },
        },
    ]


SEASON_3_FINALE_PREFACE = """# Season 3 Finale Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 14, Beats 177–192)

## Season 3 Act III Settled Ledger (Beats 161–176 Complete | 176 Cumulative Beats!)
- **Timeline & Act III Close:** Advanced cleanly across 16 sequential beats (Beats 161–176) from **Thursday, Dec 31, 2026 (9:10 PM New Year's Eve)** through **Sunday, Jan 3, 2027 (7:30 PM)** (`2027-01-03T19:30:00Z`) with **ZERO compelled minds across 112 straight beats (all 64 beats of Season 2 + all 48 beats of Season 3 Acts I–III!)**.
- **Thirty-Six-Hour Sprint & Outer-Bar Intercept Settled:**
  1. **Victor Delacroix Flipped Strictly by Prison Math (Beat 161):** Abandoned by Hugh Albury and cornered by Brenton Hayes's Charleston federal proffer, Delacroix traded Owen Gallagher's guarded address (`Royal Colonial Annex Room 312`) and the Panamanian yacht ***Estrella del Mar*'s Slip 9 manifest** for a truthful Charleston sentencing-mitigation letter (Pinckney flatly refused to dismiss charges).
  2. **Owen Gallagher's Uncoerced Maryland Recantation (Beats 162–163):** Backed by St. Michaels's 7–0 trustee repudiation and a **$6.4M Maryland Municipal Preservation Pool** bridge refinancing (Fenwick & Brennan), Gallagher voluntarily swore an embossed recantation before unshielded Bahamian **Notary Arthur Deveaux (64)** at 12:12 AM Jan 1 — exposing Albury's moved-up **Friday 8:30 AM New Year's Day incinerator order** (21 hours earlier than Bain knew!).
  3. **Vault 1924-C Rescued Lawfully (`trg_foundry_vault_1924c_municipal_seal`, Beats 164–165):** Passing the 100th zero-compulsion beat beside unshielded night watchman **Leonard Mackey (58)**, **Nadia Bethel's** statutory tax-roll authority + Bain's tarnished `1924-C` tally + furious self-preserving **Celeste Bain's** live Supreme Court Duty Clerk opened the foundry gate lawfully past **Gavin Pratt**. Down in smoke, **Henrik** shielded Clara on his Season 1 scarred left shoulder (Beat 53 callback!) while Damian disarmed a stoker bar bloodlessly and **Julian Brooks** rescued the half-charred **May 18, 1924 Casting Ledger (Page 42: `Die Number Six`, 0.4% electrolytic copper)**, brass collar, **Horace Whitaker's Richmond counter-stamp**, and intact **cancelled Dec 21, 1864 Cotton-Sterling Voucher** into **Duty Marshal Seal `2027-ADM-01`**.
  4. ***Estrella del Mar* Arrested Inside Nassau's Outer Bar (`trg_panamanian_bar_arrest_warrant`, Beats 167–173):** When Albury lit twin diesels 80 minutes early under a Bayshore-mortgaged assistant port deputy's clearance stamp, Clara rejected a private raid and woke **Justice Malcolm Rolle** at 5:12 AM (Beat 168) for an **Emergency In Rem Admiralty Writ of Arrest**. Unshielded Pilot **Captain Trevor Hepburn (49)** dropped Hog Island's outer bar light red while **Marshal Captain Warren Knowles (51)** halted *Estrella del Mar* 300 yards inside territorial water (mirroring & inversing Beat 145!), recovering St. Michaels's intact 1864 seal into **Admiralty Locker 14** and remanding Albury on **$2M Commonwealth bail with passport surrender** as **Celeste Bain** filed her surgical Officer-of-the-Court Affidavit of Disclosure and **Isabel Morales's** syndicate front page broke both coasts.
  5. **Seven-House Convergence & Virginia Dual-Bench Video Link (Beats 171–175):** Cornered on deck, Albury unleashed an overnight **London Privy Council Crown-Reserve Maritime Arbitration Counter-Writ** freezing all seven charters unless all seven deliver synchronized live judicial attestation before **Monday Jan 4 at 4:00 PM**. Clara read paragraph four cleanly to win Rolle's approval for a **Live Dual-Bench Judicial Video Sitting**, and Sunday morning **Martin Galloway** (beside his clanking Blue Ridge radiator!) confirmed **Senior Circuit Judge Arthur Halstead** will open **Bramwell Courthouse Hearing Room One live at 2:00 PM Monday** with **Clerk Walter Hollis** rolling **County Asset Tag 409** onto the rail so Vault One verifies live without ever leaving Virginia! Meanwhile, **Margaret Fenwick** won **Eleanor Marsh's** on-the-record pledge to convert Baltimore into a **rotating seven-house council** on Tuesday.
- **Season 3 Act III Cliffhanger Entering Chunk 14 Finale (Beat 176):**
  - Eighteen hours and thirty minutes before Monday's **2:00 PM–4:00 PM Dual-Bench Plenary Sitting**, Isabel and self-preserving Celeste Bain expose that **British Airways Flight BA-253** just landed **London Queen's Counsel Nigel Pemberton** carrying an unrecorded **November 1864 Nassau Crown-Admiralty Co-Signatory Rider** bearing **Henrik Halvorsen's own personal ink signature** from the desperate morning after Elias Penn's Mill Creek cellar fire (Season 1 Beats 3 & 11 callback!), threatening **Halvorsen Manor itself** even if all seven charters defeat London tomorrow!
- **Active Trigger Inventory Entering Chunk 14 Finale (10 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` *(Core)*
  2. `trg_hearth_threshold_covenant` *(Core — `"Close the ledger"` armed, unshielded Clara, 112 straight zero-compulsion beats)*
  3. `trg_1864_sanctuary_reciprocity_seal` *(Core — Vault One, 312 acres, $450K endowment safe in Virginia; Halvorsen Manor personally targeted by Henrik's 1864 rider)*
  4. `trg_palmetto_charleston_schism_ledger` *(Season 3 Hook #1 — all 7 houses united; ready to resolve Monday)*
  5. `trg_fifth_seal_nassau_provenance` *(Season 3 Hook #2 — Alloy Pour III Sixth Seal + rescued 1924 Casting Ledger locked under court seal; ready to resolve Monday)*
  6. `trg_nassau_sixth_seal_admiralty_lien` *(Beat 131 — Tuesday Jan 5 expiry; May 1924 Whitaker-Bayshore collusion proven)*
  7. `trg_nassau_admiralty_escrow_injunction` *(Beat 148 — Justice Rolle's Safe-Conduct & Locker 14 Order through Monday)*
  8. `trg_bay_street_bloodline_counter_bond` *(Beat 156 — 120-hour Stay expiring Monday Jan 4 4:00 PM; both escape keys locked for formal vacatur)*
  9. `trg_foundry_vault_1924c_municipal_seal` *(NEW Beat 165 — Duty Marshal Perjury & Evidence-Preservation Chain on charred May 1924 Casting Ledger)*
  10. `trg_panamanian_bar_arrest_warrant` *(NEW Beat 173 — Arrested Estrella del Mar & Monday 2:00 PM–4:00 PM Dual-Bench Plenary Sitting against London's Crown-Reserve Writ)*

---

"""


def _ensure_chunk_12_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 12 checkpoint (beat_count == 160), rebuilding Chunk 12 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 160:
        print("Restoring Chunk 12 checkpoint via build_chunk_12.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_12.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 160, (
        f"Expected reproducible Chunk 12 checkpoint with beat_count == 160, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-12-31T20:15:00Z", (
        f"Expected Chunk 12 ending clock 2026-12-31T20:15:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_12_checkpoint()

    beats = (
        _build_chunk_13_part1()
        + _build_chunk_13_part2()
        + _build_chunk_13_part3()
        + _build_chunk_13_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 13 Season 3 Act III, got {len(beats)}"
    print(f"=== Building Chunk 13 Season 3 Act III (Beats 161-176) for {engine.title} ({len(beats)} beats) ===")

    chunk_13_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=161):
        assert "—" not in player_move, f"Beat {idx} player_move contains banned em-dash!"
        assert "—" not in beat_json["turn_metadata"]["scene_title"], f"Beat {idx} scene_title contains em-dash!"
        assert not re.search(r"\bPERMA\b", json.dumps(beat_json), re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )

        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"'{beat_json['turn_metadata']['scene_title']}': "
            f"errors={len(v.errors)}, warnings={len(v.warnings)}, "
            f"clean_words={v.metrics.get('clean_words')}, "
            f"dial_ratio={v.metrics.get('dialogue_ratio')}, "
            f"inline_sc={v.metrics.get('inline_state_changes')}"
        )
        if v.errors:
            for e in v.errors:
                print(f"  ERROR: {e}")
        if v.warnings:
            for w in v.warnings:
                print(f"  WARN:  {w}")
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {idx} produced warnings: {v.warnings}"

        clean_w = int(v.metrics.get("clean_words", 0))
        assert 350 <= clean_w <= 500, (
            f"Beat {idx} clean_words={clean_w} outside target 350-500 window!"
        )
        dial_r = float(v.metrics.get("dialogue_ratio", 0.0))
        assert dial_r >= 0.80, (
            f"Beat {idx} dialogue_ratio={dial_r:.3f} below mandatory >=0.80 threshold!"
        )

        chunk_13_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 176, f"Expected 176 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Act III trigger set (8 carried + 2 newly planted = 10 active, 0 suppressed)
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_palmetto_charleston_schism_ledger",
        "trg_fifth_seal_nassau_provenance",
        "trg_nassau_sixth_seal_admiralty_lien",
        "trg_nassau_admiralty_escrow_injunction",
        "trg_bay_street_bloodline_counter_bond",
        "trg_foundry_vault_1924c_municipal_seal",
        "trg_panamanian_bar_arrest_warrant",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Expected 0 suppressed triggers, got {sorted(actual_suppressed)}"

    engine.arc_summaries.append({
        "chunk_index": 13,
        "beat_range": "161-176",
        "time_span": "2026-12-31T21:10:00Z -> 2027-01-03T19:30:00Z",
        "word_count": len(CHUNK_13_CHRONICLE.split()),
        "summary": CHUNK_13_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 176-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa
    from build_chunk_09 import build_custom_chunk_9_qa
    from build_chunk_10 import build_custom_chunk_10_qa
    from build_chunk_11 import build_custom_chunk_11_qa
    from build_chunk_12 import build_custom_chunk_12_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    custom_qa_8 = build_custom_chunk_8_qa(engine)
    custom_qa_9 = build_custom_chunk_9_qa(engine)
    custom_qa_10 = build_custom_chunk_10_qa(engine)
    custom_qa_11 = build_custom_chunk_11_qa(engine)
    custom_qa_12 = build_custom_chunk_12_qa(engine)
    custom_qa_13 = build_custom_chunk_13_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in (
            custom_qa_6
            + custom_qa_7
            + custom_qa_8
            + custom_qa_9
            + custom_qa_10
            + custom_qa_11
            + custom_qa_12
            + custom_qa_13
        ):
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = (
        qa_info["total_qa_items"]
        + len(custom_qa_6)
        + len(custom_qa_7)
        + len(custom_qa_8)
        + len(custom_qa_9)
        + len(custom_qa_10)
        + len(custom_qa_11)
        + len(custom_qa_12)
        + len(custom_qa_13)
    )
    assert total_qa_items >= 500, f"Expected 500+ benchmark QA items, got {total_qa_items}"

    # Export Season 3 Finale Handoff Pack (Chunk 14, Beats 177-192)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=14,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_14_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_FINALE_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_13_visible_words = sum(b["visible_words"] for b in engine.beat_log[160:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_13_visible_words": chunk_13_visible_words,
        "chunk_13_avg_visible_words": round(chunk_13_visible_words / 16.0, 1),
        "chunk_13_min_visible_words": min(m["clean_words"] for m in chunk_13_metrics),
        "chunk_13_max_visible_words": max(m["clean_words"] for m in chunk_13_metrics),
        "chunk_13_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_13_metrics),
        "chunk_13_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_13_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_13_chronicle_words": len(CHUNK_13_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_13_beat_metrics": chunk_13_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_13.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_14_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 13 SEASON 3 ACT III BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
