#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 20 - Season 5 (Final Season) Act II (Beats 273-288) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 5 (Final Season) Act II: The Bi-River Ratification & Return to Prague.
Resumes deterministically from the verified Chunk 19 Season 5 Act I checkpoint
(beat_count == 272) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_19.py if beat_count != 272 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 273-288) with strictly monotonic ISO timestamps from Wednesday
Feb 3, 2027 10:15 AM EST through Thursday Feb 25, 2027 10:50 PM CET on Mala Strana Balcony
in snowy Prague, validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes,
keeps zero innocent mortals compelled across all 288 beats, retires BOTH
trg_s5_bi_river_public_custodianship_ratification_bond (Beat 278) AND
trg_s5_eighth_seat_perpetual_succession_covenant (Beat 279) cleanly to expired via simultaneous
Georgia & Louisiana municipal/notarial ratification under unbought Harriet Hollis & Commissioner
Eleanor Rutledge's Charleston Audit, escorts Katarina, Gabriel, and censured Celeste into Prague
under Neutral Observer Alois Gruber's Vienna Safe-Transit Escort, and plants TWO new active
Prague Season 5 Act II conditional triggers (trg_s5_prague_old_town_vault_dual_key_compact at
Beat 283 & trg_s5_cerny_old_town_vault_ledger_echo on culpable 465-year-old immortal Bursar
Jaroslav Cerny at Beat 286 honoring Beat 163's written open-cards oath) leading directly into
Season 5 Act III (Chunk 21, Beats 289-304) and the Series Finale (Chunk 22, Beats 305-320).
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


def _s5_act2_audits(
    note: str,
    *,
    include_ratification: bool = True,
    ratification_status: str = "active_latent",
    include_succession: bool = True,
    succession_status: str = "active_latent",
    include_vault_compact: bool = False,
    vault_compact_status: str = "active_latent",
    include_cerny_echo: bool = False,
    cerny_echo_status: str = "active_latent",
) -> list[dict[str, Any]]:
    """Build deterministic audit rows for all currently active Season 5 triggers."""
    rows: list[dict[str, Any]] = [
        {
            "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
            "interaction_or_collision": note,
        }
    ]
    if include_succession:
        rows.append(
            {
                "trigger_id": "trg_s5_eighth_seat_perpetual_succession_covenant",
                "status": succession_status,
                "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
                "interaction_or_collision": note,
            }
        )
    if include_ratification:
        rows.append(
            {
                "trigger_id": "trg_s5_bi_river_public_custodianship_ratification_bond",
                "status": ratification_status,
                "targets": [
                    "pc_katarina",
                    "npc_gabriel",
                    "npc_helena",
                    "npc_camille_bouchard",
                    "npc_celeste",
                    "npc_tomas_havlicek",
                ],
                "interaction_or_collision": note,
            }
        )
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
    return rows


def _build_beats_273_to_276() -> list[tuple[str, dict[str, Any]]]:
    """Beats 273-276: Unbought Harriet Hollis & Eleanor Rutledge take a red pen to the Three-Tier
    Charter; Harriet audits Whitaker Archive in person in Savannah forcing Zero-Immortal-Deliberation
    & Local Majority Parity to break Tulane's deadlock; Alois Gruber wires Vienna's Neutral
    Safe-Transit Protocol warning of surviving 1712 Prague elders Jaroslav Cerny & Milada Kolarova;
    and Katarina & Gabriel share an unmasked hearthlit eve before the final Bi-River audit."""

    # =========================================================================
    # BEAT 273: Whitaker Maritime Archive - The Unbought Red Pen
    # =========================================================================
    move_273 = (
        "Advancing sixteen hours and twenty-five minutes from Forsyth Balcony's sixth bell to "
        "Wednesday morning, February 3, 2027 at 10:15 AM EST inside cedar-scented Whitaker "
        "Maritime Archive, I take a plain wooden chair behind the voting rail beside Gabriel to "
        "honor our freshly signed Immortal Advisory Sunset Clause with zero vote or veto. "
        "Opening the live three-harbor drafting wire uniting Savannah's uncompelled circle, "
        "New Orleans (Camille and Maître Simone Broussard), and Charleston (unbought Harriet "
        "Hollis and Commissioner Eleanor Rutledge), I invite Harriet straight to mark every flaw "
        "she sees in our Three-Tier Custodianship Charter."
    )

    beat_273_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - MORNING (WEDNESDAY, FEB 3, 2027 - 10:15 AM EST / 9:15 AM CST)\n\n"
        "Winter sun cuts across cedar worktables where Helena, Beatrice Moreau, Margot Beauchamp, "
        "Arthur Pendelton, Owen Gallagher, Marcel, Raymond Cleary, Lukas Steiner, and Frau Ingrid "
        "Steiner spread the draft Three-Tier Charter while Katarina and Gabriel sit quietly behind "
        "the gallery rail. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "luminous_season_5_act_1_sovereign_legacy -> disciplined_non_voting_restraint",
            },
            "Katarina took a gallery seat behind the voting rail honoring her wet-ink Sunset Clause",
        )
        + "On Charleston's screen, unbought Harriet Hollis uncorks a thick crimson pencil.\n\n"
        "HARRIET (V.O.)\n"
        "Good, Miss Petrova, stay right back behind that wooden rail where non-voting advisors "
        "belong. Do not expect Charleston to rubber-stamp Savannah poetry just because Prague set "
        "a fourteen-day clock. Read Clause Five of your own draft aloud, Miss Helena: renewable "
        "five-year invited immortal counsel with zero cooling-off gap and zero lobbying register! "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "emotional": "unsentimental_civic_independence -> sharp_unbought_auditor_scrutiny",
                "knowledge_gained": "spotted_loophole_in_five_year_renewable_immortal_counsel_clause",
            },
            "Harriet Hollis caught a real structural loophole in the draft Bi-River Custodianship Charter",
        )
        + "You really think two sharp people who never grow gray cannot steer a polite seven-year "
        "committee over Sunday coffee if nobody logs when they step inside the room?\n\n"
        "RUTLEDGE (V.O.)\n"
        "Harriet is right on Georgia and South Carolina fiduciary law, Arthur. Add a mandatory "
        "one-year cooling-off gap between invited advisory terms plus a public attendance ledger "
        "signed by the presiding curator, or Charleston does not touch your audit line on February "
        "sixteenth.\n\n"
        "CAMILLE (V.O.)\n"
        "Hold on, Eleanor, because New Orleans just hit an even steeper wall before coffee! "
        "Tulane's finance committee and Dean Arlene Fontenot love Clarisse's eighteen-thousand-ounce "
        "endowment, yet Orleans Parish municipal notarial law requires a full ten-day public "
        "posting window from February fifth through February fifteenth before any simultaneous vote!\n\n"
        "BROUSSARD (V.O.)\n"
        "Wait one minute, Camille: there is a second stick in Tulane's wheel. Two parish finance "
        "trustees refuse to sign unless New Orleans holds co-equal local veto over Bayou St. John "
        "grants so Savannah never outvotes Louisiana three to two!\n\n"
        "MARCEL\n"
        "Honestly, good for New Orleans and good for Harriet Hollis! If we are building something "
        "that lasts two hundred years after we are dust, let everybody argue over the plumbing now "
        "in broad daylight instead of smiling for Prague's cameras.\n\n"
        "ARTHUR\n"
        "Ten-day posting starts Friday morning sharp, Maître Broussard, putting us dead onto "
        "Tuesday February sixteenth at eleven Eastern, ten Central. Harriet, if you want to test "
        "our plumbing yourself, drive down Highway Seventeen Saturday afternoon and audit our "
        "ledgers in person.\n\n"
        "BEATRICE\n"
        "One final note before we redraft Clause Five. Wholly clear-headed Klara Dvorakova passed "
        "my clerk desk an hour ago before boarding Prague's flight with Radek Stransky. She left "
        "one crisp warning for Katarina and Celeste: Prague's Old Town Vault holds an unbroken "
        "1712 Founding Quorum Ledger naming five original elders, and two of those five still sit "
        "alive on Hradcany stone today."
    )

    beat_273 = {
        "turn_metadata": {
            "beat_id": 273,
            "scene_title": "The Unbought Red Pen",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-02-03T15:15:00Z",
            "in_world_day_label": "Wednesday, Feb 03, 2027 - 10:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 25 minutes",
            "calendar_check": "Advances monotonically +16h25m from Beat 272 (2027-02-02T22:50:00Z) to Wed Feb 3, 2027 10:15 AM EST.",
            "why_cut_here": "Opens Act II with genuine mortal democratic friction rather than rubber-stamping while planting the two living 1712 Prague elders waiting across the ocean.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet Hollis and Eleanor Rutledge demand airtight anti-lobbying curbs while Tulane's finance board demands local veto parity before posting Feb 5.",
                    "what_if_they_fail": "Simultaneous Georgia-Louisiana ratification misses Tue Feb 16, triggering Prague summary sunset of post-1712 seats.",
                    "why_now": "Orleans Parish's 10-day public posting window must file Friday Feb 5 to meet the Feb 16 ratification clock.",
                },
                "value_charge_flip": "ratification_confidence: + -> tested",
                "active_opposition_and_clock": "14-day Bi-River Ratification Bond (23.1h / 336h) + Orleans Parish 10-day posting clock + unbought Charleston audit scrutiny.",
                "someone_behaves_badly": "Harriet Hollis cuts briskly across Savannah's neat legal prose with a red pencil, bluntly reminding Katarina to stay behind the non-voting rail.",
            },
            "core_problem": "Signing away formal immortal votes does not satisfy an unbought civic auditor or proud Louisiana trustees who fear soft informal influence and out-of-state dominance.",
            "pressure_and_dilemma": "Must accept real mortal amendments restricting Katarina and Gabriel even further without bending a single trustee or missing Friday's 10-day Orleans Parish posting deadline.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "All three Season 5 clocks tick cleanly: 14-day Bi-River Ratification Bond (23.1h / 336h) hits real mortal audit friction from Charleston and New Orleans ahead of Feb 16."
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Katarina and Gabriel signed away permanent votes", "Clause Five lacks a cooling-off period and attendance log"],
                    "falsely_believes": ["Savannah's lawyers may have left Clause Five loose to soften the blow for Katarina"],
                    "hides": ["Quiet respect for Marcel and Margot standing firm without foreign cash"],
                    "must_not_know": ["What specific names sit inside Prague's 1712 Founding Quorum Ledger"],
                },
                "npc_helena": {
                    "knows": ["Harriet demands tighter Clause Five guardrails", "Tulane requires a 10-day posting window starting Feb 5", "Two original 1712 Prague elders still live"],
                    "falsely_believes": ["A single Saturday audit visit may settle every local governance dispute smoothly"],
                    "hides": ["Real strain balancing Savannah, New Orleans, Charleston, and Prague simultaneously"],
                    "must_not_know": ["That Jaroslav Cerny is already planning an 1848 dummy ledger swap inside Prague's Old Town Vault"],
                },
            },
            "cause_and_effect": "Beat 272 closed Act I with the 14-day simultaneous ratification bond active -> Because Harriet Hollis and Tulane scrutinize the draft honestly with zero compulsion -> Arthur invites Harriet to inspect Whitaker Archive in person Saturday while Orleans Parish preps Friday's 10-day posting.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Approve the charter quickly to help the protagonists beat Prague's deadline.",
                    "original_chosen_reaction": "Pull out a thick red pencil, keep Katarina strictly behind the non-voting rail, and expose the soft-lobbying loophole in Clause Five.",
                    "new_light_reframe": "Proves unbought mortal democracy actually sharpens the charter instead of weakening it.",
                    "voice_fingerprint_check": "Blunt, salty Charleston surveyor cadence with zero sycophancy.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Complain that Charleston and New Orleans are slowing Savannah down.",
                    "original_chosen_reaction": "Cheer Harriet and Tulane for arguing over the institutional plumbing in daylight rather than putting on theater for Prague.",
                    "new_light_reframe": "Shows Savannah's living citizens genuinely taking ownership of the institution.",
                    "voice_fingerprint_check": "Grounded Bay Street workshop pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of steering rooms instinctively bristle at sitting silent behind a gallery rail, checked consciously by her wet-ink Sunset Clause.",
                    "whole_life_pressure": "Cold rain dampness aching faintly along her Beat 119 left-rib scar while her untouched notebook sits closed in her lap.",
                    "sensory_perceptions": {
                        "sight": "Red pencil marks flashing on Charleston's screen while Helena and Arthur take notes briskly.",
                        "hearing": "Harriet's dry voice cutting cleanly across the speaker and Marcel's blunt laugh.",
                        "touch_and_kinesthetics": "Smooth cedar rail cool under her Beat 59 scarred left palm.",
                        "smell": "Aged linen paper, beeswax, and fresh Bull Street lemon vervain.",
                        "taste": "Bitter black coffee from Forsyth Square.",
                    },
                    "triggered_memories": ["Prague 1712 elders locking guild artisans outside the hall whenever charters were drafted."],
                    "emotions": {"surface_emotion": "composed_restraint", "hidden_underlying_emotion": "fierce_quiet_pride_watching_real_democracy_work"},
                    "needs": ["Keep hands completely off mortal deliberation while letting Harriet strengthen the charter"],
                    "intentions": "Observe Saturday's in-person Charleston audit strictly from the gallery and prepare for Prague's two surviving 1712 elders.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet amusement watching Katarina respect a gallery rail she would have vaulted three months ago.",
                    "whole_life_pressure": "Sorting winter European rail timetables from Vienna to Prague in his coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady shoulders beside him and Beatrice holding Klara Dvorakova's parting note.",
                        "hearing": "Broussard outlining Louisiana's 10-day public posting statute.",
                        "touch_and_kinesthetics": "Beat 1 silver watch steady inside his wool vest.",
                        "smell": "Cedar chests and rain-damp Savannah brick.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Charleston's King Street pilings in 1986 compared to Harriet Hollis wielding a red pencil today."],
                    "emotions": {"surface_emotion": "quiet_amused_steadiness", "hidden_underlying_emotion": "sharp_vigilance_over_pragues_two_living_1712_elders"},
                    "needs": ["Identify which two 1712 Prague elders still sit on Hradcany's bench"],
                    "intentions": "Check Celeste's Paris memory and Alois Gruber's Vienna corridor before boarding east.",
                    "internal_monologue": "Harriet Hollis just did more to make Savannah bulletproof than five centuries of velvet treaties ever managed. Now we need to know which two ghosts from 1712 are sharpening pens in Prague.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Relieved exhaustion mixed with fierce artisan pride taking Harriet's red marks straight onto vellum.",
                    "whole_life_pressure": "Three private museum restoration frames waiting under dust cloths back on Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Arthur circling Clause Five beside Camille's split monitor.",
                        "hearing": "Eleanor Rutledge setting concrete statutory conditions for Charleston's seal.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid against her linen collar.",
                        "smell": "Vervain steam and cedar drawers.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Stripping bad varnish off a 1790 frame until the real oak grain showed clean."],
                    "emotions": {"surface_emotion": "focused_stewardship", "hidden_underlying_emotion": "quiet_gratitude_that_katarina_stayed_behind_the_rail"},
                    "needs": ["Lock Clause Five's amendments and file Friday's Orleans Parish posting on time"],
                    "intentions": "Welcome Harriet and Eleanor in person Saturday afternoon to audit Whitaker's stacks honestly.",
                    "internal_monologue": "Harriet is right, and Tulane is right. A real charter survives because people push back hard before the ink dries, not because everyone nods politely.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wholly clear-headed since Beat 269, torn between lingering sting over Katarina's wharf rule and fierce scholarly loyalty to uncorrupted 1712 vellum.",
                    "whole_life_pressure": "Checking her leather parchment tube through transatlantic baggage inspection beside taciturn Radek Stransky.",
                    "sensory_perceptions": {
                        "sight": "Gray Georgia runway tarmac sliding beneath Prague-bound wings.",
                        "hearing": "Cabin chime and Stransky tapping his leather folio.",
                        "touch_and_kinesthetics": "Cool brass hygrometer tucked inside her wool coat pocket.",
                        "smell": "Cabin air and dry leather.",
                        "taste": "Bitter airline tea.",
                    },
                    "triggered_memories": ["Uncompelled Frau Ingrid Steiner lifting her four-petal St. Vitus rubbing under Savannah light."],
                    "emotions": {"surface_emotion": "stiff_scholarly_reserve", "hidden_underlying_emotion": "quiet_alarm_over_what_bursar_cerny_plans_in_prague"},
                    "needs": ["Reach Prague's Old Town Vault before Bursar Cerny alters the 1712 trays"],
                    "intentions": "Report accurately to Dean Havlicek while guarding her 1848 copy of Annex Four.",
                    "internal_monologue": "Katarina Petrova used my own motto against me on Factors Walk, and I will never forgive her manners. Yet Jaroslav Cerny will not burn St. Vitus Annex Four on my watch either.",
                    "offscreen_activity": "En route back to Prague with Radek Stransky, wholly uncompelled Klara Dvorakova reviews her sealed 1848 copy of Annex Four and drafts a private integrity memorandum for Dean Tomas Havlicek.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_273_script},
        "player_handoff": {
            "active_dilemma": "Unbought Harriet Hollis and Tulane's finance trustees refuse to rubber-stamp the Bi-River Charter without stricter immortal cooling-off rules and co-equal local veto parity ahead of Friday's 10-day Orleans Parish posting.",
            "prompt": "How do you conduct yourself when Harriet Hollis and Commissioner Eleanor Rutledge arrive in person at Whitaker Archive on Saturday to audit Savannah's books?",
        },
    }

    # =========================================================================
    # BEAT 274: Whitaker Maritime Archive - Zero Seats at the Table
    # =========================================================================
    move_274 = (
        "Advancing three days, four hours, and fifteen minutes to Saturday afternoon, February 6, "
        "2027 at 2:30 PM EST after Orleans Parish cleanly posted our ten-day public notice Friday "
        "morning, I step calmly back to the sunny reading-room window alcove beside Gabriel as "
        "unbought Harriet Hollis and Commissioner Eleanor Rutledge arrive in person from Charleston "
        "for their physical audit of Whitaker Maritime Archive. Leaving every immortal hand off "
        "the cedar table and zero innocent mortals touched, I let Harriet inspect our revised "
        "Clause Five and speak her terms straight to Savannah and New Orleans."
    )

    beat_274_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - AFTERNOON (SATURDAY, FEB 6, 2027 - 2:30 PM EST / 1:30 PM CST)\n\n"
        "Cold February sunlight washes cedar stacks where wholly unbought Harriet Hollis sets a "
        "scuffed steel coffee thermos straight beside Folio 1790-VII, ignoring the porcelain cup "
        "Margot offered. Commissioner Eleanor Rutledge flips cleanly through Arthur Pendelton's "
        "redlined Bi-River Charter beside Helena, Frau Ingrid Steiner, and Marcel while Camille, "
        "Maître Simone Broussard, and Tulane Preservation Dean Arlene Fontenot watch live on screen.\n\n"
        "HARRIET\n"
        "I brought my own thermos from King Street, Miss Petrova, so stay right over by that sunny "
        "window alcove with your hands in plain sight while I read Georgia books. Let us get one "
        "thing dead straight for Tulane's Dean on that screen too: Charleston is not down here "
        "doing charity for Savannah. I audited every line of your eighteen-thousand-ounce public "
        "endowment ledger and Doctor Beauchamp's binding invoices since noon. Clean ink, honest "
        "math, zero skimmed pennies.\n\n"
        "RUTLEDGE\n"
        "Now look at the two concrete amendments Harriet and I are stapling onto Article Six right "
        "here in wet blue ink, Arthur. Amendment One: Zero Immortal Presence in Deliberative "
        "Executive Session. When living custodians vote budgets, elect seven-year chairs, or pick "
        "apprentices, neither Katarina Petrova nor Monsieur Gabriel sits inside the room, period. "
        + sc(
            "M",
            "person_or_agent",
            "npc_eleanor_rutledge",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "crisp_lowcountry_judicial_rigor",
                "knowledge_gained": "stapled_zero_immortal_executive_session_and_local_majority_parity_into_charter",
            },
            "Commissioner Eleanor Rutledge and Harriet Hollis imposed binding structural guardrails during physical audit",
        )
        + "Amendment Two: Local Majority Parity. Savannah holds absolute local veto over Bull Street "
        "and Whitaker grants; New Orleans holds absolute local veto over Bayou St. John ironwork "
        "grants.\n\n"
        "FONTENOT (V.O.)\n"
        "Hold everything, Commissioner Rutledge! Say Amendment Two again for my finance trustees "
        "standing right behind my desk! Local Majority Parity gives Tulane's Creole Ironwork Chair "
        "full independent veto on Louisiana allocations while sharing the same public endowment?\n\n"
        "BROUSSARD (V.O.)\n"
        "That clears our final Louisiana Civil Code objection on the spot, Dean Fontenot! Our "
        "ten-day public posting logged cleanly at nine yesterday morning, and with Amendment Two "
        "stapled in blue ink, Orleans Parish clears simultaneous ratification for Tuesday February "
        "sixteenth at ten sharp Central!\n\n"
        "CAMILLE (V.O.)\n"
        "Thank you, Miss Hollis! You just saved our Gulf Annex from a week of university committee "
        "trench warfare!\n\n"
        "HARRIET\n"
        "Do not thank me, Doctor Bouchard-Dupre; thank basic waterfront bookkeeping. Nobody signs "
        "a joint wharf deed without equal keys on both docks. Look up from that window rail, Miss "
        "Helena: your Aunt Ingrid's seven-year rotation plus my two amendments turn this into a "
        "real public house nobody owns by blood or shadow. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "sharp_unbought_auditor_scrutiny -> dry_earned_civic_resolve",
            },
            "Harriet Hollis certified Whitaker Archive's physical books clean while keeping strict personal distance from Katarina",
        )
        + "And no, Miss Petrova, do not step over to shake my hand on the way out. We stay square "
        "on the books, not friends. Eleanor and I drive back down for the live gavel on Tuesday "
        "February sixteenth.\n\n"
        "INGRID\n"
        "Put a second stitch along that blue amendment margin before you drive north, Miss Hollis; "
        "that is the finest bit of civic joinery I have seen since Vienna 1984."
    )

    beat_274 = {
        "turn_metadata": {
            "beat_id": 274,
            "scene_title": "Zero Seats at the Table",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-02-06T19:30:00Z",
            "in_world_day_label": "Saturday, Feb 06, 2027 - 2:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 4 hours 15 minutes",
            "calendar_check": "Advances monotonically +76h15m from Beat 273 (2027-02-03T15:15:00Z) to Sat Feb 6, 2027 2:30 PM EST, 29h after Friday Feb 5's Orleans Parish 10-day public posting.",
            "why_cut_here": "Lands Harriet Hollis's in-person Charleston physical audit on Savannah soil, breaking Tulane's deadlock via real democratic pushback while keeping Harriet proudly unbought.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet and Eleanor demand Katarina and Gabriel be legally barred from executive deliberation sessions to earn Charleston's audit seal and Tulane's vote.",
                    "what_if_they_fail": "Tulane's finance committee withholds consent and Charleston withholds its audit seal, dooming Feb 16 ratification.",
                    "why_now": "Orleans Parish's 10-day notice is already ticking from Feb 5; final amendment language must lock before public comment closes.",
                },
                "value_charge_flip": "bi_river_unity: fractured -> locked_at_real_cost",
                "active_opposition_and_clock": "14-day Bi-River Ratification Bond (99.3h / 336h) + mortal democratic insistence on excluding immortals from closed voting rooms.",
                "someone_behaves_badly": "Harriet brings her own steel thermos, snubs Margot's cup, orders Katarina to keep clear of the table, and refuses a farewell handshake.",
            },
            "core_problem": "Leaving a legacy that genuinely outlives the self requires accepting exclusion from the rooms you bled to protect.",
            "pressure_and_dilemma": "Katarina must surrender even silent presence inside future board deliberations so Savannah, New Orleans, and Charleston lock hands as true equals.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "14-day Bi-River Ratification Bond (99.3h / 336h) clears Tulane's finance hurdle via Harriet Hollis and Eleanor Rutledge's unbought blue-ink amendments."
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Whitaker Archive's 18,000 oz endowment ledgers are spotless", "Zero Immortal Presence and Local Majority Parity are stapled in blue ink"],
                    "falsely_believes": ["Katarina still secretly dislikes being kept out of the voting room"],
                    "hides": ["Genuine admiration for Frau Ingrid Steiner's craft discipline"],
                    "must_not_know": ["What Vienna's Alois Gruber is preparing to wire Savannah about Prague's 1712 elders"],
                },
                "npc_camille_bouchard": {
                    "knows": ["Orleans Parish posted the 10-day public notice Friday Feb 5", "Dean Fontenot's finance committee accepts Local Majority Parity"],
                    "falsely_believes": ["Tuesday Feb 16 ratification is now clear of major local hazards"],
                    "hides": ["Worry for Katarina and Gabriel walking back into Prague after 315 years"],
                    "must_not_know": ["That an obscure 1884 Chatham municipal bonding fee will surface on Monday Feb 15"],
                },
            },
            "cause_and_effect": "Beat 273 exposed Clause Five and Tulane's local-veto impasse -> Because Harriet Hollis and Eleanor Rutledge physically audit Whitaker Archive and staple Two Amendments -> Tulane Dean Fontenot unlocks Louisiana ratification for Tue Feb 16 while excluding immortals from deliberative votes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Warm up to Katarina after seeing the ledgers are clean and shake hands.",
                    "original_chosen_reaction": "Bring her own steel thermos, certify the books cleanly, lock Katarina out of executive board rooms, and explicitly refuse a handshake while maintaining 'square on the books, not friends.'",
                    "new_light_reframe": "Deepens the thematic contrast between real civic craft and hollow personal flattery.",
                    "voice_fingerprint_check": "Unmistakable King Street Wharf bluntness and bookkeeper exactness.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Defend Katarina's feelings against Harriet's bluntness.",
                    "original_chosen_reaction": "Praise Harriet's two amendments as 'the finest bit of civic joinery since Vienna 1984.'",
                    "new_light_reframe": "Links Viennese master guild craft directly to South Carolina waterfront integrity.",
                    "voice_fingerprint_check": "Crisp bookbinding metaphor ('stitch', 'civic joinery').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A sharp, honest twinge of exile hearing herself legally barred from future voting rooms, balanced by deep relief seeing Helena and Camille no longer need her shield.",
                    "whole_life_pressure": "Morning sun warming her pale-pink Beat 182 forearm scar against the window sill.",
                    "sensory_perceptions": {
                        "sight": "Harriet's scuffed steel thermos sitting squarely beside Folio 1790-VII and blue ink drying on Article Six.",
                        "hearing": "Dean Fontenot's relieved voice from New Orleans and Ingrid's crisp approval.",
                        "touch_and_kinesthetics": "Warm window pine beneath her elbow beside Gabriel's steady sleeve.",
                        "smell": "Black thermos coffee, cedar stacks, and winter dust.",
                        "taste": "Clean air and quiet humility.",
                    },
                    "triggered_memories": ["Standing on Forsyth Balcony twelve weeks ago convinced control was the only lock that lasted."],
                    "emotions": {"surface_emotion": "serene_unflinching_acceptance", "hidden_underlying_emotion": "bittersweet_pride_at_making_herself_unnecessary"},
                    "needs": ["Keep every step strictly lawful until Feb 16 ratification closes"],
                    "intentions": "Accept Harriet's Zero-Immortal-Presence rule completely and prepare for Alois Gruber's Prague escort terms.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn pride refusing to let European wealth or tragic biographies bend her surveyor's plumb line.",
                    "whole_life_pressure": "King Street Wharf piling crane inspection waiting at seven sharp Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Spotless Chatham County ledgers and Katarina standing peacefully back by the window without interrupting once.",
                        "hearing": "Maître Broussard confirming Orleans Parish's Feb 16 calendar.",
                        "touch_and_kinesthetics": "Warm dented steel thermos solid in her grip.",
                        "smell": "Strong dark roast and waxed cedar.",
                        "taste": "Charleston chicory.",
                    },
                    "triggered_memories": ["Hauling charred rigging off her father's lighters in October 1986."],
                    "emotions": {"surface_emotion": "unsentimental_civic_firmness", "hidden_underlying_emotion": "grudging_respect_for_a_woman_who_actually_stepped_back"},
                    "needs": ["Protect Southern working coastal craft from future hidden hands"],
                    "intentions": "Return to Charleston tonight and come back Tuesday Feb 16 to press her audit seal honestly.",
                    "internal_monologue": "She stood by that window without trying one smooth word while I locked her out of her own boardroom. Does not make us friends, not by a mile, yet it makes this charter worth signing.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep quiet warmth watching Katarina take exclusion without a flicker of resentment.",
                    "whole_life_pressure": "Waiting on Alois Gruber's Vienna rail schedule to plan their Prague crossing.",
                    "sensory_perceptions": {
                        "sight": "Harriet's blue ink drying beside Ingrid's bone folder.",
                        "hearing": "Helena thanking Eleanor Rutledge with zero performative politeness.",
                        "touch_and_kinesthetics": "Shoulder brushing Katarina's dark wool beside the window.",
                        "smell": "Cedar and lemon vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on King Street pier in 1986 knowing Harriet would never trust easily."],
                    "emotions": {"surface_emotion": "grounded_calm", "hidden_underlying_emotion": "fierce_tenderness_for_katarinas_growth"},
                    "needs": ["Keep Katarina's focus steady as Europe's escort protocol arrives"],
                    "intentions": "Review Vienna's diplomatic wire with Beatrice early next week.",
                    "internal_monologue": "Five hundred years of wanting every key in her fist, and she just smiled quiet from a window while Harriet Hollis locked the executive door. That is real freedom.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Chessmaster precision balancing Vienna's long-term interest against Prague's 1712 hardliners.",
                    "whole_life_pressure": "Coordinating private Austrian railway diplomatic plates at Wien Hauptbahnhof.",
                    "sensory_perceptions": {
                        "sight": "Prague's 1712 Founding College roster spread across green Palais Bruckner marble.",
                        "hearing": "Winter wind rattling Ringstrasse double glass.",
                        "touch_and_kinesthetics": "Gold signet cool against his palm as he drafts Vienna's neutral escort writ.",
                        "smell": "Wax, dark Austrian roast, and cedar.",
                        "taste": "Dry red Burgenland wine.",
                    },
                    "triggered_memories": ["Katarina Petrova refusing his Christmas buyout in New Orleans and signing away her crown in Savannah."],
                    "emotions": {"surface_emotion": "dignified_neutral_composure", "hidden_underlying_emotion": "sharp_strategic_respect"},
                    "needs": ["Ensure Prague's hardline elders do not ambush his Neutral Safe-Transit Escort"],
                    "intentions": "Transmit Vienna's Escort Protocol to Savannah next Friday and warn Katarina about Bursar Cerny and Arch-Notary Kolarova.",
                    "internal_monologue": "If Savannah's mortal boards actually survive a real South Carolina audit without magic, Hradcany's old men will panic. Time to put Vienna's rail carriage on the board.",
                    "offscreen_activity": "At Palais Bruckner, Neutral Observer Alois Gruber signs Vienna's Prague Safe-Transit Diplomatic Protocol and confirms Jaroslav Cerny and Milada Kolarova petitioned Hradcany under Statute Six.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_274_script},
        "player_handoff": {
            "active_dilemma": "Harriet Hollis and Eleanor Rutledge stapled Zero-Immortal-Presence and Local Majority Parity into the Bi-River Charter, unlocking Tulane for Tuesday Feb 16 while locking you out of future voting rooms.",
            "prompt": "When Director Alois Gruber opens Vienna's Neutral Observer wire next Friday to deliver Prague's transit terms and warn of the two surviving 1712 elders, how do you engage him?",
        },
    }

    # =========================================================================
    # BEAT 275: River Street Exchange - The Austrian Escort's Terms
    # =========================================================================
    move_275 = (
        "Advancing five days, twenty hours, and ten minutes to Friday morning, February 12, 2027 "
        "at 10:40 AM EST (4:40 PM CET), four days before Tuesday's simultaneous ratification bell, "
        "I step openly under my sole true legal name into Magistrate Beatrice Moreau's sunlit "
        "River Street Exchange chambers beside Gabriel, Sovereign Eighth Peer Helena, and Arthur "
        "Pendelton. Opening the multi-continent diplomatic wire uniting Lake Geneva (Henrik "
        "Lindholm, Mathilde von Sternberg, and censured Celeste) with Neutral Constitutional "
        "Observer Director Alois Gruber in Vienna, I ask Gruber straight what terms govern "
        "Vienna's Prague escort and who the two surviving 1712 elders are."
    )

    beat_275_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (FRIDAY, FEB 12, 2027 - 10:40 AM EST / 4:40 PM CET)\n\n"
        "River glare brightens polished oak beside Beatrice Moreau's brass bell as twin diplomatic "
        "monitors frame Lake Geneva's bench and Vienna's green marble library where Director Alois "
        "Gruber holds a silver-sealed rail transit warrant.\n\n"
        "GRUBER (V.O.)\n"
        "Good morning, Savannah, and compliments on your South Carolina amendments, Katarina "
        "Petrova; barring yourself from executive boardrooms in wet blue ink showed genuine steel. "
        "As Neutral Constitutional Observer, Haus Bruckner's accredited Vienna-to-Prague diplomatic "
        "rail coach stands reserved at Wien Hauptbahnhof for Monday morning, February twenty-second, "
        "once your Tuesday ratification clears. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "emotional": "poised_kingmaker_watchfulness -> candid_dignified_neutral_escort",
                "knowledge_gained": "savannah_and_new_orleans_locked_feb_16_ratification_under_harriet_hollis_amendments",
            },
            "Alois Gruber transmitted Vienna's Neutral Safe-Transit Escort Protocol and disclosed Prague's two surviving 1712 elders",
        )
        + "Do not confuse neutrality with sentiment: Vienna despises Hradcany's shadow vetoes "
        "almost as much as Savannah does. Therefore take one free European briefing before you "
        "pack wool.\n\n"
        "BEATRICE\n"
        "We are listening on open record, Director Gruber. Name the two surviving 1712 elders "
        "Magistra Dvorakova mentioned before flying home.\n\n"
        "GRUBER (V.O.)\n"
        "First: Senior Bursar Jaroslav Cerny, four hundred sixty-five years old, keeper of Old "
        "Town Vault's iron keys and the hardest anti-mortal traditionalist left in Bohemia. "
        "Second: Arch-Notary Milada Kolarova, four hundred forty, guardian of the 1712 Founding "
        "Roll who held the wax pan the very night you broke Prague's ledger, Katarina. Yesterday "
        "both petitioned Dean Havlicek to invoke Prague 1712 Statute Six, claiming Madame Celeste's "
        "Beat One-Twenty Geneva censure disqualifies her as a 1712 eyewitness unless your "
        "simultaneous Tuesday ratification clears with zero abstentions!\n\n"
        "CELESTE (V.O.)\n"
        "Milada Kolarova still alive and still clutching that crimson wax pan after three hundred "
        "fifteen winters! Hear me loud across four thousand miles, Alois and Henrik: I am NOT "
        "petitioning Geneva for early censure amnesty to satisfy Jaroslav Cerny! My Beat "
        "One-Twenty Two-Year Enforcement Censure stays nailed straight onto my wool lapel! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "emotional": "steady_1712_prague_resolve -> fierce_unrepentant_1712_witness_pride",
                "knowledge_gained": "jaroslav_cerny_and_milada_kolarova_invoked_1712_statute_six_against_her_censure",
            },
            "Celeste refused censure amnesty again while bracing to confront Arch-Notary Milada Kolarova in Prague",
        )
        + "My 1712 memory stands on primary Parisian ink, not diplomatic ribbons, and I will board "
        "your Vienna rail car beside Katarina and Gabriel on Monday the twenty-second!\n\n"
        "LINDHOLM (V.O.)\n"
        "Statute Six noted on Lake Geneva's docket, Director Gruber. Zero abstentions on Tuesday "
        "February sixteenth at eleven Eastern, ten Central binds Hradcany to seat both living 1712 "
        "eyewitnesses regardless of Geneva's administrative censure.\n\n"
        "STERNBERG (V.O.)\n"
        "And notice how quiet Dean Tomas Havlicek stayed while Cerny filed that petition, Savannah: "
        "Havlicek is holding his own hardliners on a short chain waiting to see if Georgia and "
        "Louisiana actually pass an unbought vote Tuesday morning.\n\n"
        "HELENA\n"
        "Four days left until eleven Eastern Tuesday. Every Whitaker trustee, every Tulane board "
        "member, and Harriet Hollis's Charleston audit seal are locked for the exact same hour. "
        "Polish your rail brass, Director Gruber; we are giving Prague zero abstentions."
    )

    beat_275 = {
        "turn_metadata": {
            "beat_id": 275,
            "scene_title": "The Austrian Escort's Terms",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-02-12T15:40:00Z",
            "in_world_day_label": "Friday, Feb 12, 2027 - 10:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "5 days 20 hours 10 minutes",
            "calendar_check": "Advances monotonically +140h10m from Beat 274 (2027-02-06T19:30:00Z) to Fri Feb 12, 2027 10:40 AM EST (4:40 PM CET), 4 days before Tue Feb 16 ratification.",
            "why_cut_here": "Introduces Prague's two surviving 1712 elders (Jaroslav Cerny and Milada Kolarova), preserves Alois Gruber's dignified neutral chessmaster standing, and raises Tue Feb 16's bar to zero abstentions.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber delivers Vienna's neutral rail escort while warning Savannah that Cerny and Kolarova just raised Tuesday's ratification threshold to unanimous zero-abstention compliance.",
                    "what_if_they_fail": "Even a single mortal trustee abstention gives Cerny legal ammo under Statute Six to bar censured Celeste from testifying in Prague's Old Town Vault.",
                    "why_now": "Four days remain until Tuesday Feb 16's simultaneous Bi-River vote and ten days until Vienna's Monday Feb 22 Prague rail departure.",
                },
                "value_charge_flip": "prague_prep: clear -> razor_edged",
                "active_opposition_and_clock": "14-day Bi-River Ratification Bond (239.5h / 336h) + Prague Statute Six zero-abstention squeeze by Jaroslav Cerny & Milada Kolarova.",
                "someone_behaves_badly": "Celeste snaps fiercely across four thousand miles rejecting any hint of censure amnesty even though her Beat 120 censure is Cerny's target.",
            },
            "core_problem": "Celeste's scrupulous fidelity to her Beat 120 censure becomes a live procedural wedge for Prague's 1712 hardliners unless Savannah and New Orleans achieve an unbought unanimous vote.",
            "pressure_and_dilemma": "Cannot bend a single mortal trustee to guarantee zero abstentions, yet any abstention risks silencing Celeste at Prague's Old Town Vault door.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "14-day Bi-River Ratification Bond (239.5h / 336h) tightens to a zero-abstention standard after Cerny and Kolarova invoke 1712 Statute Six in Prague."
            ),
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": ["Cerny and Kolarova filed Statute Six", "Vienna's Feb 22 rail escort is reserved", "Harriet stapled Zero-Immortal-Presence into the charter"],
                    "falsely_believes": ["Cerny will stick strictly to procedural challenges inside Hradcany"],
                    "hides": ["Vienna's quiet hope that Hradcany's monopoly breaks permanently in March"],
                    "must_not_know": ["Whether Katarina has spoken privately to any Prague guild artisan yet"],
                },
                "npc_celeste": {
                    "knows": ["Milada Kolarova still guards the 1712 Founding Roll", "Cerny is attacking her Beat 120 censure under Statute Six"],
                    "falsely_believes": ["Kolarova will side automatically with Cerny against both women"],
                    "hides": ["Old 1712 guilt over watching Katarina flee Prague alone"],
                    "must_not_know": ["That Kolarova actually remembers why Katarina broke the 1712 blood-bond registry"],
                },
            },
            "cause_and_effect": "Beat 274 secured Harriet Hollis's physical audit and Tulane's local-veto deal -> Because Cerny and Kolarova file 1712 Statute Six in Prague -> Gruber transmits Vienna's Feb 22 neutral rail escort while warning Savannah Tuesday's simultaneous vote must pass with zero abstentions.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Secretly plot to betray Katarina on the train to Prague.",
                    "original_chosen_reaction": "Maintain dignified, self-interested neutral candor, admitting Vienna dislikes Prague's shadow vetoes too and briefing Savannah honestly on Cerny and Kolarova.",
                    "new_light_reframe": "Elevates Gruber into a grandmaster statesman rather than a mustache-twirling repeat villain.",
                    "voice_fingerprint_check": "Silk-dry Viennese economy with cool strategic compliment.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Ask Henrik Lindholm to suspend her censure temporarily so she can testify.",
                    "original_chosen_reaction": "Refuse early censure remission fiercely, insisting her Beat 120 censure stays pinned intact while her 1712 memory stands on primary ink.",
                    "new_light_reframe": "Honors Celeste's four-season arc from arrogant enforcer to accountable equal.",
                    "voice_fingerprint_check": "Razor Parisian dignity with zero self-pity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "An unmistakable chill hearing Milada Kolarova's name after 315 winters, steadied instantly by Gabriel's calm shoulder beside her.",
                    "whole_life_pressure": "Three days left before Tuesday's simultaneous ratification bell while winter wool coats hang packed at Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber's silver rail seal on Vienna's screen and Celeste's fierce chin on Geneva's panel.",
                        "hearing": "Gruber naming Jaroslav Cerny and Milada Kolarova across clean diplomatic audio.",
                        "touch_and_kinesthetics": "Beat 59 left-palm scar resting flat against oak.",
                        "smell": "Beeswax, harbor air, and Beatrice's dark tea.",
                        "taste": "Dry Georgia morning air.",
                    },
                    "triggered_memories": ["The smell of hot crimson wax in Hradcany's cellar the winter night in 1712 she burned the guild-enslavement warrant."],
                    "emotions": {"surface_emotion": "ice_clear_strategic_focus", "hidden_underlying_emotion": "deep_ancient_reckoning_rising_from_1712"},
                    "needs": ["Keep Tuesday's simultaneous vote wholly uncompelled and unanimous without touching a single trustee"],
                    "intentions": "Stand back in daylight through Tuesday's vote, then board Alois Gruber's Vienna rail car beside Gabriel and Celeste.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp recognition of how deeply Milada Kolarova's name struck Katarina's calm.",
                    "whole_life_pressure": "Double-checking winter boots and valid European passports sitting atop the Forsyth desk.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes fixed on Vienna's monitor and Helena leaning crisp toward Arthur.",
                        "hearing": "Celeste refusing early censure amnesty without blinking.",
                        "touch_and_kinesthetics": "Cool oak chair arm under his forearm.",
                        "smell": "River damp and leather folios.",
                        "taste": "Trace of morning chicory.",
                    },
                    "triggered_memories": ["Crossing illegally through European ports for a century compared to boarding Vienna's rail car openly today."],
                    "emotions": {"surface_emotion": "steady_watchfulness", "hidden_underlying_emotion": "protective_awareness_of_katarinas_1712_wound"},
                    "needs": ["Give Katarina one quiet, unarmored night at home before Tuesday's vote"],
                    "intentions": "Back Helena's logistics cleanly while staying right beside Katarina every mile into Bohemia.",
                    "internal_monologue": "Milada Kolarova held the wax pan in 1712. Katarina did not flinch once on camera, yet I felt her pulse drop three beats. She is not walking back onto Prague stone alone.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Steely resolve keeping every Savannah and New Orleans detail spotless ahead of Tuesday.",
                    "whole_life_pressure": "Coordinating municipal clerk filing stamps with Arthur and Maître Broussard across two time zones.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's brass bell gleaming beside Arthur's blue-amended charter.",
                        "hearing": "Mathilde von Sternberg noting Tomas Havlicek's restraint in Prague.",
                        "touch_and_kinesthetics": "Pen balanced steady against her notepad.",
                        "smell": "Lemon vervain and waxed oak.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Standing on Whitaker cedar winning 6-to-0 wholly uncompelled."],
                    "emotions": {"surface_emotion": "crisp_command", "hidden_underlying_emotion": "pride_in_celestes_refusal_to_dodge_her_censure"},
                    "needs": ["Verify every single Georgia and Louisiana board seat confirms attendance for Tue Feb 16"],
                    "intentions": "Deliver zero abstentions honestly in full daylight without a single shortcut.",
                    "internal_monologue": "Zero abstentions, zero compulsion, zero excuses. If our boards stand up Tuesday morning because they actually believe in what they built, Jaroslav Cerny loses his stick before Katarina even leaves Georgia.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four and a half centuries of bitter territorial pride guarding Prague's Old Town Vault iron keys against modern dilution.",
                    "whole_life_pressure": "Inspecting damp limestone drains beneath Staromestska Klenotnice in freezing Bohemian sleet.",
                    "sensory_perceptions": {
                        "sight": "Heavy iron vault trays and an unindexed 1848 three-statute copy resting beside brass candlesticks.",
                        "hearing": "Tyn Church bells muffled through vaulted stone.",
                        "touch_and_kinesthetics": "Cold 1712 iron vault keys heavy on his wool belt.",
                        "smell": "Wet limestone, beeswax, and old flax rag.",
                        "taste": "Bitter plum brandy.",
                    },
                    "triggered_memories": ["Helping Tomas Havlicek stitch the 1848 seal over Annex Four after Prague's street barricades."],
                    "emotions": {"surface_emotion": "glacial_traditionalist_contempt", "hidden_underlying_emotion": "ruthless_determination_to_bury_annex_four"},
                    "needs": ["Keep Savannah's eyewitnesses from ever seeing the authentic brass-bound 1712 Annex Four roll"],
                    "intentions": "Prepare the clean 1848 dummy ledger inside Old Town Vault's outer tray if Savannah survives Feb 16.",
                    "internal_monologue": "Tomas Havlicek plays professor while Americans vote away three centuries of silence. Let them pass their little Georgia referendum; when the vault lid lifts, they will see three clean statutes and nothing more.",
                    "offscreen_activity": "Deep inside Prague's Old Town Vault, Senior Bursar Jaroslav Cerny quietly measures the outer brass tray dimensions against a pristine 1848 three-statute manuscript.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_275_script},
        "player_handoff": {
            "active_dilemma": "Cerny and Kolarova just invoked 1712 Statute Six demanding zero abstentions on Tuesday's simultaneous Bi-River vote to seat censured Celeste beside you in Prague.",
            "prompt": "With two quiet nights left before Tuesday's simultaneous ratification gavel, how do you spend Sunday eve beside Gabriel before Monday's final 24-hour check-in?",
        },
    }

    # =========================================================================
    # BEAT 276: Forsyth Square Gallery - The Last Eve Before Two Rivers
    # =========================================================================
    move_276 = (
        "Advancing two days, eleven hours, and forty-five minutes to Sunday night, February 14, "
        "2027 at 10:25 PM EST inside our warm hearthlit Forsyth Square upstairs gallery while two "
        "plain winter valises sit packed with zero false passports beside Gabriel's closed Beat 1 "
        "silver pocket watch and our signed Sunset Clause, I step cleanly into Gabriel's arms "
        "confronting Prague's 315-year ghost honestly without a single mask. Guiding his warm "
        "hands beneath my dark silk collar to meet slow kisses along jaw, throat, collarbone, and "
        "parted lips across our permanent scars in unhurried consenting parity, I let the night "
        "close in a crisp fade-to-black straight into Monday morning at 7:20 AM EST as Beatrice "
        "Moreau's urgent dawn wire chimes beside steaming black chicory."
    )

    beat_276_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, FEB 14, 2027 - 10:25 PM EST)\n\n"
        "Oak firelight warms two packed European valises, the solid brass Forsyth house key, and "
        "Gabriel's closed Beat 1 silver pocket watch. Gabriel eases charcoal wool carefully past "
        "Katarina's pale-pink Beat 182 right-forearm scar, warm palms framing her face while his "
        "thumb brushes slowly beneath her jawline. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "disciplined_non_voting_restraint -> unguarded_hearthlit_resolve_before_two_rivers",
            },
            "Katarina met Gabriel in unguarded consenting closeness on the eve of Bi-River ratification and Prague's crossing",
        )
        + "\n\nGABRIEL\n"
        "Thirty-six hours until Georgia and Louisiana sign the same clock, and eight days until "
        "our boots hit Prague snow for the first time in three hundred fifteen winters. Do not "
        "hold Milada Kolarova's name rigid behind your ribs tonight, Katarina. Whatever happened "
        "around that crimson wax pan in 1712, you are not walking back into Bohemia alone.\n\n"
        "His lips linger slow along her jaw and down the warm curve of her neck, kissing gently "
        "across the hollow above her collarbone while his palms glide warm along her waist, spine, "
        "and hips beneath dark silk.\n\n"
        "GABRIEL\n"
        "Easy across your knitted Beat One-Nineteen left ribs and your healed Bayou forearm, love. "
        "Feel how quiet and steady your breath turns against my parted lips when every mask is "
        "gone and nobody in Prague or Vienna gets a vote inside this room. Stay warm right here "
        "against me until morning calls our porch.\n\n"
        "Katarina rests her Beat 59 scarred left palm steady across his chest over his permanent "
        "silver rib line as slow kisses deepen in golden hearthlight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "deeply_anchored_shared_freedom -> serene_unshielded_devotion_before_prague",
            },
            "Gabriel anchored Katarina in unhurried adult parity ahead of Bi-River ratification and Prague",
        )
        + "\n\nFADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (MONDAY, FEB 15, 2027 - 7:20 AM EST)\n\n"
        "Pale Monday sun stripes two steaming chicory mugs as Beatrice Moreau's dawn diplomatic "
        "receiver chimes briskly beside the closed silver pocket watch.\n\n"
        "BEATRICE (V.O.)\n"
        "Morning, you two; grab your coats because unbought Harriet Hollis just caught an "
        "eleventh-hour snag twenty-seven hours before tomorrow's simultaneous bell! A Chatham "
        "County municipal clerk uncovered an obscure 1884 public trust-bonding fee of eighteen "
        "thousand five hundred dollars that must post in daylight civic cash before eleven "
        "tomorrow! Touch one penny of Clarisse's public endowment OR immortal money, and Prague "
        "cries breach!\n\n"
        "GABRIEL\n"
        "Eighteen thousand five hundred strictly out of living mortal guild pockets in twenty-seven "
        "hours, zero immortal cash allowed. Good thing Marcel, Margot, Owen, and Tulane's Dean "
        "never liked quitting at the finish line. Let us get down to Whitaker Street and watch "
        "Savannah settle its own bill."
    )

    beat_276 = {
        "turn_metadata": {
            "beat_id": 276,
            "scene_title": "The Last Eve Before Two Rivers",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2027-02-15T12:20:00Z",
            "in_world_day_label": "Monday, Feb 15, 2027 - 7:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 20 hours 40 minutes",
            "calendar_check": "Advances monotonically from Beat 275 (2027-02-12T15:40:00Z) through Sun night Feb 14 (10:25 PM EST) via crisp fade-to-black into Mon Feb 15, 2027 7:20 AM EST (12:20Z).",
            "why_cut_here": "Delivers Chunk 20's first earned 50/50 adult intimacy beat (soft-erotic prose + crisp HBO fade-to-black) while cutting cleanly into a concrete 27-hour mortal-only bonding snag ahead of Tue Feb 16.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Katarina unarmored before Prague's ghosts, then Beatrice flags an 1884 $18,500 municipal bonding fee requiring pure living mortal guild cash.",
                    "what_if_they_fail": "If Katarina or Gabriel pays a dime OR the fee misses 11:00 AM Tuesday, simultaneous ratification stalls and Cerny invokes Statute Six.",
                    "why_now": "Twenty-seven hours remain before Tue Feb 16 at 11:00 AM EST / 10:00 AM CST.",
                },
                "value_charge_flip": "morning_calm: + -> urgent_mortal_test",
                "active_opposition_and_clock": "14-day Bi-River Ratification Bond (308.17h / 336h, <28h left!) + 1884 Chatham County $18,500 municipal bonding snag.",
                "someone_behaves_badly": None,
            },
            "core_problem": "An obscure 1884 county bonding rule tests whether Savannah and New Orleans's mortal craft guilds truly own this charter without leaning on immortal wallets.",
            "pressure_and_dilemma": "Katarina and Gabriel cannot write a check or compel a clerk; the living citizens must raise $18,500 honestly inside 27 hours.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "14-day Bi-River Ratification Bond enters final 28 hours (308.17h / 336h) under an unexpected 1884 Chatham municipal trust-bonding fee caught by Harriet Hollis."
            ),
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Chatham County requires $18,500 in pure mortal civic bonding cash before Tue 11:00 AM", "Immortal funds and public endowment are barred"],
                    "falsely_believes": ["Raising $18,500 overnight might take until the final minutes Tuesday"],
                    "hides": ["Quiet pride that Harriet Hollis caught the snag BEFORE Prague's lawyers could"],
                    "must_not_know": ["What exact surprise question Harriet Hollis plans to test Helena and Camille with tomorrow"],
                },
                "npc_beatrice_moreau": {
                    "knows": ["Harriet Hollis flagged the 1884 municipal bonding fee in time to cure it lawfully"],
                    "falsely_believes": ["Prague's observers might try exploiting any clerical delay tomorrow"],
                    "hides": ["Admiration for Harriet Hollis's thoroughness"],
                    "must_not_know": ["That Jaroslav Cerny already staged an 1848 dummy ledger in Prague"],
                },
            },
            "cause_and_effect": "Beat 275 revealed Cerny and Kolarova's zero-abstention Statute Six trap -> After Katarina and Gabriel ground themselves honestly on Sunday eve -> Harriet Hollis's dawn audit catches an obscure 1884 $18,500 municipal fee forcing Savannah and New Orleans's mortal guilds to prove self-sufficiency.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Offer to cover the $18,500 quietly through a straw mortal friend.",
                    "original_chosen_reaction": "Insist immediately that zero immortal cash touches the bond and trust Marcel, Margot, Owen, and Tulane to settle Savannah's own bill.",
                    "new_light_reframe": "Reinforces both characters' genuine surrender of hidden control.",
                    "voice_fingerprint_check": "Warm, direct Southern candor shifting smoothly from hearthlit intimacy to daylight trust.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, settled warmth beside Gabriel dissolving centuries of solitary vigil, keeping hands effortlessly off the checkbook at dawn.",
                    "whole_life_pressure": "Packed wool coats beside the stair landing waiting for Europe's winter crossing.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight softening into crisp Monday morning sun over black chicory mugs.",
                        "hearing": "Beatrice's crisp voice naming the 1884 Chatham County bonding statute.",
                        "touch_and_kinesthetics": "Matching Beat 59, Beat 119, and healed Beat 182 scars warm against clean linen.",
                        "smell": "Woodsmoke, dark chicory, and cedar.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Paying $4,000 cash for Raymond's roof in Beat 13 versus stepping back cleanly so free neighbors carry their own weight today."],
                    "emotions": {"surface_emotion": "anchored_quiet_readiness", "hidden_underlying_emotion": "gratitude_that_harriet_caught_the_snag_early"},
                    "needs": ["Watch Savannah and New Orleans clear the 1884 bond strictly on their own strength"],
                    "intentions": "Take her non-voting gallery seat at River Street Exchange tomorrow morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshaken devotion paired with clean discipline honoring Harriet's audit rules.",
                    "whole_life_pressure": "Checking the Tuesday rail luggage list for Prague sleet.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm face in Monday sun and two steaming mugs on oak.",
                        "hearing": "Beatrice outlining the $18,500 civic bond cutoff.",
                        "touch_and_kinesthetics": "Beat 59 silver rib line warm under buttoned linen.",
                        "smell": "Chicory and dying hearth oak.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Thirty Chatham County merchants rallying overnight in December without a drop of magic."],
                    "emotions": {"surface_emotion": "wry_confident_calm", "hidden_underlying_emotion": "deep_pride_in_their_savannah_circle"},
                    "needs": ["Keep zero immortal fingerprints anywhere near Tuesday's municipal bond"],
                    "intentions": "Walk with Katarina to River Street Exchange tomorrow morning as clean non-voting witnesses.",
                    "internal_monologue": "Harriet Hollis caught a century-old county fee twenty-seven hours ahead of Prague's gavel and never even asked for thanks. Watch Marcel and Owen clear that bill before sundown.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Bay Street craft pride refusing to let an 1884 county stamp trip Savannah's charter.",
                    "whole_life_pressure": "Two antique mirror frames waiting for crating before noon.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher and Arthur Pendelton already counting guild pledge slips across his Bay Street counter.",
                        "hearing": "Rain tapping the transom and Margot calling from Whitaker Street.",
                        "touch_and_kinesthetics": "His healed shoulder flexing easy as he writes his Bay Street guild check.",
                        "smell": "Pine shavings and strong coffee.",
                        "taste": "Chicory.",
                    },
                    "triggered_memories": ["Handing Katarina a $480 cash invoice in Beat 61 so Bay Street stayed square."],
                    "emotions": {"surface_emotion": "blunt_determined_grit", "hidden_underlying_emotion": "quiet_pride_owning_savannahs_future"},
                    "needs": ["Post the full $18,500 municipal bonding fee strictly from living craft guild dues before Tuesday 10:00 AM"],
                    "intentions": "Pool local artisan, museum, and Tulane guild dues cleanly with zero immortal money.",
                    "internal_monologue": "Eighteen thousand five hundred split cleanly across Bay Street, Whitaker trustees, and Tulane's ironwork guild, receipted in daylight. Let Prague chew on that tomorrow morning.",
                    "offscreen_activity": "On Bay Street, Marcel, Owen Gallagher, Dr. Margot Beauchamp, Arthur Pendelton, Raymond Cleary, and Tulane Dean Fontenot assemble the $18,500 municipal trust-bonding fee strictly from living guild dues with certified bank receipts.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_276_script},
        "player_handoff": {
            "active_dilemma": "Twenty-seven hours before Tuesday's simultaneous ratification bell, an obscure 1884 Chatham municipal bonding fee demands $18,500 in pure living guild cash with zero immortal money allowed.",
            "prompt": "As the final fifteen minutes tick down inside River Street Exchange on Tuesday morning, February 16, how do you take your place behind the non-voting gallery rail?",
        },
    }

    return [
        (move_273, beat_273),
        (move_274, beat_274),
        (move_275, beat_275),
        (move_276, beat_276),
    ]



def _build_beats_277_to_280() -> list[tuple[str, dict[str, Any]]]:
    """Beats 277-280: Mortal guilds clear the 1884 fee wholly uncompelled and answer Harriet Hollis's
    final municipal-sale test; Savannah & New Orleans execute Simultaneous Bi-River Public
    Ratification under Charleston's unbought seal retiring trg_s5_bi_river_public_custodianship_ratification_bond
    (Beat 278); Lake Geneva certifies Clarisse's 30-day Perpetual Succession Covenant retired to expired
    (Beat 279); and Savannah's free circle sends Katarina & Gabriel east to Prague from Forsyth Balcony."""

    # =========================================================================
    # BEAT 277: River Street Exchange - Fifteen Minutes Across Two Rivers
    # =========================================================================
    move_277 = (
        "Advancing twenty-seven hours and twenty-five minutes to Tuesday morning, February 16, "
        "2027 at 10:45 AM EST (9:45 AM CST / 4:45 PM CET), fifteen minutes before the simultaneous "
        "Bi-River ratification bell, I take my seat silently beside Gabriel in the rear wooden "
        "gallery of River Street Exchange behind the brass rail so zero immortals sit inside "
        "mortal deliberation. Watching unbought Harriet Hollis and Commissioner Eleanor Rutledge "
        "man Charleston's independent audit table opposite Savannah's uncompelled circle while live "
        "screens link New Orleans, Lake Geneva, Vienna, and Prague, I hold completely still as "
        "Harriet puts one final hard question to Helena and Camille."
    )

    beat_277_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (TUESDAY, FEB 16, 2027 - 10:45 AM EST / 9:45 AM CST / 4:45 PM CET)\n\n"
        "Six diplomatic monitors glow emerald uniting New Orleans (Camille, Maître Simone "
        "Broussard, Dean Arlene Fontenot), Lake Geneva (Henrik Lindholm, Mathilde von Sternberg, "
        "Verena von Hallwyl, Jakob Moser, censured Celeste), Vienna (Neutral Observer Alois "
        "Gruber), and Prague (Dr. Tomas Havlicek and wholly clear-headed Magistra Klara "
        "Dvorakova). Behind the rear wooden rail, Katarina and Gabriel sit motionless while "
        "unbought Harriet Hollis holds Charleston's heavy brass audit stamp an inch over vellum.\n\n"
        "MARCEL\n"
        "Check that stamped Chatham County bank slip yourself, Miss Hollis! Eighteen thousand "
        "five hundred dollars exact posted at nine-twenty this morning: Bay Street dealers, "
        "Whitaker trustees, Owen's Scottish-Savannah credit union, and Tulane's Creole Ironwork "
        "Guild! Zero immortal money, zero endowment touched, and zero compelled clerks anywhere "
        "on two rivers!\n\n"
        "FONTENOT (V.O.)\n"
        "Verified under Orleans Parish notary seal, Commissioner Rutledge! Every single Louisiana "
        "trustee stands present for ten sharp Central, zero abstentions!\n\n"
        "HARRIET\n"
        "Your 1884 bonding receipt clears clean, Mister Marcel, and thank you for keeping both "
        "hands behind that back rail, Miss Petrova. Only I am NOT dropping Charleston's brass "
        "stamp until Miss Helena and Doctor Bouchard-Dupre answer one last plain waterfront "
        "question live in front of Prague! Thirty years from today, when your hair is gray and "
        "some slick Savannah or New Orleans mayor wants to sell Bull Street or Bayou St. John to "
        "a hotel developer, what stops a future board from buckling?\n\n"
        "HELENA\n"
        "Frau Ingrid Steiner's Divided-Key Preservation Easement in Article Nine, Miss Hollis! "
        "Read the exact lock: altering a single brick deed or endowment rule requires unanimous "
        "wet-ink concurrence from Savannah's Whitaker Chair, New Orleans's Tulane Chair, AND "
        "Charleston's independent Coastal Civic Audit Seat! No single mayor, no single city, and "
        "no single immortal can unlock all three keys alone!\n\n"
        "CAMILLE (V.O.)\n"
        "And my grandfather's 1842 forge deeds plus Clarisse's rescued 1791 foundry deeds sit "
        "recorded as irrevocable public craft trusts under Louisiana Civil Code Section 1971! "
        "Even if a future board went mad, the deed reverts straight into public university "
        "preservation rather than any private developer's pocket!\n\n"
        "RUTLEDGE\n"
        "Clean constitutional joinery, Helena and Camille. Every single trustee present in both "
        "states, zero abstentions, zero immortal hands on the ink. Harriet?\n\n"
        "HARRIET\n"
        "Answer satisfies King Street Wharf, Eleanor. Two minutes until eleven Eastern, ten "
        "Central. Ring your Savannah bell, Judge Moreau; let Prague watch working citizens govern "
        "themselves."
    )

    beat_277 = {
        "turn_metadata": {
            "beat_id": 277,
            "scene_title": "Fifteen Minutes Across Two Rivers",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-02-16T15:45:00Z",
            "in_world_day_label": "Tuesday, Feb 16, 2027 - 10:45 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 25 minutes",
            "calendar_check": "Advances monotonically +27h25m from Beat 276 (2027-02-15T12:20:00Z) to Tue Feb 16, 2027 10:45 AM EST (9:45 AM CST / 4:45 PM CET).",
            "why_cut_here": "Cuts right before the 11:00 AM simultaneous bell after Savannah and New Orleans's uncompelled citizens clear the 1884 fee and pass Harriet Hollis's final generational-capture test.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet demands proof against future municipal corruption from Helena and Camille alone before lowering Charleston's audit stamp.",
                    "what_if_they_fail": "Charleston withholds its civic audit seal at 11:00 AM, invalidating the Three-Tier Charter before Prague and Geneva.",
                    "why_now": "Fifteen minutes remain on the 14-day Bi-River Public Custodianship Ratification Bond.",
                },
                "value_charge_flip": "audit_clearance: poised -> earned_in_daylight",
                "active_opposition_and_clock": "14-day Bi-River Ratification Bond (335.58h / 336h, final 15 minutes!) + live six-city scrutiny from Prague, Vienna, and Lake Geneva.",
                "someone_behaves_badly": "Harriet holds her brass stamp mid-air in front of six cities refusing to rush until Helena and Camille answer her toughest thirty-year political question.",
            },
            "core_problem": "Proving before Dr. Tomas Havlicek that non-dynastic mortal institutions can genuinely resist municipal greed thirty years later without an immortal pulling strings behind the curtain.",
            "pressure_and_dilemma": "Katarina and Gabriel must stay completely silent behind the rear gallery rail while the living craftspeople answer for themselves.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "14-day Bi-River Ratification Bond hits its final 15 minutes (335.58h / 336h); all mortal trustees present with zero abstentions and $18,500 civic fee posted cleanly."
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Katarina and Gabriel sit silently behind the gallery rail", "Living guild dues cleared the $18,500 fee", "Unbought Harriet Hollis grilled Helena and Camille live"],
                    "falsely_believes": ["Prague's Old Town Vault still holds an unchallenged original 1712 roll"],
                    "hides": ["Genuine, unsettled respect watching Savannah answer his own constitutional objection"],
                    "must_not_know": ["That Senior Bursar Jaroslav Cerny secretly moved an 1848 dummy roll into Old Town Vault's outer tray"],
                },
                "npc_helena": {
                    "knows": ["Zero abstentions in Georgia and Louisiana", "Harriet Hollis is satisfied with Article Nine's three-key easement"],
                    "falsely_believes": ["Retiring the 14-day bond opens a smooth vault inspection in Prague"],
                    "hides": ["Quiet awe seeing Savannah, New Orleans, and Charleston stand truly side by side"],
                    "must_not_know": ["What Cerny and Kolarova have prepared behind Prague's vault door"],
                },
            },
            "cause_and_effect": "Beat 276 flagged the 1884 $18,500 civic fee -> Because Marcel, Owen, Margot, and Tulane pool living guild dues cleanly and Helena and Camille satisfy Harriet Hollis's three-key municipal test -> Beatrice prepares to ring 11:00 AM Eastern / 10:00 AM Central for simultaneous ratification.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Stamp the charter instantly after seeing the $18,500 receipt.",
                    "original_chosen_reaction": "Pause mid-air with the brass stamp in front of six watching cities to ask the sharpest real-world municipal corruption question on the board.",
                    "new_light_reframe": "Directly refutes Tomas Havlicek's Beat 258 fear of mortal boards selling out to mayors.",
                    "voice_fingerprint_check": "Grounded, skeptical King Street Wharf pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet stillness sitting behind the rear oak rail realizing she does not need to speak a single word for Savannah to hold its ground.",
                    "whole_life_pressure": "Two packed European valises waiting upstairs at Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Harriet's brass audit stamp poised in bright sunlight while Dr. Havlicek leans subtly closer to Prague's lens.",
                        "hearing": "Helena and Camille citing Frau Ingrid Steiner's three-key preservation easement without hesitation.",
                        "touch_and_kinesthetics": "Hands folded calm in her lap over dark wool, Beat 59 palm scar resting easy.",
                        "smell": "Polished oak, river breeze, and faint wax.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Beat 1's stolen brooch and velvet alibis compared to watching free citizens build a three-city shield without her."],
                    "emotions": {"surface_emotion": "serene_watchful_stillness", "hidden_underlying_emotion": "profound_unspoken_fulfillment"},
                    "needs": ["Witness simultaneous 11:00 AM ratification close cleanly without interference"],
                    "intentions": "Remain silent behind the rail while Georgia, Louisiana, and South Carolina ratify together.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Warm pride watching Marcel wave a clean bank slip across six cities.",
                    "whole_life_pressure": "Checking his Beat 1 silver pocket watch counting the last two minutes to 11:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber nodding once, almost imperceptibly, on Vienna's monitor.",
                        "hearing": "Harriet telling Beatrice to ring Savannah's bell.",
                        "touch_and_kinesthetics": "Cool silver watch lid beneath his thumb.",
                        "smell": "Oak, lemon vervain, and ink.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Six weeks ago fighting over a single Bay Street cellar versus three Southern harbors standing as equals today."],
                    "emotions": {"surface_emotion": "composed_satisfaction", "hidden_underlying_emotion": "deep_love_seeing_katarina_at_peace_in_the_gallery"},
                    "needs": ["See the 14-day bond retired cleanly on Geneva's ledger"],
                    "intentions": "Stay steady beside Katarina through the 11:00 AM roll-call.",
                    "internal_monologue": "Look at Tomas Havlicek's face on Prague's screen. He expected theatrical Georgia promises; instead Harriet Hollis just cross-examined our own people harder than he ever could.",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce King Street Wharf integrity satisfied only when the math and keys actually hold.",
                    "whole_life_pressure": "Needs to be back on East Bay Street before five to sign dock crane clearances.",
                    "sensory_perceptions": {
                        "sight": "Three interlocking clauses dried cleanly in blue and black ink across cream Georgia vellum.",
                        "hearing": "Camille citing Louisiana Civil Code Section 1971 verbatim.",
                        "touch_and_kinesthetics": "Heavy brass Charleston audit seal warm in her grip.",
                        "smell": "Stamp ink and river sun.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Tearing Willem van Dijk's $140,000 waiver in half on East Bay Street."],
                    "emotions": {"surface_emotion": "stern_waterfront_approval", "hidden_underlying_emotion": "quiet_pride_protecting_southern_working_trades"},
                    "needs": ["Press Charleston's independent audit seal cleanly at 11:00 AM"],
                    "intentions": "Execute Charleston's audit stamp beside Savannah and New Orleans without softening her boundary toward Katarina.",
                    "internal_monologue": "Three cities, three keys, zero immortals inside the voting room, and real guild dues paying the bond. Daddy would have put his thumb straight on that ledger.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuine intellectual astonishment clashing against 390 years of hard-won caution.",
                    "whole_life_pressure": "Knowing Jaroslav Cerny is pacing outside his walnut library waiting to challenge Celeste.",
                    "sensory_perceptions": {
                        "sight": "Six clear video panels showing Savannah, New Orleans, and Charleston holding their own.",
                        "hearing": "Harriet Hollis grilling Helena without a trace of fear or subservience.",
                        "touch_and_kinesthetics": "Slender fingers resting quiet beside his obsidian Hradcany seal.",
                        "smell": "Coal smoke and aged Bohemian leather.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["The 1712 St. Vitus master glaziers arguing on Old Town cobbles before blood-oath houses silenced them."],
                    "emotions": {"surface_emotion": "austere_attentive_calm", "hidden_underlying_emotion": "deep_constitutional_reckoning"},
                    "needs": ["Honor Prague's reciprocal duty cleanly if simultaneous ratification passes with zero abstentions"],
                    "intentions": "Bind Prague to unbolt Old Town Vault upon Katarina and Celeste's arrival once Geneva certifies the vote.",
                    "internal_monologue": "They did not merely sign away veto power; they sat silently behind a rail while an unbought South Carolina surveyor redesigned their charter. Perhaps 1712 Annex Four was not naive after all.",
                    "offscreen_activity": "In Prague's walnut library, Dr. Tomas Havlicek prepares Hradcany's official Old Town Vault unsealing order contingent on 11:00 AM simultaneous ratification.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_277_script},
        "player_handoff": {
            "active_dilemma": "Two minutes remain until 11:00 AM EST / 10:00 AM CST simultaneous ratification across Savannah, New Orleans, and Charleston with six cities watching live.",
            "prompt": "As Savannah's and New Orleans's bells strike the simultaneous ratification hour together, how do you witness the retirement of the 14-day Bi-River Bond?",
        },
    }

    # =========================================================================
    # BEAT 278: River Street Exchange - Simultaneous Ink on Two Rivers
    # =========================================================================
    move_278 = (
        "Advancing fifteen minutes straight to Tuesday, February 16, 2027 at 11:00 AM EST "
        "(10:00 AM CST / 5:00 PM CET) as Savannah's River Street clock and New Orleans's St. Louis "
        "Cathedral bell strike the simultaneous hour together across the live wire, I stay seated "
        "respectfully behind the gallery rail beside Gabriel with my Beat 59 scarred palm resting "
        "quiet on my knee. Watching Savannah's uncompelled circle, New Orleans's Gulf Annex board, "
        "and unbought Harriet Hollis and Commissioner Eleanor Rutledge ratify the Three-Tier "
        "Non-Dynastic Public Custodianship Charter in simultaneous wet ink with zero abstentions, "
        "I watch Henrik Lindholm retire trg_s5_bi_river_public_custodianship_ratification_bond "
        "cleanly to expired and bind Prague's 1712 Founding College to unseal Old Town Vault."
    )

    beat_278_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (TUESDAY, FEB 16, 2027 - 11:00 AM EST / 10:00 AM CST / 5:00 PM CET)\n\n"
        "Savannah and New Orleans bells strike together as Helena, Margot, Arthur, Owen, Marcel, "
        "Raymond, and Lukas sign Georgia vellum dead in sync with Camille, Dean Fontenot, and "
        "Maître Broussard on screen, while Harriet Hollis stamps Charleston's brass seal beside "
        "Eleanor Rutledge. "
        + sc(
            "W",
            "object",
            "obj_bi_river_public_custodianship_charter",
            100,
            {
                "spatial_location": "river_street_exchange_magistrate_blotter",
                "physical_condition": "simultaneously_ratified_georgia_louisiana_charleston_audit_zero_abstentions",
                "ownership_possession": "held_in_tri_city_public_custody_zero_immortal_votes",
            },
            "Savannah, New Orleans, and unbought Charleston simultaneously ratified the Three-Tier Non-Dynastic Public Custodianship Charter with zero abstentions",
        )
        + "\n\nHARRIET\n"
        "Audited clean at eleven-zero-two Eastern, zero favors owed, zero abstentions on either "
        "river. We stay square on the books, Miss Petrova, not friends. Keep your ledger honest "
        "in Prague, Miss Helena and Doctor Bouchard-Dupre.\n\n"
        "HELENA\n"
        "Georgia Superior wet ink stamped on the exact bell, Assessor Lindholm, zero immortals "
        "inside the rail!\n\n"
        "CAMILLE (V.O.)\n"
        "Matched to the second under Orleans Parish Civil Code Section 1971, Lake Geneva! Both "
        "rivers stand signed!\n\n"
        "BEATRICE\n"
        "Certified under Georgia Superior and Orleans Parish simultaneous notarial timestamps, "
        "Assessor Lindholm! Every single mortal trustee across Savannah, New Orleans, and "
        "Charleston acted wholly uncompelled, zero abstentions, eighteen thousand ounces of "
        "Clarisse's public endowment untouched!\n\n"
        "LINDHOLM (V.O.)\n"
        "Verified six-to-zero on Lake Geneva's bench, Zurich and Bern concurring! At five-zero-four "
        "Central European, the Fourteen-Day Bi-River Public Custodianship Ratification Bond stands "
        "SATISFIED AND PERMANENTLY RETIRED! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_bi_river_public_custodianship_ratification_bond",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "simultaneous_bi_river_ratification_satisfied_zero_abstentions",
            },
            "Simultaneous Georgia and Louisiana ratification under unbought Charleston audit satisfied and retired the 14-day bond with zero abstentions",
            trigger_id="trg_s5_bi_river_public_custodianship_ratification_bond",
            targets=["pc_katarina", "npc_gabriel", "npc_helena", "npc_camille_bouchard", "npc_celeste", "npc_tomas_havlicek"],
        )
        + "Prague's Statute Six abstention bar is dead on arrival: both Katarina Petrova AND "
        "Madame Celeste de Montclair retain full 1712 eyewitness standing with Celeste's Beat "
        "One-Twenty censure intact!\n\n"
        "On Prague's monitor, Dr. Tomas Havlicek inclines his gray head once beside quiet Klara "
        "Dvorakova.\n\n"
        "HAVLICEK (V.O.)\n"
        "Remarkable civic discipline, Savannah, New Orleans, and Charleston. Prague honors its "
        "reciprocal covenant without evasion: Hradcany's 1712 Founding College is hereby bound to "
        "unbolt Prague's Old Town Vault upon Katarina Petrova and Celeste de Montclair's arrival "
        "to verify original brass-bound Annex Four! "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            50,
            {
                "emotional": "austere_attentive_calm -> solemn_reciprocal_constitutional_respect",
                "knowledge_gained": "bi_river_ratification_passed_unanimously_binding_prague_to_unbolt_old_town_vault",
            },
            "Dr. Tomas Havlicek accepted Savannah's unanimous simultaneous ratification and bound Prague to open Old Town Vault",
        )
        + "Only complete Clarisse Bouchard's final thirty-day filing in Lake Geneva this Friday "
        "February nineteenth before boarding Director Gruber's rail escort.\n\n"
        "GRUBER (V.O.)\n"
        "Noted with Viennese appreciation, Dean Havlicek. My neutral diplomatic rail coach awaits "
        "Wien Hauptbahnhof Platform Three Monday morning, February twenty-second.\n\n"
        "CELESTE (V.O.)\n"
        "Keep my Beat One-Twenty censure pinned spotless on the wall, Henrik! Friday we close "
        "Clarisse's thirty-day clock, and Monday we step back onto Prague stone!"
    )

    beat_278 = {
        "turn_metadata": {
            "beat_id": 278,
            "scene_title": "Simultaneous Ink on Two Rivers",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-02-16T16:00:00Z",
            "in_world_day_label": "Tuesday, Feb 16, 2027 - 11:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "15 minutes",
            "calendar_check": "Advances monotonically +15m from Beat 277 (2027-02-16T15:45:00Z) to Tue Feb 16, 2027 11:00 AM EST (10:00 AM CST / 5:00 PM CET), right before the 336h cutoff of trg_s5_bi_river_public_custodianship_ratification_bond.",
            "why_cut_here": "Executes Chunk 20's first major payoff: simultaneous Georgia-Louisiana ratification under unbought Charleston audit cleanly retiring trg_s5_bi_river_public_custodianship_ratification_bond to expired and locking Prague's duty to unseal Old Town Vault.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah, New Orleans, and Charleston ratify simultaneously with zero abstentions to retire the 14-day bond and bind Hradcany to unbolt Old Town Vault.",
                    "what_if_they_fail": "Any lapse voids Annex Four reciprocity and triggers Cerny's Statute Six bar against Celeste.",
                    "why_now": "Exact 11:00 AM EST / 10:00 AM CST simultaneous hour on Tue Feb 16, 2027.",
                },
                "value_charge_flip": "bi_river_charter: provisional -> permanently_ratified",
                "active_opposition_and_clock": "Retires 14-day Bi-River Ratification Bond cleanly to expired; 3 days remain to Clarisse's Feb 19 filing cutoff and 32 days to Prague's March 20 High Conclave.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing the 14-day ratification test cleanly shifts the entire arena from American civic craft straight back to Prague 1712.",
            "pressure_and_dilemma": "Now that Savannah and New Orleans proved unbought mortal governance works, Katarina and Celeste must physically verify 1712 Annex Four inside Prague's Old Town Vault under the eyes of two living 1712 elders.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Simultaneous Georgia-Louisiana ratification with zero abstentions under unbought Charleston audit cleanly expires trg_s5_bi_river_public_custodianship_ratification_bond; Clarisse's 30-day covenant clears Friday Feb 19; Prague's 60-day appeal advances toward March 20.",
                ratification_status="expired_explicitly",
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Both rivers ratified simultaneously with zero abstentions", "Prague is legally bound to unseal Old Town Vault for Katarina and Celeste"],
                    "falsely_believes": ["Old Town Vault's outer tray still holds the unaltered brass-bound 1712 Annex Four roll"],
                    "hides": ["Quiet worry that Jaroslav Cerny will resist opening the vault calmly"],
                    "must_not_know": ["That Cerny already prepared an 1848 dummy roll swap"],
                },
                "npc_harriet_hollis": {
                    "knows": ["Charleston's independent Coastal Civic Audit Seal is entered permanently on the Bi-River Charter"],
                    "falsely_believes": ["Her job now stays strictly on Southern waterfront ledgers"],
                    "hides": ["Real pride in Helena, Camille, and Margot standing tall without European strings"],
                    "must_not_know": ["The supernatural 1712 blood-oath details waiting inside Prague's Old Town Vault"],
                },
            },
            "cause_and_effect": "Beat 277 cleared Harriet Hollis's final municipal-capture question -> Because Georgia, Louisiana, and South Carolina execute simultaneous ink with zero abstentions -> trg_s5_bi_river_public_custodianship_ratification_bond retires cleanly to expired, binding Prague to unseal Old Town Vault.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Sneer and invent a flimsy technical excuse to reject the vote.",
                    "original_chosen_reaction": "Bow with genuine constitutional gravity, honor Prague's reciprocal duty on camera, and point cleanly to Friday's final Geneva filing.",
                    "new_light_reframe": "Preserves Havlicek as a dignified, principled opponent whose real battle is over historical truth in Prague.",
                    "voice_fingerprint_check": "Measured, scholarly Central European cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, luminous stillness watching three living American cities seal a sanctuary charter that will outlive every mortal in the room without a single mask or compelled mind.",
                    "whole_life_pressure": "Knowing Prague's freezing cobbles wait six days away.",
                    "sensory_perceptions": {
                        "sight": "Harriet's brass audit stamp lifting off cream vellum beside simultaneous smiles from New Orleans's screen.",
                        "hearing": "Savannah and New Orleans bells fading together under Henrik Lindholm's crisp Bernese certification.",
                        "touch_and_kinesthetics": "Gabriel's steady fingers resting lightly across her Beat 59 scarred knuckles behind the rail.",
                        "smell": "Fresh wax, river sun, and oak.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Signing her 1919 secret covenant alone in the dark compared to sitting peacefully behind a rail watching honest daylight ink dry."],
                    "emotions": {"surface_emotion": "composed_luminous_grace", "hidden_underlying_emotion": "deep_resolve_to_face_prague_1712_clean"},
                    "needs": ["Close Clarisse's 30-day covenant cleanly Friday and prepare for Monday's Vienna-Prague rail crossing"],
                    "intentions": "Let Savannah's living custodians savor their victory before Friday's final Bull Street filing.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated relief braided with steady adult ownership of Bull Street's future.",
                    "whole_life_pressure": "Frau Ingrid Steiner waiting to bind the final tri-city parchment in fresh linen boards before Friday.",
                    "sensory_perceptions": {
                        "sight": "Every trustee signature drying cleanly down the Georgia margin matching Camille's Louisiana screen.",
                        "hearing": "Dr. Havlicek binding Prague to open Old Town Vault.",
                        "touch_and_kinesthetics": "Clarisse's 1790 brass seal warm beside her wrist.",
                        "smell": "Ink, lemon vervain, and wax.",
                        "taste": "Clean joy.",
                    },
                    "triggered_memories": ["Telling Katarina on Beat 61 that Bull Street belongs to living craft and honest daylight."],
                    "emotions": {"surface_emotion": "radiant_steady_triumph", "hidden_underlying_emotion": "fierce_concern_sending_katarina_and_gabriel_into_prague"},
                    "needs": ["Complete Geneva's final filing Friday Feb 19 to retire Clarisse's 30-day covenant"],
                    "intentions": "Host Friday's closing Bull Street wire and equip Katarina with certified copies of Ingrid's 1712 St. Vitus rubbing.",
                    "internal_monologue": "We actually did it. Zero abstentions, zero compulsion, and Harriet Hollis put Charleston's seal beside ours. Now Friday closes Clarisse's thirty days, and Katarina walks back into Prague holding real craft.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshaken warmth watching Katarina's fingers relax beside his behind the rail.",
                    "whole_life_pressure": "Confirming Sunday evening's flight into Vienna for Monday morning's Hauptbahnhof rail departure.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber lifting his silver rail writ calmly on Vienna's monitor.",
                        "hearing": "Celeste vowing to keep her Beat 120 censure bolted intact into Prague.",
                        "touch_and_kinesthetics": "Warmth of Katarina's scarred palm steady under his hand.",
                        "smell": "Wax and dry Savannah oak.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Forsyth Balcony in Beat 1 thinking Katarina only cared about escaping clocks."],
                    "emotions": {"surface_emotion": "quiet_anchored_pride", "hidden_underlying_emotion": "sharp_readiness_for_prague"},
                    "needs": ["Keep Katarina safe and centered as they enter Bohemia"],
                    "intentions": "Finalize Friday's filing and board for Vienna Sunday night.",
                    "internal_monologue": "Fourteen days done to the minute, zero innocent mortals bent, and Tomas Havlicek bowed on camera. Now comes the city where five centuries started.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_milada_kolarova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred and forty years of unsentimental archival memory stirring sharply at Katarina Petrova's return.",
                    "whole_life_pressure": "Cross-checking the original 1712 Crimson Breakage Warrant inside Hradcany's inner iron chest.",
                    "sensory_perceptions": {
                        "sight": "Katarina's youthful 1712 signature under green lamp glass inside Hradcany's scriptorium.",
                        "hearing": "Snow tapping leaded Bohemian casements and Jaroslav Cerny's heavy boots pacing the corridor.",
                        "touch_and_kinesthetics": "Cold 1712 Golden Bull seal brass smooth under her gloved thumb.",
                        "smell": "Old vellum, beeswax, and woodsmoke.",
                        "taste": "Bitter Bohemian herbal tea.",
                    },
                    "triggered_memories": ["Holding the crimson wax pan in 1712 the night Katarina burned the glass-gilder enslavement warrant."],
                    "emotions": {"surface_emotion": "stern_archival_stillness", "hidden_underlying_emotion": "deep_curiosity_whether_katarina_truly_changed"},
                    "needs": ["Keep both the 1712 Golden Bull Seal and Katarina's 1712 Breakage Warrant locked strictly in her own custody"],
                    "intentions": "Test Katarina Petrova and Celeste de Montclair face-to-face once they cross into Prague.",
                    "internal_monologue": "Savannah passed with zero abstentions, and Jaroslav is already slamming doors down the hall. Let Katarina walk onto Staromestska stone next week; I want to see the woman who survived three centuries of her own fire.",
                    "offscreen_activity": "Inside Hradcany's scriptorium, Arch-Notary Milada Kolarova locks the 1712 Golden Bull Charter Seal and Katarina's original 1712 Crimson Breakage Warrant into her personal steel docket chest.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_278_script},
        "player_handoff": {
            "active_dilemma": "The 14-day Bi-River Ratification Bond is cleanly retired to expired, binding Prague to unseal Old Town Vault once Lake Geneva certifies Clarisse's 30-day Perpetual Succession Covenant this Friday Feb 19.",
            "prompt": "Inside Helena's Bull Street studio on Friday morning, February 19, how do you close Clarisse's 30-day covenant and set Savannah's stewardship before crossing to Vienna and Prague?",
        },
    }

    # =========================================================================
    # BEAT 279: Bull Street Restoration Studio - Clarisse's Thirty Days Closed
    # =========================================================================
    move_279 = (
        "Advancing three days and fifteen minutes to Friday morning, February 19, 2027 at "
        "11:15 AM EST (5:15 PM CET), the exact thirtieth day of Clarisse Bouchard's 1791 "
        "Perpetual Succession Covenant, I stand openly under my sole true legal name beside "
        "Gabriel inside Helena's sunlit Bull Street studio smelling of pine varnish and lemon "
        "vervain. Watching Frau Ingrid Steiner set the freshly linen-bound Bi-River Charter beside "
        "Beat 1's sapphire brooch and Clarisse's 1791 foundry deeds on the live wire to New "
        "Orleans, Lake Geneva, and Vienna, I wait as Henrik Lindholm retires "
        "trg_s5_eighth_seat_perpetual_succession_covenant cleanly to expired and Helena hands me "
        "certified copies of Ingrid's 1712 St. Vitus rubbing for Prague."
    )

    beat_279_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (FRIDAY, FEB 19, 2027 - 11:15 AM EST / 10:15 AM CST / 5:15 PM CET)\n\n"
        "Clear winter light warms pine workbenches where Frau Ingrid Steiner places the newly "
        "sewn linen-and-calfskin Three-Tier Bi-River Charter cleanly beside Beat 1's sapphire "
        "brooch, Clarisse's 1790 brass seal, and the rescued 1791 foundry deeds under Helena's "
        "raking lamp. Live monitors link New Orleans (Camille and Maître Simone Broussard), Lake "
        "Geneva (Henrik Lindholm, Mathilde von Sternberg, Verena von Hallwyl, Jakob Moser, "
        "censured Celeste), and Vienna (Alois Gruber).\n\n"
        "LINDHOLM (V.O.)\n"
        "Entered at five-seventeen Central European on the thirtieth day! Georgia Superior Court, "
        "Orleans Parish Civil Code Section 1971, and Charleston's Coastal Civic Audit Seat stand "
        "harmonized in final diplomatic filing with zero innocent mortals compelled! Clarisse "
        "Bouchard's Thirty-Day Perpetual Succession Covenant stands SATISFIED AND PERMANENTLY "
        "RETIRED! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_eighth_seat_perpetual_succession_covenant",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "clarisse_1791_perpetual_succession_covenant_satisfied_permanently",
            },
            "Final Geneva certification of Georgia, Louisiana, and Charleston's simultaneous Bi-River Charter retired Clarisse's 30-day Perpetual Succession Covenant cleanly to expired",
            trigger_id="trg_s5_eighth_seat_perpetual_succession_covenant",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
        )
        + "Only ONE clock remains on Europe's board: Prague's 1712 Founding-Charter High Conclave, "
        "twenty-nine days out on Saturday, March twentieth!\n\n"
        "STERNBERG (V.O.)\n"
        "Six moderate Alpine and Viennese seats stand solidly behind your completed Bi-River "
        "Charter, Sovereign Eighth Peer Bouchard! Deliver original brass-bound Annex Four out of "
        "Prague's Old Town Vault cleanly, Katarina Petrova, and March twentieth finishes 1712 for "
        "good.\n\n"
        "GRUBER (V.O.)\n"
        "Haus Bruckner's Neutral Safe-Transit Escort activates Sunday night, Katarina and Gabriel. "
        "Clear Vienna airport Monday at nine-thirty local, and my private diplomatic rail coach "
        "leaves Wien Hauptbahnhof for Prague at eleven-thirty sharp with Madame Celeste aboard.\n\n"
        "CAMILLE (V.O.)\n"
        "And notice how clean both sanctuaries sit behind you: Bull Street's 1790 Patent, my 1842 "
        "Gulf Sanctuary Annex, all eighteen thousand ounces of Bi-River gold, and Harriet Hollis's "
        "Charleston Marine Safety Fund stay bolted inviolate while Helena and I seat our first "
        "rotating mortal craft boards!\n\n"
        "Helena wraps a certified archival tube holding Frau Ingrid Steiner's 1996 four-petal St. "
        "Vitus flax rubbing in oiled cloth and presses it squarely into Katarina's Beat 59 scarred "
        "palm, holding her gaze razor-clear.\n\n"
        "HELENA\n"
        "I am staying right here in Georgia to seat Savannah's first rotating seven-year board "
        "beside Margot, Marcel, Arthur, Owen, Raymond, Lukas, and Frau Steiner. You take Gabriel, "
        "meet Celeste in Vienna, and carry our honest craft straight into Prague. Just remember "
        "Beat One-Sixty-Three on Bohemian stone too: zero innocent Czech citizens touched, and "
        "every card laid open on the wire before you move.\n\n"
        "INGRID\n"
        "Wait until twilight porch cider tomorrow before locking your satchel, Katarina Petrova; "
        "I have one old Prague address from 1996 to put inside your glove before you board."
    )

    beat_279 = {
        "turn_metadata": {
            "beat_id": 279,
            "scene_title": "Clarisse's Thirty Days Closed",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-02-19T16:15:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 - 11:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 15 minutes",
            "calendar_check": "Advances monotonically +72h15m from Beat 278 (2027-02-16T16:00:00Z) to Fri Feb 19, 2027 11:15 AM EST (5:15 PM CET), exact 30-day close of Clarisse's Perpetual Succession Covenant.",
            "why_cut_here": "Executes Chunk 20's second major retirement (trg_s5_eighth_seat_perpetual_succession_covenant -> expired), leaves only Prague's March 20 Conclave active, locks Alois Gruber's Monday Vienna rail escort, and plants Ingrid Steiner's 1996 Prague bindery lead.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and New Orleans close Clarisse's 30-day covenant cleanly so Helena stays home to govern while Katarina and Gabriel cross to Prague.",
                    "what_if_they_fail": "Any filing defect on Day 30 reopens Prague's non-dynastic disqualification before Katarina reaches Vienna.",
                    "why_now": "Exact Day 30 cutoff of Clarisse Bouchard's 1791 Perpetual Succession Covenant (Feb 19, 2027).",
                },
                "value_charge_flip": "atlantic_legacy: contested -> permanently_secured",
                "active_opposition_and_clock": "Retires trg_s5_eighth_seat_perpetual_succession_covenant cleanly to expired; 29 days remain on trg_s5_prague_1712_founding_charter_appeal to Sat Mar 20, 2027.",
                "someone_behaves_badly": None,
            },
            "core_problem": "With the Atlantic half of Clarisse's legacy permanently secured, Katarina must leave Helena behind in Savannah and return alone with Gabriel and Celeste to the city where 1712 broke her life.",
            "pressure_and_dilemma": "Honoring Beat 163's open-cards oath and zero mortal compulsion inside Prague's hostile 1712 stronghold while Helena stays four thousand miles west.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Final Geneva filing retires trg_s5_eighth_seat_perpetual_succession_covenant cleanly to expired; only Prague's 60-day appeal remains active entering Vienna's Monday Neutral Safe-Transit Escort.",
                include_ratification=False,
                succession_status="expired_explicitly",
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Clarisse's 30-day covenant is permanently retired", "She stays in Savannah to seat the first rotating mortal board", "Ingrid has an old 1996 Prague address for Katarina"],
                    "falsely_believes": ["Prague's Old Town Vault unsealing will be largely archival once Ingrid's rubbing is presented"],
                    "hides": ["Quiet ache letting Katarina and Gabriel walk into Bohemia without her at their flank"],
                    "must_not_know": ["That Jaroslav Cerny already hid the authentic 1712 roll behind an 1848 dummy ledger"],
                },
                "npc_ingrid_steiner": {
                    "knows": ["Her 1996 four-petal St. Vitus rubbing came from Master Binder Vaclav Novotny's family shop on Celetna Street in Prague"],
                    "falsely_believes": ["Old Town guild memory alone may expose any modern tampering cleanly"],
                    "hides": ["Fierce maternal determination to protect ordinary Czech craftspeople from immortal crossfire"],
                    "must_not_know": ["The exact night Jaroslav Cerny patrols St. Agnes Convent quay"],
                },
            },
            "cause_and_effect": "Beat 278 retired the 14-day ratification bond -> Because Lake Geneva certifies final Day 30 filing on Feb 19 -> trg_s5_eighth_seat_perpetual_succession_covenant retires cleanly to expired, activating Alois Gruber's Monday Vienna-Prague Neutral Safe-Transit Escort.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Insist on flying to Prague to join the final fight alongside Katarina.",
                    "original_chosen_reaction": "Choose purposefully to stay in Georgia to seat Savannah's first rotating mortal board and govern the living institution she bled to build.",
                    "new_light_reframe": "Proves Helena is a genuine sovereign steward of living craft, not a sidekick chasing adventure.",
                    "voice_fingerprint_check": "Grounded, unsentimental Savannah custodian clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet pride watching Helena claim her own ground in Georgia instead of chasing Europe, paired with crisp vigilance over Ingrid's Prague lead.",
                    "whole_life_pressure": "The oiled archival tube containing Ingrid's 1712 rubbing cool against her Beat 59 scarred palm.",
                    "sensory_perceptions": {
                        "sight": "Freshly sewn linen boards gleaming beside Beat 1's sapphire brooch under warm Bull Street sun.",
                        "hearing": "Henrik Lindholm retiring Clarisse's 30-day clock and Ingrid mentioning an old Prague address.",
                        "touch_and_kinesthetics": "Solid oiled archival tube steady in her grip.",
                        "smell": "Pine varnish, beeswax, and steeped lemon vervain.",
                        "taste": "Clean herbal warmth.",
                    },
                    "triggered_memories": ["Standing in this same Bull Street studio in Beat 12 watching Helena lift the 1790 brass seal for the first time."],
                    "emotions": {"surface_emotion": "steady_resolved_calm", "hidden_underlying_emotion": "quiet_gratitude_for_a_living_legacy"},
                    "needs": ["Collect Ingrid's Prague address tomorrow twilight and depart cleanly for Vienna Sunday night"],
                    "intentions": "Honor Beat 163's open-cards oath across Bohemia and bring Prague 1712 to a clean close.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Steady pride in Savannah's newly bound charter balanced by sharp protective care for Katarina.",
                    "whole_life_pressure": "First Savannah Seven-Year Rotating Board organizational meeting booked for Monday morning at Whitaker Archive.",
                    "sensory_perceptions": {
                        "sight": "Katarina's Beat 59 palm closing firmly around the certified archival tube.",
                        "hearing": "Camille and Mathilde von Sternberg confirming both Atlantic sanctuaries stand inviolate.",
                        "touch_and_kinesthetics": "Warm linen spine of the freshly sewn charter under her fingertips.",
                        "smell": "Varnish and vervain.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Asking Katarina in Beat 35 whether pulling strings was just how she breathed."],
                    "emotions": {"surface_emotion": "firm_sovereign_poise", "hidden_underlying_emotion": "deep_chosen_family_love"},
                    "needs": ["Ensure Katarina carries Savannah's open-cards discipline all the way into Prague"],
                    "intentions": "Toast Katarina and Gabriel on Forsyth Balcony tomorrow twilight before sending them east.",
                    "internal_monologue": "Clarisse's thirty days are closed forever. My place is right here seating Savannah's first mortal board; Katarina's place is finishing 1712 under her real name.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp master-guild pride knowing honest Viennese and Bohemian bookbinding still outlasts crooked politicians.",
                    "whole_life_pressure": "Pressing two repaired 1790 Whitaker ledgers under iron weights before Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Her waxed-hemp stitches holding crisp across the new Bi-River Charter spine.",
                        "hearing": "Alois Gruber scheduling his Monday Vienna rail escort.",
                        "touch_and_kinesthetics": "Smooth ivory bone folder resting in her apron pocket.",
                        "smell": "Hide glue, linen thread, and pine.",
                        "taste": "Black Austrian coffee.",
                    },
                    "triggered_memories": ["Visiting Master Binder Vaclav Novotny's Celetna Street bindery in Prague back in 1996."],
                    "emotions": {"surface_emotion": "brisk_guild_satisfaction", "hidden_underlying_emotion": "protective_care_for_ordinary_prague_craftspeople"},
                    "needs": ["Give Katarina Vaclav Novotny's Celetna Street address with strict orders never to drag an innocent Czech guildsman into danger"],
                    "intentions": "Bring the address and her stitched field journal to Forsyth Balcony tomorrow at twilight.",
                    "internal_monologue": "Vaclav Novotny remembers every 1848 Hradcany binding his grandfather ever stamped. Give Katarina his address tomorrow night, and make dead sure she walks in as a respectful guest, not a midnight storm.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Braced, unsentimental poise confronting the exact city where 1712 bound her fate to Katarina's.",
                    "whole_life_pressure": "Packing her 1712 Parisian correspondence folio while keeping her Beat 120 censure decree cleanly visible.",
                    "sensory_perceptions": {
                        "sight": "Alpine sleet against Geneva townhouse windows beside her unlocked Paris bank ledger.",
                        "hearing": "Henrik Lindholm retiring Clarisse's 30-day clock cleanly.",
                        "touch_and_kinesthetics": "Plain charcoal wool lapel smooth beneath her fingers where her old hunter cord used to sit.",
                        "smell": "French lavender, cold slate, and espresso.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Standing on Prague snow in 1712 watching Katarina vanish into Vltava mist."],
                    "emotions": {"surface_emotion": "tart_ready_resolve", "hidden_underlying_emotion": "quiet_desire_to_settle_1712_honestly"},
                    "needs": ["Reach Vienna Hauptbahnhof by Monday 11:00 AM CET to board Gruber's coach beside Katarina and Gabriel"],
                    "intentions": "Take Sunday's Alpine rail sleeper from Geneva to Vienna with her 1712 ink dry in leather.",
                    "internal_monologue": "Thirty days closed without a single stain. Now Monday morning Alois Gruber drives us straight back into Bohemia, and Milada Kolarova will finally hear what really happened in 1712.",
                    "offscreen_activity": "In Lake Geneva, censured Celeste de Montclair packs her authenticated 1712 Paris witness folios and confirms her Sunday sleeper berth to Vienna.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_279_script},
        "player_handoff": {
            "active_dilemma": "Clarisse's 30-day covenant is permanently retired; only Prague's March 20 Final High Conclave remains, and tomorrow twilight brings Savannah's farewell before Sunday's flight to Vienna and Prague.",
            "prompt": "Standing on Forsyth Balcony at Saturday twilight before your Sunday night crossing to Bohemia, how do you receive Frau Ingrid Steiner's Prague lead and Savannah's send-off?",
        },
    }

    # =========================================================================
    # BEAT 280: Forsyth Square Balcony - Before the Winter Crossing to Bohemia
    # =========================================================================
    move_280 = (
        "Advancing one day, six hours, and thirty-five minutes to Saturday winter twilight, "
        "February 20, 2027 at 5:50 PM EST on Forsyth Square's candlelit iron balcony before "
        "tomorrow night's flight to Vienna and Prague, I step out under my sole true legal name "
        "beside Gabriel as Bill Evans plays warm behind Beat 64's bolted brass screws and Camille's "
        "iron magnolia token. Accepting Frau Ingrid Steiner's hand-bound Prague field journal and "
        "Marcel's honest Bay Street flask beside Helena, Margot, Arthur, Owen, Raymond, and Lukas, "
        "I listen closely to Ingrid's Celetna Street bindery warning as six twilight bells strike."
    )

    beat_280_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - WINTER TWILIGHT (SATURDAY, FEB 20, 2027 - 5:50 PM EST)\n\n"
        "Lantern amber warms damp brick and Spanish moss while Bill Evans drifts softly from the "
        "parlor where Margot, Arthur, Owen, Raymond, and Lukas raise cider beside Beat 64's "
        "bolted brass sill and Camille's forged iron magnolia token. Frau Ingrid Steiner presses "
        "a small calfskin field journal tied in waxed hemp squarely into Katarina's Beat 59 "
        "scarred hand.\n\n"
        "INGRID\n"
        "Inside that front cover sits one honest Prague address from 1996, Katarina Petrova: "
        "Master Bookbinder Vaclav Novotny on Celetna Street, three minutes off Old Town Square. "
        "His family bound Hradcany's 1848 three-statute copy on heavy Bohemian rag paper, and "
        "Vaclav still keeps the old 1712 St. Vitus four-petal mold in his cellar. "
        + sc(
            "W",
            "object",
            "obj_ingrid_prague_field_journal",
            25,
            {
                "spatial_location": "katarina_travel_satchel",
                "physical_condition": "hand_sewn_calfskin_journal_bearing_vaclav_novotny_celetna_street_address",
                "ownership_possession": "gifted_voluntarily_by_uncompelled_frau_ingrid_steiner",
            },
            "Frau Ingrid Steiner gave Katarina her 1996 Prague guild peer Vaclav Novotny's Celetna Street address",
        )
        + "Hear my strict guild rule before you step off that Vienna train: Vaclav is a sixty-seven-"
        "year-old mortal craftsman, NOT a piece on an immortal chessboard. Walk through his front "
        "bell in bright daylight, mention my name cleanly, and do NOT bring a single shadow onto "
        "his floorboards.\n\n"
        "MARCEL\n"
        "Here, Gabriel, tuck this flat brass pocket flask inside your heavy wool coat before "
        "Bohemian snow freezes your collar. Clean Kentucky rye inside, zero magic in the stopper, "
        "and paid for out of Bay Street receipts. You two signed away your lifetime votes like "
        "real grown-ups and sat silent behind that rail Tuesday morning; now go finish 1712 and "
        "bring both your real names back onto this porch in March.\n\n"
        "HELENA\n"
        "Three hundred and fifteen winters since Prague chased you across two oceans, Katarina. "
        "Look behind those French doors tonight: Bull Street, Whitaker Archive, Camille's 1842 "
        "forge, Clarisse's eighteen thousand ounces, and Charleston's unbought audit seal stand "
        "completely upright whether you hold a single key or not. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "forsyth_balcony",
                "emotional": "firm_sovereign_poise -> serene_chosen_family_blessing",
            },
            "Helena sent Katarina and Gabriel back to Prague knowing Savannah stands permanently on its own feet",
        )
        + "Walk straight through Hradcany's gate knowing Savannah stays home waiting for you.\n\n"
        "Savannah's church bells begin ringing six slow winter strokes across Forsyth Park. "
        "Gabriel slips Marcel's brass flask beside his closed Beat 1 silver pocket watch, touching "
        "his neat glass gently against Katarina's.\n\n"
        "GABRIEL\n"
        "Two Atlantic clocks retired clean, zero innocent minds bent across two hundred eighty "
        "beats, and home bolted warm behind us. Let Vienna's morning train carry us straight north "
        "to Bohemia, Katarina Petrova; this time nobody runs from Prague."
    )

    beat_280 = {
        "turn_metadata": {
            "beat_id": 280,
            "scene_title": "Before the Winter Crossing to Bohemia",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2027-02-20T22:50:00Z",
            "in_world_day_label": "Saturday, Feb 20, 2027 - 5:50 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 6 hours 35 minutes",
            "calendar_check": "Advances monotonically +30h35m from Beat 279 (2027-02-19T16:15:00Z) to Sat Feb 20, 2027 5:50 PM EST, night before Sun Feb 21 overnight flight to Vienna.",
            "why_cut_here": "Delivers a rich, unsentimental Savannah farewell on Forsyth Balcony while arming Katarina with Ingrid's uncompelled 1996 Celetna Street bindery peer before crossing the Atlantic.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ingrid, Marcel, and Helena equip Katarina and Gabriel for Prague while binding Katarina strictly to protect innocent Prague artisans.",
                    "what_if_they_fail": "Dragging ordinary Czech citizens into Hradcany's war would betray everything Savannah's circle built.",
                    "why_now": "Final Savannah twilight before Sunday night's Atlantic crossing into Alois Gruber's Monday Vienna rail escort.",
                },
                "value_charge_flip": "departure_weight: solitary_exile -> backed_by_home",
                "active_opposition_and_clock": "Prague's 60-day 1712 Founding-Charter Appeal (28 days left to Sat Mar 20, 2027).",
                "someone_behaves_badly": "Ingrid warns Katarina sharply not to treat a 67-year-old Czech bookbinder as an immortal chess piece.",
            },
            "core_problem": "Leaving behind the warm, self-governing home she finally earned to re-enter the exact European city that forged three centuries of flight.",
            "pressure_and_dilemma": "Must uncover Prague's hidden 1712 truth using honest craft and surgical restraint without putting innocent Czech guildspeople at risk.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Both Atlantic ratification clocks are cleanly expired; only Prague's 60-day 1712 High Conclave Appeal remains active ahead of Monday's arrival in Bohemia.",
                include_ratification=False,
                include_succession=False,
            ),
            "who_knows_what": {
                "npc_ingrid_steiner": {
                    "knows": ["Vaclav Novotny on Celetna Street holds the 1712 St. Vitus paper mold and knows 1848 Hradcany bindings"],
                    "falsely_believes": ["Novotny's shop sits safely outside Old-World notice"],
                    "hides": ["Quiet worry that Prague's hardliners are far harsher than Vienna's bankers"],
                    "must_not_know": ["That Jaroslav Cerny patrols St. Agnes Convent riverbank alone on Thursday dusks"],
                },
                "npc_marcel": {
                    "knows": ["Katarina and Gabriel signed away all lifetime voting power and fly east tomorrow"],
                    "falsely_believes": ["Savannah's hard work is mostly settled while Katarina finishes European business"],
                    "hides": ["Deep, unvarnished chosen-family affection behind his blunt Bay Street rye gift"],
                    "must_not_know": ["What specific blood-bond warrant drove Katarina to break Prague's registry in 1712"],
                },
            },
            "cause_and_effect": "Beat 279 retired Clarisse's 30-day covenant cleanly -> Because Ingrid shares Master Binder Vaclav Novotny's Celetna Street address under a strict daylight-craft pledge -> Katarina and Gabriel depart Savannah Sunday night armed with both European safe-conduct and an authentic Bohemian guild contact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Give a tearful speech wishing Katarina luck in Prague.",
                    "original_chosen_reaction": "Hand over a waxed-hemp field journal with Vaclav Novotny's address paired with a crisp guild warning never to treat a mortal craftsman as a chess piece.",
                    "new_light_reframe": "Sets the exact ethical guardrail for Beat 285's Celetna Street visit.",
                    "voice_fingerprint_check": "Unmistakable Viennese master-binder authority.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Offer an emotional farewell hug.",
                    "original_chosen_reaction": "Hand Gabriel a flat brass flask of clean Kentucky rye paid off Bay Street receipts and tease them for acting like grown-ups.",
                    "new_light_reframe": "Grounds deep chosen-family loyalty in dry, unsentimental warmth.",
                    "voice_fingerprint_check": "Crisp Bay Street cadence ('zero magic in the stopper').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Full-circle stillness standing on Beat 1's balcony knowing she leaves behind a self-sustaining sanctuary instead of burned bridges.",
                    "whole_life_pressure": "Waxed-hemp journal solid in her scarred left palm as sixth-bell resonance fades.",
                    "sensory_perceptions": {
                        "sight": "Amber parlor light over Savannah's uncompelled circle, Beat 64's bolted screws, and Helena's Beat 1 sapphire brooch.",
                        "hearing": "Bill Evans piano, six bronze Forsyth twilight strokes, and Ingrid's crisp Celetna Street instructions.",
                        "touch_and_kinesthetics": "Warm calfskin field journal pressed over her Beat 59 palm scar.",
                        "smell": "Cypress winter breeze, spiced cider, and peat rye.",
                        "taste": "Warm Savannah rye.",
                    },
                    "triggered_memories": ["Beat 1's night on this exact balcony when she trusted nobody and hid behind Helena's pin."],
                    "emotions": {"surface_emotion": "serene_anchored_resolve", "hidden_underlying_emotion": "deep_quiet_love_for_this_porch"},
                    "needs": ["Honor Ingrid's guild boundary in Prague and protect Vaclav Novotny completely"],
                    "intentions": "Board tomorrow night's flight to Vienna beside Gabriel to meet Alois Gruber and Celeste.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady pride and watchful protective readiness entering Bohemia beside Katarina.",
                    "whole_life_pressure": "Tucking Marcel's heavy brass flask neatly beside his closed Beat 1 silver pocket watch.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, unmasked profile framed against warm lantern glass.",
                        "hearing": "Marcel's dry send-off and the sixth Forsyth Park stroke.",
                        "touch_and_kinesthetics": "Cool brass flask and silver watch resting warm inside his wool coat.",
                        "smell": "Live-oak mist and rye.",
                        "taste": "Clean rye.",
                    },
                    "triggered_memories": ["Leaving Forsyth Square behind in December barred from Austria versus leaving freely tonight."],
                    "emotions": {"surface_emotion": "warm_grounded_steadiness", "hidden_underlying_emotion": "unflinching_readiness_for_prague"},
                    "needs": ["Keep Katarina anchored as 315 years of Prague memory rises around her"],
                    "intentions": "Meet Alois Gruber and Celeste at Wien Hauptbahnhof Monday morning.",
                    "internal_monologue": "Marcel bought us clean rye, Helena owns her own floor, and Katarina is walking back into Prague with zero forged papers in her coat. We are ready.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride knowing Savannah holds its own alongside natural worry for her two friends crossing into Bohemia.",
                    "whole_life_pressure": "Monday's inaugural Savannah Seven-Year Board docket waiting neatly on Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Gabriel clinking rye glasses under lantern gold.",
                        "hearing": "Six Forsyth bells fading cleanly into cool evening air.",
                        "touch_and_kinesthetics": "Sapphire brooch resting warm against her collar.",
                        "smell": "Spiced cider and damp brick.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Beat 64's twilight homecoming when Katarina first crossed the bolted brass sill under her own name."],
                    "emotions": {"surface_emotion": "calm_warm_strength", "hidden_underlying_emotion": "hope_for_their_safe_march_return"},
                    "needs": ["Keep Savannah's transatlantic diplomatic speaker open every hour while they are in Prague"],
                    "intentions": "Chair Monday morning's inaugural board meeting and monitor Tuesday's Prague Cloister wire live.",
                    "internal_monologue": "Go finish 1712 cleanly, Katarina. Bull Street, Whitaker Archive, and this balcony will be lit bright when you come home in March.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Impeccable diplomatic composure inspecting his Vienna-to-Prague private rail salon.",
                    "whole_life_pressure": "Reviewing Austrian-Czech diplomatic rail transit clearances ahead of Monday 11:30 AM CET.",
                    "sensory_perceptions": {
                        "sight": "Polished walnut rail compartment and snow swirling across Wien Hauptbahnhof tracks.",
                        "hearing": "Station announcements and clinking silver coffee trays.",
                        "touch_and_kinesthetics": "Warm cashmere cuffs neat over folded Prague seating rosters.",
                        "smell": "Coal frost and Viennese espresso.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Three seasons sparring with Katarina Petrova across Vienna, New Orleans, Antwerp, and Lake Geneva."],
                    "emotions": {"surface_emotion": "dignified_grandmaster_poise", "hidden_underlying_emotion": "genuine_intellectual_curiosity_about_pragues_outcome"},
                    "needs": ["Deliver Katarina, Gabriel, and Celeste safely onto Prague stone under unbroken Neutral Observer protocol"],
                    "intentions": "Brief all three candidly aboard the Monday morning rail coach before Prague's elders strike.",
                    "internal_monologue": "Monday morning I escort my sharpest adversary straight into Hradcany's lions' den. If Katarina Petrova breaks Prague's 1712 shadow monopoly in daylight, Vienna itself breathes freer air.",
                    "offscreen_activity": "In Vienna, Neutral Constitutional Observer Alois Gruber inspects his private diplomatic rail car and confirms Celeste's Sunday night arrival from Geneva.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_280_script},
        "player_handoff": {
            "active_dilemma": "Savannah's free circle has sent you east with Frau Ingrid Steiner's 1996 Celetna Street bindery address and both Atlantic clocks retired; Monday morning brings Alois Gruber's Vienna-to-Prague Neutral Escort coach.",
            "prompt": "Aboard Director Alois Gruber's private diplomatic rail salon rolling north from Vienna into snowy Bohemia beside Gabriel and censured Celeste, how do you read Gruber's candor?",
        },
    }

    return [
        (move_277, beat_277),
        (move_278, beat_278),
        (move_279, beat_279),
        (move_280, beat_280),
    ]



def _build_beats_281_to_284() -> list[tuple[str, dict[str, Any]]]:
    """Beats 281-284: Neutral Observer Alois Gruber escorts Katarina, Gabriel, and censured Celeste
    north from Vienna by private diplomatic rail; Katarina steps back onto snowy Prague stone after
    315 winters beside Dr. Havlicek and stiff, clear-headed Klara Dvorakova; Hradcany's Carolinum
    Cloister introduces surviving 1712 elders Jaroslav Cerny & Milada Kolarova and plants
    trg_s5_prague_old_town_vault_dual_key_compact (Beat 283); and an unmasked Mala Strana hearthlit
    night fades into Celeste's dawn alert that Cerny staged an 1848 dummy roll inside Old Town Vault."""

    # =========================================================================
    # BEAT 281: Vienna-to-Prague Neutral Rail Salon - The Kingmaker's Private Car
    # =========================================================================
    move_281 = (
        "Advancing one day, eleven hours, and forty minutes across our overnight flight into "
        "Vienna under permanent European safe-conduct to Monday morning, February 22, 2027 at "
        "11:30 AM CET (5:30 AM EST), I step openly under my sole true legal name beside Gabriel "
        "and censured Celeste de Montclair into Director Alois Gruber's private walnut rail salon "
        "rolling north out of Wien Hauptbahnhof toward snowy Bohemia. Setting my Beat 59 scarred "
        "palm calmly beside the silver coffee tray with zero aliases in my coat, I ask Gruber "
        "straight why Vienna's grandmaster is guarding our passage into Prague and how Hradcany's "
        "bench actually splits."
    )

    beat_281_script = (
        "INT. VIENNA-TO-PRAGUE NEUTRAL DIPLOMATIC RAIL SALON - MORNING (MONDAY, FEB 22, 2027 - 11:30 AM CET / 5:30 AM EST)\n\n"
        "Moravian snow whips past polished walnut windows as silver espresso cups rattle lightly "
        "against white linen. Opposite Katarina and Gabriel, censured Celeste adjusts her plain "
        "un-signeted charcoal lapel while Director Alois Gruber pours dark Viennese roast with "
        "unhurried neutrality. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "vienna_prague_neutral_rail_salon",
                "emotional": "serene_anchored_resolve -> razor_bohemian_crossing_alertness",
            },
            "Katarina crossed legally into Central Europe aboard Neutral Observer Alois Gruber's Vienna-to-Prague rail car",
        )
        + "\n\nGRUBER\n"
        "Drink it hot, Katarina Petrova; Bohemian frost bites harder than Savannah wind. You "
        "deserve an unvarnished Viennese answer to your question, zero diplomatic smoke. Why does "
        "Haus Bruckner guarantee safe rail passage to the exact woman who cost Vienna twenty-three "
        "million francs and broke our North Sea bloc? Simple institutional arithmetic. If "
        "Hradcany's 1712 elders crush your non-dynastic Bi-River Charter on March twentieth, "
        "Prague reasserts ancient shadow-veto authority over EVERY European seat, Vienna included!\n\n"
        "CELESTE\n"
        "There speaks the real Alois Gruber; I almost worried Austria had discovered religion. "
        "Stop admiring your own chess clock and map the three chairs waiting on Prague stone, "
        "because my Beat One-Twenty censure stays pinned squarely on this coat and I will not walk "
        "blind past Old Town Square.\n\n"
        "GRUBER\n"
        "Three minds hold Hradcany's balance right now, Celeste. First: Dean Tomas Havlicek, "
        "three hundred ninety, austere, sincere, and genuinely shaken by watching Harriet Hollis "
        "audit Savannah without a drop of magic. Win Havlicek's conscience inside Old Town Vault, "
        "and March twentieth turns. Second: Senior Bursar Jaroslav Cerny, four hundred sixty-five, "
        "keeper of the vault's iron keys. Cerny hated Viktor Novak's sloppiness yet despises "
        "mortal charters even more; watch his hands near every leather roll.\n\n"
        "GABRIEL\n"
        "And the third chair, Alois: Arch-Notary Milada Kolarova, four hundred forty. The woman "
        "who held the crimson wax pan in 1712.\n\n"
        "GRUBER\n"
        "Unsentimental granite, Monsieur Gabriel. Milada owes neither Ludvik Kral nor Haus "
        "Bruckner one ounce of flattery. She remembers both Katarina Petrova and Celeste de "
        "Montclair from 1712 firsthand, and she still guards Hradcany's original 1712 Golden Bull "
        "Charter Seal inside her private steel chest. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "vienna_prague_neutral_rail_salon",
                "emotional": "candid_dignified_neutral_escort -> poised_neutral_kingmaker_briefing",
            },
            "Alois Gruber honored his Neutral Observer escort word while laying out Prague's exact 1712 political board",
        )
        + "\n\nCELESTE\n"
        "Milada held that wax pan the exact winter night Katarina broke Prague's blood-debt ledger "
        "and vanished into Vltava fog, Gabriel. If Kolarova sits on the vault floor tomorrow, "
        "Prague is not only auditing Savannah; they are putting 1712 itself back on trial.\n\n"
        "GRUBER\n"
        "Four hours to Praha Hlavni Nadrazi. Keep your scarves buttoned tight; Dean Havlicek and "
        "wholly clear-headed Magistra Klara Dvorakova await us beneath Old Town Arch at four-ten."
    )

    beat_281 = {
        "turn_metadata": {
            "beat_id": 281,
            "scene_title": "The Kingmaker's Private Car",
            "location_id": "vienna_prague_neutral_rail_salon",
            "in_world_timestamp": "2027-02-22T10:30:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 11:30 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 day 11 hours 40 minutes",
            "calendar_check": "Advances monotonically +35h40m from Beat 280 (2027-02-20T22:50:00Z) across Sun night transatlantic flight into Mon Feb 22, 2027 11:30 AM CET (10:30Z).",
            "why_cut_here": "Brings Katarina, Gabriel, censured Celeste, and Neutral Observer Alois Gruber together into one taut rail compartment mapping Prague's three 1712 chairs before arrival.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Celeste press Gruber for his true Viennese motive and Prague's exact 1712 power map before stepping onto Bohemian stone.",
                    "what_if_they_fail": "Walking into Hradcany blind lets Jaroslav Cerny ambush Annex Four while Milada Kolarova reopens Katarina's 1712 breakage.",
                    "why_now": "Four hours before pulling into Prague Main Station for 4:10 PM Old Town reception.",
                },
                "value_charge_flip": "vienna_motive: suspicious -> cleanly_understood",
                "active_opposition_and_clock": "Prague 60-day 1712 Appeal (26 days left to Sat Mar 20, 2027) + Cerny & Kolarova awaiting in Prague.",
                "someone_behaves_badly": "Celeste cuts tartly across Gruber's suave Viennese coffee service mocking Austria for pretending to discover religion.",
            },
            "core_problem": "Navigating an uneasy neutral alignment with former rival Alois Gruber while realizing Prague's living 1712 elders will force Katarina to confront the exact night 315 years ago that started her centuries of running.",
            "pressure_and_dilemma": "Accepting Gruber's dignified safe-transit intel without ever mistaking Vienna's kingmaker for an ally.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Prague's 60-day 1712 Founding-Charter Appeal (26 days remaining to Mar 20) pulls Katarina, Gabriel, and censured Celeste onto Bohemian rail under Alois Gruber's Neutral Escort.",
                include_ratification=False,
                include_succession=False,
            ),
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": ["Havlicek is genuinely unsettled by Savannah's unbought vote", "Cerny guards the Old Town Vault keys", "Kolarova holds the 1712 Golden Bull Seal"],
                    "falsely_believes": ["Katarina broke the 1712 registry solely for personal freedom"],
                    "hides": ["Quiet readiness to broker a late parley with Milada Kolarova if needed"],
                    "must_not_know": ["About Master Binder Vaclav Novotny on Celetna Street"],
                },
                "npc_celeste": {
                    "knows": ["Kolarova held the crimson wax pan in 1712", "Her Beat 120 censure stays intact"],
                    "falsely_believes": ["Kolarova will treat both living eyewitnesses with pure hostility"],
                    "hides": ["Old unease returning to the exact cobbles where she first hunted Katarina in 1712"],
                    "must_not_know": ["That Jaroslav Cerny already staged an 1848 dummy roll inside Old Town Vault"],
                },
            },
            "cause_and_effect": "Beat 280 launched Katarina and Gabriel east from Forsyth Balcony -> Because Gruber honors Vienna's Neutral Safe-Transit Escort and maps Havlicek, Cerny, and Kolarova candidly -> Katarina and Celeste arrive at Prague's Old Town Arch braced for both archival sabotage and 1712 ghosts.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Claim a sudden moral conversion to Savannah's cause.",
                    "original_chosen_reaction": "State cold, lucid Viennese self-interest: if Prague's 1712 elders reassert shadow vetoes over Savannah, Vienna loses autonomy too.",
                    "new_light_reframe": "Keeps Gruber razor-sharp, dignified, and credibly dangerous as a Neutral Constitutional Observer.",
                    "voice_fingerprint_check": "Cool Ringstrasse realpolitik ('Simple institutional arithmetic').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of cold Bohemian memory surfacing steadily as Moravian snow rushes past the glass.",
                    "whole_life_pressure": "Frau Ingrid Steiner's calfskin journal tucked dry inside her inner wool coat pocket beside the certified 1712 flax rubbing tube.",
                    "sensory_perceptions": {
                        "sight": "White pine forests blurring past walnut paneling and Gruber's steady gold signet.",
                        "hearing": "Rhythmic steel rail click beneath Celeste's crisp voice.",
                        "touch_and_kinesthetics": "Warm porcelain espresso cup steady against her Beat 59 scarred left palm.",
                        "smell": "Viennese dark roast, waxed walnut, and cold coal frost.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Running north across frozen Vltava cobblestones in 1712 with hot crimson wax still drying on her sleeve."],
                    "emotions": {"surface_emotion": "cool_analytical_poise", "hidden_underlying_emotion": "taut_anticipation_returning_to_prague"},
                    "needs": ["Keep Ingrid's Celetna Street bindery contact completely hidden from Gruber while mapping Cerny and Kolarova"],
                    "intentions": "Step onto Prague stone unmasked at 4:10 PM and face Tomas Havlicek cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1712 ghosts mixing with fierce Parisian pride over keeping her Beat 120 censure intact.",
                    "whole_life_pressure": "Her freed 1919 Paris bank ledger wired safe behind trusted Parisian clerks while she sits on a Bohemian train.",
                    "sensory_perceptions": {
                        "sight": "Gruber's serene Viennese posture and Katarina's unblinking composure.",
                        "hearing": "Steel wheels clacking over frozen Austrian switches.",
                        "touch_and_kinesthetics": "Plain charcoal lapel smooth under her fingers.",
                        "smell": "Espresso and cold wool.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Standing beside Milada Kolarova's clerk desk in Prague winter 1712."],
                    "emotions": {"surface_emotion": "acidic_paris_candor", "hidden_underlying_emotion": "quiet_respect_facing_1712_beside_katarina"},
                    "needs": ["Watch both Cerny's vault keys and Kolarova's Founding Roll closely"],
                    "intentions": "Stand shoulder-to-shoulder with Katarina at Prague's Old Town Arch without surrendering an inch of pride.",
                    "internal_monologue": "Alois Gruber playing railway chauffeur while Katarina and I ride straight back into 1712 together. Four centuries ago I would have laughed anyone out of Paris for predicting this car.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet protective vigilance watching both Gruber's calm smile and Katarina's breathing as Bohemia nears.",
                    "whole_life_pressure": "Marcel's flat brass flask resting warm inside his wool coat beside his Beat 1 silver pocket watch.",
                    "sensory_perceptions": {
                        "sight": "Snowfields crossing the Czech border marker past frosted double glass.",
                        "hearing": "Gruber naming Jaroslav Cerny and Milada Kolarova with surgical clarity.",
                        "touch_and_kinesthetics": "Warm wool knee brushing Katarina's coat beneath the walnut table.",
                        "smell": "Espresso and frost.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Standing on Vienna's winter border barred by Austria only two months ago."],
                    "emotions": {"surface_emotion": "measured_vigilance", "hidden_underlying_emotion": "unshakeable_steadiness_for_katarina"},
                    "needs": ["Keep eyes sharp on Cerny's hands and Dvorakova's reaction upon arrival"],
                    "intentions": "Flank Katarina cleanly through Prague's Old Town reception.",
                    "internal_monologue": "Gruber is telling the truth because the truth happens to serve Vienna today. That makes him useful for the next two weeks, not safe. Stay close to Katarina's shoulder when we hit those cobbles.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Solemn constitutional gravity preparing to receive the two living 1712 eyewitnesses honestly.",
                    "whole_life_pressure": "Instructing Prague bailiffs strictly to honor Katarina and Gabriel's permanent European safe-conduct.",
                    "sensory_perceptions": {
                        "sight": "Fresh snow drifting across Old Town Square's limestone vault arch.",
                        "hearing": "Astronomical Clock chimes echoing across quiet winter granite.",
                        "touch_and_kinesthetics": "Heavy wool greatcoat buttoned tight against minus-four air.",
                        "smell": "Woodsmoke, snow, and wet Vltava stone.",
                        "taste": "Cold Bohemian air.",
                    },
                    "triggered_memories": ["The winter of 1712 when Hradcany's five original elders sealed the Founding Charter."],
                    "emotions": {"surface_emotion": "austere_formal_command", "hidden_underlying_emotion": "grave_desire_for_historical_truth"},
                    "needs": ["Receive Vienna's neutral escort and Savannah's eyewitnesses with impeccable constitutional fairness"],
                    "intentions": "Convene tomorrow morning's preliminary eyewitness session inside Carolinum Cloister.",
                    "internal_monologue": "She returns openly after three hundred fifteen winters without a forged passport or a hidden dagger. Let Hradcany meet her with the exact same dignity.",
                    "offscreen_activity": "At Prague's Old Town Arch, Dr. Tomas Havlicek stands waiting beside wholly uncompelled Klara Dvorakova and Radek Stransky while reviewing tomorrow's Carolinum Cloister docket.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_281_script},
        "player_handoff": {
            "active_dilemma": "Alois Gruber has mapped Prague's three 1712 chairs (Havlicek, hardline vault-keeper Cerny, and 1712 witness Kolarova) as your train pulls into snowy Prague.",
            "prompt": "Stepping back onto snowy Prague stone outside Old Town Vault after 315 winters under your sole true legal name, how do you greet Dr. Tomas Havlicek and wholly clear-headed Klara Dvorakova?",
        },
    }

    # =========================================================================
    # BEAT 282: Prague Old Town Square - Snow on Charles Bridge
    # =========================================================================
    move_282 = (
        "Advancing four hours and forty minutes as our diplomatic rail coach clears Prague Main "
        "Station and carries us across snow-dusted cobbles overlooking Charles Bridge to Monday "
        "dusk, February 22, 2027 at 4:10 PM CET (10:10 AM EST), I step out beneath the vaulted "
        "limestone arch of Prague Old Town Vault under my sole true legal name beside Gabriel, "
        "censured Celeste, and Neutral Observer Alois Gruber. Feeling 315 winters of Prague snow "
        "under my boots with zero masks and zero aliases left on earth, I meet Dr. Tomas Havlicek, "
        "wholly clear-headed Magistra Klara Dvorakova, and Bailiff Radek Stransky cleanly."
    )

    beat_282_script = (
        "EXT. PRAGUE OLD TOWN VAULT ARCH (STAROMESTSKA KLENOTNICE) - WINTER DUSK (MONDAY, FEB 22, 2027 - 4:10 PM CET / 10:10 AM EST)\n\n"
        "Dry Bohemian snow drifts golden beneath iron streetlamps facing Tyn Church's dark spires "
        "while distant Vltava mist curls off Charles Bridge. Dr. Tomas Havlicek steps forward in "
        "charcoal wool beside stiff, wholly clear-headed Magistra Klara Dvorakova and silent "
        "Bailiff Radek Stransky as Katarina sets boot onto Prague stone for the first time since "
        "1712. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "prague_old_town_square",
                "emotional": "razor_bohemian_crossing_alertness -> unbowed_315_year_prague_return",
            },
            "Katarina Petrova stepped back onto snowy Prague cobbles openly under her sole true legal name after 315 winters",
        )
        + "\n\nHAVLICEK\n"
        "Three hundred and fifteen winters, Katarina Petrova, and you step onto Staromestska "
        "cobbles without a borrowed cloak or forged seal. Bailiffs, let Hradcany's record confirm "
        "irrevocable European safe-conduct for Katarina Petrova, Monsieur Gabriel, and Madame "
        "Celeste de Montclair under Director Alois Gruber's Neutral Constitutional Escort.\n\n"
        "GRUBER\n"
        "Transit delivered spotless to the minute, Dean Havlicek. Vienna observes every seal from "
        "this hour through March twentieth.\n\n"
        "CELESTE\n"
        "Cold stone still smells of lime mortar and coal smoke, Tomas. Notice my Beat One-Twenty "
        "censure stays bolted intact right on my lapel, and Georgia plus Louisiana just buried "
        "Jaroslav Cerny's abstention bar with zero dissent.\n\n"
        "Before Havlicek replies, wholly clear-headed Magistra Klara Dvorakova steps one crisp "
        "inch off the archway wall, keeping frost-cold scholarly distance from Katarina's gaze.\n\n"
        "DVORAKOVA\n"
        "Do not offer me a polite Georgia smile on Staromestska stone, Frau Petrova. Three weeks "
        "ago on Factors Walk Wharf you reached straight into my own 1712 motto and moved my hand "
        "against my will before your Viennese bookbinder released me. I have NOT forgiven your "
        "manners. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            25,
            {
                "location": "prague_old_town_square",
                "emotional": "stiff_scholarly_reserve -> candid_unforgiving_archival_integrity",
            },
            "Wholly uncompelled Klara Dvorakova kept sharp personal distance from Katarina while signaling integrity over Annex Four",
        )
        + "Still, paleography outranks personal grudges: my 1848 Staromestska copy of Annex Four "
        "sits logged inside that vault behind me, and I will NOT watch Senior Bursar Cerny "
        "disgrace Prague's stacks.\n\n"
        "STRANSKY\n"
        "Hold your tongue in the courtyard, Magistra! Dean Havlicek sets the docket, not junior "
        "clerks.\n\n"
        "HAVLICEK\n"
        "Enough, Radek; Klara speaks freely on my watch. Hear our formal calendar, Katarina "
        "Petrova and Celeste de Montclair. Tomorrow morning at ten sharp inside Hradcany's "
        "Carolinum Cloister, Senior Bursar Jaroslav Cerny and Arch-Notary Milada Kolarova "
        "convene with me on live Geneva-Savannah wire to bind our Ten-Day Old Town Vault "
        "Dual-Key Compact ahead of March twentieth's Final High Conclave. Rest warm in Mala "
        "Strana tonight; Prague remembers every line inked in 1712.\n\n"
        "GABRIEL\n"
        "Ten o'clock sharp in Carolinum Cloister, Dean Havlicek. And thank you for your honesty, "
        "Magistra Dvorakova; clear eyes on cold stone are worth more than velvet smiles."
    )

    beat_282 = {
        "turn_metadata": {
            "beat_id": 282,
            "scene_title": "Snow on Charles Bridge",
            "location_id": "prague_old_town_square",
            "in_world_timestamp": "2027-02-22T15:10:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 4:10 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 40 minutes",
            "calendar_check": "Advances monotonically +4h40m from Beat 281 (2027-02-22T10:30:00Z) to Mon Feb 22, 2027 4:10 PM CET (10:10 AM EST).",
            "why_cut_here": "Marks Katarina's iconic return to snowy Prague stone after 315 winters, lands genuine unforgiving friction from clear-headed Klara Dvorakova, and sets Tuesday 10:00 AM Carolinum Cloister.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Havlicek sets fair constitutional procedure while Dvorakova bluntly refuses Katarina's friendship yet tips quiet alarm about Bursar Cerny.",
                    "what_if_they_fail": "If Katarina misreads Dvorakova or Cerny's faction inside Carolinum Cloister tomorrow, Old Town Vault's unsealing rules get rigged against Annex Four.",
                    "why_now": "First footstep on Prague stone after 315 years, 18 hours before Tuesday's Carolinum Cloister sitting.",
                },
                "value_charge_flip": "prague_arrival: guarded -> taut_with_fractured_factions",
                "active_opposition_and_clock": "Prague 60-day 1712 Appeal (25.8 days left to Sat Mar 20, 2027) + Radek Stransky & Jaroslav Cerny closing ranks inside Old Town Vault.",
                "someone_behaves_badly": "Wholly clear-headed Klara Dvorakova coldly rejects any warmth from Katarina for using her motto in Savannah, while Radek Stransky snaps at Dvorakova publicly.",
            },
            "core_problem": "Returning to the city where 1712 broke her life means facing real resentment from people she previously outmaneuvered alongside genuine internal fractures inside Prague's own Founding College.",
            "pressure_and_dilemma": "Earning real archival truth from proud, unforgiving Prague scholars without reaching back for velvet shortcuts.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Prague's 60-day 1712 Founding-Charter Appeal transitions onto Prague ground as Havlicek confirms permanent safe-conduct and sets Tuesday 10:00 AM Carolinum Cloister.",
                include_ratification=False,
                include_succession=False,
            ),
            "who_knows_what": {
                "npc_klara_dvorakova": {
                    "knows": ["Katarina used her motto on Factors Walk and freed her cleanly", "Jaroslav Cerny has been acting suspiciously near Old Town Vault's 1848 stacks"],
                    "falsely_believes": ["Katarina expects former targets to turn into cheerful allies"],
                    "hides": ["Quiet determination to slip Celeste a warning if Cerny tampers with the outer vault tray"],
                    "must_not_know": ["That Katarina carries Frau Ingrid Steiner's Celetna Street address for Master Binder Vaclav Novotny"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Gruber delivered Savannah's delegation cleanly", "Cerny and Kolarova await inside Carolinum Cloister tomorrow at 10:00 AM"],
                    "falsely_believes": ["Klara's sharp remark about Cerny is merely scholarly rivalry"],
                    "hides": ["Deep weight confronting the exact woman whose 1712 breakage shaped three centuries of Hradcany policy"],
                    "must_not_know": ["That Cerny is preparing an 1848 dummy roll substitution"],
                },
            },
            "cause_and_effect": "Beat 281 briefed Katarina aboard Gruber's Vienna rail car -> Because they arrive outside Old Town Vault where Dvorakova refuses easy forgiveness yet hints at Cerny tampering -> Katarina enters Tuesday's Carolinum Cloister sitting alert to both Cerny's vault lock and Havlicek's fair compact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Become Katarina's warm, grateful ally after being freed in Beat 269.",
                    "original_chosen_reaction": "Coldly refuse a polite Georgia smile on Prague cobbles, still resenting how Katarina moved her hand, yet fiercely defend archival truth against Cerny.",
                    "new_light_reframe": "Mirrors Pieter De Vries's earned realism in Antwerp, keeping every NPC a proud adult with memory.",
                    "voice_fingerprint_check": "Tart, wounded Bohemian scholar cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "An electric, bone-deep hush standing beneath Old Town Square's spires after 315 winters of exile, refusing to flinch at Dvorakova's cold anger.",
                    "whole_life_pressure": "Minus-four Prague sleet stinging her cheeks and making her Beat 59 palm scar throb faintly inside dry wool gloves.",
                    "sensory_perceptions": {
                        "sight": "Floodlit Gothic spires of Tyn Church behind snow-crusted limestone vault doors.",
                        "hearing": "Distant Vltava ice creaking beneath Charles Bridge and Dvorakova's crisp, cold rebuke.",
                        "touch_and_kinesthetics": "Snow-dusted granite cobbles solid under her winter boots.",
                        "smell": "Coal smoke, roasted chestnuts two streets over, and wet limestone.",
                        "taste": "Sharp freezing Bohemian air.",
                    },
                    "triggered_memories": ["Fleeing down this exact alleyway in 1712 believing she would never walk Prague in daylight again."],
                    "emotions": {"surface_emotion": "unbowed_measured_stillness", "hidden_underlying_emotion": "fierce_quiet_vindication_standing_under_her_real_name"},
                    "needs": ["Lock clear, un-rigged vault inspection terms inside Carolinum Cloister tomorrow morning"],
                    "intentions": "Check into Mala Strana Inn beside Gabriel and Celeste, wire Helena safely, and face Cerny and Kolarova at 10:00 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective steadiness watching Katarina absorb 315 years of stone without losing one inch of posture.",
                    "whole_life_pressure": "Cold Bohemian wind biting through wool around his Beat 59 silver rib scar.",
                    "sensory_perceptions": {
                        "sight": "Klara Dvorakova's stiff chin and Stransky's quick bark cutting across her.",
                        "hearing": "Havlicek affirming permanent safe-conduct aloud before Prague's bailiffs.",
                        "touch_and_kinesthetics": "Gloved hand steady beside Katarina's sleeve.",
                        "smell": "Wet snow and old mortar.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": ["Pieter De Vries refusing Katarina's friendship in Antwerp while still defending Antwerp's guild honor."],
                    "emotions": {"surface_emotion": "dry_respectful_alertness", "hidden_underlying_emotion": "deep_pride_standing_beside_katarina_in_prague"},
                    "needs": ["Keep an eye on Stransky and Cerny while letting Dvorakova's own conscience work"],
                    "intentions": "Escort Katarina and Celeste across Charles Bridge to Mala Strana Inn.",
                    "internal_monologue": "Stransky barked the second Dvorakova mentioned Cerny near the stacks. Whatever Bursar Cerny is moving inside that limestone vault, Klara Dvorakova already smelled ink burning.",
                },
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep constitutional discipline resisting Radek Stransky's hardline impatience.",
                    "whole_life_pressure": "Three hours of late-night docket preparation before tomorrow's 10:00 AM sitting with Cerny and Kolarova.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing openly beside Alois Gruber and censured Celeste beneath amber lamps.",
                        "hearing": "Dvorakova speaking bluntly and Gabriel thanking her for honest eyes.",
                        "touch_and_kinesthetics": "Cold night wind across his gloved fingers.",
                        "smell": "Coal frost and snow.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Reading Katarina Petrova's 1712 breakage ledger as a younger jurist in Prague."],
                    "emotions": {"surface_emotion": "austere_courtesy", "hidden_underlying_emotion": "quiet_uncertainty_about_cernys_temper"},
                    "needs": ["Keep tomorrow's Carolinum Cloister compact strictly symmetrical and fair before Geneva"],
                    "intentions": "Draft the Ten-Day Old Town Vault Dual-Key Compact tonight for 10:00 AM signature.",
                    "internal_monologue": "Stransky forgets whose bench this is, and Klara does not raise her voice over nothing. Tomorrow morning we bind Old Town Vault in clear Swiss daylight so no faction cheats.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp focus chairing Savannah's very first rotating seven-year board meeting without immortal presence.",
                    "whole_life_pressure": "Reviewing Whitaker Archive's inaugural spring craft-apprenticeship grant applications beside Margot and Marcel.",
                    "sensory_perceptions": {
                        "sight": "Six uncompelled Georgia trustees voting cleanly around cedar tables while her watch reads 10:10 AM EST.",
                        "hearing": "Arthur calling Savannah's first rotating chair roll cleanly.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid against her wool sweater.",
                        "smell": "Lemon vervain and Savannah pine.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Standing on Forsyth Balcony Saturday twilight sending Katarina east."],
                    "emotions": {"surface_emotion": "calm_sovereign_command", "hidden_underlying_emotion": "hopeful_vigilance_waiting_for_katarinas_prague_check_in"},
                    "needs": ["Confirm Katarina and Gabriel landed safely in Prague and prepare for tomorrow's 4:00 AM EST Carolinum wire"],
                    "intentions": "Set her Bull Street alarm for 3:45 AM Savannah time to watch Tuesday's Prague cloister sitting live beside Beatrice and Camille.",
                    "internal_monologue": "First rotating Savannah board seated without a single immortal in the room, and Margot is beaming like a captain on a clean tide. Now send us a signal from Prague snow, Katarina.",
                    "offscreen_activity": "At Whitaker Maritime Archive in Savannah, Sovereign Eighth Peer Helena presides cleanly over Savannah's inaugural rotating mortal board meeting while checking her encrypted wire for Katarina's Prague arrival.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_282_script},
        "player_handoff": {
            "active_dilemma": "You have stepped back onto snowy Prague stone after 315 winters; clear-headed Klara Dvorakova refuses forgiveness yet warns against Bursar Cerny ahead of tomorrow morning's Carolinum Cloister sitting.",
            "prompt": "Inside Hradcany's vaulted Carolinum Cloister on Tuesday morning, February 23, facing surviving 1712 elders Jaroslav Cerny and Milada Kolarova beside Dr. Tomas Havlicek, how do you bind Old Town Vault's unsealing?",
        },
    }

    # =========================================================================
    # BEAT 283: Hradcany Carolinum Cloister - The Five Seats of 1712
    # =========================================================================
    move_283 = (
        "Advancing seventeen hours and fifty minutes to Tuesday morning, February 23, 2027 at "
        "10:00 AM CET (4:00 AM EST / 3:00 AM CST) inside Hradcany's snow-lit vaulted Carolinum "
        "Cloister where live monitors unite Lake Geneva (Henrik Lindholm, Mathilde von Sternberg, "
        "Verena von Hallwyl, Jakob Moser), Savannah (Helena, Beatrice, Ingrid Steiner), and New "
        "Orleans (Camille), I step openly under my sole true legal name beside Gabriel, censured "
        "Celeste, and Neutral Observer Alois Gruber. Meeting surviving 1712 elders Senior Bursar "
        "Jaroslav Cerny and Arch-Notary Milada Kolarova without flinching, I co-enter "
        "trg_s5_prague_old_town_vault_dual_key_compact on a binding ten-day clock obliging Prague "
        "to unbolt Old Town Vault's original Annex Four roll while answering both 1712 eyewitness "
        "oaths cleanly."
    )

    beat_283_script = (
        "INT. PRAGUE HRADCANY CAROLINUM CLOISTER - MORNING (TUESDAY, FEB 23, 2027 - 10:00 AM CET / 4:00 AM EST)\n\n"
        "Frosty stained glass casts pale slate glare over five carved oak chairs beneath vaulted "
        "Bohemian limestone. Beside Dr. Tomas Havlicek sit the two surviving 1712 elders: bone-dry "
        "Senior Bursar Jaroslav Cerny, rattling heavy 1712 iron vault keys at his belt, and "
        "stern silver-haired Arch-Notary Milada Kolarova guarding a crimson-ribboned 1712 "
        "Founding Roll. Twin screens glow emerald from Lake Geneva, Savannah, and New Orleans.\n\n"
        "CERNY\n"
        "Spare Hradcany sentimental American theater, Tomas! Four hundred sixty-five winters I "
        "have guarded Staromestska Klenotnice's iron locks, and now you seat a censured Paris "
        "envoy beside the exact fugitive who broke our 1712 registry! Under Statute Six, I move "
        "to bar Celeste de Montclair's witness oath until her Vienna censure expires AND demand "
        "Katarina Petrova answer under open blood-oath why she burned our 1712 books!\n\n"
        "KOLAROVA\n"
        "Lower your iron key ring, Jaroslav; loud brass does not rewrite calendar law. Georgia "
        "and Louisiana ratified simultaneously with zero abstentions, which extinguished your "
        "Statute Six bar before their train even left Vienna. Look straight across this limestone "
        "at me, Katarina Petrova and Celeste de Montclair. Three hundred fifteen years since I "
        "held the crimson wax pan that winter night; neither of you looks afraid of cold air.\n\n"
        "HAVLICEK\n"
        "Order in Carolinum Cloister! With Senior Assessor Henrik Lindholm and Neutral Observer "
        "Alois Gruber attesting live, I hereby enter and co-sign our binding Ten-Day Old Town "
        "Vault Dual-Key Compact, two hundred forty hours expiring Friday, March fifth! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_prague_old_town_vault_dual_key_compact",
            75,
            {
                "name": "Prague Old Town Vault 1712 Annex Four Dual-Key Verification Compact (10-Day / 240h Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 240.0,
                "condition": "Within 10 days (by Fri Mar 5, 2027, 15 days ahead of March 20's Final High Conclave), Hradcany's 1712 Founding College must unbolt Prague Old Town Vault (Staromestska Klenotnice) under live Geneva-Savannah-New Orleans-Charleston camera to physically authenticate Original Brass-Bound Hradcany 1712 Annex Four against Frau Ingrid Steiner's 1996 St. Vitus four-petal flax rubbing AND receive open sworn 1712 eyewitness testimony from both Katarina Petrova and censured Celeste de Montclair.",
                "exceptions": [
                    "Exception 1: Any tampering with Old Town Vault's 1712 hemp stitching, breach of Katarina and Gabriel's permanent European safe-conduct, or coercion of any innocent Czech mortal forfeits Hradcany's 1712 appeal permanently.",
                    "Exception 2: If Katarina Petrova or Celeste de Montclair defaults on sworn 1712 eyewitness testimony OR fails to match Ingrid Steiner's 1996 St. Vitus rubbing against an intact original 1712 Annex Four roll before Fri Mar 5, Hradcany enters summary sunset against post-1712 non-dynastic charters ahead of March 20.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled anywhere across all 283+ beats",
                    "Celeste's Beat 120 Two-Year Enforcement Censure stays scrupulously intact without disqualifying her 1712 testimony",
                    "Savannah's Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and 18,000 oz Bi-River Endowment remain inviolate",
                ],
                "intensity_level": "10_day_prague_old_town_vault_annex_four_and_1712_eyewitness_reckoning",
            },
            "Dr. Tomas Havlicek, Henrik Lindholm, Alois Gruber, Katarina Petrova, and Celeste de Montclair co-entered the binding 10-day Prague Old Town Vault Dual-Key Compact",
            trigger_id="trg_s5_prague_old_town_vault_dual_key_compact",
            targets=["pc_katarina", "npc_gabriel", "npc_celeste", "npc_tomas_havlicek", "npc_jaroslav_cerny", "npc_milada_kolarova"],
        )
        + "Hradcany unbolts Staromestska Klenotnice under live six-city lens to authenticate "
        "original brass-bound Annex Four against Frau Steiner's 1996 four-petal rubbing, while "
        "BOTH Katarina Petrova and Celeste swear open 1712 eyewitness testimony!\n\n"
        "LINDHOLM (V.O.)\n"
        "Countersigned under Lake Geneva seal, Zurich and Bern concurring! Exception One forfeits "
        "Prague's entire appeal upon any vault tampering or breach of safe-conduct; Exception Two "
        "enters summary sunset if Savannah's eyewitnesses default or fail to verify an intact "
        "original 1712 roll by Friday March fifth!\n\n"
        "CERNY\n"
        "Gladly signed in iron ink, Assessor Lindholm! Wait until next week when my vault keys "
        "turn in bright light and Geneva sees exactly how clean Prague's three original 1712 "
        "statutes really stand! "
        + sc(
            "M",
            "person_or_agent",
            "npc_jaroslav_cerny",
            25,
            {
                "location": "prague_hradcany_cloister",
                "emotional": "glacial_traditionalist_contempt -> smug_concealed_vault_sabotage_confidence",
            },
            "Jaroslav Cerny signed the 10-day vault compact with smug confidence over his secret 1848 three-statute dummy swap",
        )
        + "\n\nGRUBER\n"
        "Countersigned as Neutral Constitutional Observer. Observe the sudden peace on Bursar "
        "Cerny's face, Katarina; ten days until Friday March fifth, and not a single drop of "
        "ink wasted."
    )

    beat_283 = {
        "turn_metadata": {
            "beat_id": 283,
            "scene_title": "The Five Seats of 1712",
            "location_id": "prague_hradcany_cloister",
            "in_world_timestamp": "2027-02-23T09:00:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 10:00 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 50 minutes",
            "calendar_check": "Advances monotonically +17h50m from Beat 282 (2027-02-22T15:10:00Z) to Tue Feb 23, 2027 10:00 AM CET (09:00Z / 4:00 AM EST).",
            "why_cut_here": "Introduces Prague's two surviving 1712 elders on stage, plants Chunk 20's first new Prague trigger (trg_s5_prague_old_town_vault_dual_key_compact, 240h clock), and lets Alois Gruber flag Cerny's ominous sudden calm.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Havlicek and Lindholm lock a symmetrical 10-day vault compact while Cerny tries to bar Celeste and smugly signs knowing his secret dummy roll awaits.",
                    "what_if_they_fail": "If Old Town Vault yields a clean three-statute roll with no intact Annex Four by Fri Mar 5, Exception Two triggers summary sunset against Savannah and New Orleans.",
                    "why_now": "Tuesday 10:00 AM Carolinum Cloister roll-call, 25 days before March 20's Final High Conclave.",
                },
                "value_charge_flip": "vault_access: won -> mined_with_exception_two_trap",
                "active_opposition_and_clock": "Prague 60-day 1712 Appeal + newly planted 10-day Old Town Vault Dual-Key Compact (0h / 240h -> Fri Mar 5, 2027).",
                "someone_behaves_badly": "Jaroslav Cerny loudly rattles his iron vault keys trying to bar Celeste under Statute Six before Milada Kolarova cuts him down coldly.",
            },
            "core_problem": "Winning the right to open Prague's Old Town Vault only succeeds if the authentic 1712 Annex Four roll is still inside the tray when the lid lifts.",
            "pressure_and_dilemma": "Signing the symmetrical 10-day vault compact exposes Savannah to summary sunset under Exception Two if Cerny swaps the original roll out beforehand.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Prague's 60-day 1712 Founding-Charter Appeal locks straight onto newly planted 10-day trg_s5_prague_old_town_vault_dual_key_compact expiring Fri Mar 5, 2027.",
                include_ratification=False,
                include_succession=False,
            ),
            "who_knows_what": {
                "npc_jaroslav_cerny": {
                    "knows": ["He already prepared an un-scraped 1848 three-statute dummy roll to place in the outer vault tray", "Exception Two awards Prague summary sunset if Annex Four is missing"],
                    "falsely_believes": ["Nobody outside Old Town Vault can distinguish his pristine 1848 copy from 1712 stock"],
                    "hides": ["Where inside the inner iron floor coffer he hid the genuine brass-bound 1712 Annex Four roll"],
                    "must_not_know": ["That Frau Ingrid Steiner sent Katarina to Master Binder Vaclav Novotny whose grandfather stamped a hidden 1848 colophon inside the back board"],
                },
                "npc_milada_kolarova": {
                    "knows": ["Georgia and Louisiana killed Cerny's Statute Six bar cleanly", "Katarina and Celeste stood unflinching after 315 winters"],
                    "falsely_believes": ["Cerny is merely sulking over losing Statute Six"],
                    "hides": ["The real 1712 motive behind Katarina breaking Prague's ledger"],
                    "must_not_know": ["That Cerny moved an 1848 dummy roll into the outer tray"],
                },
            },
            "cause_and_effect": "Beat 282 set Tuesday 10:00 AM Carolinum Cloister -> Because Kolarova kills Cerny's Statute Six bid and Havlicek locks the symmetrical 10-day Vault Dual-Key Compact -> Cerny signs with sudden smugness, alerting Katarina, Gabriel, and Gruber that Old Town Vault's tray is rigged.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Side blindly with Cerny as a twin hardline elder.",
                    "original_chosen_reaction": "Shut Cerny's noisy key-rattling down cleanly on calendar law while locking cold, measuring eyes onto Katarina and Celeste after 315 years.",
                    "new_light_reframe": "Establishes Kolarova as an independent moral fulcrum of 1712 rather than Cerny's twin.",
                    "voice_fingerprint_check": "Dry, unsentimental archaic judicial precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant hunter-scholar recognition clocking how abruptly Jaroslav Cerny's fury melted into smugness the second Exception Two hit the parchment.",
                    "whole_life_pressure": "Ingrid's Celetna Street bindery journal resting steady against her ribs beneath tailored wool.",
                    "sensory_perceptions": {
                        "sight": "Cerny's sudden satisfied smile beside Milada Kolarova's calm steel-gray eyes and glowing Savannah screens.",
                        "hearing": "Heavy iron keys clinking at Cerny's belt and Gruber's quiet aside.",
                        "touch_and_kinesthetics": "Cold Carolinum limestone beneath her boots and pen ink drying beneath her real name.",
                        "smell": "Aged vellum, beeswax, and freezing Bohemian stone.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Dietrich Hofmann smiling the exact same calm way right before pulling a hotel-dated stay out of his pocket."],
                    "emotions": {"surface_emotion": "ice_clear_poise", "hidden_underlying_emotion": "razor_certainty_that_cerny_rigged_the_vault_tray"},
                    "needs": ["Discover what Cerny moved into Old Town Vault and consult Master Binder Vaclav Novotny in pure daylight"],
                    "intentions": "Sign the 10-day vault compact cleanly, rest beside Gabriel in Mala Strana tonight, and follow Ingrid's Celetna Street bindery lead tomorrow.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four and a half centuries of rigid Old-Town bursar pride masking quiet glee behind his harsh bark.",
                    "whole_life_pressure": "Needs to double-check the lower iron floor coffer bolts inside Staromestska Klenotnice before tomorrow dusk.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm signature beside Celeste's bare un-signeted lapel.",
                        "hearing": "Henrik Lindholm reading Exception Two verbatim onto Lake Geneva's record.",
                        "touch_and_kinesthetics": "Cold 1712 iron keys solid against his wool coat.",
                        "smell": "Limestone dust and candle tallow.",
                        "taste": "Dry plum brandy memory.",
                    },
                    "triggered_memories": ["Sliding the genuine brass-bound 1712 Annex Four roll under the inner iron floor coffer in 1848."],
                    "emotions": {"surface_emotion": "smug_archaic_compliance", "hidden_underlying_emotion": "venomous_triumph_over_his_1848_dummy_roll"},
                    "needs": ["Keep everyone away from Old Town Vault's lower iron floor coffer until next week's camera opens"],
                    "intentions": "Let Savannah walk straight onto Exception Two when his outer tray shows three un-scraped statutes.",
                    "internal_monologue": "Milada snapped at my keys and Tomas beamed like a Swiss schoolmaster, and neither of them saw the trap close. Next week the outer tray opens clean as snow, three statutes and zero stitch holes, and Savannah dies on Henrik Lindholm's own rule.",
                },
                {
                    "character_id": "npc_milada_kolarova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of quiet historical judgment weighing whether Katarina Petrova truly outgrew 1712's desperation.",
                    "whole_life_pressure": "Keeping the 1712 Golden Bull Seal and Katarina's 1712 Breakage Warrant dry inside Hradcany's scriptorium.",
                    "sensory_perceptions": {
                        "sight": "Katarina's Beat 59 scarred left palm pressing cleanly beside her wet-ink signature.",
                        "hearing": "Gruber's quiet warning note directed at Cerny's smugness.",
                        "touch_and_kinesthetics": "Crimson-ribboned 1712 Founding Roll cool beneath her gloved palms.",
                        "smell": "Beeswax, frost, and old rag stock.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Watching Katarina Petrova stand alone in a candlelit 1712 vault choosing exile to save a mortal glazier's family."],
                    "emotions": {"surface_emotion": "stern_impartial_scrutiny", "hidden_underlying_emotion": "guarded_curiosity_toward_katarina"},
                    "needs": ["Speak with Katarina and Celeste away from Cerny's ears before Old Town Vault opens"],
                    "intentions": "Quietly accept Neutral Observer Alois Gruber's proposal for a brief bridge-tower parley later this week.",
                    "internal_monologue": "Look at her left palm; silver scar straight across the lifeline, and not a flicker of 1712 panic in her eyes. Before this vault opens, I mean to hear her voice away from Jaroslav's noise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce Bohemian paleographer fury catching Bursar Cerny red-handed inside the outer vault corridor.",
                    "whole_life_pressure": "Checking Staromestska Klenotnice's evening humidity log before the inner doors lock.",
                    "sensory_perceptions": {
                        "sight": "Fresh candle-wax shavings beside an 1848 three-statute ledger seated inside the 1712 outer presentation tray.",
                        "hearing": "Heavy iron door bolts sliding behind Jaroslav Cerny's retreating boots.",
                        "touch_and_kinesthetics": "Cold parchment folder trembling faintly between gloved fingers.",
                        "smell": "Beeswax, wet limestone, and iron.",
                        "taste": "Cold cellar air.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner pointing cleanly at gutter four's scraped hemp stitch in Savannah."],
                    "emotions": {"surface_emotion": "frozen_scholarly_outrage", "hidden_underlying_emotion": "iron_resolve_to_stop_forgery_without_befriending_katarina"},
                    "needs": ["Alert Celeste de Montclair anonymously before Cerny seals the vault room tomorrow"],
                    "intentions": "Slip a crisp unsigned paleographer warning note beneath Celeste's Mala Strana Inn sill before sunrise.",
                    "internal_monologue": "An 1848 three-statute dummy roll swapped straight into the 1712 outer tray! I still despise Katarina Petrova's Georgia manners, yet I will NOT let Jaroslav Cerny turn Hradcany into Ludvik Kral's circus.",
                    "offscreen_activity": "Inspecting Old Town Vault's humidity log, wholly uncompelled Klara Dvorakova discovers Cerny's 1848 three-statute dummy swap and prepares a crisp dawn warning slip for Celeste's Mala Strana door.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_283_script},
        "player_handoff": {
            "active_dilemma": "You co-signed Hradcany's 10-day Old Town Vault Dual-Key Compact, yet Bursar Jaroslav Cerny's sudden smug calm over Exception Two signals he rigged the vault tray.",
            "prompt": "Back inside your warm Mala Strana inn parlor overlooking snowy Hradcany spires on Tuesday night, February 23, how do you meet Gabriel before Wednesday dawn's warning?",
        },
    }

    # =========================================================================
    # BEAT 284: Mala Strana Inn Parlor - Three Hundred Fifteen Winters Later
    # =========================================================================
    move_284 = (
        "Advancing twelve hours and forty-five minutes to Tuesday night, February 23, 2027 at "
        "10:45 PM CET inside our timber-beamed Mala Strana inn parlor overlooking snow-dusted "
        "Vltava rooftops and floodlit Hradcany spires, I lay Frau Ingrid Steiner's calfskin "
        "Celetna Street journal neatly beside Gabriel's closed Beat 1 silver pocket watch and our "
        "signed Ten-Day Vault Compact. Standing unmasked in the exact city where 1712 carved three "
        "centuries of flight into my bones, I step straight into Gabriel's unhurried arms to meet "
        "slow kisses along jaw, throat, collarbone, and parted lips across our permanent scars in "
        "consenting adult parity, before fading cleanly to black into Wednesday morning at 7:40 AM "
        "CET as censured Celeste raps sharply on our oak door carrying a crisp dawn slip."
    )

    beat_284_script = (
        "INT. PRAGUE MALA STRANA INN PARLOR - NIGHT (TUESDAY, FEB 23, 2027 - 10:45 PM CET)\n\n"
        "Warm stove glow softens frosted casements overlooking floodlit Hradcany spires beside "
        "Gabriel's closed Beat 1 silver pocket watch and Ingrid Steiner's calfskin journal. "
        "Gabriel slips dark wool gently off Katarina's shoulders, cupping her cheek softly as "
        "his thumb brushes beneath her ear. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "prague_malostranska_inn_parlor",
                "emotional": "unbowed_315_year_prague_return -> deeply_healed_prague_closeness_without_exile",
            },
            "Katarina met Gabriel in unmasked adult parity inside Prague, transforming 315 years of exile into chosen presence",
        )
        + "\n\nGABRIEL\n"
        "Look out past that frosted latch, Katarina: Hradcany's lit towers across Vltava snow, "
        "and instead of running down an alley under a borrowed surname, you are standing right "
        "here beside me owning every scar you ever carried. Leave Jaroslav Cerny's iron keys "
        "outside our bolt until sunrise, love.\n\n"
        "His lips linger slow along her jaw and down the warm curve of her neck, kissing gently "
        "across the hollow above her collarbone while his palms glide warm down her waist, spine, "
        "and hips beneath dark silk.\n\n"
        "GABRIEL\n"
        "Easy across your knitted Beat One-Nineteen left ribs and your pale Bayou forearm. Feel "
        "how quiet and steady your breath turns against my parted lips right here in Bohemia, "
        "zero masks left anywhere on earth, just warm skin and both of us carrying equal weight "
        "until morning finds the snow.\n\n"
        "Katarina rests her Beat 59 scarred left palm warm across his chest over his permanent "
        "silver rib line as unhurried kisses deepen in amber stove light.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. PRAGUE MALA STRANA INN PARLOR - MORNING (WEDNESDAY, FEB 24, 2027 - 7:40 AM CET / 1:40 AM EST)\n\n"
        "Crisp Bohemian dawn stripes two steaming Czech coffee cups as censured Celeste steps "
        "briskly through the opened door holding an unsigned blue-ink archival slip.\n\n"
        "CELESTE\n"
        "Drink fast, both of you; somebody slid this crisp Bohemian cursive straight under my "
        "corridor sill at six-fifteen! I know Klara Dvorakova's Staromestska nib stroke anywhere, "
        "wholly uncompelled and still furious at your Georgia manners, Katarina. Read her three "
        "lines: 'Last night Bursar Cerny swapped an intact 1848 three-statute copy into Old Town "
        "Vault's outer display tray to hide gutter four and trigger Exception Two.'\n\n"
        "GABRIEL\n"
        "There explains Cerny's sudden grin yesterday morning! Wait: an 1848 three-statute copy "
        "bound in Prague? Reach straight for Frau Ingrid Steiner's calfskin journal, Katarina! "
        "Master Bookbinder Vaclav Novotny on Celetna Street opens his shutters at two o'clock, "
        "and his family bound Prague's 1848 folio!"
    )

    beat_284 = {
        "turn_metadata": {
            "beat_id": 284,
            "scene_title": "Three Hundred Fifteen Winters Later",
            "location_id": "prague_malostranska_inn_parlor",
            "in_world_timestamp": "2027-02-24T06:40:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 7:40 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 40 minutes",
            "calendar_check": "Advances monotonically from Beat 283 (2027-02-23T09:00:00Z) through Tue night Feb 23 (10:45 PM CET) via crisp fade-to-black into Wed Feb 24, 2027 7:40 AM CET (06:40Z).",
            "why_cut_here": "Delivers Chunk 20's second earned 50/50 adult intimacy beat on Prague soil (reclaiming 315 years of exile in warm parity) before cutting cleanly into Dvorakova's autonomous dawn whistleblow on Cerny's 1848 swap.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste brings Dvorakova's autonomous dawn warning proving Cerny swapped an 1848 dummy roll into Old Town Vault's outer tray.",
                    "what_if_they_fail": "If they cannot prove the outer tray holds an 1848 binder's copy AND force Cerny's inner iron floor coffer open, Exception Two triggers summary sunset on Mar 5.",
                    "why_now": "Nine days remain on the 10-day Old Town Vault Dual-Key Compact; Vaclav Novotny's Celetna Street bindery opens this afternoon.",
                },
                "value_charge_flip": "prague_dusk_peace: + -> urgent_archival_counterstrike",
                "active_opposition_and_clock": "Prague 60-day Appeal + 10-day Old Town Vault Compact (21.67h / 240h) + Jaroslav Cerny's secret 1848 dummy ledger swap.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Cerny's 1848 dummy roll swap can defeat Lake Geneva's visual cameras unless Savannah finds an unmistakable 1848 physical binder's mark AND forces Cerny to open the true inner coffer.",
            "pressure_and_dilemma": "Must enlist 67-year-old mortal master bookbinder Vaclav Novotny strictly on honest craft merit without risking him or compelling a single syllable.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Prague's 60-day appeal and active 10-day Old Town Vault Dual-Key Compact (21.67h / 240h) face direct sabotage from Jaroslav Cerny's 1848 dummy roll swap.",
                include_ratification=False,
                include_succession=False,
                include_vault_compact=True,
            ),
            "who_knows_what": {
                "npc_celeste": {
                    "knows": ["Wholly uncompelled Klara Dvorakova tipped off Cerny's 1848 dummy roll swap", "Ingrid Steiner's Celetna Street peer Vaclav Novotny knows 1848 bindings"],
                    "falsely_believes": ["Exposing the 1848 copy alone might force Cerny to hand over the original roll"],
                    "hides": ["Quiet admiration that Dvorakova put scholarly honesty above personal resentment"],
                    "must_not_know": ["What specific hidden 1848 colophon stamp Novotny's grandfather placed inside the back board"],
                },
                "npc_gabriel": {
                    "knows": ["Cerny staged an 1848 three-statute copy in the outer tray", "Novotny's bindery sits three minutes off Old Town Square"],
                    "falsely_believes": ["Cerny will keep his vault keys locked tight until next week's hearing"],
                    "hides": ["Protective readiness to guard any deserted quay if Katarina must confront culpable immortal Cerny"],
                    "must_not_know": ["That Milada Kolarova already holds both Exception One 1712 pieces inside Hradcany"],
                },
            },
            "cause_and_effect": "Beat 283 clocked Cerny's suspicious calm signing the 10-day vault compact -> Because wholly uncompelled Klara Dvorakova slips Celeste a dawn warning exposing Cerny's 1848 dummy swap -> Katarina and Gabriel head straight to Master Bookbinder Vaclav Novotny's Celetna Street bindery on pure craft merit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Demand they break into Old Town Vault tonight to steal back the original roll.",
                    "original_chosen_reaction": "Recognize Dvorakova's uncompelled Staromestska nib instantly and let Ingrid Steiner's bookbinder lead drive a clean daylight proof.",
                    "new_light_reframe": "Shows Celeste fully converted to daylight craft over dark-alley raids after Rotterdam Beat 218.",
                    "voice_fingerprint_check": "Tart, observant Parisian precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded, unarmored peace waking beside Gabriel beneath Hradcany's spires shifting cleanly into razor archival focus.",
                    "whole_life_pressure": "Ingrid Steiner's waxed-hemp field journal warming beside her coffee mug.",
                    "sensory_perceptions": {
                        "sight": "Crisp Staromestska blue ink on Dvorakova's unsigned slip catching morning snow glare.",
                        "hearing": "Celeste's clipped cadence and Gabriel naming Celetna Street.",
                        "touch_and_kinesthetics": "Warm linen collar over her Beat 119 left-rib scar and Beat 59 palm resting steady on oak.",
                        "smell": "Strong Czech roast coffee, coal stove warmth, and fresh snow.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner warning her Saturday twilight to walk through Vaclav Novotny's front bell in bright daylight."],
                    "emotions": {"surface_emotion": "sharp_composed_clarity", "hidden_underlying_emotion": "deep_gratitude_for_honest_uncompelled_scholars"},
                    "needs": ["Meet Master Binder Vaclav Novotny on pure craft merit and uphold Ingrid's strict daylight rule"],
                    "intentions": "Walk openly down Celetna Street at 2:20 PM beside Gabriel and Celeste with Frau Ingrid Steiner on audio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep lingering warmth from last night paired with taut tactical clarity over Cerny's vault swap.",
                    "whole_life_pressure": "Buttoning his cuffs neatly over his Beat 59 silver rib scar while checking Celetna Street on his folded Prague map.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes reading Dvorakova's three lines without a blink.",
                        "hearing": "Celeste praising Dvorakova's integrity through dry Parisian wit.",
                        "touch_and_kinesthetics": "Warm coffee ceramic against his palms.",
                        "smell": "Dark coffee and pine hearth.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Uncompelled Hendrikus de Groot tossing his 1791 log onto Veerhaven balcony out of pure Dutch honor."],
                    "emotions": {"surface_emotion": "alert_resolute_focus", "hidden_underlying_emotion": "quiet_pride_watching_uncompelled_allies_stand_up"},
                    "needs": ["Keep Vaclav Novotny wholly safe and untouched while securing hard 1848 physical proof"],
                    "intentions": "Link Frau Ingrid Steiner live onto Celetna Street this afternoon.",
                    "internal_monologue": "First Hendrikus de Groot in Rotterdam, then Pieter De Vries in Antwerp, now Klara Dvorakova in Prague. Honest craft keeps beating four centuries of lockboxes.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp satisfaction seeing her faith in daylight proof pay off right on Prague cobbles.",
                    "whole_life_pressure": "Cold draft under her un-signeted Beat 120 lapel as winter wind rattles the casement.",
                    "sensory_perceptions": {
                        "sight": "Two calm lovers over morning coffee looking entirely unbothered by Bohemia's biggest ambush.",
                        "hearing": "Gabriel tying Dvorakova's warning straight to Ingrid Steiner's Celetna Street address.",
                        "touch_and_kinesthetics": "Crisp blue-ink paper crease beneath her gloved thumb.",
                        "smell": "Czech coffee and woodsmoke.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Swearing on Beat 218 in Rotterdam never to trade daylight proof for dark alleys again."],
                    "emotions": {"surface_emotion": "crisp_vindicated_poise", "hidden_underlying_emotion": "real_respect_for_klara_dvorakova"},
                    "needs": ["Verify Novotny's 1848 binder mark and secure Helena's open-cards blessing if Cerny must be checked"],
                    "intentions": "Accompany Katarina and Gabriel down Celetna Street at two-twenty.",
                    "internal_monologue": "Klara Dvorakova still cannot stand the sight of Katarina, and she still risked Hradcany's wrath to expose a forged vault tray. That is the kind of stubbornness that wins March twentieth.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vaclav_novotny",
                    "entity_type": "human",
                    "unconscious_effects": "Sixty-seven years of unhurried Bohemian master-bookbinder patience and pride in honest linen thread.",
                    "whole_life_pressure": "Trimming gilded calfskin endpapers for a Charles University music manuscript before closing at five.",
                    "sensory_perceptions": {
                        "sight": "Bright Prague winter glare over Celetna Street cobbles and brass glue pots.",
                        "hearing": "Quiet shop bell and faint Tyn Church chimes.",
                        "touch_and_kinesthetics": "Warm hide-glue brush smooth in his ink-stained fingers.",
                        "smell": "Beeswax, linen sizing, and old cedar presses.",
                        "taste": "Caraway roll and black tea.",
                    },
                    "triggered_memories": ["Drinking plum tea with Frau Ingrid Steiner in 1996 while pulling rubbings off his 1712 St. Vitus four-petal mold."],
                    "emotions": {"surface_emotion": "calm_craftsman_focus", "hidden_underlying_emotion": "fond_nostalgia_for_viennese_guild_days"},
                    "needs": ["Finish his university commission cleanly before dusk"],
                    "intentions": "Open his afternoon counter at two sharp, wholly unaware Ingrid Steiner's friends are walking down Celetna Street.",
                    "internal_monologue": "Two more signatures to sew before afternoon tea. Nobody rushes honest linen thread in February.",
                    "offscreen_activity": "Inside his warm Celetna Street bookbindery, wholly uncompelled Master Binder Vaclav Novotny trims university folio boards beside his grandfather's 1848 colophon stamps.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_284_script},
        "player_handoff": {
            "active_dilemma": "Wholly uncompelled Klara Dvorakova warned you that Bursar Jaroslav Cerny swapped an intact 1848 three-statute copy into Old Town Vault's outer tray to trigger Exception Two.",
            "prompt": "Walking down sunlit Celetna Street to meet Ingrid Steiner's 67-year-old Czech master bookbinder peer Vaclav Novotny wholly in daylight, how do you uncover the 1848 binder's proof and honor Beat 163's open-cards oath?",
        },
    }

    return [
        (move_281, beat_281),
        (move_282, beat_282),
        (move_283, beat_283),
        (move_284, beat_284),
    ]



def _build_beats_285_to_288() -> list[tuple[str, dict[str, Any]]]:
    """Beats 285-288: Uncompelled Master Binder Vaclav Novotny on Celetna Street unlocks his
    grandfather's hidden 1848-NOV colophon proof while Katarina honors Beat 163's open-cards oath
    live to Savannah and New Orleans; Katarina plants trg_s5_cerny_old_town_vault_ledger_echo on
    culpable 465yo immortal Bursar Jaroslav Cerny along deserted St. Agnes Quay; Neutral Observer
    Alois Gruber brokers a piercing Bridge Tower parley with Arch-Notary Milada Kolarova revealing
    the true 1712 glazier warrant and Kral's March 20 video petition; and Season 5 Act II closes
    under Prague's Vltava winter bells poised for Act III (Chunk 21)."""

    # =========================================================================
    # BEAT 285: Celetna Street Bindery & Open Cards - The Bindery on Celetna Street
    # =========================================================================
    move_285 = (
        "Advancing six hours and forty minutes to bright Wednesday afternoon, February 24, 2027 "
        "at 2:20 PM CET (8:20 AM EST) inside Master Bookbinder Vaclav Novotny's warm hide-glue-"
        "scented shop on Celetna Street, I keep both hands calmly resting on the oak counter with "
        "zero compulsion anywhere near an ordinary Czech artisan and switch Frau Ingrid Steiner "
        "live on audio from Savannah alongside Helena, Beatrice, and Camille. Accepting Novotny's "
        "1848 binder colophon key on pure craft merit, I then step into our quiet Mala Strana "
        "parlor to honor Beat 163's open-cards oath in crisp black ink, writing Exception Two "
        "'Vltava, St. Vitus, Four Petals Unbroken' onto a cream card, reading it aloud onto "
        "Savannah's wire, and placing physical custody straight into Gabriel's and Celeste's hands."
    )

    beat_285_script = (
        "INT. VACLAV NOVOTNY'S BOOKBINDERY - CELETNA STREET, PRAGUE - AFTERNOON (WEDNESDAY, FEB 24, 2027 - 2:20 PM CET / 8:20 AM EST)\n\n"
        "Wholly uncompelled Master Bookbinder Vaclav Novotny lifts an antique iron blind-stamp "
        "die onto oak beside glue pots as Frau Ingrid Steiner speaks live from Savannah.\n\n"
        "NOVOTNY\n"
        "Ingrid Steiner calling from Georgia after thirty years! You still owe me two linen "
        "needles from 1996, old friend! Look straight at this iron colophon punch, ladies and "
        "gentleman: 1848-NOV! My grandfather bound Hradcany's three-statute 1848 copy on thicker "
        "rag stock, and he hated erasing old guild pages so keenly he blind-stamped 1848-NOV "
        "inside the lower-left pasteboard beneath the green silk endpaper! "
        + sc(
            "W",
            "object",
            "obj_novotny_1848_colophon_key",
            50,
            {
                "spatial_location": "katarina_travel_satchel",
                "physical_condition": "authenticated_brass_rubbing_and_affidavit_of_1848_nov_blind_colophon",
                "ownership_possession": "gifted_voluntarily_by_uncompelled_master_binder_vaclav_novotny",
            },
            "Wholly uncompelled Czech Master Bookbinder Vaclav Novotny provided the authentic 1848-NOV blind-colophon proof exposing Cerny's dummy roll",
        )
        + "Shine a plain pocket raking lamp across that endpaper in daylight, and nobody on earth "
        "can pass an 1848 copy off as 1712!\n\n"
        "INGRID (V.O.)\n"
        "Thank you, Vaclav! Keep your door bolted warm and stay far clear of Hradcany politics; "
        "our people only needed honest bookbinder ink!\n\n"
        "NOVOTNY\n"
        "Always honest linen, Ingrid. Funny thing too: take my brass rubbing of the Old Town "
        "Vault's 1712 lintel motto I sketched in 1978, 'Stara Mesta Nezapominaji,' The Old Town "
        "Never Forgets. That severe gray-haired Bursar still walks deserted St. Agnes Convent "
        "riverbank quay strictly alone every Thursday dusk at five-thirty checking the Vltava "
        "flood stones; zero locals go near that icy mud after dark.\n\n"
        "INT. PRAGUE MALA STRANA INN PARLOR - LATE AFTERNOON (WEDNESDAY, FEB 24, 2027 - 3:40 PM CET / 9:40 AM EST)\n\n"
        "Katarina slides a freshly inked cream card between Gabriel and Celeste beside Novotny's "
        "rubbing and Ingrid's 1996 flax sheet on live Savannah wire.\n\n"
        "HELENA (V.O.)\n"
        "Zero Czech mortals touched on Celetna Street, and Beat One-Sixty-Three holds across "
        "another ocean! Read Katarina's exact Exception Two card aloud onto my Savannah wire "
        "before either of you sets foot near St. Agnes Quay tomorrow dusk!\n\n"
        "CAMILLE (V.O.)\n"
        "Logged beside Maître Broussard's seal in New Orleans too! Give us every word clean, "
        "Celeste!\n\n"
        "CELESTE\n"
        "Entered verbatim onto Savannah's record, Helena: 'Vltava, St. Vitus, Four Petals "
        "Unbroken.' Coupled directly to Frau Steiner's 1996 four-petal rubbing and Vaclav "
        "Novotny's 1848-NOV colophon key, strictly targeting culpable four-hundred-sixty-five-"
        "year-old Bursar Jaroslav Cerny with zero mortals within four blocks! "
        + sc(
            "W",
            "object",
            "obj_cerny_exception_two_card",
            25,
            {
                "spatial_location": "gabriel_and_celeste_custody",
                "physical_condition": "wet_ink_cream_card_vltava_st_vitus_four_petals_unbroken",
                "ownership_possession": "held_jointly_by_gabriel_and_celeste_witnessed_live_by_helena_and_ingrid",
            },
            "Katarina honored Beat 163's open-cards oath in advance by handing the written Exception Two off-switch card to Gabriel and Celeste live on Savannah's wire",
        )
        + "\n\nGABRIEL\n"
        "I am holding the St. Agnes stone bridge myself at five-thirty tomorrow, Helena. Not a "
        "single Prague citizen walks within four blocks while Katarina faces Jaroslav Cerny alone."
    )

    beat_285 = {
        "turn_metadata": {
            "beat_id": 285,
            "scene_title": "The Bindery on Celetna Street",
            "location_id": "prague_celetna_bindery",
            "in_world_timestamp": "2027-02-24T13:20:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 2:20 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 40 minutes",
            "calendar_check": "Advances monotonically +6h40m from Beat 284 (2027-02-24T06:40:00Z) to Wed Feb 24, 2027 2:20 PM CET (13:20Z / 8:20 AM EST).",
            "why_cut_here": "Rewards Ingrid Steiner's craft friendship with uncompelled Czech Master Binder Vaclav Novotny's 1848-NOV blind-colophon proof and executes Beat 163's written open-cards oath ahead of Thursday dusk.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina secures physical 1848-NOV proof purely on craft merit without endangering Novotny, then locks Beat 163's written Exception Two card with Helena, Ingrid, Gabriel, and Celeste.",
                    "what_if_they_fail": "Without both the 1848-NOV colophon key and a way to force Cerny's inner iron floor coffer open, Old Town Vault's outer dummy roll triggers Exception Two sunset.",
                    "why_now": "Twenty-four hours before Bursar Jaroslav Cerny's solitary Thursday 5:30 PM inspection of St. Agnes Convent riverbank quay.",
                },
                "value_charge_flip": "archival_leverage: blind -> armed_with_1848_craft_proof",
                "active_opposition_and_clock": "Prague 60-day Appeal + 10-day Old Town Vault Compact (28.33h / 240h) + Jaroslav Cerny's hidden inner iron coffer.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving Cerny's outer tray holds an 1848 dummy roll stops Exception Two, yet only forcing Cerny to unlock the hidden inner iron coffer delivers authentic brass-bound 1712 Annex Four to Lake Geneva.",
            "pressure_and_dilemma": "Protecting 67-year-old Vaclav Novotny completely from Prague's immortal war while honoring Beat 163's written open-cards rule before confronting culpable 465-year-old Jaroslav Cerny.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Prague's 60-day appeal and 10-day Old Town Vault Compact (28.33h / 240h) gain decisive daylight craft ammunition via Novotny's 1848-NOV colophon proof while Beat 163's open-cards oath locks Exception Two in ink.",
                include_ratification=False,
                include_succession=False,
                include_vault_compact=True,
            ),
            "who_knows_what": {
                "npc_vaclav_novotny": {
                    "knows": ["Frau Ingrid Steiner asked for his grandfather's 1848-NOV colophon rubbing and his 1978 vault-lintel sketch"],
                    "falsely_believes": ["This is purely an academic museum provenance dispute over a 1712 archival manuscript"],
                    "hides": ["Nothing; wholly open, free, and uncompelled"],
                    "must_not_know": ["Any supernatural truth about vampires, Hradcany's High Conclave, or Jaroslav Cerny's true age"],
                },
                "npc_helena": {
                    "knows": ["Novotny stayed wholly uncompelled and out of danger", "Exception Two reads 'Vltava, St. Vitus, Four Petals Unbroken' and rests in Gabriel and Celeste's custody"],
                    "falsely_believes": ["Confronting Cerny tomorrow dusk will mirror Klara Dvorakova's clean Savannah sequence"],
                    "hides": ["Quiet tension wondering what Exception One seals Cerny already holds"],
                    "must_not_know": ["That Arch-Notary Milada Kolarova holds Katarina's original 1712 Crimson Breakage Warrant inside Hradcany"],
                },
            },
            "cause_and_effect": "Beat 284 revealed Cerny's 1848 dummy roll swap -> Because wholly uncompelled Vaclav Novotny provides the hidden 1848-NOV colophon proof and Cerny's 1712 lintel motto while Katarina places Exception Two into Gabriel and Celeste's hands live on Savannah's wire -> Katarina is legally and ethically prepared to confront culpable 465-year-old Cerny alone on deserted St. Agnes Quay tomorrow dusk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vaclav_novotny",
                    "obvious_cliche_reaction": "Dramatically suspect supernatural danger and volunteer to break into Hradcany.",
                    "original_chosen_reaction": "Tease Ingrid Steiner cheerfully about two linen needles from 1996, share his grandfather's honest binder's stamp out of pure craft pride, and stay warmly inside his shop.",
                    "new_light_reframe": "Celebrates ordinary human craftsmanship outsmarting centuries of aristocratic secrecy.",
                    "voice_fingerprint_check": "Warm, matter-of-fact Czech master artisan cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet satisfaction seeing honest bookbinding craft from 1848 expose Jaroslav Cerny without putting a single mortal in harm's way.",
                    "whole_life_pressure": "Cold river air nipping her coat sleeves as twilight gathers outside Mala Strana.",
                    "sensory_perceptions": {
                        "sight": "Warm brass glue pots in Novotny's shop giving way to crisp black ink drying on the cream Exception Two card.",
                        "hearing": "Ingrid teasing Vaclav across four thousand miles and Helena logging every word of Exception Two.",
                        "touch_and_kinesthetics": "Brass colophon rubbing cool inside her wool coat beside her Beat 59 scarred palm.",
                        "smell": "Hide glue, beeswax, and Mala Strana coal hearth.",
                        "taste": "Trace of black tea.",
                    },
                    "triggered_memories": ["Honoring Beat 163's open-cards oath in New Orleans, Charleston, Rotterdam, Antwerp, Geneva, and Savannah."],
                    "emotions": {"surface_emotion": "surgical_serene_poise", "hidden_underlying_emotion": "fierce_gratitude_for_ingrids_guild_world"},
                    "needs": ["Confront culpable immortal Jaroslav Cerny strictly alone tomorrow dusk with zero mortals within four blocks"],
                    "intentions": "Meet Cerny on St. Agnes Convent Quay at 5:30 PM Thursday while Gabriel secures the bridge.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp operational vigilance inspecting the Mala Strana river bridge approaches before dusk.",
                    "whole_life_pressure": "Checking his Beat 1 silver watch and folding Katarina's Exception Two card neatly into his breast pocket.",
                    "sensory_perceptions": {
                        "sight": "Celeste checking the exact wording of the cream card beside Ingrid's 1996 flax rubbing.",
                        "hearing": "Helena's firm reminder across the transatlantic wire.",
                        "touch_and_kinesthetics": "Crisp cardstock tucked safe beside Marcel's brass flask.",
                        "smell": "Coal smoke and aged paper.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Securing deserted quays in Charleston, Rotterdam, Antwerp, Geneva, and Factors Walk so zero innocent mortals ever stepped inside range."],
                    "emotions": {"surface_emotion": "steady_operational_calm", "hidden_underlying_emotion": "sharp_readiness_against_cernys_old_world_temper"},
                    "needs": ["Keep St. Agnes Quay completely clear of Prague mortals tomorrow at 5:30 PM"],
                    "intentions": "Scout St. Agnes Convent riverbank tonight and hold the arched stone footbridge tomorrow dusk.",
                    "internal_monologue": "Vaclav Novotny never even knew he just handed us the stake for Jaroslav Cerny's 1848 forgery, and his shop stays completely untouched. Tomorrow at five-thirty I lock the bridge tight.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor satisfaction matching an 1848 bookbinder's hidden stamp straight against Cerny's vault lock.",
                    "whole_life_pressure": "Waiting on a private diplomatic courier from Alois Gruber hinting at an evening parley tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Novotny's crisp 1848-NOV rubbing lying flat beside Ingrid's four-petal St. Vitus flax sheet.",
                        "hearing": "Helena logging Exception Two verbatim on Savannah's clerk tape.",
                        "touch_and_kinesthetics": "Cold ivory linen of the Exception Two card under her gloved thumb.",
                        "smell": "Beeswax and stove heat.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Reading the 1712 brass motto above Staromestska Klenotnice three centuries ago."],
                    "emotions": {"surface_emotion": "dry_calculating_approval", "hidden_underlying_emotion": "quiet_awe_at_craft_outlasting_empires"},
                    "needs": ["Memorize Exception Two word-for-word before Old Town Vault opens next week"],
                    "intentions": "Keep Novotny's rubbing and Ingrid's flax sheet locked dry inside Mala Strana's safe while Katarina and Gabriel handle Thursday dusk.",
                    "internal_monologue": "Stara Mesta Nezapominaji. Jaroslav Cerny loves boasting that the Old Town never forgets; wait until his own 1712 motto forces him to unlock that floor coffer in front of Lake Geneva.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smug four-century certainty over his clean 1848 outer tray mixed with rigid routine inspecting the Vltava flood stones.",
                    "whole_life_pressure": "Checking river ice levels near St. Agnes Convent tomorrow dusk before Old Town Vault's moisture gauges rise.",
                    "sensory_perceptions": {
                        "sight": "Pristine 1848 three-statute manuscript sitting neat beneath velvet inside the outer vault display box.",
                        "hearing": "Tyn Church bells sounding three across snowy slate.",
                        "touch_and_kinesthetics": "Heavy iron vault key ring cold against his knuckles.",
                        "smell": "Wet limestone and old tallow.",
                        "taste": "Bitter plum brandy.",
                    },
                    "triggered_memories": ["Locking the brass-bound 1712 Annex Four roll under the inner iron floor coffer in 1848."],
                    "emotions": {"surface_emotion": "cold_proprietary_pride", "hidden_underlying_emotion": "scorn_for_modern_americans"},
                    "needs": ["Keep Old Town Vault sealed cleanly until next week's Geneva camera hearing"],
                    "intentions": "Walk his solitary Thursday 5:30 PM flood-gauge check along deserted St. Agnes Convent Quay.",
                    "internal_monologue": "Not a scraped stitch on the entire 1848 roll. Next week Henrik Lindholm peers through his Bernese glass, finds three spotless statutes, and sends Savannah packing back across the sea.",
                    "offscreen_activity": "Inside Old Town Vault, Jaroslav Cerny double-locks the inner iron floor coffer hiding original 1712 Annex Four and sets his solitary Thursday dusk riverbank walk.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_285_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Vaclav Novotny handed you the 1848-NOV blind-colophon proof and Cerny's 1712 lintel motto, and Beat 163's written Exception Two card now sits safely with Gabriel and Celeste.",
            "prompt": "Stepping into the amber quay-lamp mist of deserted St. Agnes Convent Riverbank on Thursday dusk while Gabriel secures zero Prague mortals within four blocks, how do you confront culpable 465-year-old Bursar Jaroslav Cerny?",
        },
    }

    # =========================================================================
    # BEAT 286: St. Agnes Convent Riverbank Quay - The Old Town Never Forgets
    # =========================================================================
    move_286 = (
        "Advancing twenty-seven hours and ten minutes to Thursday dusk, February 25, 2027 at "
        "5:30 PM CET (11:30 AM EST) along the fog-wrapped, completely deserted stone quay behind "
        "St. Agnes Convent while Gabriel holds the icy footbridge guaranteeing zero Czech mortals "
        "within four blocks, I step openly into the amber quay-lamp pool under my sole true legal "
        "name beside culpable 465-year-old immortal Senior Bursar Jaroslav Cerny. Invoking his "
        "authentic 1712 Old Town Bursar motto, 'Stara Mesta Nezapominaji,' I hold three surgical "
        "seconds of eye contact and plant trg_s5_cerny_old_town_vault_ledger_echo cleanly onto his "
        "fierce Bohemian bursar honor: if he presents the 1848 three-statute dummy roll inside Old "
        "Town Vault to deceive Lake Geneva, his 1712 honor compels him to unbolt the inner iron "
        "floor coffer himself, lift out original brass-bound 1712 Annex Four beneath Henrik "
        "Lindholm's lens, and declare his 1848 substitution aloud, suspending under Exception One "
        "if Dr. Havlicek and Arch-Notary Milada Kolarova display the 1712 Hradcany Golden Bull "
        "Charter Seal paired with my original 1712 Crimson Breakage Warrant, and dissolving "
        "permanently to expired under Exception Two when Gabriel and Celeste lay Ingrid Steiner's "
        "1996 St. Vitus rubbing beside Vaclav Novotny's 1848-NOV colophon key and speak 'Vltava, "
        "St. Vitus, Four Petals Unbroken' aloud."
    )

    beat_286_script = (
        "EXT. PRAGUE ST. AGNES CONVENT RIVERBANK QUAY - WINTER DUSK (THURSDAY, FEB 25, 2027 - 5:30 PM CET / 11:30 AM EST)\n\n"
        "Freezing Vltava mist blankets deserted seventeenth-century granite beneath one amber "
        "flood-gauge lantern. Senior Bursar Jaroslav Cerny freezes beside the iron tide marker "
        "as Katarina's level gaze holds his across three unbroken seconds, planting the Old Town "
        "vault echo strictly onto culpable 465-year-old immortal honor while zero Czech mortals "
        "stand within four blocks. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_cerny_old_town_vault_ledger_echo",
            75,
            {
                "name": "Bursar Jaroslav Cerny 1712 Old Town Vault Ledger Parity Echo (Stara Mesta Nezapominaji)",
                "activation_status": "active",
                "cooldown_or_timer_hours": None,
                "condition": "Planted strictly on culpable 465-year-old immortal Prague Bursar Jaroslav Cerny (zero innocent mortals within four blocks; written Exception Two card handed to Gabriel and Celeste live on Helena and Ingrid's wire in Beat 285): the instant Cerny presents the 1848 three-statute dummy copy inside Old Town Vault to deceive Lake Geneva and conceal original brass-bound Hradcany 1712 Annex Four, his own 1712 Old Town Bursar oath ('Stara Mesta Nezapominaji') compels him to unlock the inner iron floor coffer himself, lift authentic brass-bound 1712 Annex Four beneath Henrik Lindholm's lens, and confess his 1848 substitution aloud while keeping his sharp intellect and proud hauteur intact.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Dr. Tomas Havlicek and Arch-Notary Milada Kolarova jointly present the 1712 Hradcany Golden Bull Charter Seal paired with Katarina Petrova's original 1712 Crimson Breakage Warrant bearing her youthful blood-wax.",
                    "Exception 2: Dissolves permanently to expired with zero residue the instant Gabriel and censured Celeste lay Frau Ingrid Steiner's certified 1996 St. Vitus four-petal flax rubbing beside Pan Vaclav Novotny's 1848-NOV colophon key and speak 'Vltava, St. Vitus, Four Petals Unbroken' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled across all 286+ beats",
                    "Cerny's critical intelligence and proud Bohemian hauteur remain intact",
                    "Beat 163 open-cards oath honored in full prior to planting",
                ],
                "intensity_level": "prague_old_town_vault_annex_four_ledger_parity_collision",
            },
            "Katarina planted trg_s5_cerny_old_town_vault_ledger_echo on culpable 465yo immortal Bursar Jaroslav Cerny along deserted St. Agnes Quay with zero mortals nearby",
            trigger_id="trg_s5_cerny_old_town_vault_ledger_echo",
            targets=["npc_jaroslav_cerny"],
        )
        + "\n\nCERNY\n"
        "You actually dug up my 1712 Old Town brass lintel motto in Vltava fog, Katarina "
        "Petrova? 'Stara Mesta Nezapominaji.' The Old Town Never Forgets. Four hundred sixty-five "
        "winters guarding Hradcany's iron trays, and now the exact fugitive who burned our "
        "registry in 1712 lectures me on archival honesty! "
        + sc(
            "M",
            "person_or_agent",
            "npc_jaroslav_cerny",
            50,
            {
                "location": "prague_st_agnes_quay",
                "emotional": "smug_concealed_vault_sabotage_confidence -> bristling_cornered_1712_bursar_pride",
                "psychological_defense": "compelled_1712_old_town_vault_parity_echo_intellect_and_pride_intact",
            },
            "Jaroslav Cerny's fierce 1712 bursar honor absorbed Katarina's vault-parity echo without blunting his venom or sharp tactical mind",
        )
        + "Do not flatter yourself thinking I owe Georgia or Lake Geneva one grain of mercy! I "
        "still despise handing ancient vaults to rotating American committees! Yet no bursar of "
        "Staromestska Klenotnice passes off an 1848 binder's dummy under 1712 brass like a cheap "
        "street forger! If that outer tray opens to deceive Henrik Lindholm, I will turn my own "
        "iron key in the floor coffer and set the true brass-bound Annex Four onto oak myself!\n\n"
        "Cerny lets out one dry, venomous Bohemian laugh, patting his heavy 1712 iron key ring "
        "with sharp, unbroken cunning.\n\n"
        "CERNY\n"
        "Only wipe that serene American look off your chin before walking back across the bridge, "
        "Katarina Petrova! I am a sworn 1712 College Bursar, NOT your puppet! Should Tomas "
        "Havlicek and Arch-Notary Milada Kolarova lay our 1712 Hradcany Golden Bull Charter Seal "
        "beside your OWN original 1712 Crimson Breakage Warrant straight across my ledger rail, "
        "statutory 1712 hierarchy locks my wrist cold and bolts that floor coffer shut! And guess "
        "what Milada Kolarova already locked inside her steel chest Tuesday night? BOTH of them! "
        "Now clear my flood stones before the Vltava freezes your boots!\n\n"
        "Cerny strides sharply into swirling yellow mist toward Old Town. Eight seconds later "
        "Gabriel steps cleanly off the deserted stone arch beside Katarina, pulling his dark wool "
        "collar tight against sleet.\n\n"
        "GABRIEL\n"
        "Zero Czech mortals within four blocks, three surgical seconds on a four-hundred-sixty-"
        "five-year-old hardliner, and he just confirmed Milada Kolarova already holds both "
        "Exception One 1712 seals in steel! Good timing too: Celeste just wired that Neutral "
        "Observer Alois Gruber arranged a quiet Bridge Tower parley with Milada Kolarova herself "
        "at eight-fifteen tonight."
    )

    beat_286 = {
        "turn_metadata": {
            "beat_id": 286,
            "scene_title": "The Old Town Never Forgets",
            "location_id": "prague_st_agnes_quay",
            "in_world_timestamp": "2027-02-25T16:30:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 5:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 10 minutes",
            "calendar_check": "Advances monotonically +27h10m from Beat 285 (2027-02-24T13:20:00Z) to Thu Feb 25, 2027 5:30 PM CET (16:30Z / 11:30 AM EST).",
            "why_cut_here": "Plants Chunk 20's second new active Prague conditional trigger (trg_s5_cerny_old_town_vault_ledger_echo) strictly on culpable 465-year-old immortal Cerny with zero mortals nearby, reveals Kolarova already holds both Exception One 1712 pieces, and launches tonight's Bridge Tower parley.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina locks Cerny's 1712 bursar pride to expose his own 1848 dummy roll inside Old Town Vault, while Cerny reveals Kolarova already armed Exception One.",
                    "what_if_they_fail": "If Cerny hides original Annex Four inside the floor coffer and Kolarova triggers Exception One before Exception Two lands, Savannah loses the 10-day Vault Compact.",
                    "why_now": "Cerny's sole solitary riverbank check of the week, eight days before the March 5 Vault Compact cutoff.",
                },
                "value_charge_flip": "vault_trap: armed -> double_edged_with_kolarova_seals",
                "active_opposition_and_clock": "Prague 60-day Appeal + 10-day Old Town Vault Compact (55.5h / 240h) + newly planted trg_s5_cerny_old_town_vault_ledger_echo.",
                "someone_behaves_badly": "Jaroslav Cerny sneers bitterly at Katarina over 1712 and gloats that Milada Kolarova holds Katarina's own youthful 1712 Breakage Warrant to freeze his wrist.",
            },
            "core_problem": "Arming Cerny's pride puts original Annex Four within reach yet puts Arch-Notary Milada Kolarova squarely in command of Exception One.",
            "pressure_and_dilemma": "Katarina must face Milada Kolarova tonight at the Bridge Tower without hiding a syllable of why she broke Prague's ledger in 1712.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Prague's 60-day appeal and 10-day Old Town Vault Compact (55.5h / 240h) now interlock with newly planted trg_s5_cerny_old_town_vault_ledger_echo strictly on culpable 465yo immortal Cerny.",
                include_ratification=False,
                include_succession=False,
                include_vault_compact=True,
            ),
            "who_knows_what": {
                "npc_jaroslav_cerny": {
                    "knows": ["Katarina planted a vault-parity trigger on his 1712 motto", "Milada Kolarova holds both the 1712 Golden Bull Seal and Katarina's 1712 Crimson Breakage Warrant"],
                    "falsely_believes": ["Katarina's allies have zero independent physical proof of his 1848 copy once Kolarova freezes him"],
                    "hides": ["The exact floor-coffer iron bolt beneath Old Town Vault's outer stand"],
                    "must_not_know": ["About Vaclav Novotny's 1848-NOV blind-colophon proof or Exception Two's exact wording"],
                },
                "npc_gabriel": {
                    "knows": ["Zero Czech mortals came within four blocks", "Milada Kolarova holds both Exception One 1712 pieces", "Alois Gruber arranged an 8:15 PM Bridge Tower parley with Kolarova"],
                    "falsely_believes": ["Kolarova might be trying to negotiate an early settlement before next week's vault sitting"],
                    "hides": ["Tension wondering what buried 1712 secret Kolarova knows about Katarina"],
                    "must_not_know": ["That Ludvik Kral's Alpine counsel just filed an emergency March 20 cross-examination petition"],
                },
            },
            "cause_and_effect": "Beat 285 armed Katarina with Novotny's 1848-NOV proof, Cerny's 1712 motto, and Beat 163's written Exception Two card -> Because Katarina plants trg_s5_cerny_old_town_vault_ledger_echo cleanly on culpable Cerny and learns Kolarova holds both Exception One pieces -> Tonight's 8:15 PM Bridge Tower parley with Milada Kolarova becomes decisive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "obvious_cliche_reaction": "Turn docile and instantly hand Katarina his vault keys in the fog.",
                    "original_chosen_reaction": "Keep every ounce of four-century Bohemian spite and razor intellect, admitting his bursar pride hates cheap 1848 forgery while gloating that Milada Kolarova holds Katarina's own 1712 Breakage Warrant.",
                    "new_light_reframe": "Preserves high-stakes intellectual mind-control tension where the target stays formidably dangerous.",
                    "voice_fingerprint_check": "Harsh, archaic Old-Town bursar hauteur.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp 1712 memory flaring clean at hearing her own original Crimson Breakage Warrant still sits in Milada Kolarova's hands, kept razor-steady by Gabriel beside her.",
                    "whole_life_pressure": "Freezing Vltava spray speckling her dark wool coat above her Beat 59 palm scar.",
                    "sensory_perceptions": {
                        "sight": "Yellow river fog swallowing Cerny's retreating coat beneath stone convent arches.",
                        "hearing": "Ice clinking softly against granite piers and Gabriel relaying Celeste's Bridge Tower wire.",
                        "touch_and_kinesthetics": "Cold wet stone beneath her boots and Gabriel's steady hand briefly touching her sleeve.",
                        "smell": "Frozen river silt, wet granite, and coal smoke.",
                        "taste": "Sharp sleet air.",
                    },
                    "triggered_memories": ["Pressing youthful blood-wax onto that 1712 Prague registry sheet the night she burned the glazier-enslavement warrant."],
                    "emotions": {"surface_emotion": "composed_surgical_readiness", "hidden_underlying_emotion": "fierce_willingness_to_face_1712_without_flinching"},
                    "needs": ["Meet Arch-Notary Milada Kolarova at 8:15 PM beneath Old Town Bridge Tower with total candor"],
                    "intentions": "Collect Celeste and walk openly to Staromestska Mostecka Vez under Gruber's neutral parley.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded tactical relief that the bridge stayed wholly empty paired with alert curiosity about Milada Kolarova.",
                    "whole_life_pressure": "Checking his Beat 1 silver pocket watch noting less than three hours before 8:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes beneath the amber flood lantern and snow gathering on convent tiles.",
                        "hearing": "Cerny's fading bootsteps and distant tram bells across the Vltava.",
                        "touch_and_kinesthetics": "Exception Two cream card tucked dry beside Marcel's brass flask.",
                        "smell": "Wet limestone and woodsmoke.",
                        "taste": "Freezing winter mist.",
                    },
                    "triggered_memories": ["Standing guard on Antwerp's Berth Seven and Savannah's Factors Walk."],
                    "emotions": {"surface_emotion": "crisp_tactical_steadiness", "hidden_underlying_emotion": "quiet_devotion_standing_beside_her_in_1712s_shadow"},
                    "needs": ["Learn whether Milada Kolarova is Cerny's shield or Hradcany's last honest judge"],
                    "intentions": "Bring Katarina and Celeste to the Old Town Bridge Tower arch at 8:15 PM.",
                    "internal_monologue": "Zero innocent souls within four blocks, trigger locked cleanly onto a four-century saboteur, and now Milada Kolarova wants to talk beneath Charles Bridge Tower. Tonight we finally hear 1712 straight from the woman who held the wax pan.",
                },
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Bristling 1712 bursar honor fighting straight against his hardline fury at Katarina's surgical trigger.",
                    "whole_life_pressure": "Cold river spray stiffening his knuckles around his iron vault keys as he climbs back to Old Town.",
                    "sensory_perceptions": {
                        "sight": "Amber mist closing behind Katarina's unblinking silhouette.",
                        "hearing": "Heavy iron keys knocking together against wool.",
                        "touch_and_kinesthetics": "Bitter frost biting his collar.",
                        "smell": "River ice and coal haze.",
                        "taste": "Bitter bile and winter air.",
                    },
                    "triggered_memories": ["Swearing his 1712 bursar oath beneath Staromestska Klenotnice's brass lintel."],
                    "emotions": {"surface_emotion": "venomous_archaic_defiance", "hidden_underlying_emotion": "unease_that_she_knew_his_exact_1712_motto"},
                    "needs": ["Ensure Milada Kolarova brings both 1712 Exception One pieces to Old Town Vault next week"],
                    "intentions": "Press Havlicek and Kolarova to keep the 1712 Golden Bull Seal and Breakage Warrant ready on the vault bench.",
                    "internal_monologue": "She hit my own 1712 motto on an empty bank without one witness in earshot. Let her enjoy the trick; the second Milada sets that Golden Bull beside her 1712 Breakage Warrant, my wrist locks tight and Savannah burns.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_milada_kolarova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of stern judicial memory preparing to look Katarina Petrova dead in the eye without Hradcany's spectators.",
                    "whole_life_pressure": "Wrapping her dark wool cloak tight before walking down to the Old Town Bridge Tower arch.",
                    "sensory_perceptions": {
                        "sight": "A fresh Alpine remand courier envelope stamped with Ludvik Kral's counsel crest resting on her desk.",
                        "hearing": "Vltava wind whistling through Gothic stone battlements.",
                        "touch_and_kinesthetics": "Cool iron lantern handle steady in her gloved hand.",
                        "smell": "Old vellum and pine smoke.",
                        "taste": "Bitter Bohemian tea.",
                    },
                    "triggered_memories": ["Holding the wax pan in 1712 as Katarina burned a cruel guild-enslavement bond and vanished into snow."],
                    "emotions": {"surface_emotion": "granite_unsparing_calm", "hidden_underlying_emotion": "grave_respect_testing_katarinas_conviction"},
                    "needs": ["Confront Katarina and Celeste honestly over 1712 and warn them of Kral's March 20 Alpine petition"],
                    "intentions": "Meet Neutral Observer Alois Gruber, Katarina, Gabriel, and Celeste beneath the Old Town Bridge Tower at 8:15 PM.",
                    "internal_monologue": "Jaroslav wants me as his padlock, and Ludvik Kral's Alpine lawyers just filed for live video cross-examination on March twentieth. Tonight I ask Katarina Petrova straight whether three centuries taught her anything beyond running.",
                    "offscreen_activity": "Locking Hradcany's steel chest, Arch-Notary Milada Kolarova walks down toward Prague's Old Town Bridge Tower carrying news of Ludvik Kral's emergency March 20 video petition.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_286_script},
        "player_handoff": {
            "active_dilemma": "You planted trg_s5_cerny_old_town_vault_ledger_echo on culpable Bursar Jaroslav Cerny, yet Arch-Notary Milada Kolarova holds both Exception One 1712 pieces and awaits you under Neutral Observer Alois Gruber's lantern at 8:15 PM.",
            "prompt": "Beneath the Gothic snow-swept arch of Prague's Old Town Bridge Tower tonight, how do you answer Arch-Notary Milada Kolarova after 315 winters?",
        },
    }

    # =========================================================================
    # BEAT 287: Prague Old Town Bridge Tower - The Arch-Notary's Lantern
    # =========================================================================
    move_287 = (
        "Advancing two hours and forty-five minutes to Thursday night, February 25, 2027 at "
        "8:15 PM CET (2:15 PM EST) beneath the snow-swept Gothic archway of Prague's Old Town "
        "Bridge Tower strictly out of mortal earshot, I step openly under my sole true legal name "
        "beside Gabriel and censured Celeste into the lantern circle held by Neutral Observer "
        "Director Alois Gruber and Arch-Notary Milada Kolarova. Keeping my Beat 59 scarred left "
        "palm visible with zero velvet evasion, I meet Kolarova's 315-year gaze straight to hear "
        "what she remembers of 1712 and what storm just rose out of Alpine iron for March twentieth."
    )

    beat_287_script = (
        "EXT. PRAGUE OLD TOWN BRIDGE TOWER ARCH (STAROMESTSKA MOSTECKA VEZ) - NIGHT (THURSDAY, FEB 25, 2027 - 8:15 PM CET / 2:15 PM EST)\n\n"
        "Snow spirals silver past Charles Bridge statues beneath a high Gothic vault. Director "
        "Alois Gruber stands calm in black Viennese cashmere holding an iron street lantern beside "
        "Arch-Notary Milada Kolarova, whose keen gray gaze moves from Celeste's plain Beat 120 "
        "lapel straight onto Katarina's Beat 59 scarred left palm.\n\n"
        "KOLAROVA\n"
        "Do not bow on Charles Bridge, Katarina Petrova, and keep your Parisian wit dry, Celeste. "
        "Three hundred and fifteen winters ago I stood three paces from my crimson wax pan while "
        "you tore open Hradcany's blood-debt registry and vanished across frozen river ice. "
        "Ludvik Kral told Europe for three centuries you broke that seal out of selfish greed. "
        "I am the last elder alive who actually read the sheet you burned before you ran.\n\n"
        "GABRIEL\n"
        "What sheet did she burn in 1712, Arch-Notary Kolarova?\n\n"
        "KOLAROVA\n"
        "A perpetual blood-bond servitude warrant drafted by Kral's predecessor to enslave a "
        "mortal Old Town master glass-gilder's guild family for three generations. "
        + sc(
            "M",
            "person_or_agent",
            "npc_milada_kolarova",
            50,
            {
                "location": "prague_charles_bridge_tower",
                "emotional": "granite_unsparing_calm -> piercing_historical_candor",
                "knowledge_gained": "revealed_katarinas_1712_registry_breakage_saved_a_mortal_prague_glazier_guild_family",
            },
            "Arch-Notary Milada Kolarova revealed the buried truth of 1712 before Gabriel, Celeste, and Neutral Observer Alois Gruber",
        )
        + "You shattered Hradcany's lock to free honest craftsmen, Katarina, and paid three "
        "centuries as a hunted ghost for refusing to trust ANY institution to stay clean! Now "
        "look at the bitter irony standing beneath this tower tonight: you walk back into Prague "
        "begging Hradcany to trust rotating mortal boards for the next three hundred years!\n\n"
        "CELESTE\n"
        "She did not beg a single bench from Savannah to Lake Geneva, Milada! She signed away her "
        "own lifetime vote, sat silent behind a wooden rail while unbought Southern citizens "
        "rewrote her charter, and stood beside me with my Beat One-Twenty censure bolted straight "
        "to my wool! Which brings us to your steel chest: are you playing padlock for Jaroslav "
        "Cerny next week?\n\n"
        "KOLAROVA\n"
        "I am nobody's padlock, Celeste, though statutory 1712 duty still binds my hand if both "
        "seals are lawfully invoked on the vault bench. Hear why I agreed to Director Gruber's "
        "lantern tonight instead: one hour ago impeached Ludvik Kral's Alpine remand counsel "
        "filed an emergency High Conclave petition demanding live video cross-examination on "
        "March twentieth! Kral is NOT sitting silent in Austrian iron while Prague decides 1712.\n\n"
        "GRUBER\n"
        "Observed cleanly under Neutral Constitutional standing, Arch-Notary Kolarova. Two rivers "
        "ratified without bending a single citizen, Dean Havlicek listens with open eyes, and "
        "Jaroslav Cerny stands cornered on his own floor. Do not waste your hard-won restraint "
        "inside Staromestska Klenotnice next week, Katarina Petrova; prove honest craft endures "
        "without masks, and March twentieth belongs to daylight."
    )

    beat_287 = {
        "turn_metadata": {
            "beat_id": 287,
            "scene_title": "The Arch-Notary's Lantern",
            "location_id": "prague_charles_bridge_tower",
            "in_world_timestamp": "2027-02-25T19:15:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 8:15 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 286 (2027-02-25T16:30:00Z) to Thu Feb 25, 2027 8:15 PM CET (19:15Z / 2:15 PM EST).",
            "why_cut_here": "Delivers Season 5 Act II's defining emotional revelation (why Katarina broke Prague 1712: to free a mortal glazier's guild family!) while warning that impeached Ludvik Kral's Alpine counsel just filed for March 20 live cross-examination.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kolarova tests whether Katarina's faith in mortal institutions is genuine after 1712's disillusionment, while Celeste presses whether Kolarova will trip Exception One for Cerny.",
                    "what_if_they_fail": "If Kolarova invokes the 1712 Golden Bull + Breakage Warrant cleanly inside Old Town Vault without Savannah matching Exception Two first, Cerny's 1848 dummy roll wins.",
                    "why_now": "Two hours after Cerny was cornered on St. Agnes Quay, and one hour after Kral's Alpine counsel filed for March 20 video cross-examination.",
                },
                "value_charge_flip": "1712_wound: ancient_shame -> redeemed_into_craft_lineage",
                "active_opposition_and_clock": "Prague 60-day Appeal + 10-day Old Town Vault Compact (58.25h / 240h) + armed Cerny Vault Echo + Kral's fresh March 20 Alpine cross-examination petition.",
                "someone_behaves_badly": "Milada Kolarova slices straight through any polite greeting, refusing bows and challenging Katarina on the brutal irony of trusting institutions after 1712.",
            },
            "core_problem": "The exact wound that drove Katarina into three centuries of velvet alibis in 1712 was saving ordinary craftspeople from corrupt institutional chains, making Season 5's non-dynastic charter the true completion of her 315-year circle.",
            "pressure_and_dilemma": "Kolarova respects Katarina's courage yet remains strictly bound by 1712 statute if Exception One is called on the vault bench next week.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "All three active Prague triggers (60-day Appeal, 10-day Old Town Vault Compact, and Cerny's armed Vault Ledger Echo) converge beneath Kolarova's candor and Kral's fresh March 20 Alpine video filing.",
                include_ratification=False,
                include_succession=False,
                include_vault_compact=True,
                include_cerny_echo=True,
            ),
            "who_knows_what": {
                "npc_milada_kolarova": {
                    "knows": ["Katarina broke the 1712 ledger to burn a mortal glazier-family enslavement warrant", "Kral's Alpine counsel filed for March 20 video cross-examination"],
                    "falsely_believes": ["Jaroslav Cerny is merely relying on strict procedural bars inside Old Town Vault"],
                    "hides": ["Quiet hope that Katarina's daylight craft proves Hradcany's 1712 Annex Four truly works"],
                    "must_not_know": ["That Katarina planted trg_s5_cerny_old_town_vault_ledger_echo on Cerny three hours ago or about Vaclav Novotny's 1848-NOV key"],
                },
                "npc_gabriel": {
                    "knows": ["Why Katarina truly broke Prague 1712 for the first time", "Kral's Alpine lawyers filed for March 20 video testimony"],
                    "falsely_believes": ["Next week's vault hearing will close the primary archival struggle cleanly before March 20"],
                    "hides": ["Profound, quiet awe realizing Katarina spent 315 years carrying a selfless crime without ever boasting of it"],
                    "must_not_know": ["What exact hidden card Ludvik Kral is preparing for March 20's Series Finale"],
                },
            },
            "cause_and_effect": "Beat 286 armed Cerny's vault echo and exposed Kolarova's two Exception One pieces -> Because Neutral Observer Alois Gruber hosts Kolarova's Bridge Tower parley revealing Katarina's 1712 glazier rescue and Kral's March 20 Alpine filing -> Katarina, Gabriel, and Celeste walk onto Mala Strana Balcony knowing the full stakes of both Old Town Vault and March 20.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Promise secretly to withhold Exception One and sabotage Cerny for Katarina.",
                    "original_chosen_reaction": "Reveal the buried 1712 glazier truth honestly while refusing to betray her own 1712 statutory office, warning Katarina squarely about Kral's Alpine petition instead.",
                    "new_light_reframe": "Keeps Kolarova's judicial integrity unbroken while completing Katarina's 315-year thematic circle.",
                    "voice_fingerprint_check": "Granite-clean, unsentimental archaic Bohemian jurist voice.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Demand a secret concession from Katarina in exchange for brokering the meeting.",
                    "original_chosen_reaction": "Hold the iron lantern calmly as Neutral Constitutional Observer and remind Katarina not to waste her hard-won restraint next week.",
                    "new_light_reframe": "Cements Gruber's dignified kingmaker arc across Season 5.",
                    "voice_fingerprint_check": "Measured, dry Viennese statesman elegance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three hundred and fifteen winters of unspoken solitary weight finally named aloud in clean snow beside the man who knows every scar she carries.",
                    "whole_life_pressure": "Cold Charles Bridge mist frosting her wool lapel as lantern gold catches her Beat 59 scarred palm.",
                    "sensory_perceptions": {
                        "sight": "Milada Kolarova's stern, unblinking gray eyes beside Alois Gruber's steady iron lantern and Celeste's fierce defense.",
                        "hearing": "The 1712 glass-gilder warrant spoken aloud for the first time in three centuries over muffled Vltava water.",
                        "touch_and_kinesthetics": "Gabriel's quiet shoulder rock-solid beside hers beneath the Gothic arch.",
                        "smell": "Cold river snow, lantern oil, and old stone.",
                        "taste": "Sharp Bohemian frost.",
                    },
                    "triggered_memories": ["The terrified Prague glass-gilder's workshop in winter 1712 and Helena's sunlit Bull Street gilt bench in 2026 linking across three centuries."],
                    "emotions": {"surface_emotion": "luminous_unflinching_stillness", "hidden_underlying_emotion": "profound_circle_closing_release"},
                    "needs": ["Protect Old Town Vault's unsealing cleanly next week and brace for Kral's March 20 video cross-examination"],
                    "intentions": "Return with Gabriel and Celeste to Mala Strana Balcony to wire Savannah and New Orleans before midnight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, fierce awe realizing Katarina carried 1712's true reason silently for three centuries without ever asking anyone for applause.",
                    "whole_life_pressure": "Cold bridge wind biting his cheek as he tracks Kolarova's warning about Ludvik Kral's Alpine lawyers.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes catching lantern light between Katarina's scarred palm and Kolarova's gloved hands.",
                        "hearing": "Kolarova stating plainly that Katarina broke Prague 1712 to free honest craftsmen.",
                        "touch_and_kinesthetics": "Warmth radiating steady between their wool sleeves in minus-five air.",
                        "smell": "Oil smoke and river frost.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Believing in Beat 1 that Katarina only ever looked out for her own escape boat."],
                    "emotions": {"surface_emotion": "quiet_reverent_steadiness", "hidden_underlying_emotion": "overwhelming_love_and_respect"},
                    "needs": ["Bring Katarina back out of the freezing arch to Mala Strana and link Savannah on the wire"],
                    "intentions": "Stand beside Katarina and Celeste on Mala Strana Balcony to brief Helena and Camille on everything.",
                    "internal_monologue": "A mortal glass-gilder's guild family in 1712. Three centuries she let all of Europe call her a selfish thief rather than boast about who she saved. No wonder Helena's Bull Street bench felt like home from night one.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Startled, unsentimental respect hearing the buried truth of 1712 straight from Milada Kolarova's lips.",
                    "whole_life_pressure": "Cold wind cutting across her un-signeted Beat 120 lapel as she weighs Kral's March 20 Alpine filing.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing utterly composed while 315 years of slander dissolves under a single bridge lantern.",
                        "hearing": "Alois Gruber reminding Katarina calmly to keep her restraint sharp.",
                        "touch_and_kinesthetics": "Gloved fingers resting steady on her wool pocket holding Exception Two's copy.",
                        "smell": "Lantern oil and Vltava ice.",
                        "taste": "Cold frost.",
                    },
                    "triggered_memories": ["Hunting Katarina across European ports for centuries without ever knowing what sheet burned in 1712."],
                    "emotions": {"surface_emotion": "fierce_paris_loyalty", "hidden_underlying_emotion": "quiet_humbled_awe"},
                    "needs": ["Prepare her own 1712 testimony for Old Town Vault and March 20"],
                    "intentions": "Stand beside Katarina and Gabriel on Mala Strana Balcony tonight to report cleanly to Savannah.",
                    "internal_monologue": "Four centuries I chased her across Europe assuming she broke 1712 for pride, and all along she burned a servitude warrant to free a glazier's family. Wait until Tomas Havlicek hears both of us swear that under oath.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Bitter six-century venom nursing one last constitutional ambush from inside deep Alpine iron.",
                    "whole_life_pressure": "Cold iron remand cuffs chafing his wrists as his Alpine counsel confirms filing receipt from Lake Geneva.",
                    "sensory_perceptions": {
                        "sight": "Gray Alpine concrete walls and a crisp stamped High Conclave filing receipt passed beneath steel bars.",
                        "hearing": "High mountain wind howling past narrow ventilation slits.",
                        "touch_and_kinesthetics": "Heavy consecrated iron links cold across his forearms.",
                        "smell": "Wet concrete and lamp tallow.",
                        "taste": "Bitter iron dust.",
                    },
                    "triggered_memories": ["Bleeding on Tybee limestone while Henrik Lindholm measured his chipped 1714 die."],
                    "emotions": {"surface_emotion": "glacial_malicious_patience", "hidden_underlying_emotion": "obsessive_desire_to_drag_katarina_down_on_march_20"},
                    "needs": ["Force live March 20 High Conclave cross-examination if Old Town Vault fails to stop Savannah"],
                    "intentions": "Wait inside Alpine iron for March 20's live feed while Cerny fights inside Old Town Vault next week.",
                    "internal_monologue": "Let Havlicek play fair scholar and let Gruber play neutral tourist. If Cerny's dummy roll fails next week, March twentieth puts my face straight onto Prague's High Conclave wall.",
                    "offscreen_activity": "From Geneva's deep Alpine remand wing, impeached Ludvik Kral signs his emergency petition demanding live video cross-examination at March 20's Final High Conclave.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_287_script},
        "player_handoff": {
            "active_dilemma": "Arch-Notary Milada Kolarova has finally revealed the mortal glazier-guild truth of 1712 and warned that impeached Ludvik Kral filed for live March 20 video cross-examination.",
            "prompt": "Stepping out onto your snow-rimmed Mala Strana iron balcony above the Vltava at 10:50 PM CET beside Gabriel and censured Celeste to close Season 5 Act II on live wire with Savannah and New Orleans, how do you frame the road into Old Town Vault and March 20?",
        },
    }

    # =========================================================================
    # BEAT 288: Prague Mala Strana Balcony - Winter Bells Over the Vltava
    # =========================================================================
    move_288 = (
        "Advancing two hours and thirty-five minutes to Thursday night, February 25, 2027 at "
        "10:50 PM CET (4:50 PM EST / 3:50 PM CST) on our snow-rimmed Mala Strana iron balcony "
        "overlooking dark Vltava water and floodlit Hradcany Castle, I set Gabriel's closed Beat 1 "
        "silver pocket watch, Marcel's Bay Street flask, our simultaneously ratified Bi-River "
        "Charter, Frau Ingrid Steiner's 1996 St. Vitus four-petal rubbing, Vaclav Novotny's "
        "1848-NOV colophon key, and our cream Exception Two card cleanly along the frosted rail. "
        "Standing wholly unmasked under my sole true legal name with all three permanent scars "
        "honest in winter lantern light beside Gabriel and censured Celeste, I open the live "
        "transatlantic speaker to Savannah and New Orleans as Prague's eleven-o'clock bells begin "
        "ringing across frozen stone."
    )

    beat_288_script = (
        "EXT. PRAGUE MALA STRANA IRON BALCONY - WINTER NIGHT (THURSDAY, FEB 25, 2027 - 10:50 PM CET / 4:50 PM EST / 3:50 PM CST)\n\n"
        "Snow dust glitters across frosted iron facing floodlit Hradcany Castle and Old Town Spire "
        "across black Vltava swells. Along the rail sit Gabriel's closed Beat 1 silver watch, "
        "Marcel's Bay Street flask, the certified Bi-River Charter, Ingrid Steiner's 1996 St. "
        "Vitus rubbing, Vaclav Novotny's 1848-NOV colophon key, and the cream Exception Two card "
        "beside the glowing transatlantic speaker uniting Savannah and New Orleans. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "prague_malostranska_balcony",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "luminous_unflinching_stillness -> unmasked_prague_act_2_sovereign_readiness",
            },
            "Katarina Petrova closed Season 5 Act II unmasked over the Vltava with both Atlantic clocks retired and three Prague triggers poised for Act III",
        )
        + "\n\nHELENA (V.O.)\n"
        "Four-fifty afternoon light on Bull Street, you three, and Savannah's first rotating mortal "
        "board just approved our spring craft apprenticeships without one immortal vote in the "
        "room! Margot, Marcel, Arthur, Owen, Raymond, Lukas, and Frau Steiner are raising cider "
        "right beside Beat Sixty-Four's bolted brass sill, and unbought Harriet Hollis wired "
        "Charleston's clean quarterly ledger ten minutes ago! Wait until you hear what Ingrid says "
        "about Milada Kolarova's 1712 glass-gilder warrant!\n\n"
        "INGRID (V.O.)\n"
        "Three hundred fifteen years ago you broke Prague's iron lock to save honest glaziers, "
        "Katarina Petrova, and this week my old guild friend Vaclav Novotny handed you 1848-NOV "
        "in broad daylight without a hair on his head disturbed! That is what real craft builds "
        "when nobody hides behind velvet!\n\n"
        "CAMILLE (V.O.)\n"
        "New Orleans stands bolted inviolate right beside Savannah: Tulane's Bayou St. John "
        "Ironwork Chair cleared our first grant docket clean today! Eight days left on Old Town "
        "Vault's Dual-Key Compact, twenty-three days to March twentieth, and not a single "
        "innocent mortal compelled across two hundred eighty-eight beats!\n\n"
        "Beside Katarina on frosted Prague stone, censured Celeste adjusts her plain charcoal "
        "Beat 120 lapel with sharp, unrepentant Parisian steel.\n\n"
        "CELESTE\n"
        "My 1919 Paris bank breathes free, my Beat One-Twenty censure stays nailed spotless to my "
        "coat, and Exception Two sits dry in my glove waiting for Jaroslav Cerny's outer tray "
        "next week! Let impeached Ludvik Kral file every Alpine video petition he likes; both "
        "living 1712 eyewitnesses are already standing on Prague stone.\n\n"
        "Tyn Church and St. Vitus Cathedral begin ringing eleven slow winter strokes across "
        "frozen river mist. Gabriel clicks his Beat 1 silver pocket watch shut beside Marcel's "
        "brass flask and touches neat rye softly against Katarina's glass as lantern gold catches "
        "her Beat 59 left-palm scar.\n\n"
        "GABRIEL\n"
        "Two rivers permanently ratified under unbought daylight, three hundred fifteen years of "
        "Prague silence finally spoken aloud, and three live boards set straight inside Old Town "
        "Vault for next week. No fire escapes, no velvet alibis, zero masks anywhere from "
        "Savannah to Bohemia. Drink with us above the Vltava, love; next week we unbolt 1712 "
        "for good.\n\n"
        "Dry Bohemian snow drifts softly across the frosted iron rail as the eleventh cathedral "
        "stroke rolls over floodlit Hradcany Castle.\n\n"
        "FADE OUT."
    )

    beat_288 = {
        "turn_metadata": {
            "beat_id": 288,
            "scene_title": "Winter Bells Over the Vltava",
            "location_id": "prague_malostranska_balcony",
            "in_world_timestamp": "2027-02-25T21:50:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 10:50 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h35m from Beat 287 (2027-02-25T19:15:00Z) to Thu Feb 25, 2027 10:50 PM CET (21:50Z / 4:50 PM EST / 3:50 PM CST).",
            "why_cut_here": "Closes Season 5 Act II (Chunk 20) with luminous balcony symmetry mirrored across the Atlantic onto snowy Prague above the Vltava, poised cleanly with 3 active Prague triggers for Act III (Chunk 21) and the Series Finale (Chunk 22).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah, New Orleans, and Prague's two living 1712 eyewitnesses unite across continents ahead of next week's Old Town Vault unsealing and March 20's Final High Conclave.",
                    "what_if_they_fail": "If Cerny's 1848 dummy roll and Kolarova's Exception One seals beat Exception Two inside Old Town Vault, Savannah loses Annex Four before March 20.",
                    "why_now": "Eight days remain on the 10-day Old Town Vault Dual-Key Compact (expiring Fri Mar 5) and 23 days to Sat Mar 20's Final High Conclave.",
                },
                "value_charge_flip": "season_5_momentum: defensive_ratification -> offensive_prague_reckoning",
                "active_opposition_and_clock": "Three active Prague triggers: trg_s5_prague_1712_founding_charter_appeal (Mar 20), trg_s5_prague_old_town_vault_dual_key_compact (Mar 5), and trg_s5_cerny_old_town_vault_ledger_echo (armed for Old Town Vault).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Savannah and New Orleans are permanently ratified in daylight, leaving only Prague's Old Town Vault unsealing and March 20's Final High Conclave (with Ludvik Kral's Alpine cross-examination) to finish 315 years of history.",
            "pressure_and_dilemma": "Executing Old Town Vault's unsealing cleanly in Act III without breaking Beat 163's open-cards oath or harming a single innocent Czech citizen while Neutral Observer Alois Gruber watches every move.",
            "active_triggers_and_rules_audit": _s5_act2_audits(
                "Season 5 Act II curtain closes with both Atlantic clocks cleanly retired and three active Prague triggers poised for Act III (Old Town Vault unsealing -> March 20 Final High Conclave).",
                include_ratification=False,
                include_succession=False,
                include_vault_compact=True,
                include_cerny_echo=True,
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Savannah's first rotating mortal board approved spring craft apprenticeships", "Katarina broke Prague 1712 to free a mortal glass-gilder's guild family", "Exception Two sits dry with Gabriel and Celeste"],
                    "falsely_believes": ["Next week's Old Town Vault hearing is the last hard archival hurdle before March 20"],
                    "hides": ["Quiet longing to have Katarina and Gabriel back on Forsyth porch once Prague closes"],
                    "must_not_know": ["What specific surprise testimony impeached Ludvik Kral is preparing from Alpine iron for March 20"],
                },
                "npc_celeste": {
                    "knows": ["Both living 1712 eyewitnesses stand ready on Prague stone", "Kral's Alpine counsel petitioned for March 20 video cross-examination", "Her Beat 120 censure stays intact"],
                    "falsely_believes": ["Cerny will fold fast once 1848-NOV and Exception Two land in daylight"],
                    "hides": ["Deep, unsentimental pride standing beside Katarina where three centuries began"],
                    "must_not_know": ["Whether Dr. Tomas Havlicek holds a final constitutional test beyond Old Town Vault for March 20"],
                },
            },
            "cause_and_effect": "Beat 287 uncovered the buried 1712 glazier truth and Kral's March 20 Alpine petition -> Because Katarina, Gabriel, and Celeste unite with Savannah and New Orleans across the Vltava winter bells -> Season 5 Act II closes poised directly for Act III's Old Town Vault unsealing collision and Series Finale March 20 High Conclave.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Deliver a generic cheerleader speech over the phone.",
                    "original_chosen_reaction": "Connect Katarina's 1712 rescue of Prague glass-gilders straight to Vaclav Novotny's 1848-NOV colophon stamp today, framing honest craft as the unbroken thread across three centuries.",
                    "new_light_reframe": "Articulates the series' quiet emotional thesis without ever naming abstract frameworks aloud.",
                    "voice_fingerprint_check": "Grounded Viennese bookbinder warmth and clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete, unmasked alignment standing on snowy Prague iron facing Hradcany Castle with zero disguises, zero border bars, and a living non-dynastic legacy already flourishing four thousand miles west.",
                    "whole_life_pressure": "Cold Bohemian rye glass warming in her Beat 59 scarred left palm as Prague's eleven-o'clock bells fade across frozen water.",
                    "sensory_perceptions": {
                        "sight": "Floodlit Hradcany Castle rising pale above dark Vltava ice beside Gabriel's Beat 1 silver pocket watch, Marcel's brass flask, and the cream Exception Two card.",
                        "hearing": "Helena, Ingrid, and Camille's voices across the speaker mingling with Tyn Church and St. Vitus bells.",
                        "touch_and_kinesthetics": "All three permanent scars steady beneath dry wool as Gabriel's crystal rim touches hers.",
                        "smell": "Freezing snow, peat rye, and faint hearth pine.",
                        "taste": "Clean Kentucky rye.",
                    },
                    "triggered_memories": ["Forsyth Square Balcony in Beats 1, 64, 128, 192, 256, and 272 mirrored tonight across snowy Prague spires."],
                    "emotions": {"surface_emotion": "luminous_unmasked_sovereignty", "hidden_underlying_emotion": "quiet_certainty_that_honest_craft_endures"},
                    "needs": ["Execute Old Town Vault's unsealing cleanly in Act III and answer March 20's Final High Conclave"],
                    "intentions": "Step into Season 5 Act III ready to unbolt Staromestska Klenotnice in broad Geneva daylight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounded devotion standing beside Katarina in the exact city where five centuries of running started, now wholly free.",
                    "whole_life_pressure": "Marcel's Bay Street flask cool beside his closed Beat 1 silver pocket watch on frosted iron.",
                    "sensory_perceptions": {
                        "sight": "Lantern gold catching Katarina's Beat 59 palm scar against floodlit Hradcany towers.",
                        "hearing": "Eleven Prague cathedral bells rolling across dark Vltava ice.",
                        "touch_and_kinesthetics": "Cold iron balcony rail under one palm and warm crystal rye glass in the other.",
                        "smell": "Snow mist and clean rye.",
                        "taste": "Smooth Kentucky rye.",
                    },
                    "triggered_memories": ["Leaving Katarina's glass untouched on Forsyth rail in Beat 1 compared to raising Marcel's clean rye above the Vltava tonight."],
                    "emotions": {"surface_emotion": "serene_unbreakable_devotion", "hidden_underlying_emotion": "fierce_readiness_for_act_3"},
                    "needs": ["Stand shoulder to shoulder with Katarina and Celeste through Old Town Vault next week"],
                    "intentions": "Keep Novotny's 1848-NOV key and Exception Two ready for Old Town Vault's camera.",
                    "internal_monologue": "Savannah is standing on its own two feet, New Orleans is clear, Charleston stays unbought, and tonight we toast over the exact river where 1712 began. Next week we open that vault.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unsentimental Parisian pride standing beside Katarina on Prague stone after four centuries of rivalry transformed into equal accountability.",
                    "whole_life_pressure": "Her Beat 120 Two-Year Enforcement Censure intact on plain dark wool in freezing river air.",
                    "sensory_perceptions": {
                        "sight": "Floodlit Old Town spires and the cream Exception Two card dry beside Ingrid's 1996 St. Vitus rubbing.",
                        "hearing": "Eleven slow Bohemian bell strokes answering Savannah's laughter over the transatlantic speaker.",
                        "touch_and_kinesthetics": "Warm wool gloves folded calmly along frosted iron.",
                        "smell": "Coal frost and crisp winter air.",
                        "taste": "Clean rye warmth.",
                    },
                    "triggered_memories": ["Standing on Prague snow in 1712 thinking old power meant never answering to anyone."],
                    "emotions": {"surface_emotion": "crisp_fearless_poise", "hidden_underlying_emotion": "quiet_solidarity_with_katarina_and_gabriel"},
                    "needs": ["Speak 1712's complete truth beside Katarina inside Old Town Vault and on March 20"],
                    "intentions": "Deliver Exception Two cleanly next week without asking Geneva for a single day off her censure.",
                    "internal_monologue": "Let Ludvik Kral rattle his Alpine chains and let Jaroslav Cerny guard his 1848 dummy roll. Both living witnesses of 1712 are awake on Prague stone, and neither of us is hiding anymore.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Austere constitutional resolve watching Prague's eleven-o'clock bells count down toward Old Town Vault's unsealing.",
                    "whole_life_pressure": "Reviewing Ludvik Kral's emergency March 20 Alpine video petition beside Klara Dvorakova's integrity memo.",
                    "sensory_perceptions": {
                        "sight": "Snow drifting across Hradcany courtyard lanterns beneath his walnut library casement.",
                        "hearing": "St. Vitus Cathedral striking eleven across silent towers.",
                        "touch_and_kinesthetics": "Obsidian Hradcany seal cool against his fingertips.",
                        "smell": "Aged Bohemian leather, beeswax, and coal smoke.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Watching unbought Harriet Hollis cross-examine Savannah's board on live camera nine days ago."],
                    "emotions": {"surface_emotion": "solemn_impartial_vigilance", "hidden_underlying_emotion": "quiet_hope_that_annex_four_stands_intact"},
                    "needs": ["Oversee next week's Old Town Vault unsealing with absolute impartiality while answering Kral's March 20 video filing"],
                    "intentions": "Summon all five Hradcany seats, Neutral Observer Alois Gruber, Lake Geneva's lens, and both 1712 eyewitnesses into Staromestska Klenotnice next week.",
                    "internal_monologue": "Klara's memo warns me to inspect the outer vault tray personally, and Kral demands a March twentieth camera from Alpine iron. Next week inside Old Town Vault, Prague finally discovers what survived three centuries of dark.",
                    "offscreen_activity": "In Hradcany's walnut library, Dr. Tomas Havlicek reads Klara Dvorakova's integrity memorandum and sets the formal Old Town Vault unsealing hour for Act III (Chunk 21).",
                },
            ],
        },
        "screenplay_beat": {"script": beat_288_script},
        "player_handoff": {
            "active_dilemma": "Both Atlantic clocks are permanently retired and Savannah's first rotating mortal board is already governing; three active Prague triggers now converge on next week's Old Town Vault unsealing and March 20's Final High Conclave.",
            "prompt": "Entering Season 5 Act III (Chunk 21, Beats 289-304) as Staromestska Klenotnice's iron doors unbolt before six continents, how do you expose Cerny's 1848 dummy roll, answer Kolarova's Exception One seals, and authenticate original 1712 Annex Four?",
        },
    }

    return [
        (move_285, beat_285),
        (move_286, beat_286),
        (move_287, beat_287),
        (move_288, beat_288),
    ]



def build_chunk_20_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_273_to_276()
        + _build_beats_277_to_280()
        + _build_beats_281_to_284()
        + _build_beats_285_to_288()
    )


def _append_custom_chunk20_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Append curated Season 5 Act II (Beats 273-288) long-horizon multi-hop QA items onto
    benchmark_qa.jsonl while preserving all prior curated items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk20_items = [
        {
            "category": "unbought_charleston_audit_and_bi_river_amendments_273_278",
            "target_entity": "npc_harriet_hollis",
            "evidence_beats": [200, 238, 261, 273, 274, 277, 278],
            "question": (
                "Trace how unbought Harriet Hollis and Commissioner Eleanor Rutledge reshaped "
                "Savannah and New Orleans's Three-Tier Public Custodianship Charter across "
                "Beats 273-278 while preserving Harriet's strict personal independence from "
                "Katarina Petrova."
            ),
            "ground_truth": {
                "concrete_amendments": "In Beat 273 Harriet caught the soft-lobbying loophole in Clause Five and demanded a 1-year cooling-off gap plus public attendance log; in Beat 274 Harriet and Eleanor physically audited Whitaker Archive in Savannah (Harriet bringing her own steel thermos and refusing a handshake) and stapled two binding amendments into Article Six: Zero Immortal Presence in Deliberative Executive Session and Local Majority Parity, breaking Tulane Dean Arlene Fontenot's Louisiana finance deadlock.",
                "eleventh_hour_snag_and_ratification": "In Beat 276 Harriet's dawn audit caught an obscure 1884 $18,500 Chatham municipal trust-bonding fee that Marcel, Owen, Margot, and Tulane cleared purely from living guild dues (Beat 277), after which Harriet pressed Charleston's independent brass audit seal during Tue Feb 16's simultaneous 11:00 AM EST / 10:00 AM CST ratification ('square on the books, not friends') in Beat 278.",
            },
        },
        {
            "category": "dual_atlantic_clock_retirement_feb_16_and_feb_19_2027",
            "target_entity": "trg_s5_bi_river_public_custodianship_ratification_bond",
            "evidence_beats": [254, 271, 277, 278, 279],
            "question": (
                "Identify the exact dates, beats, and legal outcomes retiring BOTH "
                "trg_s5_bi_river_public_custodianship_ratification_bond AND "
                "trg_s5_eighth_seat_perpetual_succession_covenant cleanly to expired in Season 5 Act II."
            ),
            "ground_truth": {
                "ratification_bond_retired": "Beat 278 (Tue Feb 16, 2027, 11:00 AM EST / 10:00 AM CST): Georgia Superior Court (Savannah) and Orleans Parish Civil Code Section 1971 (New Orleans) executed simultaneous wet-ink ratification with zero abstentions under Charleston's unbought audit seal, extinguishing Cerny's Statute Six bar and retiring trg_s5_bi_river_public_custodianship_ratification_bond to expired while binding Prague to unbolt Old Town Vault.",
                "succession_covenant_retired": "Beat 279 (Fri Feb 19, 2027, 11:15 AM EST): On the exact 30th day, Senior Assessor Henrik Lindholm entered final harmonized Geneva certification retiring Clarisse Bouchard's 1791 Perpetual Succession Covenant (trg_s5_eighth_seat_perpetual_succession_covenant) permanently to expired, leaving Savannah's inaugural rotating mortal board governing Bull Street while Katarina and Gabriel departed for Prague.",
            },
        },
        {
            "category": "alois_gruber_neutral_escort_and_prague_1712_elders_275_283",
            "target_entity": "npc_alois_gruber",
            "evidence_beats": [258, 271, 275, 281, 282, 283, 287],
            "question": (
                "Explain Director Alois Gruber's exact strategic motive as Neutral Constitutional "
                "Observer escorting Katarina, Gabriel, and censured Celeste into Prague (Beats "
                "275-287) and identify Prague's three key 1712 bench figures."
            ),
            "ground_truth": {
                "gruber_neutral_motive": "Gruber kept his Neutral Safe-Transit Escort word aboard his private Vienna-to-Prague diplomatic rail coach (Beat 281) out of lucid Viennese self-interest: if Hradcany's 1712 hardliners crush Savannah on March 20, Prague reasserts shadow-veto authority over every European house including Vienna.",
                "prague_three_chairs": "Dr. Tomas Havlicek (390, principled Constitutional Dean shaken by Savannah's unbought vote), Senior Bursar Jaroslav Cerny (465, hardline keeper of Old Town Vault's iron keys who swapped an 1848 dummy roll into the outer tray), and Arch-Notary Milada Kolarova (440, stern 1712 eyewitness who held the crimson wax pan in 1712 and guards the 1712 Golden Bull Seal).",
            },
        },
        {
            "category": "uncompelled_craft_chain_ingrid_dvorakova_novotny_280_285",
            "target_entity": "obj_novotny_1848_colophon_key",
            "evidence_beats": [262, 264, 269, 280, 282, 284, 285],
            "question": (
                "Trace how wholly uncompelled archival integrity across Klara Dvorakova, Frau "
                "Ingrid Steiner, and Czech Master Bookbinder Vaclav Novotny exposed Jaroslav "
                "Cerny's secret 1848 dummy roll swap without compelling a single innocent mortal."
            ),
            "ground_truth": {
                "dvorakova_whistleblow": "Wholly clear-headed since Beat 269 and still refusing Katarina's friendship on Staromestska stone (Beat 282), Klara Dvorakova caught Cerny swapping an intact 1848 three-statute copy into Old Town Vault's outer tray and slipped an anonymous Staromestska cursive warning under Celeste's Mala Strana door at dawn (Beat 284).",
                "ingrid_to_novotny_proof": "Honoring Frau Ingrid Steiner's Beat 280 Celetna Street address and strict daylight-craft rule, Katarina visited uncompelled 67-year-old Master Bookbinder Vaclav Novotny with Ingrid live on audio (Beat 285); Novotny freely shared his grandfather's hidden blind-stamped 1848-NOV pasteboard colophon key and Old Town Vault's 1712 lintel motto ('Stara Mesta Nezapominaji').",
            },
        },
        {
            "category": "katarina_1712_prague_breakage_true_motive_and_kral_petition_287",
            "target_entity": "npc_milada_kolarova",
            "evidence_beats": [20, 23, 39, 60, 252, 281, 287],
            "question": (
                "What buried historical truth about Katarina Petrova's 1712 Prague registry "
                "breakage did Arch-Notary Milada Kolarova reveal beneath Prague's Old Town Bridge "
                "Tower in Beat 287, and what new March 20 threat emerged from Alpine iron?"
            ),
            "ground_truth": {
                "true_1712_motive": "Arch-Notary Milada Kolarova revealed before Gabriel, Celeste, and Neutral Observer Alois Gruber that Katarina did NOT break Hradcany's 1712 registry for selfish greed as Ludvik Kral claimed for three centuries: she tore it open to burn a perpetual blood-bond servitude warrant drafted to enslave a mortal Old Town master glass-gilder's guild family for three generations.",
                "kral_march_20_filing": "Kolarova warned that impeached Ludvik Kral's Alpine remand counsel just filed an emergency High Conclave petition demanding live video cross-examination at March 20's Final High Conclave.",
            },
        },
        {
            "category": "season_5_act_2_two_new_prague_triggers_and_open_cards_oath_283_288",
            "target_entity": "trg_s5_cerny_old_town_vault_ledger_echo",
            "evidence_beats": [163, 283, 285, 286, 288],
            "question": (
                "List all three active Season 5 triggers entering Chunk 21 (Beat 289+), including "
                "both newly planted Prague Act II triggers, and verify how Katarina honored Beat "
                "163's open-cards oath and zero innocent mortal compulsion across all 288 beats."
            ),
            "ground_truth": {
                "three_active_triggers": [
                    "trg_s5_prague_1712_founding_charter_appeal (60-day Final High Conclave Appeal, 23 days left to Sat Mar 20, 2027)",
                    "trg_s5_prague_old_town_vault_dual_key_compact (10-day / 240h Prague Old Town Vault Annex Four verification compact planted Beat 283, expiring Fri Mar 5, 2027)",
                    "trg_s5_cerny_old_town_vault_ledger_echo (planted Beat 286 strictly on culpable 465yo immortal Bursar Jaroslav Cerny along deserted St. Agnes Quay with zero mortals within 4 blocks)",
                ],
                "open_cards_and_exceptions": "In Beat 285 Katarina wrote Exception Two ('Vltava, St. Vitus, Four Petals Unbroken') onto a cream card, read it aloud onto Helena and Ingrid's Savannah wire, and placed physical custody into Gabriel and Celeste's hands prior to Beat 286; Cerny confirmed Arch-Notary Kolarova already holds both Exception One pieces (1712 Hradcany Golden Bull Seal + Katarina's original 1712 Crimson Breakage Warrant) ahead of Act III.",
            },
        },
        {
            "category": "season_5_act_2_scars_censure_intimacy_and_vltava_symmetry_288",
            "target_entity": "prague_malostranska_balcony",
            "evidence_beats": [1, 59, 64, 119, 120, 182, 251, 272, 276, 284, 288],
            "question": (
                "Verify how Chunk 20 (Beats 273-288) maintains every permanent scar, safe-conduct, "
                "Celeste's Beat 120 censure, 50/50 adult intimacy pacing (Beats 276 & 284), and "
                "the Vltava balcony mirror closing Season 5 Act II (Beat 288)."
            ),
            "ground_truth": {
                "permanent_invariants": "Katarina Petrova stands solely under her true legal name carrying Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries his Beat 59 silver rib scar; both hold irrevocable European safe-conduct; Celeste's 1919 Paris bank stays free while her Beat 120 Two-Year Enforcement Censure stays scrupulously intact even after refusing early amnesty against Cerny's Statute Six challenge (Beat 275); all three sanctuaries and the 18,000 oz endowment stay inviolate.",
                "intimacy_and_act2_curtain": "Beats 276 (Forsyth gallery Sun Feb 14 night -> Mon Feb 15 dawn) and 284 (Prague Mala Strana inn Tue Feb 23 night -> Wed Feb 24 dawn) balance non-graphic soft-erotic adult prose with crisp HBO fade-to-black; Beat 288 mirrors Forsyth Balcony onto snowy Mala Strana Balcony overlooking floodlit Hradcany Castle under eleven Vltava cathedral bells with Savannah's first rotating mortal board already governing live on the speaker.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk20_items:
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


def _write_chunk_21_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_21_handoff.md launching Season 5 (FINAL SEASON) Act III (Chunk 21, Beats 289-304)
    with a crisp Season 5 Act II Complete Ledger and deterministic Beat 288 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=21,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    act3_banner = """# Season 5 (FINAL SEASON) Act III Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 21, Beats 289-304)

## Season 5 Act II Complete Ledger (Beats 273-288 Settled - 288 Cumulative Beats!)
- **What Just Happened in Season 5 Act II (Wed Feb 3, 2027 10:15 AM EST -> Thu Feb 25, 2027 10:50 PM CET):**
  - **Unbought Charleston Audit & Genuine Democratic Friction (Beats 273-276):** Sitting behind the non-voting gallery rail under her wet-ink Sunset Clause, Katarina watched **unbought Harriet Hollis** and **Commissioner Eleanor Rutledge** take a crimson pencil to the draft charter, exposing a soft-lobbying gap in Clause Five while Tulane's finance trustees balked over local veto parity and Louisiana's 10-day public posting rule (Beat 273). On Saturday Feb 6, Harriet drove down to Whitaker Archive in person (bringing her own steel thermos, keeping Katarina by the window, and refusing a farewell handshake) and stapled **Zero Immortal Presence in Deliberative Executive Session** plus **Local Majority Parity** into Article Six, unlocking Tulane Dean Arlene Fontenot and Orleans Parish (Beat 274). On Friday Feb 12, **Neutral Observer Alois Gruber** transmitted Vienna's Monday Feb 22 diplomatic rail escort protocol while warning that Prague's two surviving 1712 elders (**Senior Bursar Jaroslav Cerny, 465** and **Arch-Notary Milada Kolarova, 440**) invoked **1712 Statute Six** targeting **censured Celeste's** Beat 120 censure unless ratification passed with zero abstentions, as Celeste fiercely refused early amnesty (Beat 275). After an earned hearthlit Sunday eve fading into Monday dawn, Harriet caught an obscure 1884 `$18,500` Chatham County municipal bonding fee requiring pure living mortal guild dues inside 27 hours (Beat 276).
  - **Simultaneous Bi-River Ratification & Both Atlantic Clocks Retired (Beats 277-280):** On Tuesday Feb 16, Savannah and New Orleans's uncompelled guilds (**Marcel, Owen, Margot, Tulane**) cleared the `$18,500` fee honestly with zero immortal cash while **Helena** and **Camille** passed Harriet's thirty-year municipal-sale test using **Frau Ingrid Steiner's** three-key preservation easement (Beat 277). At **11:00 AM EST / 10:00 AM CST sharp**, Georgia Superior Court, Orleans Parish Civil Code Section 1971, and unbought Charleston's Coastal Civic Audit Seat ratified simultaneously with zero abstentions, **retiring `trg_s5_bi_river_public_custodianship_ratification_bond` cleanly to `expired`** and legally binding Prague to unbolt Old Town Vault (Beat 278). On Day 30 (Fri Feb 19), Lake Geneva certified final filing **retiring `trg_s5_eighth_seat_perpetual_succession_covenant` cleanly to `expired`**, leaving Helena to chair Savannah's inaugural rotating mortal board while handing Katarina certified copies of Ingrid's 1996 four-petal St. Vitus rubbing (Beat 279). On Forsyth Balcony Saturday twilight, Ingrid gifted Katarina the Celetna Street address of her 1996 Czech guild peer **Master Bookbinder Vaclav Novotny** under a strict daylight-craft rule, and Marcel gave Gabriel a clean Bay Street rye flask (Beat 280).
  - **Return to Snowy Prague & Two New Active Prague Triggers (Beats 281-288):** Aboard **Neutral Observer Alois Gruber's** Vienna-to-Prague diplomatic rail car (Mon Feb 22), Gruber candidly mapped Hradcany's three chairs (**Havlicek, Cerny, Kolarova**) alongside **censured Celeste** (Beat 281). Stepping back onto snowy Prague cobbles openly after 315 winters, Katarina faced **Dr. Tomas Havlicek** and stiff, wholly clear-headed **Magistra Klara Dvorakova** (who refused Georgia smiles yet vowed not to let Cerny disgrace the stacks) (Beat 282). Inside **Hradcany Carolinum Cloister** (Tue Feb 23), **Milada Kolarova** killed Cerny's Statute Six bar on calendar law while Havlicek, Lindholm, Gruber, Katarina, and Celeste co-entered **`trg_s5_prague_old_town_vault_dual_key_compact`** (10-day / 240h clock expiring Fri Mar 5, 2027), as Cerny's sudden smug calm betrayed a rigged vault tray (Beat 283). After an unmasked Mala Strana hearthlit night fading into Wednesday dawn, Celeste brought Dvorakova's autonomous whistleblow slip exposing Cerny's swap of an intact 1848 three-statute copy into Old Town Vault's outer tray (Beat 284). Visiting uncompelled 67-year-old **Master Bookbinder Vaclav Novotny** on Celetna Street with Ingrid live on audio, Katarina gained his grandfather's hidden **`1848-NOV`** pasteboard colophon proof plus Old Town Vault's 1712 lintel motto (*"Stara Mesta Nezapominaji"*), then honored **Beat 163's open-cards oath** verbatim by placing Exception Two (**`"Vltava, St. Vitus, Four Petals Unbroken"`**) into Gabriel and Celeste's hands live on Savannah's wire (Beat 285). Along deserted St. Agnes Convent Quay (Thu Feb 25, Gabriel holding zero Czech mortals within 4 blocks), Katarina planted **`trg_s5_cerny_old_town_vault_ledger_echo`** strictly on culpable 465-year-old immortal **Jaroslav Cerny**, learning Kolarova already locked both Exception One 1712 pieces inside steel (Beat 286). Beneath Prague's **Old Town Bridge Tower**, **Alois Gruber** hosted a piercing neutral parley with **Arch-Notary Milada Kolarova**, who finally spoke the buried truth of 1712 (Katarina broke Prague's ledger to burn a servitude warrant enslaving a mortal glass-gilder's guild family!) while warning that impeached **Ludvik Kral's Alpine counsel** just petitioned for live video cross-examination on March 20 (Beat 287). Season 5 Act II closed on snowy **Mala Strana Balcony** above the Vltava under eleven cathedral bells while Savannah's first rotating mortal board celebrated spring craft apprenticeships live across the sea (Beat 288)!

## Active Season 5 Triggers Entering Chunk 21 (Beat 289+)
1. **`trg_s5_prague_1712_founding_charter_appeal` (60-Day / 1440h Clock):** Prague's Final 1712 Hradcany Founding-Charter High Conclave Appeal (~23 days remaining to Sat Mar 20, 2027), now joined by Ludvik Kral's Alpine video cross-examination petition!
2. **`trg_s5_prague_old_town_vault_dual_key_compact` (10-Day / 240h Clock):** Prague Old Town Vault (`Staromestska Klenotnice`) unsealing & physical verification of original brass-bound Hradcany 1712 Annex Four plus dual sworn 1712 eyewitness testimony from Katarina Petrova and censured Celeste (~8 days remaining to Fri Mar 5, 2027).
3. **`trg_s5_cerny_old_town_vault_ledger_echo` (Armed Conditional Compulsion on Culpable 465yo Immortal Jaroslav Cerny):** Fires inside Old Town Vault if Cerny presents the 1848 three-statute dummy roll; Exception One = 1712 Hradcany Golden Bull Seal + Katarina's original 1712 Crimson Breakage Warrant (held by Arch-Notary Milada Kolarova); Exception Two = `"Vltava, St. Vitus, Four Petals Unbroken"` beside Ingrid Steiner's 1996 St. Vitus rubbing & Vaclav Novotny's `1848-NOV` colophon key (already held in writing by Gabriel & Celeste!).
4. *(Cleanly retired to `expired` in Chunk 20: `trg_s5_bi_river_public_custodianship_ratification_bond` at Beat 278 AND `trg_s5_eighth_seat_perpetual_succession_covenant` at Beat 279!)*

## Permanent Costs, Scars & Hard Invariants Entering Season 5 Act III (Beat 289+)
- **Zero innocent mortals compelled across all 288 beats** (every mortal across Savannah, New Orleans, Charleston, Rotterdam, Antwerp, Geneva, Vienna, and Prague including Pan Vaclav Novotny remains 100% uncompelled).
- **Katarina Petrova & Gabriel:** Standing openly on Prague stone under sole true legal names with irrevocable European safe-conduct and wet-ink Immortal Advisory Sunset Clause (barred from mortal board executive sessions!); Katarina carries Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries Beat 59 silver rib scar.
- **Celeste de Montclair:** Freed 1919 Paris bank intact; **Beat 120 Two-Year Enforcement Censure stays scrupulously intact** (having fiercely refused early amnesty); seated as living 1712 Prague eyewitness beside Katarina.
- **All Sanctuaries & Endowments Permanently Inviolate & Self-Governing:** Savannah's first rotating mortal board is already governing Bull Street & Whitaker Archive; Camille's 1842 Gulf Sanctuary Annex & Tulane Ironwork Chair are operating cleanly; 18,000 oz Bi-River Endowment and Harriet Hollis's `$1,230,000` Charleston Marine Safety Fund stand untouched (with Harriet still squarely unbought!).

---

"""
    out_path.write_text(act3_banner + base_md, encoding="utf-8")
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
    if engine.beat_count != 272:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_19.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 272, (
        f"Expected Chunk 19 checkpoint at beat_count == 272, got beat_count == {engine.beat_count}."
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

    beats = build_chunk_20_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 20 (Beats 273-288), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_20_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=273):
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
        chunk_20_records.append(rec)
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

    # Write chunk_20_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_20_jsonl = OUT_DIR / "chunk_20_beats.jsonl"
    with chunk_20_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_20_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp Season 5 Act II chronicle summary for Chunk 20 (Beats 273-288)
    engine.arc_summaries.append({
        "chunk": 20,
        "beat_range": "273-288",
        "in_world_span": "2027-02-03T15:15:00Z -> 2027-02-25T21:50:00Z",
        "summary": (
            "Unbought Charleston auditor Harriet Hollis and Commissioner Eleanor Rutledge audited "
            "Whitaker Archive in person, stapling Zero Immortal Presence in Deliberative Executive "
            "Session and Local Majority Parity into Article Six to unlock Tulane and catch an 1884 "
            "$18,500 Chatham municipal bonding fee cleared wholly by living guild dues. On Tuesday "
            "Feb 16 at 11:00 AM EST / 10:00 AM CST, Savannah, New Orleans, and Charleston executed "
            "simultaneous wet-ink ratification with zero abstentions, retiring "
            "trg_s5_bi_river_public_custodianship_ratification_bond (Beat 278), followed on Day 30 "
            "(Fri Feb 19) by Lake Geneva retiring trg_s5_eighth_seat_perpetual_succession_covenant "
            "(Beat 279). Neutral Constitutional Observer Alois Gruber escorted Katarina, Gabriel, "
            "and censured Celeste by diplomatic rail from Vienna onto snowy Prague stone after 315 "
            "winters, where Dr. Tomas Havlicek and Arch-Notary Milada Kolarova co-entered 10-day "
            "trg_s5_prague_old_town_vault_dual_key_compact (Beat 283). After wholly clear-headed "
            "Klara Dvorakova exposed Bursar Jaroslav Cerny's 1848 dummy roll swap and uncompelled "
            "Czech Master Binder Vaclav Novotny shared his 1848-NOV colophon proof, Katarina "
            "honored Beat 163's open-cards oath and planted trg_s5_cerny_old_town_vault_ledger_echo "
            "strictly on culpable immortal Cerny (Beat 286), before Milada Kolarova revealed the "
            "buried 1712 Prague glass-gilder rescue and Ludvik Kral's March 20 Alpine cross-"
            "examination petition beneath Charles Bridge Tower (Beat 287), closing Act II above the "
            "Vltava (Beat 288)."
        ),
    })

    # Save deterministic cumulative checkpoint (288 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk20_qa(qa_path, preserved_curated)
    assert total_qa_items >= 780, f"Expected >= 780 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_21_handoff(engine, OUT_DIR / "chunk_21_handoff.md")

    chunk_20_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s5_prague_1712_founding_charter_appeal",
        "trg_s5_prague_old_town_vault_dual_key_compact",
        "trg_s5_cerny_old_town_vault_ledger_echo",
    ], f"Unexpected active triggers at Beat 288: {active_triggers}"
    assert "trg_s5_bi_river_public_custodianship_ratification_bond" in expired_triggers, (
        "Expected trg_s5_bi_river_public_custodianship_ratification_bond to be cleanly expired!"
    )
    assert "trg_s5_eighth_seat_perpetual_succession_covenant" in expired_triggers, (
        "Expected trg_s5_eighth_seat_perpetual_succession_covenant to be cleanly expired!"
    )
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    summary = {
        "status": "SUCCESS",
        "season_5_act_2_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_20_visible_words": chunk_20_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "screenplay_en_dashes": sp_en_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "retired_chunk_20_triggers": [
            "trg_s5_bi_river_public_custodianship_ratification_bond",
            "trg_s5_eighth_seat_perpetual_succession_covenant",
        ],
        "planted_chunk_20_triggers": [
            "trg_s5_prague_old_town_vault_dual_key_compact",
            "trg_s5_cerny_old_town_vault_ledger_echo",
        ],
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "chunk_20_beats_jsonl": str(chunk_20_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_21_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
