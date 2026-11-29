"""Build Chunk 21 -- Season 5 (FINAL SEASON) Act III: Kalends of April & The Road to May Fourth (Beats 289-304)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 20 Season 5 Act II checkpoint
(`beat_count == 288` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 20 if needed), advances 16 sequential beats
(Beats 289-304) monotonically from Tuesday, Mar 30, 2027 (8:30 AM) across
Isabel Morales's 6:00 AM GMT Fleet Street Jersey bombshell, Clive Redfern's
Bar-standards fury at Lincoln's Inn, the Thursday, April 1, 2027 Kalends of
April climax in Royal Courts of Justice Chancery Court 14 (freezing Giles
Harbison's Jersey shell Lombard Wharf Factors with UK Serious Fraud referral,
settling Bernard Troughton and legitimate domestic creditors onto Sir Edward
Markham's 100p direct Kent civic-receiver stream, and releasing Phase Two
glazing so Gareth Pym lifts the first beveled glass onto Beatrice Ashworth's
oak rafters), Colin Langford's final Whitehall Origin Audit certifying
Francis Langford's 163-year probation honored in daylight (cleanly retiring
ALL 4 London/Kent April 1 clocks to `expired`), and their return home to
Virginia spring -- where Vivienne Hargrave sets limestone window sills and
heart-pine rafters at Alderbrook on her own 5-year budget, Councilman Calvin
Briggs raises his principled Pillar Three local-accountability constitutional
challenge, Tessa Whitmore drafts Seven-House Reciprocal Chancery Accountability
Parity, and Blue Ridge Corridor Land Group's 45% turnout-suppression blitz
sets the exact stage for the GRAND SERIES FINALE (May 4, 2027, Chunk 22)
on Thursday, Apr 29, 2027 at 10:45 PM -- exactly six months to the day,
weekday, and minute after Beat 1!

Validates every beat with zero errors, zero warnings, 350-500 visible screenplay
words, and >=0.80 dialogue ratio, folds world/mind/narrative state
deterministically, extends the unbroken zero-compulsion honor streak from 224
to 240 consecutive beats across Seasons 2, 3, 4, and 5 Acts I-III, preserves
every permanent real cost intact, cleanly retires 4 London/Kent April 1
triggers to `expired`, plants 2 tightly plotted Season 5 Act III conditional
triggers (`trg_bramwell_pillar_three_sovereignty_amendment` and
`trg_may4_bramwell_centennial_ballot_reckoning`), appends a Season 5 Act III
chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (304 cumulative beats)
  - beats.jsonl (304 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 304 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-21 cross-season QA items)
  - chunk_22_handoff.md (GRAND SERIES FINALE Launchpad for Beats 305-320)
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


def _audit_triggers(
    active_ids: list[str],
    overrides: dict[str, tuple[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Build explicit audit entries for the exact active trigger set entering a beat."""
    ov = overrides or {}
    defaults: dict[str, tuple[list[str], str, str]] = {
        "trg_vervain_immunity_gate": (
            ["npc_clara", "npc_sheriff_martha"],
            "active_latent",
            "Whitehall archivists, Beatrice Ashworth, Vivienne Hargrave, Colin Langford, and rotating coastal custodians maintain hereditary vervain discipline while Clara stands wholly unshielded and English/Virginia court, tradesman, press, and municipal mortals remain unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian maintains unbroken zero compulsion across every unshielded mortal in London, Kent, Goochland, and Bramwell Crossing (Master Philip Harlowe, Clive Redfern, Bernard Troughton, Gareth Pym, Sir Edward Markham, Isabel Morales, Tessa Whitmore, Councilman Calvin Briggs, Russell Dalton, Walter Hollis, Sheriff Harlan, Mayor Odom) with Clara's 'Close the ledger' live.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One stays bolted untouched in Bramwell Crossing beside 312 municipal waterworks acres, 84 north-orchard public river-trail acres, and $700,000 in public endowments.",
        ),
        "trg_london_thames_solent_liquidation_1864_ledger": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch", "npc_isabel"],
            "firing",
            "Final countdown to Thursday, April 1, 2027 Royal Courts Court 14 adjudication over Kent's £180,000 Medway escrow and Giles Harbison's exposed offshore Jersey proxy Lombard Wharf Factors.",
        ),
        "trg_bramwell_centennial_vault_one_succession": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_clerk_hollis", "npc_vivienne_hargrave", "npc_margaret_fenwick", "npc_eleanor_marsh"],
            "firing",
            "90-day Article Twelve constitutional succession clock expiring Tuesday, May 4, 2027 triggered by Clerk Walter Hollis's 30-year retirement filing: ratifying Bramwell's post-bloodline Tri-Pillar Civic Succession Constitution.",
        ),
        "trg_bramwell_council_vault_one_plebiscite": (
            ["pc_damian", "npc_clara", "npc_clerk_hollis", "npc_tessa_whitmore", "npc_calvin_briggs", "npc_mayor_odom", "npc_russell_dalton"],
            "firing",
            "Councilman Calvin Briggs's 45-day Bramwell Town Council Article Twelve Public Plebiscite advancing onto the May 4 ballot following March 28 clearance, contingent on spotless April 1 London closeout and plain Main Street debate.",
        ),
        "trg_1864_kalends_april_langford_clause_four_audit": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch"],
            "firing",
            "Colin Langford's Kalends of April (April 1, 2027) Clause Four Origin Audit under Page Two awaiting final Court 14 and Whitehall certification.",
        ),
        "trg_kent_glazier_april1_staging_undertaking": (
            ["npc_beatrice_ashworth", "npc_gareth_pym", "npc_clive_redfern", "npc_bernard_troughton", "npc_alistair_finch"],
            "firing",
            "Master Philip Harlowe's Interim Staging Undertaking 2027-CH-14 holding Phase Two glazing release and Kent's £180,000 Medway escrow for Thursday, April 1 Court 14 priority settlement after Gareth Pym's crew framed the oak rafters.",
        ),
        "trg_langford_season_one_reckoning_docket": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_isabel", "npc_clerk_hollis", "npc_calvin_briggs"],
            "firing",
            "Colin Langford's Dual-Witness Mid-Audit Stipulation: Bramwell March 28 Condition Two verified in person; April 1 Kent Condition One pending Thursday Court 14 and Whitehall closeout.",
        ),
        "trg_bramwell_pillar_three_sovereignty_amendment": (
            ["pc_damian", "npc_clara", "npc_calvin_briggs", "npc_tessa_whitmore", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh"],
            "firing",
            "Councilman Calvin Briggs's April 19 Pillar Three Local-Ballot Sovereignty & Peer-Rotation Accountability Rider, bridged by Tessa Whitmore's Seven-House Reciprocal Chancery Accountability Parity going before Bramwell voters on May 4.",
        ),
        "trg_may4_bramwell_centennial_ballot_reckoning": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_tessa_whitmore", "npc_clerk_hollis", "npc_calvin_briggs", "npc_russell_dalton"],
            "firing",
            "Certified May 4, 2027 Special Referendum Ballot requiring an uncoerced 45% county turnout quorum and majority yes vote against Blue Ridge Corridor Land Group's turnout-suppression radio campaign.",
        ),
    }
    out: list[dict[str, Any]] = []
    for tid in active_ids:
        tgts, st, note = defaults[tid]
        if tid in ov:
            st, note = ov[tid]
        out.append({
            "trigger_id": tid,
            "status": st,
            "targets": tgts,
            "interaction_or_collision": note,
        })
    return out


NINE_START = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_london_thames_solent_liquidation_1864_ledger",
    "trg_bramwell_centennial_vault_one_succession",
    "trg_bramwell_council_vault_one_plebiscite",
    "trg_1864_kalends_april_langford_clause_four_audit",
    "trg_kent_glazier_april1_staging_undertaking",
    "trg_langford_season_one_reckoning_docket",
]

SEVEN_POST_293 = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_bramwell_centennial_vault_one_succession",
    "trg_bramwell_council_vault_one_plebiscite",
    "trg_1864_kalends_april_langford_clause_four_audit",
    "trg_langford_season_one_reckoning_docket",
]

FIVE_POST_295 = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_bramwell_centennial_vault_one_succession",
    "trg_bramwell_council_vault_one_plebiscite",
]

SIX_POST_301 = FIVE_POST_295 + [
    "trg_bramwell_pillar_three_sovereignty_amendment",
]


def _build_chunk_21_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 289-292 (Six AM on Fleet Street, Silk Without Shadow, One Hundred Pence on the Pound, Eve of the Kalends)."""

    # =========================================================================
    # BEAT 289: Six AM on Fleet Street (Tuesday, Mar 30, 2027 | 8:30 AM)
    # =========================================================================
    move_289 = (
        "Thirteen hours and forty-five minutes after Isabel's Jersey warning on our west portico, I "
        "pour plain black coffee inside Halvorsen Manor's sunlit kitchen at eight-thirty Tuesday "
        "morning while our packed Heathrow bags wait by the mudroom door across two hundred and "
        "twenty-five consecutive zero-compulsion turns. Standing calmly beside unshielded Clara, "
        "Henrik, Vivienne Hargrave, and Colin Langford as speakerphone bridges Isabel Morales at "
        "her Clerkenwell London desk with Sir Edward Markham, Dr. Alistair Finch, and Beatrice "
        "Ashworth seven hours after Fleet Street's six-AM front page hit the Strand, I ask Isabel "
        "dryly how loudly Clive Redfern reacted when he saw Giles Harbison's Jersey trust hiding "
        "inside his own brief."
    )
    beat_289: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 289,
            "scene_title": "Six AM on Fleet Street",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2027-03-30T08:30:00Z",
            "in_world_day_label": "Tuesday, Mar 30, 2027 -- 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 45 minutes",
            "calendar_check": "Advances monotonically +13h 45m from 2027-03-29T18:45:00Z to 2027-03-30T08:30:00Z (Tuesday morning in Virginia = 1:30 PM London time; 7.5h after Isabel's 6:00 AM GMT Fleet Street bombshell; 48h to Thu Apr 1 Court 14).",
            "why_cut_here": "Pays off Beat 288's Fleet Street cliffhanger live across the Atlantic before their evening flight back to Heathrow: Clive Redfern did not fold into cartoon rage, he blew up at Lombard Wharf Factors and called an emergency Wednesday 11:00 AM Lincoln's Inn conference the hour they land.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sir Edward Markham and Beatrice want Clive Redfern to sever Harbison's covert Jersey vehicle cleanly before Thursday Court 14; Redfern demands emergency Wednesday morning face-to-face accounting at Lincoln's Inn to protect his remaining domestic clients.",
                    "what_if_they_fail": "Two distressed institutional creditors inside Redfern's 38% pool could still sign Lombard Wharf's cash buyout or stall Phase Two glass past April 1.",
                    "why_now": "Isabel's 6:00 AM GMT five-paper and Fleet Street edition just detonated on the Strand, forcing Redfern's hand inside 48 hours of Court 14.",
                },
                "value_charge_flip": "london_escrow_leverage: ambushed -> suddenly_open_for_clean_settlement",
                "active_opposition_and_clock": "Giles Harbison's Jersey shell Lombard Wharf Factors trying to buy two distressed institutional creditors before Thu Apr 1 10:00 AM; 48 hours to Kalends of April.",
                "someone_behaves_badly": "Isabel cuts off Colin Langford's polite inquiry about her Fleet Street source protection with crisp journalist steel, reminding an English trust barrister she answers to five editors, not Mayfair or Virginia.",
            },
            "core_problem": "IS: Isabel's Tuesday 6:00 AM GMT expose shattered Harbison's covert Jersey proxy in daylight, leaving Clive Redfern furious at being played yet still fiercely protective of legitimate domestic creditors. SHOULD: Land at Heathrow Wednesday morning ready to verify every shilling of Beatrice's 10-year Kent civic repayment without a penny of Virginia charity.",
            "pressure_and_dilemma": "Catching Harbison's Jersey shell hands them criminal-taint leverage, yet Redfern will still block Phase Two glass Thursday unless Beatrice's honest Kent arithmetic holds up under Lincoln's Inn scrutiny.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her 6:00 AM GMT five-paper and Fleet Street edition exposed Lombard Wharf Factors as Giles Harbison's offshore Jersey family trust",
                        "Clive Redfern's chambers rang UK Serious Fraud at 7:40 AM London time after discovering Lombard Wharf approached two distressed institutional creditors inside his 38% pool without his consent",
                    ],
                    "falsely_believes": [
                        "That Colin Langford might still try to steer Fleet Street timing if given an inch",
                    ],
                    "hides": [
                        "Quiet professional pride at breaking a genuine City-of-London financial story on her own bureau's dime",
                    ],
                    "must_not_know": [
                        "Exact details of Redfern's private Wednesday morning accounting questions before Lincoln's Inn opens",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Condition Two (Bramwell March 28 Town Hall) is certified met in person",
                        "Isabel Morales remains fiercely independent of Halvorsen Manor and broke Harbison's Jersey proxy strictly on press authority",
                    ],
                    "falsely_believes": [
                        "That Redfern may try to salvage a Mayfair fee cut despite the Jersey scandal",
                    ],
                    "hides": [
                        "Growing respect for Clara's and Vivienne's refusal to take shortcuts across either continent",
                    ],
                    "must_not_know": [
                        "What local constitutional battle Councilman Calvin Briggs plans over Pillar Three once they return to Virginia in April",
                    ],
                },
            },
            "cause_and_effect": "Because Isabel's 6:00 AM GMT front page proved Lombard Wharf Factors is Giles Harbison's Jersey family trust -> Clive Redfern discovered his own 38% domestic pool was being hijacked behind his back -> Redfern summoned Sir Edward Markham and Beatrice's delegation to Lincoln's Inn at 11:00 AM Wednesday the hour their plane lands.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Celebrate warmly with Damian and offer to coordinate courtroom strategy with Sir Edward Markham.",
                    "original_chosen_reaction": "Deliver the explosive Strand fallout with clipped reporter precision, snap back at Colin Langford when he probes her Jersey registry contact, and remind everyone she covers Court 14 strictly from the press rail.",
                    "new_light_reframe": "Preserves Isabel's fiercely unbought five-paper independence right at the climax of her London bureau arc.",
                    "voice_fingerprint_check": "Brisk Fleet Street/Chronicle deadline cadence, sharp verbs, zero deference.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Focus exclusively on London and forget Alderbrook's live stonework back in Virginia.",
                    "original_chosen_reaction": "Confirm her Goochland mason foreman set Alderbrook's first limestone window sills plumb yesterday on her own five-year budget before pivoting straight to backing Beatrice's Kent books.",
                    "new_light_reframe": "Grounds permanent real costs and self-funded craft right alongside transatlantic drama.",
                    "voice_fingerprint_check": "Unsentimental botanist-builder precision, dry Tidewater authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "225 consecutive zero-compulsion beats deeply rooted; watching daylight journalism shatter an offshore trap feels sharper than any old parlor game.",
                    "whole_life_pressure": "Packed Heathrow bags by the mudroom door and 48 hours remaining to close 1864 in London.",
                    "sensory_perceptions": {
                        "sight": "Spring light across slate kitchen counters, Vivienne's phone showing dressed Alderbrook limestone window sills, packed leather satchels by the hall door.",
                        "hearing": "Transatlantic speakerphone crackle carrying Isabel's crisp Fleet Street voice over London traffic.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug steady between dry palms.",
                        "smell": "Fresh roasted dark coffee, cedar porch air, faint crushed garden vervain from Colin Langford's wool coat.",
                        "taste": "Clean dark roast coffee.",
                    },
                    "triggered_memories": ["Reading Monday's Chronicle front page in this exact sunroom five months ago when Arthur Penn's bank board folded over breakfast."],
                    "emotions": {"surface_emotion": "wry_collected_focus", "hidden_underlying_emotion": "quiet_gratitude_for_daylight_allies"},
                    "needs": ["Keep zero compulsion spotless through Thursday Court 14", "Back Beatrice and Clara cleanly without crossing into Virginia charity"],
                    "intentions": "Take the evening Dulles flight straight to Heathrow and walk into Lincoln's Inn Wednesday morning with empty hands.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Calm parity after March 28 Town Hall clearance; quietly vigilant about keeping Vault One spotless in Tessa Whitmore's hands while crossing back east.",
                    "whole_life_pressure": "Double-checking Tessa Whitmore's morning Vault One sign-off text before heading to Dulles.",
                    "sensory_perceptions": {
                        "sight": "Damian's easy posture beside the kettle, Henrik checking flight boarding passes on the oak island.",
                        "hearing": "Sir Edward Markham's resonant Whitehall cadence answering Isabel's report.",
                        "touch_and_kinesthetics": "Crisp wool travel sweater light against her clear, unshielded throat.",
                        "smell": "Coffee steam and spring dampness drifting through the cracked sunroom door.",
                        "taste": "Toasted rye and salted butter.",
                    },
                    "triggered_memories": ["Standing in rain on Beat One's steps never dreaming Fleet Street and Bramwell Town Hall would hinge on the same week."],
                    "emotions": {"surface_emotion": "incisive_readiness", "hidden_underlying_emotion": "deep_pride_in_ordinary_craft"},
                    "needs": ["Verify Tessa holds Vault One safe", "Close Kent's Phase Two glass and Langford's audit cleanly Thursday"],
                    "intentions": "Confirm Lincoln's Inn at 11:00 AM Wednesday and keep Beatrice's 10-year books spotless.",
                    "internal_monologue": "Redfern did not hide behind Harbison's Jersey shell; he went straight to UK Serious Fraud before eight o'clock. If we match his Bar pride with clean Kent arithmetic tomorrow morning, Thursday closes without a single loose thread.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Austere Victorian discipline quietly softened by Bramwell's unbought voters yet still rigorous on April 1 Condition One.",
                    "whole_life_pressure": "Stiff knee from yesterday's walk along Mill Creek and economy return ticket tucked in his tweed pocket.",
                    "sensory_perceptions": {
                        "sight": "Packed bags lined neatly by the door, Vivienne's masonry photograph glowing on screen.",
                        "hearing": "Isabel Morales sharply swatting down his question over the speakerphone.",
                        "touch_and_kinesthetics": "Warm teacup held steadily in lean fingers.",
                        "smell": "Fresh garden vervain and dark Virginia roast.",
                        "taste": "Strong unsweetened black tea.",
                    },
                    "triggered_memories": ["Francis Langford's 1864 diary warning that hired barristers rarely outgrow their patrons' money."],
                    "emotions": {"surface_emotion": "dry_victorian_composure", "hidden_underlying_emotion": "grudging_respect_for_redfern_and_isabel"},
                    "needs": ["Witness Court 14 April 1 honestly", "Confirm zero Virginia charity touches Kent's settlement"],
                    "intentions": "Fly back to London alongside them on Langford Trust funds and attend Wednesday's Lincoln's Inn session.",
                    "internal_monologue": "Miss Morales refuses to bend an inch for Virginia or Kent, and Clive Redfern apparently refuses to let Giles Harbison soil his silk. Perhaps twenty-first-century law still keeps sharper teeth than Francis feared.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce builder's pride over Alderbrook's first window sills rising on her own budget.",
                    "whole_life_pressure": "Coordinating her Goochland foreman's Thursday timber delivery while flying back to London.",
                    "sensory_perceptions": {
                        "sight": "Sunlight across her phone showing dressed limestone sills sitting square atop course six.",
                        "hearing": "Beatrice Ashworth's brisk Kent voice over the Atlantic line.",
                        "touch_and_kinesthetics": "Faint dry lime trace still tucked beneath one thumbnail.",
                        "smell": "Fresh coffee and clean wool.",
                        "taste": "Plain hot black tea.",
                    },
                    "triggered_memories": ["Clearing twisted charred iron ribs in December snow refusing every single Halvorsen dollar."],
                    "emotions": {"surface_emotion": "crisp_satisfaction", "hidden_underlying_emotion": "steady_sisterhood_with_beatrice"},
                    "needs": ["Keep Alderbrook self-funded", "Stand beside Beatrice in Court 14 Thursday"],
                    "intentions": "Confirm Chamber Two seed-exchange revenue numbers with Julian Brooks the moment they land.",
                    "internal_monologue": "Course six cleared plumb, window sills went in square yesterday strictly on my own note, and now Redfern wants to audit Beatrice's ten-year ledger line by line. Good; honest books never fear bright light.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline of a clean Fleet Street scoop tempered by iron independence.",
                    "whole_life_pressure": "Five American editors plus Fleet Street syndication clamoring for her Wednesday courtroom follow-up.",
                    "sensory_perceptions": {
                        "sight": "Fresh Tuesday print bundles stacked beside her Clerkenwell desk.",
                        "hearing": "Strand newsroom chatter and her speakerphone linking Virginia.",
                        "touch_and_kinesthetics": "Ink smudge along her right thumb.",
                        "smell": "Wet newsprint and burnt espresso.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Standing on Bramwell Courthouse steps refusing to let anyone rent her column."],
                    "emotions": {"surface_emotion": "brisk_command", "hidden_underlying_emotion": "fierce_craft_satisfaction"},
                    "needs": ["Protect her Jersey registry contact", "Track whether Redfern's two institutional clients hold steady"],
                    "intentions": "Stay strictly on the press rail through Thursday Court 14.",
                    "internal_monologue": "Six AM Greenwich hit the Strand like a brick, and Redfern jumped straight to Serious Fraud before breakfast. Nobody buys this desk, and nobody hides behind Jersey nominees on my beat.",
                    "offscreen_activity": "Monitors UK Serious Fraud Office docket updates from her Clerkenwell desk while confirming two distressed London pension trustees froze their Lombard Wharf signatures after reading her 6:00 AM front page.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Morning sun warms slate counters and packed Heathrow satchels beside the hall door. "
                "Damian pours black coffee near unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, and COLIN LANGFORD as speakerphone connects ISABEL in Clerkenwell with SIR EDWARD MARKHAM, DR. ALISTAIR FINCH, and BEATRICE ASHWORTH.\n\n"
                "ISABEL (V.O.)\n"
                "Louder than a freight train, Damian. Six AM Greenwich hit Fleet Street and five American front pages clean, naming Lombard Wharf Factors as Giles Harbison's offshore Jersey family trust. By seven-forty London time, Clive Redfern was on the phone to UK Serious Fraud himself after discovering Harbison's Jersey clerks approached two distressed London pension trustees inside his thirty-eight percent pool last night behind his back! "
                + sc("M", "person_or_agent", "npc_clive_redfern", 50, {"emotional": "bar_standards_fury_at_harbison_betrayal", "knowledge_gained": "lombard_wharf_factors_is_giles_harbison_jersey_trust_hijacking_his_pool"}, "Isabel's 6:00 AM GMT Fleet Street expose alerts Clive Redfern that Giles Harbison secretly targeted two institutional creditors inside his own 38% pool")
                + "\n\n"
                "COLIN LANGFORD\n"
                "Admirable reporting, Miss Morales. Might your bureau share the Jersey beneficial-registry contact privately with Whitehall before chambers opens?\n\n"
                "ISABEL (V.O.)\n"
                "Not in this lifetime, Mr. Langford! Five Atlantic mastheads pay this Clerkenwell rent strictly on press ink; my sources stay behind my wall. Sir Edward already has every certified public Jersey docket number straight off page one.\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Quite right, Miss Morales, and page one was more than sufficient. I served our Chancery criminal-taint notice at eight-fifteen sharp. Thirty minutes later, Clive Redfern rang my chambers personally demanding an emergency Lincoln's Inn accounting conference at eleven AM Wednesday, the exact morning your Heathrow flight lands.\n\n"
                "BEATRICE ASHWORTH (V.O.)\n"
                "Do not uncork English cider yet, Clara. Redfern is furious at Giles Harbison, not suddenly soft on Kent. He swore he will still contest Phase Two glazing Thursday unless every shilling of my ten-year civic-receiver revenue math holds up under his accountant's pen tomorrow morning. Gareth Pym already stacked beveled glass crates beside my tarped rafters waiting on Thursday's gavel.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Tell Gareth his glass goes up dry, Beatrice. My Goochland foreman texted ten minutes ago: Alderbrook's first dressed limestone window sills went in plumb atop course six yesterday strictly on my own five-year budget, zero Halvorsen mortar. Julian Brooks and I will sit across from Redfern's accountant tomorrow morning with every Chamber Two seed-exchange contract open on oak. "
                + sc("W", "object", "obj_alderbrook_masonry_progress", 25, {"physical_condition": "course_six_plumb_with_limestone_window_sills_set_self_funded"}, "Vivienne Hargrave's foreman sets Alderbrook's first dressed limestone window sills plumb atop course six strictly on her 5-year budget")
                + "\n\n"
                "ALISTAIR FINCH (V.O.)\n"
                "Both Jersey nominees froze their signatures the instant Miss Morales's paper hit breakfast tables. Bring clean English arithmetic tomorrow at eleven, everyone; forty-eight hours remain to Kalends of April.\n\n"
                "HENRIK\n"
                "Tessa Whitmore logged Vault One double-bolted and untouched at seven-fifty, Clara, and our car leaves for Dulles after lunch. Forty-eight hours to close eighteen sixty-four cleanly.\n\n"
                "CLARA\n"
                "Thank you, Isabel, zero favors asked and zero corners cut. See you at Lincoln's Inn at eleven sharp tomorrow morning, Beatrice and Sir Edward."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's 6:00 AM Fleet Street expose triggered Clive Redfern's Bar-standards fury against Giles Harbison's covert Jersey vehicle, yet Redfern summoned an emergency Wednesday 11:00 AM Lincoln's Inn conference to stress-test every pound of Beatrice's 10-year Kent repayment before Thursday Court 14.",
            "prompt": "Cross back east to London overnight and step into Lincoln's Inn Chambers at 11:00 AM Wednesday beside unshielded Clara, Henrik, Vivienne, Beatrice, Bernard Troughton, Sir Edward Markham, and Colin Langford.",
        },
    }

    # =========================================================================
    # BEAT 290: Silk Without Shadow (Wednesday, Mar 31, 2027 | 11:00 AM)
    # =========================================================================
    move_290 = (
        "Twenty-six hours and thirty minutes later across our overnight Atlantic flight back to "
        "London, I step quietly into the oak-lined conference room of Lincoln's Inn Chambers at "
        "eleven sharp Wednesday morning -- twenty-three hours ahead of Kalends of April -- beside "
        "unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Bernard Troughton, Sir "
        "Edward Markham, Dr. Alistair Finch, and Colin Langford with both hands open and zero "
        "compulsion across two hundred and twenty-six consecutive beats. Dropping my eyes politely "
        "clear of wholly unshielded Barrister Clive Redfern and retired timber merchant Bernard "
        "Troughton, I wait calmly as Redfern slaps Isabel's folded Tuesday front page beside a "
        "signed Bar Standards complaint straight onto the mahogany table."
    )
    beat_290: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 290,
            "scene_title": "Silk Without Shadow",
            "location_id": "loc_lincolns_inn_chambers",
            "in_world_timestamp": "2027-03-31T11:00:00Z",
            "in_world_day_label": "Wednesday, Mar 31, 2027 -- 11:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 30 minutes",
            "calendar_check": "Advances monotonically +26h 30m from 2027-03-30T08:30:00Z to 2027-03-31T11:00:00Z (Wednesday morning in London; 23 hours before Thu Apr 1 10:00 AM Court 14).",
            "why_cut_here": "Pays off Clive Redfern's real character integrity: zero cartoon villainy, genuine Bar-standards fury at Giles Harbison's covert Jersey raid inside his own 38% pool, paired with razor-sharp, uncompromising advocacy demanding ironclad 100p proof for Bernard Troughton and his legitimate domestic clients before tomorrow's gavel.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive Redfern wants UK Serious Fraud to crush Harbison's Jersey shell AND wants Beatrice to prove her 10-year Kent civic-receiver cash flow holds 100p on the pound without Virginia charity; Beatrice and Sir Edward want Redfern's joint consent order releasing Phase Two glass Thursday morning.",
                    "what_if_they_fail": "Redfern's institutional creditors withhold consent Thursday morning, leaving Gareth Pym's wind-braced oak rafters unglazed in April rain.",
                    "why_now": "Twenty-three hours remain before Master Philip Harlowe opens Chancery Court 14 on April 1.",
                },
                "value_charge_flip": "redfern_stance: adversarial_creditor_silk -> furious_ally_against_harbison_still_demanding_hard_math",
                "active_opposition_and_clock": "Redfern's forensic accounting scrutiny over Kent's 10-year revenue + 23 hours to April 1 Court 14.",
                "someone_behaves_badly": "Clive Redfern cuts sharply across Sir Edward Markham's polite sympathy, refusing to be patted on the head for cleaning his own chambers and snapping straight onto Beatrice's revenue ledger.",
            },
            "core_problem": "IS: Redfern is incensed that Giles Harbison secretly tried to hijack his domestic creditor pool via Lombard Wharf Factors, yet Bar duty forbids him from signing away legitimate domestic pensions on goodwill alone. SHOULD: Join forces to freeze Harbison's Jersey vehicle with SFO referral while proving Kent's 100p civic-receiver arithmetic down to the last shilling this afternoon.",
            "pressure_and_dilemma": "Redfern will sign a joint consent order tomorrow morning ONLY if his forensic accountant verifies Beatrice's 10-year Kent revenue in person at Ashworth Herbarium today at 3:30 PM with zero Virginia subsidy.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_clive_redfern": {
                    "knows": [
                        "Lombard Wharf Factors is Giles Harbison's offshore Jersey family trust trying to buy out two distressed institutional creditors in his 38% pool at 55p cash behind his back",
                        "He already swore an emergency Jersey asset-freeze affidavit for UK Serious Fraud this morning",
                        "Bernard Troughton wants 100p direct Kent civic-receiver repayment without Mayfair haircuts or Virginia charity",
                    ],
                    "falsely_believes": [
                        "That Beatrice's 10-year Kent herbarium revenue forecast may still conceal an unfunded winter heating gap",
                    ],
                    "hides": [
                        "Stinging professional humiliation that Harbison nearly used his silk gown as cover for a back-door Jersey raid",
                    ],
                    "must_not_know": [
                        "Vampire nature, supernatural compulsion, or Colin Langford's Clause Four Origin Audit",
                    ],
                },
                "npc_bernard_troughton": {
                    "knows": [
                        "He tore up Lombard Wharf's 40p cash offer and signed onto Sir Edward Markham's 100p direct Kent civic-receiver schedule",
                        "Clive Redfern defended his full claim honestly and never leaked his Maidstone address to Lombard Wharf",
                    ],
                    "falsely_believes": [
                        "That Virginia guests are merely Beatrice's wealthy botanical colleagues observing English chancery law",
                    ],
                    "hides": [
                        "Quiet relief that his wife's nursing-home pension stands close to full 100p recovery",
                    ],
                    "must_not_know": [
                        "Vampire biology or vervain lore",
                    ],
                },
            },
            "cause_and_effect": "Because Isabel's Tuesday front page exposed Harbison's Jersey vehicle hijacking Redfern's own domestic pool -> Redfern joins Sir Edward Markham's SFO criminal-freeze motion against Lombard Wharf Factors -> yet refuses to yield Phase Two glazing until his forensic accountant audits Beatrice's 10-year Kent books in person at 3:30 PM today.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive_redfern",
                    "obvious_cliche_reaction": "Apologize meekly and surrender his entire April 1 court contest on the spot.",
                    "original_chosen_reaction": "Unleash cold, surgical Bar-standards fury against Giles Harbison's offshore betrayal, join the SFO Jersey freeze without blinking, then pivot razor-hard onto auditing Beatrice's 10-year Kent cash flow for his legitimate British clients.",
                    "new_light_reframe": "Turns Clive Redfern into an unforgettable prestige-drama opponent whose integrity makes winning his consent genuinely earned.",
                    "voice_fingerprint_check": "Clipped Lincoln's Inn silk: fierce Bar-standards pride, surgical financial precision.",
                },
                {
                    "character_id": "npc_bernard_troughton",
                    "obvious_cliche_reaction": "Sit passively as a prop while barristers talk over him.",
                    "original_chosen_reaction": "Hold both Clive Redfern and Beatrice Ashworth to plain Maidstone truth, confirming he is riding down to Kent himself at 3:30 PM to check the books and Gareth Pym's glass crates.",
                    "new_light_reframe": "Keeps working-class dignity central to the English climax.",
                    "voice_fingerprint_check": "Blunt Kent millwright cadence, practical, zero deference to silk gowns.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "226 consecutive zero-compulsion turns steady; genuine admiration for an unshielded English silk who refuses to let dirty money hide behind his gown.",
                    "whole_life_pressure": "Overnight flight fatigue shrugged off cleanly; 23 hours until Court 14.",
                    "sensory_perceptions": {
                        "sight": "Redfern's crimson-taped Bar Standards complaint beside Isabel's Tuesday Fleet Street edition, Bernard Troughton's wool cap resting squarely on mahogany.",
                        "hearing": "Rain ticking against Lincoln's Inn mullioned windows, Redfern's crisp silk sleeves rustling.",
                        "touch_and_kinesthetics": "Open empty hands resting calmly beside dark wool lapels.",
                        "smell": "Beeswax oak polish, damp English wool, faint crushed garden vervain from Colin Langford's cuff.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Standing silent beside Magistrate Fletcher's rail watching honest law outlast richer crooks."],
                    "emotions": {"surface_emotion": "composed_respect", "hidden_underlying_emotion": "quiet_pleasure_watching_integrity_win"},
                    "needs": ["Keep every English witness wholly uncompelled", "Back Beatrice cleanly through this afternoon's audit"],
                    "intentions": "Ride down to Kent at 3:30 PM and let honest math settle Redfern's final objection.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive_redfern",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of Lincoln's Inn pride scorched by Giles Harbison's covert Jersey maneuver.",
                    "whole_life_pressure": "Two institutional pension directors demanding written assurance before five o'clock that their claims stay uncompromised.",
                    "sensory_perceptions": {
                        "sight": "Isabel's Tuesday headline lying open beside his own SFO freeze affidavit.",
                        "hearing": "Sir Edward Markham's measured Whitehall voice across the table.",
                        "touch_and_kinesthetics": "Fingers taut around his silver fountain pen.",
                        "smell": "Old calfskin law reports and fresh printer's ink.",
                        "taste": "Sharp black Earl Grey.",
                    },
                    "triggered_memories": ["Swearing his Bar call oath thirty-one years ago never to lend his gown to concealed principals."],
                    "emotions": {"surface_emotion": "icy_bar_standards_fury", "hidden_underlying_emotion": "wounded_professional_honor"},
                    "needs": ["Bury Harbison's Jersey shell permanently", "Secure spotless 100p recovery for Troughton and his legitimate domestic clients"],
                    "intentions": "Send his forensic accountant straight to Kent at 3:30 PM so tomorrow's consent order is bulletproof.",
                    "internal_monologue": "Giles Harbison actually thought he could slip a Jersey family trust inside my thirty-eight percent pool under my own silk! I will see Harbison frozen by Serious Fraud before noon tomorrow, and I will still verify every shilling of Kent's ten-year ledger so Mr. Troughton gets paid in full.",
                },
                {
                    "character_id": "npc_bernard_troughton",
                    "entity_type": "human",
                    "unconscious_effects": "Protective stubbornness over his wife's nursing-home pension mixed with growing trust in straight Kent neighbors.",
                    "whole_life_pressure": "Paying Maidstone's April nursing invoice next Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Redfern's genuine anger, Beatrice's unblinking gaze, Sir Edward's direct-payment schedule.",
                        "hearing": "Crisp London rain against high leaded glass.",
                        "touch_and_kinesthetics": "Calloused fingers resting flat beside his tweed cap.",
                        "smell": "Damp wool and leather legal bindings.",
                        "taste": "Sweet builder's tea from Waterloo station.",
                    },
                    "triggered_memories": ["Tearing Lombard Wharf's 40p letter in half in Beatrice's brick yard nine days ago."],
                    "emotions": {"surface_emotion": "blunt_watchfulness", "hidden_underlying_emotion": "steady_hope"},
                    "needs": ["Confirm 100p direct civic-receiver payout holds up for ten years"],
                    "intentions": "Ride back to Kent at 3:30 PM and watch Redfern's accountant test Beatrice's books himself.",
                    "internal_monologue": "Fair play to Mr. Redfern, he did not sell my address and he is ready to skin Giles Harbison alive. Still, I want to see those Kent numbers hold up in Dr. Ashworth's own potting shed before anybody shakes hands.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Kent pride refusing to flinch under London scrutiny.",
                    "whole_life_pressure": "Gareth Pym's beveled glass crates sitting tarped in her brick yard awaiting Thursday's gavel.",
                    "sensory_perceptions": {
                        "sight": "Redfern's sharp eyes, Vivienne sitting steady beside Clara and Julian Brooks.",
                        "hearing": "Troughton's plain Kent baritone backing direct civic repayment.",
                        "touch_and_kinesthetics": "Warm brass clasp of her linen account binder beneath her palm.",
                        "smell": "Damp tweed and faint dried herbarium vervain.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Refusing Simon Pritchard's £1.2M cheque across white linen in Virginia two months ago."],
                    "emotions": {"surface_emotion": "flinty_resolve", "hidden_underlying_emotion": "quiet_respect_for_redfern_integrity"},
                    "needs": ["Clear Redfern's forensic accountant cleanly at 3:30 PM", "Keep Virginia wallets shut"],
                    "intentions": "Invite Redfern, his accountant, and Troughton straight into her Kent potting shed at 3:30 PM.",
                    "internal_monologue": "Redfern is a proper English silk after all; he hates dirty offshore proxies almost as much as I do. Bring your sharpest accountant down to Medway at half three, Mr. Redfern, and count every shilling yourself.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. LINCOLN'S INN CHAMBERS, LONDON - MORNING\n\n"
                "London rain taps tall mullioned glass. Wholly unshielded CLIVE REDFERN slaps ISABEL's folded Tuesday Fleet Street edition beside a crimson-taped Bar Standards complaint before SIR EDWARD MARKHAM, BEATRICE ASHWORTH, BERNARD TROUGHTON, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, COLIN LANGFORD, DR. ALISTAIR FINCH, and empty-handed Damian.\n\n"
                "CLIVE REDFERN\n"
                "Save your polite Whitehall sympathy, Sir Edward; I do not require consoling for cleaning my own chambers! Two distressed pension trustees inside my thirty-eight percent domestic pool were twelve hours from signing fifty-five-pence buyout papers with Lombard Wharf Factors before Miss Morales's six-AM front page landed on their breakfast trays. Giles Harbison tried to smuggle an offshore Jersey family trust beneath my silk gown without my knowledge!\n\n"
                "SIR EDWARD MARKHAM\n"
                "Which is precisely why our Chancery criminal-taint notice names Lombard Wharf Factors alone, Clive, not your chambers. Are you joining our UK Serious Fraud Office freeze motion in Court Fourteen tomorrow morning?\n\n"
                "CLIVE REDFERN\n"
                "Already swore my supporting Jersey freeze affidavit at eight-thirty sharp, Edward! Nobody uses Lincoln's Inn to launder a Mayfair felon's family trust. I will stand beside you tomorrow morning and help Master Harlowe lock Lombard Wharf Factors into criminal sequestration forever! "
                + sc("M", "person_or_agent", "npc_clive_redfern", 50, {"social_relational": "aligned_with_markham_against_harbison_jersey_proxy"}, "Clive Redfern swears an SFO Jersey freeze affidavit joining Sir Edward Markham against Giles Harbison's covert proxy")
                + "\n\n"
                "Redfern pivots sharp, tapping his silver fountain pen once against Beatrice's blue account binder.\n\n"
                "CLIVE REDFERN\n"
                "Now do not mistake loathing Giles Harbison for abandoning Mr. Troughton or my legitimate British pension trustees, Dr. Ashworth. Zero Mayfair haircuts and one hundred pence on the pound direct from Kent's civic receiver sounds splendid on paper. Before I sign a single joint consent order releasing Phase Two glass tomorrow at ten, my senior forensic accountant inspects every line of Ashworth Herbarium's ten-year revenue ledger in person, zero American charity permitted.\n\n"
                "BERNARD TROUGHTON\n"
                "Fair play to you, Mr. Redfern, and fair question too. I tore up Lombard Wharf's forty-pence insult myself, Dr. Ashworth, and I am riding down to your Medway yard this afternoon to hear those numbers hold water with my own ears.\n\n"
                "BEATRICE ASHWORTH\n"
                "Half past three sharp in my potting shed, Mr. Redfern, Mr. Troughton. Bring your sharpest pencil and inspect Gareth Pym's glass crates right beside my books. Not one Virginia penny sits in my drawer.\n\n"
                "COLIN LANGFORD\n"
                "Impressive Bar discipline, Mr. Redfern. I will observe at half past three as well; Kalends of April arrives in twenty-three hours.\n\n"
                "CLARA\n"
                "Every Chamber Two seed-exchange ledger stands open beside Beatrice's books, Mr. Redfern. Half past three in Kent."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clive Redfern joined Sir Edward Markham's SFO criminal-freeze motion against Giles Harbison's Jersey trust with fierce Bar-standards honor, yet refuses to sign tomorrow's Phase Two consent order until his forensic accountant audits Beatrice's 10-year Kent revenue books in person at 3:30 PM.",
            "prompt": "Travel down to Ashworth Herbarium's potting shed in Kent at 3:30 PM Wednesday beside unshielded Clara, Beatrice, Vivienne, Julian Brooks, Henrik, Sir Edward Markham, and Bernard Troughton as Redfern's accountant puts Kent's ten-year math under the microscope.",
        },
    }

    # =========================================================================
    # BEAT 291: One Hundred Pence on the Pound (Wednesday, Mar 31, 2027 | 3:30 PM)
    # =========================================================================
    move_291 = (
        "Four hours and thirty minutes later at three-thirty breezy Wednesday afternoon inside "
        "Ashworth Herbarium's cedar potting shed overlooking Gareth Pym's wind-braced oak rafters "
        "and stacked crates of beveled Victorian glass, I stand quietly clear by the open Dutch "
        "door beside Henrik with both hands empty and zero compulsion across two hundred and "
        "twenty-seven consecutive beats. Dropping my eyes politely off wholly unshielded Clive "
        "Redfern, his sharp forensic accountant Nigel Kemp, Bernard Troughton, and master glazier "
        "Gareth Pym, I watch Beatrice Ashworth, Julian Brooks, Vivienne Hargrave, and unshielded "
        "Clara defend every single shilling of Kent's ten-year civic-receiver ledger without "
        "reaching once for a Halvorsen dollar."
    )
    beat_291: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 291,
            "scene_title": "One Hundred Pence on the Pound",
            "location_id": "loc_ashworth_potting_shed_kent",
            "in_world_timestamp": "2027-03-31T15:30:00Z",
            "in_world_day_label": "Wednesday, Mar 31, 2027 -- 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h 30m from 2027-03-31T11:00:00Z to 2027-03-31T15:30:00Z (Wednesday afternoon in Kent; 18.5h before Thu Apr 1 10:00 AM Court 14).",
            "why_cut_here": "Real financial friction instead of hand-waved math: Redfern's forensic accountant catches a genuine £9,400 Year-Three winter heating gap; Beatrice refuses charity, and real engineering plus executed Kew/USDA Chamber Two propagation agreements close the gap cleanly so Troughton and Redfern agree to tomorrow's joint consent order.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice, Vivienne, and Julian must close a real £9,400 Year-Three Kent heating shortfall strictly on honest craft and Chamber Two public contracts so Clive Redfern signs tomorrow's 100p consent order.",
                    "what_if_they_fail": "Redfern withholds consent on Phase Two glass tomorrow morning, leaving Gareth Pym's rafters open to April storms and jeopardizing Colin Langford's Condition One.",
                    "why_now": "Eighteen and a half hours remain before Court 14 opens Thursday morning.",
                },
                "value_charge_flip": "kent_cashflow_audit: pinched_by_9400_gap -> verified_100p_clean_on_merit",
                "active_opposition_and_clock": "Forensic accountant Nigel Kemp's line-by-line audit + 18.5 hours to Court 14 and Colin Langford's final Whitehall sitting.",
                "someone_behaves_badly": "Forensic accountant Nigel Kemp bluntly flags Beatrice's Year-Three boiler figure as wishful greenhouse optimism, and Beatrice snaps back sharply before Gareth Pym's double-puttied thermal specs settle both sides.",
            },
            "core_problem": "IS: Redfern's accountant spots a genuine £9,400 Year-Three seasonal heating gap in Ashworth Herbarium's 10-year civic repayment forecast. SHOULD: Close the gap honestly through verified glazing heat-retention engineering and executed Kew/USDA Chamber Two seed-exchange contracts with zero Virginia charity.",
            "pressure_and_dilemma": "Even one pound of private Halvorsen subsidy instantly voids UK National Heritage's £420,000 grant and fails Colin Langford's Page Two audit, so Kent's books must stand strictly on real botanical and glazing craft.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_gareth_pym": {
                    "knows": [
                        "Double-puttied Victorian cedar-and-glass Phase Two sashes cut winter boiler loss by 28% across his cousin's Medway glazing benchmarks",
                        "His six Kent glaziers have beveled glass stacked ready to lift the hour Master Harlowe signs tomorrow",
                    ],
                    "falsely_believes": [
                        "That Damian and Henrik are simply quiet Virginia estate historians visiting Dr. Ashworth",
                    ],
                    "hides": [
                        "Quiet anxiety about making sure his six joiners start glazing tomorrow afternoon without delay",
                    ],
                    "must_not_know": [
                        "Vampire biology or Clause Four lore",
                    ],
                },
                "npc_clive_redfern": {
                    "knows": [
                        "Nigel Kemp's £9,400 Year-Three heating query is genuinely closed by Gareth Pym's certified glazing thermal specs plus Julian Brooks's executed Kew/USDA Chamber Two germplasm contracts",
                        "Zero private American money sits anywhere in Kent's accounts",
                    ],
                    "falsely_believes": [
                        "That Colin Langford's Whitehall sitting after Court 14 is strictly a routine 1864 trust formality",
                    ],
                    "hides": [
                        "Unexpected satisfaction at crafting a 100p settlement that beats Mayfair liquidation fees clean",
                    ],
                    "must_not_know": [
                        "Vampire nature or Colin Langford's Season 1 Virginia audit",
                    ],
                },
            },
            "cause_and_effect": "Because Nigel Kemp exposes a real £9,400 Year-Three heating gap -> Gareth Pym's thermal glazing specs and Julian Brooks's executed Kew/USDA Chamber Two propagation contracts close it cleanly without a penny of charity -> Redfern agrees to sign the 100p Joint Domestic Creditor Consent Order tomorrow morning while Langford sets his final Origin Audit sitting at Whitehall for 4:10 PM Thursday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Panic when the accountant finds a £9,400 gap or let Henrik whisper a quiet loan.",
                    "original_chosen_reaction": "Snap back at the accountant's patronizing tone, then call Gareth Pym straight to the Dutch door to put certified double-puttied glazing heat-loss figures onto the table beside Julian's Kew contracts.",
                    "new_light_reframe": "Real craft (glazing thermal physics + botanical propagation) solves an authentic financial bottleneck.",
                    "voice_fingerprint_check": "Tart Kent botanist pride, grounded in real greenhouse numbers.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Declare his audit passed early on Wednesday afternoon.",
                    "original_chosen_reaction": "Note the spotless arithmetic dryly, yet refuse to sign a single word until Master Harlowe's gavel falls Thursday morning, convening his final Whitehall Sovereign Archive verdict at 4:10 PM Kalends of April.",
                    "new_light_reframe": "Keeps suspense tight right through Thursday's double climax.",
                    "voice_fingerprint_check": "Austere Victorian barrister discipline, exacting to the hour.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "227 consecutive zero-compulsion turns rock-solid; deep quiet enjoyment watching real glaziers and botanists answer London accountants on pure craft.",
                    "whole_life_pressure": "Keeping complete stillness by the open Dutch door while six English and Virginia specialists test every pound.",
                    "sensory_perceptions": {
                        "sight": "Stacked crates of beveled glass gleaming past the yard wall, Nigel Kemp's red fountain pen tapping column three, Gareth Pym's chalk-dusted knuckles on the Dutch door.",
                        "hearing": "Wind rattling blue tarps over oak rafters, crisp rustle of ledger pages.",
                        "touch_and_kinesthetics": "Cool cedar doorframe beside empty relaxed palms.",
                        "smell": "Linseed glazing putty, damp Kent earth, rosemary and winter vervain cuttings inside the cold-frames.",
                        "taste": "Clean spring rain air.",
                    },
                    "triggered_memories": ["Watching Vivienne check course four of Alderbrook's lime stone strictly on her own five-year budget."],
                    "emotions": {"surface_emotion": "quiet_amused_stillness", "hidden_underlying_emotion": "deep_pride_in_earned_craft"},
                    "needs": ["Keep zero shortcuts and zero Virginia charity anywhere near Kent's books"],
                    "intentions": "Stand back cleanly and let tomorrow's gavel close London and Kent for good.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gareth_pym",
                    "entity_type": "human",
                    "unconscious_effects": "Third-generation pride in honest Medway joinery and thermal glass fitting.",
                    "whole_life_pressure": "Six Kent tradesmen waiting to hear whether they lift beveled glass tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "A crisp London accountant frowning over boiler figures beside his own stacked glass crates.",
                        "hearing": "Beatrice calling him squarely to the Dutch door.",
                        "touch_and_kinesthetics": "Chalk-dusted wool cap gripped lightly in calloused fingers.",
                        "smell": "Fresh oak shavings and linseed putty.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Glazing his cousin's 1998 Maidstone orangery and cutting its coal bill by a third."],
                    "emotions": {"surface_emotion": "steady_craftsman_candor", "hidden_underlying_emotion": "quiet_eagerness_to_lift_glass"},
                    "needs": ["Get Phase Two glazing cleared tomorrow at 10:00 AM"],
                    "intentions": "Lay exact Medway thermal glazing benchmarks straight in front of Nigel Kemp.",
                    "internal_monologue": "London accountants always price a leaky Victorian roof as if it stayed leaky forever. Once my six lads bed double-puttied glass onto Bernard's heart-oak rafters, Dr. Ashworth's winter boiler drops nearly thirty percent.",
                },
                {
                    "character_id": "npc_clive_redfern",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce commitment to delivering 100p on the pound for legitimate domestic clients after Harbison's betrayal.",
                    "whole_life_pressure": "Drafting the joint consent order tonight for 10:00 AM Court 14.",
                    "sensory_perceptions": {
                        "sight": "Nigel Kemp checking Gareth Pym's certified thermal sheet beside Julian Brooks's Kew/USDA contracts and nodding once.",
                        "hearing": "Bernard Troughton's dry grunt of approval.",
                        "touch_and_kinesthetics": "Cool silk lining inside his folded overcoat.",
                        "smell": "Cedar potting benches and fresh English drizzle.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching honest small creditors lose half their pensions to liquidation fees in 2022."],
                    "emotions": {"surface_emotion": "urbane_chancery_precision", "hidden_underlying_emotion": "genuine_relief_and_professional_pride"},
                    "needs": ["Sign an airtight joint consent order tonight with Sir Edward Markham"],
                    "intentions": "Present the unanimous 100p domestic creditor consent schedule to Master Harlowe at 10:00 AM sharp.",
                    "internal_monologue": "Kemp could not punch a single hole past that glazier's heat-loss math and Kew's signed propagation fees. One hundred pence on the pound, zero Mayfair haircut, and Harbison's Jersey shell goes straight to Serious Fraud tomorrow morning.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ASHWORTH HERBARIUM POTTING SHED, KENT - AFTERNOON\n\n"
                "Wind rustles blue tarps above stacked crates of beveled glass outside the open Dutch door. "
                "Forensic accountant NIGEL KEMP, forty-seven, taps a red pen sharply on Year Three of BEATRICE ASHWORTH's ledger before CLIVE REDFERN, BERNARD TROUGHTON, SIR EDWARD MARKHAM, JULIAN BROOKS, VIVIENNE HARGRAVE, unshielded CLARA, COLIN LANGFORD, HENRIK, and empty-handed Damian.\n\n"
                "NIGEL KEMP\n"
                "Hold right there, Dr. Ashworth. Years one and two clear cleanly, yet your Year-Three winter heating projection leaves a nine-thousand-four-hundred-pound shortfall on civic-receiver escrow coverage. Wishful greenhouse optimism will not satisfy Mr. Redfern's pension trustees tomorrow morning.\n\n"
                "BEATRICE ASHWORTH\n"
                "Wishful optimism, Mr. Kemp? You priced Year-Three fuel off my leaking nineteen-eighties putty! And keep your hands in your pockets, Henrik Halvorsen, nobody wants Virginia mortar! Gareth, step into this doorway and hand this gentleman your glazing heat-retention schedule.\n\n"
                "GARETH PYM leans chalk-dusted elbows onto the Dutch half-door, sliding a stamped Medway guild thermal sheet straight onto cedar.\n\n"
                "GARETH PYM\n"
                "Certified twenty-eight percent winter boiler drop the day my six lads bed double-puttied beveled sashes onto Mr. Troughton's oak rafters, sir. Cuts twelve thousand two hundred pounds a year off Dr. Ashworth's fuel bill cleanly.\n\n"
                "JULIAN BROOKS lays two blue-stamped international contracts directly beside Pym's sheet.\n\n"
                "JULIAN BROOKS\n"
                "Paired with executed Chamber Two Kew Gardens and USDA Beltsville germplasm propagation retainers already signed under Accession Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two, Mr. Kemp. Fourteen thousand pounds annual public-science revenue, zero private American charity.\n\n"
                "Kemp runs his pocket calculator twice, glances once at Bernard Troughton's oak rafters through the doorway, and gives Clive Redfern one crisp nod.\n\n"
                "NIGEL KEMP\n"
                "Arithmetic holds cleanly across all ten years, Mr. Redfern. One hundred pence on the pound covered with a six-percent reserve margin.\n\n"
                "BERNARD TROUGHTON\n"
                "Good enough for Maidstone, Mr. Redfern! Honest glass, honest oak, zero Mayfair haircut, and my wife's pension paid in full. Put my name right at the top of Sir Edward's sheet.\n\n"
                "CLIVE REDFERN\n"
                "Agreed cleanly, Dr. Ashworth, Sir Edward. My chambers transmit our signed Joint Domestic Creditor Consent Schedule tonight for ten AM sharp in Court Fourteen, alongside my full affidavit freezing Giles Harbison's Jersey trust. "
                + sc("M", "person_or_agent", "npc_clive_redfern", 50, {"cognitive_beliefs": "kent_10_year_100p_civic_receiver_math_verified_zero_charity"}, "Clive Redfern verifies Kent's 10-year 100p civic-receiver schedule via Nigel Kemp and agrees to file the Joint Domestic Creditor Consent Order for Court 14")
                + "\n\n"
                "COLIN LANGFORD\n"
                "Spotless English arithmetic, Dr. Ashworth. However, Langford Trust signs nothing ahead of the gavel. Tomorrow at four-ten sharp inside Whitehall's Sovereign Archive, once Master Harlowe rules and glass touches oak, Francis Langford's Origin Audit renders its final verdict."
            )
        },
        "player_handoff": {
            "active_dilemma": "Gareth Pym's double-puttied thermal glazing benchmarks and Julian Brooks's executed Kew/USDA contracts closed Nigel Kemp's £9,400 gap cleanly with zero charity, locking Clive Redfern's 100p consent order for 10:00 AM Thursday while Colin Langford set his final Whitehall Origin Audit verdict for 4:10 PM Kalends of April.",
            "prompt": "Return upstairs to your timber-framed Kent coaching inn suite at 10:20 PM Wednesday night beside unshielded Clara on the eve of Kalends of April.",
        },
    }

    # =========================================================================
    # BEAT 292: Eve of the Kalends (Wednesday, Mar 31, 2027 | 10:20 PM)
    # =========================================================================
    move_292 = (
        "Six hours and fifty minutes later at ten-twenty quiet Wednesday night upstairs in our "
        "timber-framed Kent coaching inn suite overlooking rain-hushed Medway orchards, twelve "
        "hours ahead of Kalends of April and crossing two hundred and twenty-eight consecutive "
        "zero-compulsion turns while Henrik and Vivienne rest peacefully downstairs beside the "
        "banked coal grate, I hang my damp wool coat neatly inside the oak wardrobe. Crossing "
        "unhurriedly to unshielded Clara beside the diamond-leaded window sash, I rest my warm "
        "palm lightly over hers on the dark wood and ask with dry, unarmored amusement whether "
        "she ever pictured an English silk, a Maidstone millwright, and a third-generation glazier "
        "finishing eighteen sixty-four together over a boiler spreadsheet."
    )
    beat_292: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 292,
            "scene_title": "Eve of the Kalends",
            "location_id": "loc_kent_coaching_inn_suite",
            "in_world_timestamp": "2027-03-31T22:20:00Z",
            "in_world_day_label": "Wednesday, Mar 31, 2027 -- 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 50 minutes",
            "calendar_check": "Advances monotonically +6h 50m from 2027-03-31T15:30:00Z to 2027-03-31T22:20:00Z (Wednesday night in Kent; 11h 40m before Thu Apr 1 10:00 AM Court 14).",
            "why_cut_here": "Intimacy Balance Beat #1 of Chunk 21: crisp HBO fade-to-black honoring 228 unbroken zero-compulsion turns on the exact eve of Kalends of April, mirroring Beat 278's clean restraint before Beat 300 delivers non-graphic soft-erotic adult prose back home in Virginia (50/50 split).",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants one unhurried, armor-free night with Damian before Thursday's double climax closes 163 years of 1864 reckoning.",
                    "what_if_they_fail": "They carry exhaustion and old 1864 shadows into Court 14 and Whitehall instead of standing clear-eyed.",
                    "why_now": "Midnight turns March into April 1, Kalends of April, inside two hours.",
                },
                "value_charge_flip": "pre_climax_strain: taut -> serene_unarmored_parity",
                "active_opposition_and_clock": "11 hours 40 minutes to Master Harlowe's Court 14 gavel and Colin Langford's final Kalends of April verdict; 34 days to Bramwell's May 4 ballot.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow closes a 163-year transatlantic reckoning across Court 14, Kent's conservatory roof, and Whitehall's Sovereign Archive, while Virginia's May 4 ballot still waits across the water. SHOULD: Meet Kalends of April grounded in quiet, unforced love and pride in ordinary craft rather than old gothic swagger.",
            "pressure_and_dilemma": "Even on the threshold of closing 1864 cleanly, neither of them forgets that real stewardship means returning home to win Bramwell's voters honestly in May.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Clive Redfern agreed to file the unanimous 100p Joint Domestic Creditor Consent Schedule and SFO Jersey freeze affidavit tomorrow at 10:00 AM",
                        "Gareth Pym's beveled glass crates sit ready to lift onto Beatrice's oak rafters the hour Master Harlowe signs",
                        "Colin Langford convenes his final Kalends of April verdict at Whitehall at 4:10 PM Thursday",
                    ],
                    "falsely_believes": [
                        "That once April 1 closes spotless in London, Councilman Calvin Briggs's May 4 debate in Bramwell will stay purely routine",
                    ],
                    "hides": [
                        "Quiet awe at how completely Damian has transformed across 228 consecutive clean turns without losing a drop of his wit",
                    ],
                    "must_not_know": [
                        "That Blue Ridge Corridor Land Group is preparing a glossy county mailer targeting Pillar Three back in Virginia",
                    ],
                },
            },
            "cause_and_effect": "Because honest thermal glazing math and Kew contracts closed Kent's final accounting hurdle -> Damian and Clara claim one serene, unhurried night in Kent rain before Thursday's Kalends of April climax -> both wake rested and clear-eyed for Court 14 and Whitehall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a melodramatic monologue about destiny on the eve of April 1.",
                    "original_chosen_reaction": "Tease Damian fondly about watching a Lincoln's Inn silk, a Maidstone millwright, and a glazier finish 1864 over a boiler spreadsheet, share one slow unhurried kiss, and click the brass lamp cleanly dark (crisp HBO fade-to-black).",
                    "new_light_reframe": "Anchors genuine intimacy in shared humor, craft, and calm trust rather than theatrical stakes.",
                    "voice_fingerprint_check": "Clara's unmistakable dry warmth, archival clarity, and affectionate candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "228 consecutive zero-compulsion turns; old restless hunger wholly quiet beside chosen parity.",
                    "whole_life_pressure": "Dawn train to London for 10:00 AM Chancery Court 14.",
                    "sensory_perceptions": {
                        "sight": "Rain beading across diamond-leaded orchard panes, warm amber coal glow over low dark oak beams.",
                        "hearing": "Soft Kent rain on slate eaves, quiet hearth crackle.",
                        "touch_and_kinesthetics": "Clara's warm fingers curling beneath his palm along the dark wooden sash.",
                        "smell": "Coal smoke, rain-wet orchard earth, clean wool.",
                        "taste": "Faint warmth of evening tea.",
                    },
                    "triggered_memories": ["Standing on Beat One's wet limestone steps five months ago holding two glasses of neat bourbon."],
                    "emotions": {"surface_emotion": "warm_dry_serenity", "hidden_underlying_emotion": "deep_unarmored_devotion"},
                    "needs": ["Rest beside unshielded Clara before Kalends of April"],
                    "intentions": "Meet Thursday morning clear-eyed and unforced.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned ease after watching five months of zero-compulsion discipline reshape two continents.",
                    "whole_life_pressure": "Early alarm set for the London morning train.",
                    "sensory_perceptions": {
                        "sight": "Damian's relaxed shoulders in amber coal light, rain streaking dark orchard glass.",
                        "hearing": "Steady Medway drizzle outside the inn eaves.",
                        "touch_and_kinesthetics": "Damian's steady palm warm over hers, cool brass bedside lamp switch.",
                        "smell": "Clean linen, coal warmth, damp English spring air.",
                        "taste": "Warm lips and quiet breath.",
                    },
                    "triggered_memories": ["Clicking the brass lamp dark in Halvorsen Manor's library on the eve of February second."],
                    "emotions": {"surface_emotion": "affectionate_ease", "hidden_underlying_emotion": "profound_chosen_belonging"},
                    "needs": ["Quiet closeness before Thursday's final English gavel"],
                    "intentions": "Share one unhurried kiss, turn the brass door latch, and sleep peacefully beside Damian.",
                    "internal_monologue": "Two hundred twenty-eight clean turns, and tomorrow a hundred sixty-three years of eighteen sixty-four closes in plain daylight. Let London and Virginia wait behind this latch until sunrise.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. KENT COACHING INN UPSTAIRS SUITE - NIGHT\n\n"
                "March rain murmurs across diamond-leaded orchard panes while coal firelight warms low oak beams. "
                "Unshielded CLARA curls her warm fingers beneath Damian's palm on the dark wood sill, dry fondness steadying her smile.\n\n"
                "CLARA\n"
                "Honestly, Mr. Halvorsen, if you had told me back in October rain that eighteen sixty-four would finally come down to a Lincoln's Inn silk, a Maidstone millwright, and a third-generation glazier arguing winter boiler efficiency over a potting bench, I would have handed back my bourbon tumbler on the spot.\n\n"
                "She turns cleanly from the rain-wet sash, resting one warm hand lightly against Damian's dark linen collar.\n\n"
                "CLARA\n"
                "Yet look how honest that room felt this afternoon. Not one forced eye, not one hidden Virginia cheque, and Clive Redfern walked out of Beatrice's brick yard ready to help Sir Edward bury Giles Harbison's Jersey trust in broad daylight. Even Henrik looked genuinely relieved keeping his wallet bolted shut while Gareth Pym proved double-puttied oak beats a Mayfair haircut.\n\n"
                "Her smile settles by half a degree into candid, clear-eyed stillness beneath the amber coal glow.\n\n"
                "CLARA\n"
                "Two hundred and twenty-eight consecutive turns without forcing a single living mind, Damian. Tomorrow morning Master Harlowe signs Phase Two glass onto Beatrice's roof, Bernard Troughton takes home a one-hundred-pence court order for his wife's pension, and at four-ten sharp Colin Langford closes Francis Langford's hundred-sixty-three-year probation inside Whitehall. Then we fly home to Virginia spring, Vivienne's rising Alderbrook window sills, and whatever tough fair debate Calvin Briggs brings onto Main Street before May fourth.\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, unhurried kiss wholly free of haste or armor. Drawing back half an inch, she reaches past his dark linen cuff, turns the brass door latch softly, and clicks the bedside lamp dark. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "kent_coaching_inn_suite", "emotional": "deep_220_beat_home_soil_devotion -> serene_228_beat_kalends_eve_parity"}, "Damian settles into crisp HBO fade-to-black stillness beside unshielded Clara across 228 unbroken zero-compulsion turns on Kalends of April eve")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "kent_coaching_inn_suite", "emotional": "radiant_220_beat_homecoming_devotion -> serene_228_beat_kalends_eve_parity"}, "Unshielded Clara clicks the brass lamp dark for crisp HBO fade-to-black stillness before Kalends of April")
                + "\n\n"
                "CLARA\n"
                "Until sunrise, though, Court Fourteen, Whitehall, and every ballot box in Virginia stay outside this oak latch. Leave tomorrow in the rain, Damian, and come to bed.\n\n"
                "Warm coals glow low across dark oak floorboards as the room falls quiet.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Kalends of April dawns in less than twelve hours with both Chancery Court 14's 10:00 AM gavel and Colin Langford's 4:10 PM Whitehall Sovereign Archive verdict waiting back-to-back.",
            "prompt": "Take your seat motionless inside Royal Courts of Justice Chancery Court 14 at 10:00 AM sharp Thursday, April 1, 2027 beside unshielded Clara, Henrik, Vivienne, Beatrice, Bernard Troughton, and Colin Langford.",
        },
    }

    return [
        (move_289, beat_289),
        (move_290, beat_290),
        (move_291, beat_291),
        (move_292, beat_292),
    ]


def _build_chunk_21_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 293-296 (Kalends of April in Court Fourteen, First Glass on Oak, Francis Langford's Final Ink, Fleet Street Farewell)."""

    # =========================================================================
    # BEAT 293: Kalends of April in Court Fourteen (Thursday, Apr 1, 2027 | 10:00 AM)
    # =========================================================================
    move_293 = (
        "Eleven hours and forty minutes across the fade-to-black to ten o'clock sharp bright "
        "Thursday morning, April first, twenty-twenty-seven -- Kalends of April -- inside London's "
        "packed Royal Courts of Justice Chancery Court Fourteen, I take my seat motionless in row "
        "one beside Henrik, Vivienne Hargrave, and unshielded Clara with both hands open on my "
        "knees and zero compulsion across two hundred and twenty-nine consecutive beats. Keeping "
        "my gaze cleanly clear of wholly unshielded Master Philip Harlowe, Clive Redfern, Bernard "
        "Troughton, and Isabel Morales on the press bench while Colin Langford watches silent "
        "beside Dr. Alistair Finch, I listen steadily as Redfern and Sir Edward Markham step to "
        "the rail together to settle eighteen sixty-four and Kent's roof in plain English law."
    )
    beat_293: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 293,
            "scene_title": "Kalends of April in Court Fourteen",
            "location_id": "loc_rcj_chancery_court_14",
            "in_world_timestamp": "2027-04-01T10:00:00Z",
            "in_world_day_label": "Thursday, Apr 1, 2027 -- 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 40 minutes",
            "calendar_check": "Advances monotonically +11h 40m from 2027-03-31T22:20:00Z to 2027-04-01T10:00:00Z (Thursday morning, Kalends of April 2027; exact Court 14 adjudication hour).",
            "why_cut_here": "Climax of the entire London/Kent High Court liquidation arc: Clive Redfern exposes Giles Harbison's covert Jersey vehicle Lombard Wharf Factors in open court, joins Sir Edward Markham's SFO criminal-freeze referral, and settles all 38% legitimate domestic creditors (led by Bernard Troughton) onto the 100p direct Kent civic-receiver schedule while Master Harlowe releases Phase Two glazing and PERMANENTLY RETIRES both Court 14 triggers (`trg_london_thames_solent_liquidation_1864_ledger` and `trg_kent_glazier_april1_staging_undertaking`)!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sir Edward Markham, Beatrice Ashworth, Bernard Troughton, and Clive Redfern want Master Philip Harlowe to sequester Harbison's Jersey shell, enter the unanimous 100p direct Kent civic-receiver repayment schedule, and release Phase Two UK National Heritage glazing funds today.",
                    "what_if_they_fail": "Phase Two stays frozen mid-rafter in April rain and Colin Langford fails Condition One at Whitehall this afternoon.",
                    "why_now": "Thursday, April 1 at 10:00 AM is the hard Kalends of April statutory deadline in Chancery Court 14.",
                },
                "value_charge_flip": "london_kent_adjudication: contested -> permanently_settled_100p_in_daylight",
                "active_opposition_and_clock": "Giles Harbison's Jersey shell Lombard Wharf Factors (attempting last-minute proxy notice) + Colin Langford's 4:10 PM Whitehall Origin Audit.",
                "someone_behaves_badly": "A junior Jersey proxy solicitor rises briefly attempting to enter a last-second Lombard Wharf Factors adjournment objection, and Master Philip Harlowe slices him down cold in two sentences before referring his instructing principal straight to UK Serious Fraud.",
            },
            "core_problem": "IS: Giles Harbison's Jersey vehicle Lombard Wharf Factors sends a junior proxy solicitor trying one last-minute adjournment play on April 1 morning. SHOULD: Crush the covert Jersey shell with UK Serious Fraud criminal referral, protect honest British tradesmen at 100p on the pound strictly off Kent revenue, release Phase Two glazing, and close the 1864 Master Ledger liquidation contest permanently.",
            "pressure_and_dilemma": "Even victory must carry zero Halvorsen charity and preserve Beatrice's honest 10-year Medway Glazing repayment so both Master Harlowe and Colin Langford certify Condition One spotless.",
            "active_triggers_and_rules_audit": _audit_triggers(
                NINE_START,
                overrides={
                    "trg_london_thames_solent_liquidation_1864_ledger": (
                        "expired_explicitly",
                        "RETIRED EXPLICITLY TO EXPIRED: Master Philip Harlowe permanently dismisses Thames & Solent's liquidation claim over the 1864 Master Ledger and Kent's £180,000 Medway escrow, sequesters Giles Harbison's Jersey shell Lombard Wharf Factors with UK Serious Fraud referral, and ratifies the 100p direct Kent civic-receiver repayment stream.",
                    ),
                    "trg_kent_glazier_april1_staging_undertaking": (
                        "expired_explicitly",
                        "RETIRED EXPLICITLY TO EXPIRED: Master Philip Harlowe lifts Interim Staging Undertaking 2027-CH-14 completely and releases UK National Heritage's Phase Two glazing draw immediately so Gareth Pym's six Kent glaziers lift new glass onto Beatrice's wind-braced oak rafters today (zero Halvorsen charity).",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_master_harlowe": {
                    "knows": [
                        "Clive Redfern's sworn Bar affidavit and Isabel Morales's certified Jersey registry records prove Lombard Wharf Factors is Giles Harbison's covert family trust",
                        "Nigel Kemp and Sir Edward Markham verified Beatrice Ashworth's 10-year 100p direct Kent civic-receiver repayment schedule off herbarium and Chamber Two science revenue with zero private Virginia charity",
                        "Bernard Troughton and all 38% legitimate domestic British creditors consent to the 100p direct civic-receiver stream",
                    ],
                    "falsely_believes": [
                        "That the Virginia visitors in row one are simply American heritage trustees observing an unusually honorable English insolvency settlement",
                    ],
                    "hides": [
                        "Deep judicial satisfaction seeing a Lincoln's Inn silk defend small pensioners and bury an offshore proxy cleanly",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or Francis Langford's supernatural Clause Four origin",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Master Harlowe just entered final orders releasing Phase Two glass, locking Harbison's Jersey shell under SFO referral, and protecting Bernard Troughton at 100p with zero Virginia charity",
                        "Zero compulsion touched a single barrister, master, tradesman, or clerk in London or Kent",
                    ],
                    "falsely_believes": [
                        "Nothing material inside Court 14; he now prepares strictly for his 4:10 PM Whitehall closing sitting",
                    ],
                    "hides": [
                        "Quiet awe that Damian and Clara cleared both Bramwell March 28 and London April 1 without a single stain",
                    ],
                    "must_not_know": [
                        "That a domestic Virginia rezoning PAC back home is about to challenge Pillar Three on Bramwell's May 4 ballot",
                    ],
                },
            },
            "cause_and_effect": "Because Clive Redfern joined Sir Edward Markham with sworn SFO Jersey freeze affidavits and verified 100p Kent arithmetic -> Master Harlowe cuts down Lombard Wharf's proxy solicitor cold, refers Harbison's Jersey shell to UK Serious Fraud, ratifies the 100p direct Kent civic-receiver repayment stream, and releases Phase Two glazing -> both Court 14 April 1 clocks retire cleanly to `expired`.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_master_harlowe",
                    "obvious_cliche_reaction": "Deliver a sentimental speech praising transatlantic friendship.",
                    "original_chosen_reaction": "Cut down Lombard Wharf Factors' junior proxy solicitor with surgical Chancery frost, sequester Harbison's Jersey vehicle under SFO referral, commend Clive Redfern's Bar standards cleanly, and release Phase Two UK Heritage funds on wet ink.",
                    "new_light_reframe": "Gives the English courtroom climax crisp, authentic Royal Courts gravity.",
                    "voice_fingerprint_check": "Dry 64-year-old Chancery Master precision: spare, authoritative, devastatingly clear.",
                },
                {
                    "character_id": "npc_clive_redfern",
                    "obvious_cliche_reaction": "Gush gratefully toward Damian or Beatrice after winning.",
                    "original_chosen_reaction": "Accept Master Harlowe's commendation with crisp Lincoln's Inn poise, hand Bernard Troughton his stamped 100p court order first, and tell Beatrice dryly to keep her quarterly Kent ledger on time for ten years.",
                    "new_light_reframe": "Preserves Redfern's dignified, razor-sharp independence to the final syllable.",
                    "voice_fingerprint_check": "Immaculate London Chancery silk, unsentimental, proud.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "229 consecutive zero-compulsion turns unbroken; deep calm watching real law close a 163-year transatlantic storm without one forced word.",
                    "whole_life_pressure": "Two more stops today: Gareth Pym lifting first glass in Kent at 1:15 PM, then Colin Langford's final Whitehall verdict at 4:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Bright April sun cutting tall Chancery windows, Master Harlowe's crimson stamp striking vellum, Bernard Troughton's weathered face easing behind Clive Redfern's silk gown.",
                        "hearing": "The crisp rap of Chancery order entry, Isabel's pen racing on the press rail.",
                        "touch_and_kinesthetics": "Warm oak gallery bench beneath relaxed empty palms.",
                        "smell": "Beeswax wood polish, parchment ink, crisp spring rain clearing off the Strand.",
                        "taste": "Clean morning tea.",
                    },
                    "triggered_memories": ["Listening to Senior Judge Halstead bring down February second's gavel in Bramwell Courthouse while Virginia snow fell outside."],
                    "emotions": {"surface_emotion": "composed_stillness", "hidden_underlying_emotion": "profound_quiet_vindication"},
                    "needs": ["Witness Court 14 close cleanly", "Accompany Beatrice down to Kent to watch first glass touch oak"],
                    "intentions": "Step out into April sun beside Clara, Henrik, Vivienne, and Beatrice and head straight for Kent's conservatory yard.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_master_harlowe",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of English Chancery discipline shining cleanly when honest barristers and honest tradesmen align.",
                    "whole_life_pressure": "Afternoon corporate insolvency docket waiting after lunch.",
                    "sensory_perceptions": {
                        "sight": "Redfern's sworn SFO affidavit resting beside Sir Edward's direct civic-receiver repayment table and Nigel Kemp's certified zero-charity audit.",
                        "hearing": "The junior Jersey proxy solicitor stuttering under his icy interruption.",
                        "touch_and_kinesthetics": "Heavy silver fountain pen pressing firm across cream court parchment.",
                        "smell": "Old calfskin statutes and fresh black Chancery ink.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Watching honest Kent tradesmen get shortchanged in a 2019 receivership and vowing never to allow hidden offshore buyers inside his court again."],
                    "emotions": {"surface_emotion": "frosty_judicial_command", "hidden_underlying_emotion": "rare_quiet_satisfaction"},
                    "needs": ["Enter final airtight orders releasing Phase Two glass and locking Harbison's Jersey shell"],
                    "intentions": "Close Thames & Solent's liquidation contest permanently and refer Lombard Wharf Factors straight to UK Serious Fraud.",
                    "internal_monologue": "Not often a Master sees opposing silk unite to strip an offshore fraudster bare and hand a retired timber merchant one hundred pence on the pound without a Mayfair haircut. Enter every line in bold ink.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Months of winter roof dread releasing cleanly into steady Kent resolve.",
                    "whole_life_pressure": "Telephoning Gareth Pym at 10:25 AM sharp so his six glaziers unwrap the beveled glass crates by noon.",
                    "sensory_perceptions": {
                        "sight": "Master Harlowe's crimson stamp hitting her Phase Two UK National Heritage release order.",
                        "hearing": "Clive Redfern telling her dryly not to miss a single quarterly remittance for ten years.",
                        "touch_and_kinesthetics": "Gloved fingers gripping her brass-clasped account binder steady.",
                        "smell": "Oak polish and April rain air.",
                        "taste": "Clear water.",
                    },
                    "triggered_memories": ["Standing in Virginia frost refusing Simon Pritchard's £1.2 million cheque and Henrik's checkbook alike."],
                    "emotions": {"surface_emotion": "dry_kent_poise", "hidden_underlying_emotion": "fierce_gratitude_for_honest_ground"},
                    "needs": ["Get Gareth Pym's first glass sash onto her oak rafters before 2:00 PM"],
                    "intentions": "Shake Bernard Troughton's hand outside Court 14 and drive straight down to Kent.",
                    "internal_monologue": "Ten honest years paid off our own Kent ledgers, zero Halvorsen pennies, Gareth's six lads lifting beveled glass onto Bernard's oak rafters by lunch, and Giles Harbison facing Serious Fraud. Worth every sleepless winter night.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ROYAL COURTS OF JUSTICE, CHANCERY COURT 14 - MORNING\n\n"
                "April sun cuts tall Chancery glass. A junior Jersey proxy solicitor rises beside the defense rail as unshielded MASTER PHILIP HARLOWE checks CLIVE REDFERN's sworn affidavit beside SIR EDWARD MARKHAM, BEATRICE ASHWORTH, BERNARD TROUGHTON, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, COLIN LANGFORD, DR. ALISTAIR FINCH, ISABEL on the press bench, and empty-handed Damian.\n\n"
                "JERSEY PROXY SOLICITOR\n"
                "Master Harlowe, Lombard Wharf Factors moves for a fourteen-day Jersey jurisdictional adjournment pending...\n\n"
                "MASTER HARLOWE\n"
                "Sit down, Counselor! Mr. Redfern's sworn Bar affidavit paired with certified Jersey registry rolls proves your instructing client is a covert offshore vehicle of Mr. Giles Harbison attempting to buy distressed domestic claims behind court oversight. Your adjournment motion is STRUCK, Lombard Wharf Factors' offshore accounts are FROZEN forthwith, and your principal's papers go straight to the UK Serious Fraud Office before noon!\n\n"
                "CLIVE REDFERN rises in full Lincoln's Inn dignity, bowing once to the bench.\n\n"
                "CLIVE REDFERN\n"
                "Much obliged, Master. My chambers commend Sir Edward Markham and forensic accountant Nigel Kemp. On behalf of Mr. Bernard Troughton and all thirty-eight percent legitimate domestic British creditors, we jointly submit our unanimous Consent Schedule settling Kent's one-hundred-eighty-thousand-pound Medway escrow into Sir Edward's direct Kent civic-receiver stream at one hundred pence on the pound over ten honest years strictly off Ashworth Herbarium and Chamber Two science revenue, zero American charity involved.\n\n"
                "BERNARD TROUGHTON\n"
                "One hundred pence on the pound, Master, zero Mayfair haircut, and straight oak holding up Kent's roof. Signed freely.\n\n"
                "MASTER HARLOWE stamps his crimson Chancery seal twice with ringing finality.\n\n"
                "MASTER HARLOWE\n"
                "Exemplary Bar standards, Mr. Redfern, and fair restitution, Mr. Troughton. Final Orders entered on Kalends of April: Thames and Solent's liquidation claims over the eighteen sixty-four Master Ledger and Kent's Medway escrow are PERMANENTLY DISMISSED WITH PREJUDICE, Harbison's Jersey shell stands sequestered for Serious Fraud, Interim Staging Undertaking Twenty-Twenty-Seven-C-H-Fourteen is LIFTED, and UK National Heritage's Phase Two glazing funds release immediately! Court permanently adjourned! "
                + sc("N", "rule_or_effect", "trg_london_thames_solent_liquidation_1864_ledger", 100, {"activation_status": "expired", "intensity_level": "permanently_closed_april_1_court_14_sfo_jersey_freeze_100p_consent"}, "Master Philip Harlowe permanently dismisses Thames & Solent's 1864 Master Ledger & £180K Kent escrow liquidation contest, freezes Harbison's Jersey shell with SFO referral, and ratifies the 100p direct Kent civic-receiver schedule", trigger_id="trg_london_thames_solent_liquidation_1864_ledger")
                + " "
                + sc("N", "rule_or_effect", "trg_kent_glazier_april1_staging_undertaking", 100, {"activation_status": "expired", "intensity_level": "phase_two_glazing_released_april_1_zero_charity"}, "Master Harlowe lifts Interim Staging Undertaking 2027-CH-14 and releases UK National Heritage Phase Two glazing funds immediately with zero Halvorsen charity", trigger_id="trg_kent_glazier_april1_staging_undertaking")
                + "\n\n"
                "CLIVE REDFERN hands Bernard Troughton his stamped court order, then offers Beatrice one dry, crisp nod.\n\n"
                "CLIVE REDFERN\n"
                "Keep every quarterly Kent remittance punctual for ten years, Dr. Ashworth. Good morning, all.\n\n"
                "BEATRICE ASHWORTH\n"
                "To the exact shilling, Mr. Redfern! Excuse me, everyone; Gareth Pym is waiting by his ladders in Kent, and our first pane of beveled glass goes up before two o'clock!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Master Philip Harlowe permanently closed Thames & Solent's 1864 ledger and Kent escrow contest, sequestered Harbison's Jersey shell with UK Serious Fraud referral, entered the 100p direct Kent civic-receiver repayment stream, and released Phase Two UK National Heritage glazing funds!",
            "prompt": "Drive down into bright Kent sunshine at 1:15 PM beside unshielded Clara, Henrik, Vivienne, Beatrice, Bernard Troughton, and Colin Langford to watch master glazier Gareth Pym lift the first new beveled glass sash onto Beatrice's 1840s oak rafters.",
        },
    }

    # =========================================================================
    # BEAT 294: First Glass on Oak (Thursday, Apr 1, 2027 | 1:15 PM)
    # =========================================================================
    move_294 = (
        "Three hours and fifteen minutes later at one-fifteen bright Thursday afternoon inside "
        "Ashworth Herbarium's sunlit brick conservatory yard in Kent -- after UK National "
        "Heritage's Phase Two glazing wire cleared Beatrice's Medway account before noon -- I stand "
        "calmly clear of the chalk-dusted scaffolding beside unshielded Clara, Henrik, Vivienne "
        "Hargrave, Julian Brooks, and Colin Langford with both hands open and zero compulsion "
        "across two hundred and thirty consecutive beats. Dropping my eyes politely off wholly "
        "unshielded master glazier Gareth Pym, his six Kent tradesmen, and retired timber merchant "
        "Bernard Troughton holding his stamped one-hundred-pence court order, I watch the first "
        "new beveled glass sash rise cleanly into the April sun above Vivienne's thriving "
        "Appalachian cuttings."
    )
    beat_294: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 294,
            "scene_title": "First Glass on Oak",
            "location_id": "loc_ashworth_conservatory_yard_kent",
            "in_world_timestamp": "2027-04-01T13:15:00Z",
            "in_world_day_label": "Thursday, Apr 1, 2027 -- 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h 15m from 2027-04-01T10:00:00Z to 2027-04-01T13:15:00Z (Thursday early afternoon, Kalends of April; 2h 55m before Colin Langford's 4:10 PM Whitehall closing sitting).",
            "why_cut_here": "Pays off Beatrice Ashworth's, Gareth Pym's, and Bernard Troughton's entire Season 4-5 Kent craft arc in physical sunlight: beveled glass seats cleanly into double-puttied heart-oak rafters paid strictly by honest Kent wages and zero Halvorsen charity, while Isabel snaps one unbought Fleet Street photograph from the public lane and refuses a ride back to London.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice, Gareth Pym, and Bernard Troughton want to verify physical Phase Two glazing and honest debt standing in daylight before Colin Langford closes his Kalends of April audit at Whitehall.",
                    "what_if_they_fail": "Any shortcut or private subsidy would taint Kent's victory right before Langford's 4:10 PM final signature.",
                    "why_now": "UK National Heritage's Phase Two wire just cleared at noon, unlocking Gareth Pym's six Kent glaziers on April 1 itself.",
                },
                "value_charge_flip": "kent_conservatory_roof: exposed_bare_rafters -> first_beveled_glass_seated_cleanly_in_sunlight",
                "active_opposition_and_clock": "2 hours 55 minutes to Colin Langford's final 4:10 PM Whitehall Origin Audit verdict.",
                "someone_behaves_badly": "When Henrik politely offers Isabel a seat in their London hire car back to Whitehall from the brick lane, Isabel cuts him off dryly over her camera strap, reminding both brothers her five-paper bureau pays its own Kent train fare.",
            },
            "core_problem": "IS: Months of financial warfare over Kent's 1840s roof finally resolve into ordinary, physical craft: linseed putty, heart-oak rafters, beveled glass, and an honest ten-year repayment ledger. SHOULD: Honor the tradesmen and botanists on their own terms without stealing their moment or offering patronizing favors.",
            "pressure_and_dilemma": "Even in earned sunlight, Colin Langford still holds his silent final judgment until 4:10 PM at Whitehall, and Bramwell's May 4 ballot awaits back across the Atlantic.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_POST_293),
            "who_knows_what": {
                "npc_gareth_pym": {
                    "knows": [
                        "UK National Heritage's Phase Two draw hit Medway bank at 12:04 PM sharp",
                        "His six Kent glaziers just bedded the first beveled glass sash cleanly onto Bernard Troughton's 2021 heart-oak rafters",
                    ],
                    "falsely_believes": [
                        "That Colin Langford is merely an austere London heritage trust solicitor inspecting Victorian joinery",
                    ],
                    "hides": [
                        "Deep artisan pride seeing three generations of Medway glazing hold true in April sun",
                    ],
                    "must_not_know": [
                        "Vampire biology or Clause Four lore",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Master Harlowe sequestered Harbison's Jersey shell and entered the 100p direct Kent civic-receiver schedule cleanly",
                        "She is shooting one candid public-lane photograph of Gareth Pym lifting the first glass sash for Friday's five-paper & Fleet Street edition",
                    ],
                    "falsely_believes": [
                        "Nothing material; she keeps strict editorial distance from Halvorsen Manor",
                    ],
                    "hides": [
                        "Genuine warmth watching Beatrice Ashworth and Bernard Troughton shake hands without a rich patron anywhere near the ledger",
                    ],
                    "must_not_know": [
                        "Private supernatural details of Colin Langford's 4:10 PM Whitehall closing sitting",
                    ],
                },
            },
            "cause_and_effect": "Because Master Harlowe released UK National Heritage's Phase Two wire this morning -> Gareth Pym's six Kent glaziers bed the first beveled glass sash cleanly onto Bernard Troughton's oak rafters while Troughton shakes Beatrice's hand on 100p direct repayment -> Colin Langford witnesses Condition One fulfilled physically before driving back to Whitehall for 4:10 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bernard_troughton",
                    "obvious_cliche_reaction": "Weep emotionally and thank Damian for saving Kent.",
                    "original_chosen_reaction": "Inspect his own 2021 heart-oak ridge beam under the newly bedded glass sash, shake Gareth Pym's and Beatrice's hands with dry Maidstone grit, and remind Beatrice to keep her quarterly civic cheques punctual.",
                    "new_light_reframe": "Honors working-class pride and mutual respect without sentimentality.",
                    "voice_fingerprint_check": "Plainspoken Kent millwright cadence, weathered, proud.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Join the group toast in the yard and ride back to London together.",
                    "original_chosen_reaction": "Shoot two sharp frames strictly from outside the public brick lane wall and turn down Henrik's lift back to London flatly on syndicate rail fare.",
                    "new_light_reframe": "Keeps Isabel's unbought independence razor-consistent right through the English triumph.",
                    "voice_fingerprint_check": "Sharp journalist economy, zero favors owed.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "230 consecutive zero-compulsion turns steady; quiet, luminous satisfaction watching sunlight strike new glass nobody forced into place.",
                    "whole_life_pressure": "Returning to Whitehall by 4:10 PM for Colin Langford's final verdict.",
                    "sensory_perceptions": {
                        "sight": "Bright April sunlight flashing across the first beveled glass sash settling neatly into double-puttied oak, Vivienne's green Appalachian cuttings thriving below.",
                        "hearing": "Wooden glazing mallets tapping brass sprigs flush, cheerful Kent chatter along the scaffolding.",
                        "touch_and_kinesthetics": "Warm brick parapet beside relaxed open hands.",
                        "smell": "Fresh linseed putty, damp Kent loam, rosemary and vervain foliage.",
                        "taste": "Clean April breeze.",
                    },
                    "triggered_memories": ["Watching Henrik mortise white-oak porch rails in November frost after deeding away 312 timber acres."],
                    "emotions": {"surface_emotion": "quiet_earned_warmth", "hidden_underlying_emotion": "deep_appreciation_for_craft"},
                    "needs": ["Respect Beatrice's and Gareth's moment completely", "Meet Colin Langford at Whitehall at 4:10 PM"],
                    "intentions": "Let Beatrice, Vivienne, Gareth, and Troughton own this sunlit yard before heading back to London.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gareth_pym",
                    "entity_type": "human",
                    "unconscious_effects": "Artisan pride filling every step on the scaffold as his six joiners set straight glass.",
                    "whole_life_pressure": "Three more bays to glaze before Kent rain rolls in Friday evening.",
                    "sensory_perceptions": {
                        "sight": "Clear spring light passing straight through newly bedded glass onto Beatrice's cold-frames.",
                        "hearing": "Bernard Troughton calling up from the brick walk.",
                        "touch_and_kinesthetics": "Pliable linseed putty warm against brass putty knife.",
                        "smell": "Seasoned oak and fresh glazing compound.",
                        "taste": "Dry chalk dust.",
                    },
                    "triggered_memories": ["Turning down Canterbury cathedral's contract eight days ago on Beatrice's plain word."],
                    "emotions": {"surface_emotion": "beaming_artisan_pride", "hidden_underlying_emotion": "relief_for_his_six_families"},
                    "needs": ["Seat bay one weather-tight before three o'clock"],
                    "intentions": "Lock the first beveled pane flush and salute Bernard's heart-oak rafters.",
                    "internal_monologue": "Twelve-oh-four sharp UK Heritage cleared our Medway bank, six lads on full spring wages, and Bernard's oak holds every single pane plumb. Best April Fool's Day Kent ever saw.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet joy seeing her three Appalachian cuttings catch sunlight under Beatrice's first new glass pane while her own Alderbrook window sills stand set back in Goochland.",
                    "whole_life_pressure": "Checking her Goochland foreman's Thursday timber-delivery confirmation before boarding Friday's flight home.",
                    "sensory_perceptions": {
                        "sight": "Bright sun flashing across newly seated English glass above thriving crimson-veined shoots.",
                        "hearing": "Beatrice and Bernard shaking hands cleanly on the brick walk.",
                        "touch_and_kinesthetics": "Cool cast-iron frame rim under her fingertips.",
                        "smell": "Warm glasshouse soil and linseed putty.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in burnt Goochland snow swearing she would invite everyone for tea the first morning new glass held winter rain."],
                    "emotions": {"surface_emotion": "dry_luminous_pride", "hidden_underlying_emotion": "deep_sisterhood_of_craft"},
                    "needs": ["Finish Whitehall at 4:10 PM and fly home to raise Alderbrook's heart-pine roof"],
                    "intentions": "Congratulate Beatrice cleanly as an equal builder.",
                    "internal_monologue": "First English glass seated dry on oak today, and next week my own heart-pine rafters rise over course six and dressed limestone sills in Goochland without owing a single patron a penny. Worth every blister.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ASHWORTH HERBARIUM CONSERVATORY YARD, KENT - AFTERNOON\n\n"
                "Bright April sun flashes off the first beveled glass sash settling smoothly onto wind-braced 1840s oak rafters as GARETH PYM taps brass glazing sprigs flush above BEATRICE ASHWORTH, BERNARD TROUGHTON, VIVIENNE HARGRAVE, JULIAN BROOKS, unshielded CLARA, HENRIK, COLIN LANGFORD, and empty-handed Damian. Beyond the low brick lane wall, ISABEL snaps two sharp frames.\n\n"
                "GARETH PYM\n"
                "(calling bright from the scaffold)\n"
                "Twelve-oh-four sharp UK National Heritage cleared Medway bank, Doctor! First beveled pane bedded tight in double putty over Mr. Troughton's oak, six Kent lads on full spring payroll, and not a single drop gets through this ridge by May! "
                + sc("W", "location", "loc_ashworth_conservatory_yard_kent", 75, {"physical_condition": "phase_two_beveled_glass_rising_over_wind_braced_oak_rafters"}, "Gareth Pym and his six Kent glaziers lift and bed the first beveled Phase Two glass sash onto Beatrice Ashworth's 1840s oak rafters on April 1")
                + "\n\n"
                "BERNARD TROUGHTON folds his crimson-stamped Chancery order neatly into his wool coat and extends one calloused hand squarely to Beatrice.\n\n"
                "BERNARD TROUGHTON\n"
                "One hundred pence on the pound straight from Kent's civic receiver, zero Mayfair haircut, zero American charity, and my twenty-twenty-one heart-oak finally wears proper glass again. Keep those quarterly payments on the nail for ten years, Dr. Ashworth, and Maidstone calls us square. "
                + sc("M", "person_or_agent", "npc_bernard_troughton", 50, {"emotional": "dignified_kent_vindication", "social_relational": "honorable_100p_civic_settlement_with_ashworth_herbarium"}, "Bernard Troughton shakes Beatrice Ashworth's hand holding his court-stamped 100p direct Kent civic-receiver repayment order")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "Every shilling on the nail, Mr. Troughton. Give Mrs. Troughton our very best in Maidstone.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Look at my three Appalachian winter cuttings catching sunlight right under that first clear pane, Beatrice. Next week my foreman lifts Virginia heart-pine rafters atop my limestone window sills back in Goochland strictly on my own five-year budget. Come autumn, you owe me a dry cup of tea on the James River.\n\n"
                "HENRIK turns politely toward the low brick lane wall where Isabel lowers her telephoto lens.\n\n"
                "HENRIK\n"
                "Our hire car has a spare seat heading straight back to Whitehall if you want to skip the slow Medway train, Isabel.\n\n"
                "ISABEL\n"
                "Keep your spare seat, Henrik Halvorsen! Five Atlantic papers pay my Southeastern rail ticket cleanly, zero favors owed! Nice glass, Dr. Ashworth; Friday's front page hits Fleet Street and Virginia at six AM sharp.\n\n"
                "Isabel strides briskly up the cobbled lane. COLIN LANGFORD watches the gleaming glass sash one quiet second, then checks his silver pocket watch.\n\n"
                "COLIN LANGFORD\n"
                "Condition One witnessed in broad English daylight, Miss Reid, Mr. Halvorsen. Now let us drive back to Whitehall. At four-ten sharp inside the Sovereign Archive, Francis Langford's hundred-sixty-three-year clock closes."
            )
        },
        "player_handoff": {
            "active_dilemma": "Gareth Pym bedded the first beveled Phase Two glass sash onto Bernard Troughton's oak rafters strictly on honest UK National Heritage funds, leaving only Colin Langford's 4:10 PM Whitehall Sovereign Archive verdict to close Francis Langford's 163-year Kalends of April covenant.",
            "prompt": "Step inside Whitehall's Sovereign Archive vault at 4:10 PM Thursday, April 1, 2027 beside unshielded Clara, Henrik, Vivienne, Beatrice, Julian Brooks, Sir Edward Markham, Dr. Alistair Finch, and Philippa Grant as Colin Langford delivers his final Origin Audit judgment.",
        },
    }

    # =========================================================================
    # BEAT 295: Francis Langford's Final Ink (Thursday, Apr 1, 2027 | 4:10 PM)
    # =========================================================================
    move_295 = (
        "Two hours and fifty-five minutes later at four-ten golden Thursday afternoon -- Kalends of "
        "April -- inside Whitehall's hushed Sovereign Archive vault in London, I stand motionless "
        "beside Henrik near the steel inspection glass with both hands open and zero compulsion "
        "across two hundred and thirty-one consecutive beats. Watching the unsealed eighteen "
        "sixty-four London Maritime Clearing Master Ledger lie open between Lock One's antique "
        "iron key and Thomas Hargrave's Alloy Pour Three bronze ward-key before Sir Edward "
        "Markham, Dr. Alistair Finch, Philippa Grant, Julian Brooks, Beatrice Ashworth, Vivienne "
        "Hargrave, and unshielded Clara, I meet austere Colin Langford's cool gray gaze without "
        "a single plea or excuse as he lifts his silver nib to render Francis Langford's final "
        "verdict."
    )
    beat_295: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 295,
            "scene_title": "Francis Langford's Final Ink",
            "location_id": "loc_whitehall_sovereign_archive",
            "in_world_timestamp": "2027-04-01T16:10:00Z",
            "in_world_day_label": "Thursday, Apr 1, 2027 -- 4:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 2027-04-01T13:15:00Z to 2027-04-01T16:10:00Z (Thursday afternoon, Kalends of April 2027; final hour of the 163-year Langford probation).",
            "why_cut_here": "Emotional and thematic zenith of the entire 5-season transatlantic 1864 reckoning: Colin Langford refuses to erase Season 1's genuine scars (Creek Tavern, Arthur Penn's pen, County-Line Tavern, 1864 Nathaniel Hargrave), certifies BOTH Condition One (Kent April 1) and Condition Two (Bramwell March 28) met in full daylight across 231 consecutive zero-compulsion turns, permanently retires BOTH Langford triggers (`trg_1864_kalends_april_langford_clause_four_audit` and `trg_langford_season_one_reckoning_docket`), and locks the 1864 Master Ledger forever into dual public archival stewardship!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, Henrik, Vivienne, and Beatrice seek honest final certification under Page Two of the 1864 Master Ledger; Colin Langford demands permanent unflinching candor about Season 1's scars alongside proof that immortal bloodlines have truly yielded to durable mortal institutions.",
                    "what_if_they_fail": "Langford Charter Trust invokes Kalends of April reversion, terminating 1864 transatlantic sanctuary reciprocity forever.",
                    "why_now": "April 1, 2027 (Kalends of April) is the exact 163-year terminal audit date carved into Mill Creek's springhouse stone.",
                },
                "value_charge_flip": "1864_transatlantic_probation: 163_years_on_trial -> permanently_honored_and_closed_in_daylight",
                "active_opposition_and_clock": "Colin Langford's exacting moral audit of Season 1 -> cleanly retired; leaves only Bramwell Crossing's May 4, 2027 voter plebiscite (33 days left).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: One hundred sixty-three years of Francis Langford's probation demand an honest accounting that neither pardons Season 1's coercive mistakes nor denies five unbroken months of earned restraint and post-bloodline institution building. SHOULD: Record both the permanent scars and the permanent proof truthfully onto Page Two and close 1864 cleanly forever.",
            "pressure_and_dilemma": "Closing England's 163-year ledger does not hand Bramwell Crossing's May 4 vote on a silver platter; Colin Langford reminds them sharply that his signature closes 1864, while Virginia's own neighbors decide May 4.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_POST_293,
                overrides={
                    "trg_1864_kalends_april_langford_clause_four_audit": (
                        "expired_explicitly",
                        "RETIRED EXPLICITLY TO EXPIRED: Colin Langford certifies Francis Langford's 163-year Kalends of April Clause Four Origin Audit honored in full daylight across both continents, permanently retiring termination risk and sealing the 1864 Master Ledger into dual public Crown-Transatlantic conservation.",
                    ),
                    "trg_langford_season_one_reckoning_docket": (
                        "expired_explicitly",
                        "RETIRED EXPLICITLY TO EXPIRED: Both Condition One (April 1 Kent Court 14 spotless, 100p tradesman payout, zero charity, Phase Two glass rising) and Condition Two (Bramwell March 28 daylight check, Halvorsen hereditary-veto renunciation, 231 clean turns) verified in person while honestly recording Season 1's scars.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_colin_langford": {
                    "knows": [
                        "Season 1 included real compulsions (Creek Tavern, Arthur Penn, County-Line Tavern) and 1864 included Nathaniel Hargrave's drowning -- none of which Damian, Henrik, or Clara tried to hide or sugarcoat",
                        "Condition One (April 1 Court 14, 100p direct Kent civic-receiver order, Phase Two glass bedded on oak, zero Virginia charity) and Condition Two (Bramwell March 28 Town Hall, Russell Dalton's independence, Tessa Whitmore's rail, 231 consecutive zero-compulsion beats) are both verified in person",
                    ],
                    "falsely_believes": [
                        "Nothing material; he sees the household clearly, scars and craft alike",
                    ],
                    "hides": [
                        "Quiet relief at laying down 163 years of solitary family watch knowing Francis Langford's real purpose endured",
                    ],
                    "must_not_know": [
                        "That Councilman Calvin Briggs will mount a sharp Pillar Three accountability challenge on Main Street two weeks from now",
                    ],
                },
            },
            "cause_and_effect": "Because both Bramwell's March 28 Town Hall and London/Kent's April 1 Court 14 & Phase Two glazing cleared spotless with zero compulsion and zero charity -> Colin Langford enters honest final certification onto Page Two acknowledging Season 1's scars while closing Francis Langford's 163-year probation permanently -> ALL FOUR London/Kent April 1 clocks are now cleanly expired, turning the entire story home to Virginia for the May 4 Series Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Deliver a tearful benediction declaring Damian fully absolved of all past sins.",
                    "original_chosen_reaction": "Record Season 1's compulsions and 1864's ferry plainly in permanent ink alongside 231 unbroken clean turns, certify both conditions met in daylight, decline a seat on Chamber Two so mortal institutions stand without hereditary tutors, and bid them go earn Bramwell's May 4 ballot honestly.",
                    "new_light_reframe": "Makes Langford's acquittal feel genuinely adult, rigorous, and unforgettable.",
                    "voice_fingerprint_check": "Austere Medway barrister gravity: crisp, unsparing, deeply honorable.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "231 consecutive zero-compulsion turns steady; profound quiet stillness as the last 1864 lock turns closed forever.",
                    "whole_life_pressure": "Flying home to Virginia tomorrow to face Bramwell Crossing's final May 4 plebiscite.",
                    "sensory_perceptions": {
                        "sight": "Colin Langford's silver nib scratching clean black ink across Page Two beside Lock One's antique iron key and Thomas Hargrave's dull bronze ward-key.",
                        "hearing": "The clean click of twin brass clasps locking the 1864 Master Ledger into permanent public display glass.",
                        "touch_and_kinesthetics": "Clara's warm fingers brushing lightly against his wrist beside open empty hands.",
                        "smell": "Vellum, dry sealing wax, faint crushed garden vervain from Langford's lapel.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing beneath Beat One's copper awning in October rain mocking a century of old ink."],
                    "emotions": {"surface_emotion": "grave_unarmored_stillness", "hidden_underlying_emotion": "deep_unburdened_peace"},
                    "needs": ["Honor Colin Langford's plain verdict", "Bring every certified English page straight home to Bramwell's voters"],
                    "intentions": "Stop by Isabel's Clerkenwell desk tomorrow morning before boarding Heathrow west to Virginia.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Five generations of Langford Trust watchfulness finally laid down cleanly.",
                    "whole_life_pressure": "Returning to Langford Hall tonight to archive his own 2027 audit notebook beside Francis Langford's 1864 diary.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik standing level without flinching as he reads Season 1's scars aloud, Clara's clear unshielded eyes, Vivienne holding her grandfather's bronze ward-key.",
                        "hearing": "Sir Edward Markham's and Dr. Alistair Finch's quiet approval.",
                        "touch_and_kinesthetics": "Heavy antique iron Lock One key resting cool in his gloved palm before entering public conservation.",
                        "smell": "Beeswax seal and old iron-gall parchment.",
                        "taste": "Dry English tea.",
                    },
                    "triggered_memories": ["Russell Dalton telling Henrik Halvorsen to keep his wallet shut beside Francis Langford's springhouse stone five days ago."],
                    "emotions": {"surface_emotion": "austere_solemnity", "hidden_underlying_emotion": "quiet_earned_pride_in_mortal_law"},
                    "needs": ["Enter an unvarnished permanent record that honors both history's scars and today's proof"],
                    "intentions": "Certify Condition One and Condition Two met, retire both Langford dockets forever, and hand Lock One into permanent public archive custody.",
                    "internal_monologue": "I do not erase October or December eighteen sixty-four; honest law never erases a scar. Yet watching two immortal brothers hand away their hereditary veto while an orchardist, a deputy clerk, and a Maidstone timber merchant hold the floor upright proves Francis Langford's wager finally paid out.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Profound steadiness watching five full seasons of 1864 ghosts close cleanly in broad daylight.",
                    "whole_life_pressure": "Sending certified digital copies of Langford's final Page Two seal and Master Harlowe's Court 14 order straight to Tessa Whitmore before boarding tomorrow's plane.",
                    "sensory_perceptions": {
                        "sight": "Langford's crimson wax drying cleanly beside Whitehall's brass stamp, Henrik's shoulders easing beneath dark wool.",
                        "hearing": "Sir Edward Markham logging the 1864 Master Ledger into permanent public Crown-Transatlantic conservation.",
                        "touch_and_kinesthetics": "Her warm hand resting lightly beside Damian's steady wrist.",
                        "smell": "Warm crimson sealing wax and cool Whitehall vault air.",
                        "taste": "Clean spring air.",
                    },
                    "triggered_memories": ["Unclasping her brass locket on the cedar veranda at 8:13 PM five months ago."],
                    "emotions": {"surface_emotion": "luminous_grounded_calm", "hidden_underlying_emotion": "deep_pride_in_damian_and_henrik"},
                    "needs": ["Carry every clean London certificate straight home to Bramwell's voters for May 4"],
                    "intentions": "Collect certified copies from Sir Edward and fly home tomorrow.",
                    "internal_monologue": "All four London and Kent clocks closed spotless in daylight. Every single scar acknowledged honestly, zero shortcuts, zero charity. Now only one road remains: home to Bramwell Crossing and May fourth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. WHITEHALL SOVEREIGN ARCHIVE VAULT, LONDON - LATE AFTERNOON\n\n"
                "Museum lamps glow over the open 1864 Master Ledger flanked by Lock One's antique iron key and Thomas Hargrave's bronze ward-key. "
                "COLIN LANGFORD dips his silver nib before SIR EDWARD MARKHAM, DR. ALISTAIR FINCH, PHILIPPA GRANT, JULIAN BROOKS, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and empty-handed Damian.\n\n"
                "COLIN LANGFORD\n"
                "Before my ink dries on Kalends of April, understand clearly what this entry does and does not erase. Recorded permanently beside Francis Langford's hand stand December eighteen sixty-four's James River ferry AND autumn twenty-twenty-six's real transgressions: Creek Tavern, Arthur Penn's pen, and County-Line Tavern. Honest law never whitewashes a scar.\n\n"
                "Langford lifts his cool gray gaze cleanly across Damian, Henrik, Clara, Vivienne, and Beatrice.\n\n"
                "COLIN LANGFORD\n"
                "Recorded directly beneath them stands what I witnessed with my own eyes across two continents: two hundred and thirty-one unbroken turns without forcing one living mind; three hundred ninety-six permanent public acres and seven hundred thousand public dollars; an unbought Virginia orchardist speaking free beside our springhouse stone; a Kent conservatory lifting beveled glass today strictly on honest ten-year tradesman books with zero American charity; and two immortal brothers surrendering their hereditary veto forever. Condition One and Condition Two stand MET IN FULL. Francis Langford's hundred-sixty-three-year Kalends of April Origin Audit and my Mid-Audit Stipulation are HEREBY CLOSED FOREVER! "
                + sc("N", "rule_or_effect", "trg_1864_kalends_april_langford_clause_four_audit", 100, {"activation_status": "expired", "intensity_level": "certified_honored_in_daylight_kalends_of_april_163_year_probation_closed"}, "Colin Langford certifies Francis Langford's 163-year Kalends of April Clause Four Origin Audit honored in daylight and permanently retires termination risk", trigger_id="trg_1864_kalends_april_langford_clause_four_audit")
                + " "
                + sc("N", "rule_or_effect", "trg_langford_season_one_reckoning_docket", 100, {"activation_status": "expired", "intensity_level": "both_conditions_verified_season_one_scars_recorded_honestly"}, "Colin Langford certifies Condition One (April 1 Kent) and Condition Two (March 28 Bramwell) satisfied while honestly recording Season 1's scars, permanently retiring his Mid-Audit Stipulation", trigger_id="trg_langford_season_one_reckoning_docket")
                + "\n\n"
                "Langford lays his antique iron Lock One key calmly inside the velvet tray beside Vivienne's bronze ward-key as SIR EDWARD MARKHAM and DR. ALISTAIR FINCH stamp the ledger into permanent public glass.\n\n"
                "ALISTAIR FINCH\n"
                "Lock One and Lock Two sealed jointly into open Crown-Transatlantic conservation, Colin. Will Langford Trust take an advisory chair beside Chamber Two?\n\n"
                "COLIN LANGFORD\n"
                "Certainly not, Alistair; hereditary watchmen ought to know when to hang up their keys. Put my witness signature on the archive roll and let living institutions stand on their own legs. "
                + sc("W", "object", "obj_1864_london_master_ledger", 100, {"spatial_location": "whitehall_public_transatlantic_conservation_vault", "physical_condition": "kalends_of_april_verdict_sealed_permanently_closed_with_both_keys"}, "The 1864 London Maritime Clearing Master Ledger is permanently sealed with Lock One and Lock Two in public Crown-Transatlantic conservation")
                + "\n\n"
                "HENRIK\n"
                "Thank you for refusing to pretty up eighteen sixty-four or November, Mr. Langford. Every door we opened stays open.\n\n"
                "BEATRICE ASHWORTH\n"
                "My Kent conservatory holds bright glass tonight, and Chamber Two stands whole. Go win your own town's ballot cleanly on May fourth, Clara.\n\n"
                "CLARA\n"
                "Every certified April first page flies straight home onto Tessa Whitmore's counter tomorrow. Thirty-three days to May fourth, gentlemen; eighteen sixty-four is finally finished."
            )
        },
        "player_handoff": {
            "active_dilemma": "ALL FOUR London and Kent April 1 clocks have cleanly retired to expired in daylight; only one final challenge remains back home across the Atlantic: winning Bramwell Crossing's May 4, 2027 Article Twelve public plebiscite cleanly.",
            "prompt": "Stop outside Isabel Morales's Clerkenwell London press desk at 11:30 AM Friday before your afternoon Heathrow flight home to Virginia.",
        },
    }

    # =========================================================================
    # BEAT 296: Fleet Street Farewell (Friday, Apr 2, 2027 | 11:30 AM)
    # =========================================================================
    move_296 = (
        "Nineteen hours and twenty minutes later at eleven-thirty crisp Friday morning outside the "
        "open glass door of Isabel Morales's Clerkenwell London desk three hours before our "
        "Heathrow flight back to Virginia, I remain respectfully behind the outer sill beside "
        "unshielded Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth with both hands open "
        "and zero compulsion across two hundred and thirty-two consecutive beats. Studying fresh "
        "stacks of Isabel's blazing Friday five-paper and Fleet Street front page announcing "
        "Giles Harbison's Jersey freeze and Kent's rising glass, I ask Isabel dryly whether "
        "Bramwell Crossing's sharpest watchdog is staying on Fleet Street for May or flying home "
        "to watch Main Street vote."
    )
    beat_296: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 296,
            "scene_title": "Fleet Street Farewell",
            "location_id": "loc_isabel_clerkenwell_desk",
            "in_world_timestamp": "2027-04-02T11:30:00Z",
            "in_world_day_label": "Friday, Apr 2, 2027 -- 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 20 minutes",
            "calendar_check": "Advances monotonically +19h 20m from 2027-04-01T16:10:00Z to 2027-04-02T11:30:00Z (Friday morning in London; 32 days before Tue May 4, 2027 Bramwell plebiscite).",
            "why_cut_here": "Bridges London's clean triumph straight back to Virginia's realistic local climax: Isabel remains fiercely unbought (still refusing to pardon Creek Tavern or share a Heathrow cab), confirms she flies home mid-April strictly on syndicate ink to cover Bramwell's May 4 vote, AND warns Clara that Councilman Calvin Briggs already rang her Clerkenwell desk at dawn demanding Court 14's zero-charity stamp and preparing his tough Pillar Three constitutional debate!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants clean farewell parity with Beatrice and Isabel before flying west; Isabel wants zero favors and warns them straight that Calvin Briggs is already sharpening his Pillar Three questions for Main Street.",
                    "what_if_they_fail": "Returning home complacent after beating London would leave them blindsided by an honest constitutional revolt over Pillar Three.",
                    "why_now": "Three hours before Heathrow departure home to Virginia; 32 days to May 4.",
                },
                "value_charge_flip": "transatlantic_relief: triumphant -> sobered_by_main_street_ahead",
                "active_opposition_and_clock": "Councilman Calvin Briggs's upcoming Pillar Three constitutional debate in Bramwell Crossing; 32 days to Tuesday, May 4, 2027.",
                "someone_behaves_badly": "Isabel briskly shuts down Beatrice's well-meaning offer of a Kent press commendation letter and reminds Damian straight to his face that a clean London verdict still does not erase October's Creek Tavern.",
            },
            "core_problem": "IS: All four London/Kent April 1 clocks closed spotless, yet Councilman Calvin Briggs has already requested certified Court 14 proof and announced he will challenge Pillar Three on Main Street the moment they return. SHOULD: Leave England with every bond clean and independent, and fly home ready to earn Bramwell voters' trust honestly.",
            "pressure_and_dilemma": "Winning an 1864 English trust audit proves restraint; winning a 2027 small-town Virginia constitutional ballot requires answering proud, skeptical neighbors who owe Halvorsen Manor nothing.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_POST_295),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her Friday five-paper and Fleet Street edition broke Master Harlowe's SFO Jersey freeze and Gareth Pym's first glass sash",
                        "Councilman Calvin Briggs phoned her Clerkenwell desk at 7:15 AM asking for certified copies of Master Harlowe's zero-charity order and signaling he is taking Pillar Three straight to Main Street debate",
                        "She returns to her Bramwell Chronicle Virginia bureau mid-April strictly on syndicate budget to cover the May 4 vote",
                    ],
                    "falsely_believes": [
                        "That Briggs is solely running an honest solo municipal debate (she has not yet discovered Blue Ridge Corridor Land Group's upcoming county mailer)",
                    ],
                    "hides": [
                        "Quiet excitement about returning home to cover Bramwell Crossing's historic May 4 vote from her own pressroom",
                    ],
                    "must_not_know": [
                        "Blue Ridge Corridor Land Group's secret Virginia mailer still being printed back home",
                    ],
                },
            },
            "cause_and_effect": "Because Master Harlowe's April 1 order printed across five Atlantic papers at 6:00 AM -> Councilman Calvin Briggs already verified zero Virginia money touched Kent and pivoted cleanly to his real constitutional question on Pillar Three -> Damian, Clara, Henrik, and Vivienne board Heathrow west knowing May 4 will be earned strictly on Main Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Soften completely, hug Clara, and tell Damian she finally forgives Creek Tavern.",
                    "original_chosen_reaction": "Keep her fiercely unbought boundary intact (declining Beatrice's commendation letter and reminding Damian Creek Tavern stays permanently on her ledger), confirm she flies back to Virginia mid-April on syndicate ink, and hand Clara Calvin Briggs's dawn warning cleanly on the record.",
                    "new_light_reframe": "Honors Isabel's permanent real cost and integrity across all five seasons.",
                    "voice_fingerprint_check": "Crisp five-paper investigative chief, unsparing, fiercely autonomous.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "232 consecutive zero-compulsion turns steady; genuine dry fondness for Isabel's unbending refusal to soften a single line.",
                    "whole_life_pressure": "Three hours until Heathrow boarding back to Virginia.",
                    "sensory_perceptions": {
                        "sight": "Fresh Friday Fleet Street print stacks on pine, Beatrice wearing dry tweed wholly unburdened, Vivienne checking her Goochland timber text.",
                        "hearing": "London delivery vans rumbling outside Clerkenwell glass, Isabel snapping her leather courier case shut.",
                        "touch_and_kinesthetics": "Cool doorframe beside open empty hands.",
                        "smell": "Wet newsprint, bitter espresso, damp April London air.",
                        "taste": "Clean morning tea.",
                    },
                    "triggered_memories": ["Standing on Bramwell Courthouse steps at 5:00 PM in Beat 60 when Isabel told him she was keeping a live notebook on his gate forever."],
                    "emotions": {"surface_emotion": "dry_respectful_ease", "hidden_underlying_emotion": "quiet_anticipation_for_home"},
                    "needs": ["Bid Beatrice and Isabel a clean farewell", "Fly west ready for Calvin Briggs's Main Street debate"],
                    "intentions": "Board Heathrow west and return to Bramwell Crossing with zero illusions.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pride in an unbought London run paired with sharp watchdog instinct for home.",
                    "whole_life_pressure": "Handing off her Clerkenwell sub-lease cleanly to her London stringer before flying back to Virginia mid-April.",
                    "sensory_perceptions": {
                        "sight": "Damian standing respectfully outside the glass sill without leaning in, Beatrice lifting a fresh print copy.",
                        "hearing": "Clerkenwell street chimes and her own printer humming.",
                        "touch_and_kinesthetics": "Blue grease pencil tucked securely behind her press lanyard.",
                        "smell": "Fresh newsprint ink and dark roast.",
                        "taste": "Strong black espresso.",
                    },
                    "triggered_memories": ["Sitting in Creek Tavern five months ago before her career broke wide open across five Atlantic papers."],
                    "emotions": {"surface_emotion": "flinty_press_autonomy", "hidden_underlying_emotion": "quiet_respect_for_clara_and_beatrice"},
                    "needs": ["Keep zero favors owed", "Return to Virginia in time to audit Bramwell's May 4 vote"],
                    "intentions": "Deliver Calvin Briggs's dawn message cleanly and send them off to Heathrow.",
                    "internal_monologue": "Five Atlantic papers and Fleet Street print cleanly on their own ink. No commendation plaques, no pardons for October, and in two weeks I fly back to Virginia to watch Calvin Briggs test Pillar Three live on Main Street.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned relief with Phase Two glazing underway on her own roof.",
                    "whole_life_pressure": "Gareth Pym glazing bay two back in Kent this afternoon while Julian Brooks calibrates Chamber Two telemetry.",
                    "sensory_perceptions": {
                        "sight": "Her own conservatory glass shining on page one of five Atlantic newspapers.",
                        "hearing": "Isabel briskly swatting down her commendation offer.",
                        "touch_and_kinesthetics": "Warm wool scarf tucked neatly around her collar.",
                        "smell": "Ink and April rain.",
                        "taste": "Crisp English tea.",
                    },
                    "triggered_memories": ["Looking up at leaking 1840s rafters in January fearing Mayfair vultures would padlock her doors."],
                    "emotions": {"surface_emotion": "amused_kent_warmth", "hidden_underlying_emotion": "fierce_gratitude_for_equal_allies"},
                    "needs": ["See them off cleanly to Heathrow and meet them again in Virginia on May 4"],
                    "intentions": "Promise to attend Bramwell's May 4 ballot in person strictly as Chamber Two's Eighth Seat.",
                    "internal_monologue": "Isabel Morales is quite impossible to flatter, which makes her worth ten Whitehall committees. Come May fourth, my roof will be dry and I will fly west to stand beside Vivienne and Clara in Virginia.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ISABEL'S CLERKENWELL BUREAU DESK, LONDON - MORNING\n\n"
                "Fresh stacks of Friday's five-paper and Fleet Street edition crowd the pine desk: 'JERSEY SHELL FROZEN; KENT GLAZIERS RAISE GLASS; 1864 LEDGER CLOSED.' "
                "ISABEL slides a blue ledger into her satchel opposite BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and empty-handed Damian standing clear outside the open glass sill.\n\n"
                "BEATRICE ASHWORTH\n"
                "Before our Heathrow cab arrives, Miss Morales, I drafted a formal Linnean Society press commendation praising your Jersey registry investigation...\n\n"
                "ISABEL\n"
                "Tear it in half right now, Dr. Ashworth, and save the stationery! Five Atlantic mastheads pay my Clerkenwell rent strictly on syndicate ink; I do not hang heritage plaques above my desk! And before Damian gets too misty outside that glass door, yesterday's spotless Court Fourteen order still does not erase October behind Creek Tavern. That tab stays open forever.\n\n"
                "ISABEL taps her folded Virginia flight confirmation cleanly onto the newsprint.\n\n"
                "ISABEL\n"
                "As for May fourth: my London stringer keeps this desk running, and I fly home to my Bramwell Chronicle pressroom in two weeks strictly on my bureau's own ticket. Zero shared rides, zero advance scoops. "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"social_relational": "fiercely_unbought_london_victory_creek_tavern_unpardoned"}, "Isabel declines Beatrice's Linnean commendation plaque and confirms her independent return to Bramwell strictly on five-paper syndicate budget")
                + "\n\n"
                "CLARA\n"
                "We would not trust your paper if you answered any other way, Isabel. Did Virginia call your desk already this morning?\n\n"
                "ISABEL\n"
                "Seven-fifteen London time sharp. Councilman Calvin Briggs rang straight from Main Street asking for certified copies of Master Harlowe's zero-charity order. Credit to the man: he acknowledged April first closed spotless and swore he will not smear Halvorsen Manor. Then he told me on the record he is taking Pillar Three straight to Main Street debate the second you four clear Dulles customs.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Fair warning, and fair fight. By the time your plane lands in Virginia, Isabel, my Goochland heart-pine rafters will be rising straight over my self-funded limestone window sills.\n\n"
                "BEATRICE ASHWORTH\n"
                "And Gareth Pym's six glaziers will have my entire north roof slope sealed weather-tight on Kent wages, Clara. Save me an ordinary pew on May fourth; Chamber Two crosses the Atlantic to witness Bramwell's voters decide cleanly.\n\n"
                "HENRIK\n"
                "All four London and Kent clocks closed in broad daylight, brother. Thirty-two days left on home soil.\n\n"
                "CLARA\n"
                "Thank you for keeping every room honest, Isabel, and thank you for tea and oak, Beatrice. Let us catch our plane home to Virginia."
            )
        },
        "player_handoff": {
            "active_dilemma": "England's 163-year reckoning is permanently closed in daylight, yet Councilman Calvin Briggs has already verified Court 14's zero-charity stamp and prepared his principled Pillar Three Main Street debate for their return to Virginia.",
            "prompt": "Cross back west into Virginia spring and visit Alderbrook Hall ten days later at 10:15 AM Monday, April 12, 2027 as Vivienne Hargrave's self-funded heart-pine rafters rise over her dressed limestone window sills.",
        },
    }

    return [
        (move_293, beat_293),
        (move_294, beat_294),
        (move_295, beat_295),
        (move_296, beat_296),
    ]


def _build_chunk_21_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 297-300 (Window Sills and Heart Pine, Postcards on Main Street, Who Paid for the Mailer?, Spring Rain on Open Shutters)."""

    # =========================================================================
    # BEAT 297: Window Sills and Heart Pine (Monday, Apr 12, 2027 | 10:15 AM)
    # =========================================================================
    move_297 = (
        "Ten days after returning west from London into bright Virginia spring, I step out of our "
        "sedan beside Alderbrook Hall's wrought-iron conservatory gate at ten-fifteen Monday "
        "morning alongside unshielded Clara, Henrik, and Chief Conservation Chemist Julian Brooks "
        "with empty hands and zero compulsion across two hundred and thirty-three consecutive "
        "beats. Admiring Dr. Vivienne Hargrave's dressed limestone window sills and freshly cut "
        "Virginia heart-pine roof rafters rising straight over course six strictly on her own "
        "five-year restructured budget without stepping inside her work apron, I listen as "
        "Beatrice Ashworth checks in from Kent right before Investigator Martin Galloway calls "
        "from his quiet Blue Ridge office with unwelcome news from Bramwell's mailboxes."
    )
    beat_297: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 297,
            "scene_title": "Window Sills and Heart Pine",
            "location_id": "loc_alderbrook_conservatory_ruins",
            "in_world_timestamp": "2027-04-12T10:15:00Z",
            "in_world_day_label": "Monday, Apr 12, 2027 -- 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 days 22 hours 45 minutes",
            "calendar_check": "Advances monotonically +9d 22h 45m from 2027-04-02T11:30:00Z to 2027-04-12T10:15:00Z (Monday morning in Goochland, Virginia; 22 days before Tue May 4, 2027 Bramwell plebiscite).",
            "why_cut_here": "Celebrates permanent real costs and self-funded craft on both sides of the ocean (Alderbrook limestone window sills & heart-pine rafters on Vivienne's own budget + Kent north roof slope half-glazed + Galloway's quiet $14 radiator + Celeste Bain spotless in month three of bar probation), then drops the realistic domestic Virginia complication: a glossy local postcard hitting 900 Bramwell mailboxes attacking Pillar Three!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants her self-funded roof framed straight while syncing Chamber Two telemetry with Kent; Martin Galloway warns Clara and Damian that a slick local tax-fear postcard just hit 900 Bramwell mailboxes attacking Pillar Three of the May 4 ballot.",
                    "what_if_they_fail": "Bramwell voters turn skeptical before Tessa Whitmore and Clara can answer the glossy mailer in daylight.",
                    "why_now": "Twenty-two days remain before May 4, and the postcards landed in county mailboxes this morning.",
                },
                "value_charge_flip": "virginia_spring_calm: earned_craft_joy -> jolted_by_local_ballot_attack",
                "active_opposition_and_clock": "Unidentified glossy county mailer attacking Pillar Three across 900 Bramwell mailboxes + 22 days to Tuesday, May 4, 2027.",
                "someone_behaves_badly": "Vivienne crisply shoos Henrik three paces back from her foreman's heart-pine mortise stack before teasing him that she finally trusts his eyes so long as his checkbook stays in Bramwell.",
            },
            "core_problem": "IS: Both botanical roofs are rising honestly on their own budgets and every international syndicate is dead, yet a domestic Virginia glossy mailer just flooded 900 Bramwell mailboxes attacking Pillar Three as unelected out-of-state control. SHOULD: Drive back to Bramwell immediately and face local skepticism strictly in plain daylight.",
            "pressure_and_dilemma": "They cannot compel a single voter or blame a mythical offshore villain; they must uncover who paid for the mailer and answer honest local constitutional concerns head-on.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_POST_295),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Simon Pritchard's Richmond federal plea agreement cleared cleanly and Celeste Bain stays spotless in month three of her 12-month Bahamian Bar probation",
                        "Nine hundred glossy postcards attacking Pillar Three of Bramwell's May 4 ballot just landed in county mailboxes this morning",
                        "His $14 bled cast-iron radiator sits silent in his rural Blue Ridge office",
                    ],
                    "falsely_believes": [
                        "That Councilman Calvin Briggs might have helped draft the glossy postcard (not yet knowing Briggs despises it too)",
                    ],
                    "hides": [
                        "Quiet affection for watching Bramwell handle honest politics without state sirens",
                    ],
                    "must_not_know": [
                        "Which specific Virginia PAC funded the postcard before Isabel checks State Board of Elections filings",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her dressed limestone window sills and freshly milled Virginia heart-pine roof rafters stand plumb above course six strictly on her own five-year restructured budget",
                        "Beatrice Ashworth's north roof slope in Kent is already half-glazed by Gareth Pym's six tradesmen",
                    ],
                    "falsely_believes": [
                        "That May 4 will be a straightforward municipal vote once London's spotless order prints locally",
                    ],
                    "hides": [
                        "Deep quiet joy watching her grandfather's 1859 footprint rise whole again under April sun",
                    ],
                    "must_not_know": [
                        "Who funded the Bramwell glossy mailer",
                    ],
                },
            },
            "cause_and_effect": "Because April 1 closed spotless and Vivienne's self-funded rafters rise cleanly -> Martin Galloway alerts them that 900 glossy county postcards just hit Bramwell mailboxes attacking Pillar Three -> Clara, Damian, Henrik, and Vivienne prepare to meet Tessa Whitmore, Walter Hollis, Russell Dalton, and Calvin Briggs in Bramwell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Accept Henrik's help lifting a pine beam as a symbol of friendship.",
                    "original_chosen_reaction": "Keep her strict self-funded boundary intact with warm dry humor, waving Henrik three paces off her heart-pine stack while showing off her dressed limestone window sills and syncing Chamber Two telemetry with Beatrice.",
                    "new_light_reframe": "Proves permanent real costs and earned dignity endure warmly in peacetime.",
                    "voice_fingerprint_check": "Dry Cambridge-Tidewater botanist-builder cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "233 consecutive zero-compulsion turns effortless; genuine warmth seeing Vivienne's heart-pine rafters catch Virginia April sun.",
                    "whole_life_pressure": "Twenty-two days remaining until Tuesday, May 4's Bramwell Crossing voter ballot.",
                    "sensory_perceptions": {
                        "sight": "Pale limestone window sills seated square atop course six, golden Virginia heart-pine roof trusses rising into bright blue sky.",
                        "hearing": "Carpenters hammering oak pegs cleanly, Beatrice's crisp voice on speakerphone followed by Martin Galloway's gruff Blue Ridge baritone.",
                        "touch_and_kinesthetics": "Warm April sunlight across wool shoulders, empty relaxed hands.",
                        "smell": "Fresh-sawn heart pine, cured lime mortar, blooming James River dogwood.",
                        "taste": "Crisp spring air.",
                    },
                    "triggered_memories": ["Standing here in December sleet beside blackened 1859 iron ribs when Vivienne swore she would rebuild strictly on her own sweat."],
                    "emotions": {"surface_emotion": "warm_dry_admiration", "hidden_underlying_emotion": "alert_focus_on_bramwell_mailers"},
                    "needs": ["Keep zero shortcuts in Bramwell's May 4 campaign", "Learn who funded the 900 glossy postcards"],
                    "intentions": "Drive back west with Clara and Henrik to inspect the postcard at Founders' Archive Thursday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Immense quiet pride watching seven generations of Alderbrook rise strictly on her own ledger.",
                    "whole_life_pressure": "Approving Friday's glass sash delivery invoice for her Goochland foreman.",
                    "sensory_perceptions": {
                        "sight": "Fresh heart-pine ridge beams casting crisp shadows over thriving cold-frame trays.",
                        "hearing": "Beatrice reporting Gareth Pym has already glazed half her Kent north slope.",
                        "touch_and_kinesthetics": "Chalk-marked carpenter's pencil tucked behind her ear.",
                        "smell": "Fresh resinous pine and damp loam.",
                        "taste": "Clean well water.",
                    },
                    "triggered_memories": ["Signing her first restructured commercial payment in December snow."],
                    "emotions": {"surface_emotion": "flinty_builder_joy", "hidden_underlying_emotion": "sharp_irritation_at_bramwell_postcards"},
                    "needs": ["Keep Alderbrook on schedule", "Stand beside Clara in Bramwell ahead of May 4"],
                    "intentions": "Inspect the glossy postcard in Bramwell Thursday afternoon once her foreman locks the ridge purlins.",
                    "internal_monologue": "Dressed limestone sills, heart-pine rafters climbing straight into April sun, zero Halvorsen mortar, and Beatrice half-glazed across the ocean. Now let us see who is mailing glossy scare cards to Bramwell's kitchen tables.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - MORNING\n\n"
                "Bright April sun gilds dressed limestone window sills atop course six as carpenters raise golden Virginia heart-pine roof rafters. "
                "VIVIENNE HARGRAVE waves HENRIK smoothly back off a sawhorse beside unshielded CLARA, JULIAN BROOKS, and empty-handed Damian while BEATRICE ASHWORTH and INVESTIGATOR GALLOWAY speak on Clara's dual-line phone.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Three paces back off my heart-pine stack, Henrik Halvorsen! You may admire the joinery with your eyes so long as your wallet stays safely west of Charlottesville. Dressed limestone sills set plumb, heart-pine rafters bolted on my own five-year restructured budget, zero Halvorsen mortar!\n\n"
                "HENRIK\n"
                "Not a finger near your sawhorse, Doctor. Finest roof framing on the James River, wholly yours.\n\n"
                "BEATRICE ASHWORTH (V.O.)\n"
                "Good morning from Kent, Vivienne! Gareth Pym and his six lads just finished glazing half my north roof slope in April sun, Bernard Troughton's first quarterly civic-receiver remittance logged cleanly, and Chamber Two telemetry is green across both continents. Julian, did Kew's humidity feed sync?\n\n"
                "JULIAN BROOKS\n"
                "Syncing four decimals clean between Alderbrook, Vault Two, and Kent, Beatrice; USPTO Accession One-Zero-Two stands permanent worldwide.\n\n"
                "A familiar quiet line clicks open from Bramwell Crossing with zero metallic clanking behind it.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "My fourteen-dollar bled radiator is still dead silent up here, folks, so let me supply the noise instead. First, quick clean tallies: Simon Pritchard's Richmond federal plea cleared Friday, and Nassau logged Counselor Celeste Bain spotless entering month three of her twelve-month bar probation.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "Second, get back west to Bramwell Crossing by Thursday. Nine hundred glossy heavy-stock postcards hit county mailboxes this morning screaming in red ink: 'UNELECTED OUT-OF-STATE HARBORS LOCKING BRAMWELL'S VAULT FOREVER!' Somebody spent real Virginia money targeting Pillar Three right ahead of May fourth! "
                + sc("W", "object", "obj_bramwell_anti_pillar_three_postcard", 50, {"spatial_location": "bramwell_county_mailboxes", "physical_condition": "900_glossy_red_ink_mailers_attacking_pillar_three"}, "Nine hundred glossy anti-Pillar-Three postcards hit Bramwell County mailboxes three weeks ahead of the May 4 plebiscite")
                + "\n\n"
                "CLARA\n"
                "Hold one copy untouched for Isabel Morales, Martin; her plane lands back from London Friday morning. Did Calvin Briggs put his name on that return line?\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "No personal name, Clara, just a shiny Roanoke post-office box stamped 'Citizens for Local Bramwell Control.' Tessa Whitmore is posting Master Harlowe's certified April first order and Colin Langford's final audit at the Archive Thursday at two-thirty, and Russell Dalton already walked into her office looking hot under the collar.\n\n"
                "CLARA\n"
                "Keep your framing straight, Vivienne; we drive back up the mountain tonight and face every mailbox in plain daylight Thursday afternoon."
            )
        },
        "player_handoff": {
            "active_dilemma": "While Alderbrook's limestone sills and heart-pine rafters rise cleanly alongside Kent's newly glazed north slope, 900 glossy postcards from a mystery Roanoke P.O. box just flooded Bramwell mailboxes attacking Pillar Three of the May 4 ballot.",
            "prompt": "Step inside Founders' Archive Reading Room at 2:30 PM Thursday, April 15, 2027 beside unshielded Clara, Henrik, Tessa Whitmore, retiring Clerk Walter Hollis, Sheriff Harlan, Mayor Odom, and Martin Galloway as Russell Dalton and Councilman Calvin Briggs bring the glossy postcard straight to the brass rail.",
        },
    }

    # =========================================================================
    # BEAT 298: Postcards on Main Street (Thursday, Apr 15, 2027 | 2:30 PM)
    # =========================================================================
    move_298 = (
        "Three days later at two-thirty mild Thursday afternoon inside Bramwell Crossing's sunlit "
        "Founders' Archive Reading Room beside double-bolted Vault One and oiled County Asset Tag "
        "four-oh-nine, nineteen days ahead of May fourth, I stand motionless near Henrik with both "
        "hands empty and zero compulsion across two hundred and thirty-four consecutive beats. "
        "Dropping my gaze politely clear of wholly unshielded Senior Deputy Clerk Tessa Whitmore, "
        "retiring Clerk Walter Hollis, Mayor Odom, Sheriff Harlan, orchardist Russell Dalton, and "
        "Councilman Calvin Briggs as Briggs strides straight past the brass rail slapping one of "
        "the glossy red-ink postcards flat onto the oak table, I wait calmly to see whether "
        "Bramwell's sharpest skeptic is backing the mailer or raising a far thornier honest "
        "constitutional question."
    )
    beat_298: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 298,
            "scene_title": "Postcards on Main Street",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-04-15T14:30:00Z",
            "in_world_day_label": "Thursday, Apr 15, 2027 -- 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 4 hours 15 minutes",
            "calendar_check": "Advances monotonically +3d 4h 15m from 2027-04-12T10:15:00Z to 2027-04-15T14:30:00Z (Thursday afternoon in Bramwell Crossing; 19 days before Tue May 4, 2027).",
            "why_cut_here": "Elevates Councilman Calvin Briggs into a deeply realistic, honorable local foil: Briggs furiously disowns the glossy Roanoke P.O. box postcard on sight AND acknowledges Master Harlowe's April 1 zero-charity order is spotless, THEN nails the genuine constitutional flaw in Pillar Three (an unelected out-of-state coastal trustee holding 1/3 deadlock power inside Tessa Whitmore's Chancery Supermajority Lock over Bramwell's own Vault One without answering to Virginia voters).",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Calvin Briggs wants Clara and Tessa to confront why an out-of-state coastal peer in Pillar Three can freeze Bramwell's local vault maintenance without answering to a single Virginia voter; Clara and Tessa want to keep the Tri-Pillar Constitution intact against partisan takeover without alienating honest small-town voters.",
                    "what_if_they_fail": "Briggs campaigns honestly against Pillar Three on Main Street while the glossy mailer poisons undecided voters, causing May 4 to fail and dropping Vault One into simple five-seat council politics.",
                    "why_now": "Nineteen days remain before May 4, and the glossy postcards are already sitting on 900 Bramwell kitchen tables.",
                },
                "value_charge_flip": "local_plebiscite_consensus: assumed_settled_after_april_1 -> fractured_by_genuine_pillar_three_question",
                "active_opposition_and_clock": "Dual pressure: mystery Roanoke P.O. box glossy mailer + Councilman Calvin Briggs's honest constitutional objection to Pillar Three; 19 days to May 4.",
                "someone_behaves_badly": "Mayor Odom snaps sharply at Calvin Briggs accusing him of hiding behind an unsigned Roanoke P.O. box, and Briggs fires straight back refusing to let City Hall smear his honest constitutional dissent.",
            },
            "core_problem": "IS: Calvin Briggs despises sleazy glossy mailers just as much as Russell Dalton does, yet Briggs is right that Pillar Three as currently written gives an unelected out-of-state coastal trustee one-third deadlock power over Bramwell's county vault with zero local accountability mechanism. SHOULD: Expose who paid for the glossy mailer AND answer Briggs's real constitutional objection with better law rather than condescension.",
            "pressure_and_dilemma": "If they strip Pillar Three, Vault One loses interstate immunity against future county political machines; if they ignore Briggs's principled objection, honest Bramwell voters will reject the ballot themselves.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_POST_295),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Master Philip Harlowe's April 1 Court 14 order and Colin Langford's Whitehall seal prove London closed spotless with zero Virginia money leaking overseas",
                        "He had nothing to do with the glossy Roanoke P.O. box postcard and despises unsigned dark-money mailers",
                        "As drafted, Pillar Three lets a rotating trustee from Charleston or Annapolis deadlock Tessa Whitmore's Chancery Supermajority Lock over Bramwell's own Vault One without answering to Virginia voters",
                    ],
                    "falsely_believes": [
                        "That Clara and the coastal custodians will dismiss his Pillar Three objection as provincial stubbornness rather than fix the text",
                    ],
                    "hides": [
                        "Genuine respect for retiring Clerk Walter Hollis and Senior Deputy Clerk Tessa Whitmore's integrity",
                    ],
                    "must_not_know": [
                        "Vampire nature or supernatural compulsion history",
                    ],
                },
                "npc_tessa_whitmore": {
                    "knows": [
                        "Vault One, Vault Two, County Asset Tag 409, 396 public acres, and $700K endowments are spotless and certified",
                        "Master Harlowe's April 1 order and Colin Langford's final audit are logged openly on Bramwell's counter",
                        "Councilman Briggs just identified a genuine, non-frivolous statutory gap in Pillar Three's accountability clause",
                    ],
                    "falsely_believes": [
                        "Nothing material; she reads statutes cleanly without tribal loyalty",
                    ],
                    "hides": [
                        "Immediate mental drafting of a clean legal bridge that protects both local voters and coastal autonomy",
                    ],
                    "must_not_know": [
                        "Who funded the glossy Roanoke P.O. box postcard until Isabel checks PAC filings",
                    ],
                },
            },
            "cause_and_effect": "Because Martin Galloway flagged the 900 glossy postcards and Tessa logged April 1's spotless London papers -> Mayor Odom mistakenly accuses Briggs of funding the mailer, provoking Briggs to disown the slick trash publicly AND lay down his real constitutional objection to Pillar Three -> Clara promises to find who paid for the mailer AND face Briggs's honest Pillar Three test in open Town Hall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Turn out to be secretly taking bribes from the Roanoke developer mailer.",
                    "original_chosen_reaction": "Fiercely disown the unsigned glossy postcard as sleazy outside noise, credit London's April 1 zero-charity order straight to Clara's face, and then hit them with a genuinely tough, deeply principled constitutional critique of Pillar Three's unelected out-of-state vote.",
                    "new_light_reframe": "Makes Bramwell's Series Finale test genuinely democratic and intellectually worthy of five seasons.",
                    "voice_fingerprint_check": "Blunt Blue Ridge fiscal-constitutional populist: sharp, proud, zero tolerance for slick mailers or unelected vetoes.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "234 consecutive zero-compulsion turns rock-solid; wry appreciation for how an honest local councilman is a harder, cleaner puzzle than a hundred Richmond bankers.",
                    "whole_life_pressure": "Staying quiet beside Henrik so Bramwell's elected and civil-service voices own their own floor.",
                    "sensory_perceptions": {
                        "sight": "Glossy red-ink postcard glaring against dark oak beside Master Harlowe's crimson Chancery seal and oiled County Asset Tag 409.",
                        "hearing": "Mayor Odom snapping sharply at Briggs and Briggs firing straight back without raising his fists.",
                        "touch_and_kinesthetics": "Open empty hands resting easy at his sides.",
                        "smell": "Old county leather ledgers, lemon furniture polish, fresh spring air through the vestibule.",
                        "taste": "Plain morning coffee.",
                    },
                    "triggered_memories": ["Listening to Russell Dalton tell Henrik to keep his wallet shut at his own kitchen table."],
                    "emotions": {"surface_emotion": "composed_attention", "hidden_underlying_emotion": "respect_for_briggs_candor"},
                    "needs": ["Keep zero compulsion spotless", "Wait for Isabel's PAC audit Saturday before jumping to conclusions"],
                    "intentions": "Meet Isabel at the Chronicle newsroom Saturday morning once she returns from London.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Deep small-town resentment of being lumped in with anonymous Richmond-style glossy mailers.",
                    "whole_life_pressure": "Running his Main Street hardware store inventory while preparing for Monday's Town Hall debate.",
                    "sensory_perceptions": {
                        "sight": "The shiny red postcard sitting on Walter Hollis's honest oak counter, Tessa Whitmore listening with sharp eyes instead of defensive scowls.",
                        "hearing": "Mayor Odom accusing him of hiding behind a Roanoke post-office box.",
                        "touch_and_kinesthetics": "Stiff cardstock edge flicked clean across wood.",
                        "smell": "Fresh ink on cheap glossy stock and old county paper.",
                        "taste": "Bitter diner coffee.",
                    },
                    "triggered_memories": ["Watching Arthur Penn cut back-room deals behind closed doors and swearing he would never run a county seat that way."],
                    "emotions": {"surface_emotion": "bristling_honest_indignation", "hidden_underlying_emotion": "genuine_civic_conscience"},
                    "needs": ["Clear his own name of the unsigned mailer", "Force real accountability onto Pillar Three before May 4"],
                    "intentions": "Press Clara and Tessa squarely on Pillar Three and demand Monday night public debate.",
                    "internal_monologue": "First Genevieve thinks I paid for slick Roanoke junk mail, and now they expect Bramwell voters to hand a permanent veto over our own vault to some Charleston lawyer who never paved a mile of Mill Creek Road. Fix Pillar Three in plain law, or I debate it down honestly.",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Nine years of impartial civil-service discipline keeping her focused strictly on statutory craft.",
                    "whole_life_pressure": "Preparing official May 4 ballot language ahead of next week's county printing cutoff.",
                    "sensory_perceptions": {
                        "sight": "Master Harlowe's April 1 seal beside Briggs's sharp yellow-marked copy of Section Six.",
                        "hearing": "Briggs cutting cleanly past partisan noise to ask a real constitutional question.",
                        "touch_and_kinesthetics": "County fountain pen poised steady beside her notary pad.",
                        "smell": "Archival rag paper and lemon oil.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Spotting the Section Six loophole in February and locking all three pillars under Virginia Chancery."],
                    "emotions": {"surface_emotion": "cool_statutory_focus", "hidden_underlying_emotion": "quiet_admiration_for_sharp_debate"},
                    "needs": ["Keep Vault One spotless", "Evaluate whether Pillar Three truly needs a local accountability clause"],
                    "intentions": "Defend April 1's clean record factually while acknowledging Briggs's Pillar Three question deserves an honest legal answer.",
                    "internal_monologue": "Councilman Briggs is completely right on one point: if an out-of-state peer trustee ever stalls routine Bramwell vault maintenance, Virginia statutes ought to give our county clerk an explicit Chancery show-cause remedy.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Spring sun brightens double-bolted Vault One, oiled County Asset Tag 409, and Master Harlowe's certified April 1 seal. "
                "CALVIN BRIGGS slaps a glossy red-ink postcard sharply beside RUSSELL DALTON, TESSA WHITMORE, CLERK WALTER HOLLIS, MAYOR ODOM, SHERIFF HARLAN, INVESTIGATOR GALLOWAY, unshielded CLARA, HENRIK, and empty-handed Damian.\n\n"
                "MAYOR ODOM\n"
                "I thought you promised fair Main Street debate, Calvin, not hiding behind a Roanoke post-office box mailing red-ink scare cards to nine hundred kitchens!\n\n"
                "CALVIN BRIGGS\n"
                "Check your tongue before you accuse me of slick junk mail, Genevieve! I walked straight in here to tell Miss Reid two plain things face to face. First, I read Master Harlowe's April first order and Colin Langford's final stamp on Tessa's counter: London closed spotless, zero Virginia cash touched Kent, and I would not touch that unsigned Roanoke trash with fireplace tongs! "
                + sc("M", "person_or_agent", "npc_calvin_briggs", 25, {"emotional": "indignant_honest_disavowal_of_mailer", "cognitive_beliefs": "april_1_london_settlement_verified_spotless_zero_charity"}, "Councilman Calvin Briggs publicly disowns the glossy Roanoke mailer and confirms April 1 London closed spotless with zero Virginia charity")
                + "\n\n"
                "RUSSELL DALTON\n"
                "Glad to hear it, Calvin, because two neighbors down my lane already asked me who paid for that shiny card stock. Still, you did not march past Tessa's brass rail just to compliment London.\n\n"
                "CALVIN BRIGGS\n"
                "Dead right, Russell. Now look at Pillar Three of your own Tri-Pillar Constitution, Miss Reid, without a single glossy slogan. Pillar One is Tessa Whitmore's independent county clerk seat. Pillar Two is Bramwell's elected watershed seat. Pillar Three hands one-third unanimous veto inside Tessa's Chancery Supermajority Lock to an unelected coastal trustee rotating out of Charleston, Annapolis, or Baltimore! Explain to ordinary taxpayers why an out-of-state committee member who never paid one dollar of Bramwell property tax gets to deadlock our own county vault without answering to Virginia voters!\n\n"
                "CLERK HOLLIS\n"
                "Thirty years behind that desk, Calvin, and I will grant you one thing: that is an honest constitutional question, not Arthur Penn politics.\n\n"
                "TESSA WHITMORE\n"
                "Agreed cleanly, Walter. Master Harlowe's order closes London forever, Councilman, yet your Pillar Three accountability point touches real Virginia municipal code.\n\n"
                "CLARA\n"
                "Then we answer both halves in plain daylight, Councilman. Isabel Morales lands home from London tomorrow morning; by Saturday noon we find out who actually paid for nine hundred Roanoke postcards. And Monday evening at six-thirty inside Bramwell Town Hall, we put Pillar Three straight under the lights with every coastal house on the line."
            )
        },
        "player_handoff": {
            "active_dilemma": "Councilman Calvin Briggs furiously disowned the glossy Roanoke postcard and verified April 1 closed spotless, yet laid down a genuinely thorny constitutional objection to Pillar Three's unelected out-of-state vote ahead of Monday's Town Hall debate.",
            "prompt": "Step into the Bramwell Chronicle newsroom at 10:40 AM Saturday, April 17, 2027 beside unshielded Clara, Henrik, and Martin Galloway as freshly returned Isabel Morales exposes who paid for the 900 postcards right in front of Calvin Briggs.",
        },
    }

    # =========================================================================
    # BEAT 299: Who Paid for the Mailer? (Saturday, Apr 17, 2027 | 10:40 AM)
    # =========================================================================
    move_299 = (
        "Forty-four hours and ten minutes later at ten-forty crisp Saturday morning inside the "
        "ink-scented Bramwell Chronicle newsroom -- twenty-four hours after Isabel Morales landed "
        "home from London strictly on her five-paper syndicate ticket -- I lean quietly near the "
        "brick entrance beside Henrik and Investigator Martin Galloway with empty hands and zero "
        "compulsion across two hundred and thirty-five consecutive beats. Dropping my gaze "
        "politely clear of wholly unshielded Isabel Morales and Councilman Calvin Briggs, whom "
        "Isabel summoned straight onto the record beside unshielded Clara, I watch Isabel slap "
        "certified Virginia State Board of Elections PAC filings squarely under Briggs's eyes."
    )
    beat_299: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 299,
            "scene_title": "Who Paid for the Mailer?",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-04-17T10:40:00Z",
            "in_world_day_label": "Saturday, Apr 17, 2027 -- 10:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "44 hours 10 minutes",
            "calendar_check": "Advances monotonically +44h 10m from 2027-04-15T14:30:00Z to 2027-04-17T10:40:00Z (Saturday morning in Bramwell Crossing; 17 days before Tue May 4, 2027).",
            "why_cut_here": "Exposes the real, grounded domestic political adversary for the Series Finale -- NO recycled offshore conspiracies! Certified Virginia PAC filings trace the 900 glossy postcards to Blue Ridge Corridor Land Group, a local commercial-rezoning PAC backed by two former Arthur Penn county-bank allies hoping a failed May 4 vote drops Vault One into a 5-seat Town Council they can flip next autumn. Briggs condemns them live on Isabel's recorder AND refuses to drop his own principled Pillar Three accountability stand for Monday night!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants Calvin Briggs on the record facing Virginia PAC filings exposing Blue Ridge Corridor Land Group; Briggs wants to clear his own honest debate of rezoning opportunists while still holding Clara and the seven coastal houses to Monday night's Pillar Three test.",
                    "what_if_they_fail": "Blue Ridge Corridor Land Group hijacks honest small-town skepticism to defeat the May 4 ballot and capture future council zoning votes.",
                    "why_now": "Forty-eight hours before Monday night's packed Town Hall Pillar Three constitutional debate.",
                },
                "value_charge_flip": "local_opposition: murky_suspicion -> cleanly_split_between_rezoning_pac_and_honest_councilman",
                "active_opposition_and_clock": "Blue Ridge Corridor Land Group (domestic Virginia commercial-rezoning PAC) + Calvin Briggs's principled Pillar Three demand; 17 days to May 4.",
                "someone_behaves_badly": "Calvin Briggs bristles sharply when Martin Galloway asks dryly whether Briggs ever accepted hardware-store advertising from Blue Ridge Corridor Land Group, before slapping his own clean campaign receipts straight onto Isabel's lightbox.",
            },
            "core_problem": "IS: Former Arthur Penn county-bank allies formed Blue Ridge Corridor Land Group to quietly kill the May 4 Tri-Pillar Constitution so Vault One reverts to simple 5-seat council politics where they can buy zoning spillover next autumn. SHOULD: Expose the rezoning PAC cleanly in print while honoring Briggs's genuine constitutional critique on Pillar Three.",
            "pressure_and_dilemma": "Exposing a shady local PAC does not automatically win Briggs's endorsement; Briggs refuses to drop his own principled objection to unelected out-of-state trustees just because crooked developers also want the ballot dead.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_POST_295),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Virginia State Board of Elections PAC filings trace 'Citizens for Local Bramwell Control' straight to Blue Ridge Corridor Land Group, funded by two former county-bank allies of indicted Arthur Penn",
                        "Their realistic local objective is defeating May 4 so Vault One reverts to a 5-seat elected Town Council where three seats can push commercial spillover variances bordering Mill Creek's 396 public acres",
                        "Calvin Briggs took zero dollars from the PAC and openly denounced them on her live recorder",
                    ],
                    "falsely_believes": [
                        "That once her Sunday front page exposes Blue Ridge Corridor Land Group, the PAC will back off quietly (not yet knowing they will pivot to a 45% turnout-suppression boycott!)",
                    ],
                    "hides": [
                        "Quiet satisfaction at being back in her own Virginia pressroom covering real small-town democracy",
                    ],
                    "must_not_know": [
                        "Blue Ridge Corridor Land Group's upcoming late-April radio turnout-boycott tactic",
                    ],
                },
                "npc_calvin_briggs": {
                    "knows": [
                        "Blue Ridge Corridor Land Group is backed by Arthur Penn's old county-bank crowd trying to exploit his honest Pillar Three debate to capture future council zoning votes",
                        "He still believes Pillar Three requires an explicit Virginia Chancery accountability clause before Bramwell voters ratify it May 4",
                    ],
                    "falsely_believes": [
                        "That Charleston and Baltimore will flatly refuse any local accountability amendment Monday night",
                    ],
                    "hides": [
                        "Respect for Isabel's fearless local reporting and Clara's willingness to debate him without hidden strings",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural lore",
                    ],
                },
            },
            "cause_and_effect": "Because Isabel pulled Virginia State Board of Elections PAC filings exposing Blue Ridge Corridor Land Group -> Calvin Briggs condemns Arthur Penn's old rezoning allies live on Isabel's tape while holding firm on his own principled Pillar Three accountability test -> Monday 6:30 PM Town Hall becomes a true, high-stakes constitutional debate between Bramwell's Main Street and seven proud coastal houses.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Drop his Pillar Three objection immediately the second he learns bad developers dislike Pillar Three too.",
                    "original_chosen_reaction": "Blast Blue Ridge Corridor Land Group live on Isabel's recorder AND stand completely firm on his own principled Pillar Three accountability amendment for Monday night, refusing to surrender honest constitutional math just because crooked developers share a talking point.",
                    "new_light_reframe": "Deeply realistic political maturity: real constitutional questions don't disappear just because opportunistic PACs exploit them.",
                    "voice_fingerprint_check": "Steely small-town constitutionalist: plainspoken, stubborn, scrupulously clean.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "235 consecutive zero-compulsion turns steady; genuine admiration watching Isabel and Briggs carve clean daylight between sleazy PAC money and real constitutional argument.",
                    "whole_life_pressure": "Monday evening's Town Hall debate with all seven coastal houses on screen.",
                    "sensory_perceptions": {
                        "sight": "Five Atlantic mastheads glowing above Isabel's acrylic lightbox, Briggs slapping his own clean hardware-store campaign ledger beside Virginia PAC filings.",
                        "hearing": "The Heidelberg press humming softly in back, Isabel's digital recorder clicking live.",
                        "touch_and_kinesthetics": "Cool brick entrance frame beside relaxed empty hands.",
                        "smell": "Fresh printer's ink, strong Virginia coffee, warm April breeze off Main Street.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in this same pressroom in November when Isabel uncovered Piedmont Heritage's $40M water-bond trap."],
                    "emotions": {"surface_emotion": "dry_respectful_clarity", "hidden_underlying_emotion": "quiet_anticipation_for_monday_debate"},
                    "needs": ["Let Isabel, Clara, and Briggs fight this cleanly on public record"],
                    "intentions": "Prepare with Clara and Tessa for Monday 6:30 PM Town Hall.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Home-soil journalism firing on all cylinders after returning from London strictly on syndicate ink.",
                    "whole_life_pressure": "Locking Sunday morning's five-paper Virginia edition naming Blue Ridge Corridor Land Group cleanly past libel review.",
                    "sensory_perceptions": {
                        "sight": "Briggs's honest campaign sheet lying clean beside certified Virginia State Board of Elections filings.",
                        "hearing": "Briggs denouncing Arthur Penn's old bank allies clearly into her microphone.",
                        "touch_and_kinesthetics": "Warm plastic of her blinking red digital recorder in her palm.",
                        "smell": "Press ink and burnt coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Refusing Hannah Greer's Washington fellowship in this exact square five months ago."],
                    "emotions": {"surface_emotion": "razor_editorial_focus", "hidden_underlying_emotion": "genuine_respect_for_briggs_spine"},
                    "needs": ["Print Blue Ridge Corridor Land Group's donor list clean Sunday morning"],
                    "intentions": "Cover Monday night's Pillar Three Town Hall straight down the middle.",
                    "internal_monologue": "Arthur Penn's old county-bank pals think they can piggyback on Calvin Briggs's honest debate to slip commercial zoning right up against Mill Creek. Too bad for them Briggs keeps clean receipts and does not like being used.",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce pride in his spotless personal ledger colliding with sharp frustration at Martin Galloway's dry probe.",
                    "whole_life_pressure": "Drafting his formal Pillar Three Accountability Amendment Rider ahead of Monday at 6:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Two familiar county-bank names printed in bold on Virginia PAC disclosures.",
                        "hearing": "Martin Galloway apologizing gruffly once he checks Briggs's clean donor sheet.",
                        "touch_and_kinesthetics": "Thumb pressing firmly along his folded yellow legal pad.",
                        "smell": "Printer's ink and spring rain air.",
                        "taste": "Dry mouth from walking briskly up Main Street.",
                    },
                    "triggered_memories": ["Swearing to voters when he won Arthur Penn's seat that nobody in Richmond or Roanoke would ever write his motions."],
                    "emotions": {"surface_emotion": "blunt_fiery_integrity", "hidden_underlying_emotion": "determined_constitutional_focus"},
                    "needs": ["Repudiate Blue Ridge Corridor Land Group publicly", "Put his Pillar Three Accountability Amendment Rider on Monday's floor"],
                    "intentions": "Deliver his on-the-record condemnation to Isabel and walk out ready for Monday night.",
                    "internal_monologue": "So Arthur Penn's old bank buddies want May fourth to fail so three bought council seats can rezone the edge of Mill Creek next autumn. Put my condemnation on page one, Isabel, and then tell Miss Reid I am STILL filing my Pillar Three Accountability Rider Monday night!",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - MORNING\n\n"
                "Five Atlantic mastheads gleam above ISABEL's lightbox. Certified Virginia PAC filings spread across glass opposite CALVIN BRIGGS, unshielded CLARA, INVESTIGATOR GALLOWAY, HENRIK, and empty-handed Damian near the brick door.\n\n"
                "ISABEL\n"
                "Welcome back to real ink, folks, zero London favors carried home. Certified Virginia State Board of Elections filings just unmasked 'Citizens for Local Bramwell Control': every glossy postcard was funded by Blue Ridge Corridor Land Group, a domestic commercial-rezoning PAC chaired by two former county-bank directors who used to sit on indicted Arthur Penn's lending board! "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"location": "bramwell_chronicle_newsroom", "knowledge_gained": "blue_ridge_corridor_land_group_funded_900_anti_pillar_three_mailers"}, "Isabel Morales returns to Bramwell on syndicate ink and exposes Blue Ridge Corridor Land Group as the domestic rezoning PAC behind the 900 postcards")
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Clean math, Isabel: Bramwell's three hundred ninety-six permanent public acres stay untouchable either way, yet if May fourth fails and Vault One reverts to five elected council seats, flipping three council votes next autumn lets them push commercial buffer variances right up against Mill Creek. Fair question, Councilman Briggs: did that outfit ever buy print ads from your hardware store?\n\n"
                "CALVIN BRIGGS snaps his own stapled municipal campaign ledger sharply onto Isabel's glass, eyes blazing.\n\n"
                "CALVIN BRIGGS\n"
                "Read every single twenty-dollar check on my filing before you insinuate dirt on my name, Investigator! Zero PAC money, zero bank directors, zero developers!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Spotless to the penny, Councilman. Fair hit, and my apologies for asking rough.\n\n"
                "ISABEL lifts her glowing red pocket recorder squarely between them.\n\n"
                "ISABEL\n"
                "On the record for Sunday's five-paper front page, Councilman Briggs: do you repudiate Blue Ridge Corridor Land Group's mailers, and does this change your Monday night challenge?\n\n"
                "CALVIN BRIGGS\n"
                "Put this in bold type, Isabel: Arthur Penn's old rezoning cronies can keep their glossy trash off Bramwell's porches! They do not speak for one honest voter in this valley! AND do not imagine for one second that crooked developers sharing a postcard slogan erases my real constitutional objection to Pillar Three, Miss Reid! Monday night at six-thirty sharp in Town Hall, I am filing a formal Pillar Three Local-Ballot Sovereignty and Accountability Amendment Rider. Bring all seven of your coastal houses onto that screen and prove to Bramwell voters why an unelected out-of-state trustee deserves one-third lock power over our county vault!\n\n"
                "CLARA\n"
                "Every single coastal house will be live on that Town Hall screen Monday at six-thirty, Councilman. Bring your exact text, and let Bramwell decide in broad daylight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel exposed Arthur Penn's old county-bank rezoning allies (Blue Ridge Corridor Land Group) as the donors behind the 900 glossy postcards, yet Calvin Briggs condemned them cleanly AND vowed to file his formal Pillar Three Accountability Amendment Rider Monday night in front of all seven coastal houses.",
            "prompt": "Spend quiet Sunday night, April 18, 2027 at 10:15 PM upstairs inside Halvorsen Manor's bedroom beside unshielded Clara as warm Virginia spring rain falls across your greening 396 public acres ahead of Monday evening's constitutional debate.",
        },
    }

    # =========================================================================
    # BEAT 300: Spring Rain on Open Shutters (Sunday, Apr 18, 2027 | 10:15 PM)
    # =========================================================================
    move_300 = (
        "Thirty-five hours and thirty-five minutes later at ten-fifteen quiet Sunday night upstairs "
        "in Halvorsen Manor's lamplit bedroom, reaching two hundred and thirty-six consecutive "
        "turns without forcing a single living mind as warm April spring rain drifts through "
        "half-opened shutters over our greening three hundred ninety-six public acres and Russell "
        "Dalton's budding creek-buffer willows below while Henrik sleeps peacefully downstairs. "
        "Setting my dark linen jacket across the oak chair with Isabel's blazing Sunday front page "
        "naming Blue Ridge Corridor Land Group folded neatly on the table downstairs, I cross "
        "unhurriedly to unshielded Clara beside the rain-scented window, slide both gentle palms "
        "smoothly along her waist, and admit softly that after five months of hunters, syndicates, "
        "and London barristers, arguing honest municipal law with a stubborn hardware-store "
        "councilman feels like the finest victory I ever walked into."
    )
    beat_300: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 300,
            "scene_title": "Spring Rain on Open Shutters",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-04-18T22:15:00Z",
            "in_world_day_label": "Sunday, Apr 18, 2027 -- 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 hours 35 minutes",
            "calendar_check": "Advances monotonically +35h 35m from 2027-04-17T10:40:00Z to 2027-04-18T22:15:00Z (Sunday night in Bramwell Crossing; 20h 15m before Monday 6:30 PM Town Hall Pillar Three debate; 16 days before May 4).",
            "why_cut_here": "Intimacy Balance Beat #2 of Chunk 21: non-graphic soft-erotic adult sensual prose balancing Beat 292's crisp HBO fade-to-black cleanly 50/50! Celebrates 236 unbroken zero-compulsion turns in warm Virginia spring rain on the eve of the final local constitutional crucible.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian claim unhurried, unarmored physical and emotional closeness in Virginia spring rain after closing 163 years of 1864 ghosts before Monday's local constitutional debate.",
                    "what_if_they_fail": "They miss savoring the ordinary human peace they spent five months earning without shortcuts.",
                    "why_now": "Sixteen days remain before May 4, and tomorrow night brings Calvin Briggs and all seven coastal houses onto the Town Hall screen.",
                },
                "value_charge_flip": "pre_debate_readiness: alert -> deeply_rooted_spring_devotion",
                "active_opposition_and_clock": "Monday 6:30 PM Bramwell Town Hall Pillar Three debate + 16 days to Tuesday, May 4, 2027.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For the first time since October, zero supernatural hunters, offshore liens, or 1864 termination clocks hang over Halvorsen Manor, leaving only honest small-town constitutional work ahead. SHOULD: Meet each other wholly present in warm spring rain with zero armor and zero haste.",
            "pressure_and_dilemma": "Even in peace, tomorrow's Pillar Three debate will test whether proud coastal harbors like Charleston can meet a small Virginia town as true equals.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_POST_295),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "All four London and Kent April 1 clocks closed spotless and Isabel's Sunday front page exposed Blue Ridge Corridor Land Group cleanly",
                        "Calvin Briggs is filing his Pillar Three Local-Ballot Accountability Amendment Rider tomorrow at 6:30 PM with Margaret Fenwick, Graham Pinckney, Eleanor Marsh, and Owen Gallagher live on Town Hall screen",
                    ],
                    "falsely_believes": [
                        "Nothing material; she knows Graham Pinckney will push back hard tomorrow evening",
                    ],
                    "hides": [
                        "Quiet awe that Damian genuinely delights in ordinary small-town civic craft now rather than bored midnight games",
                    ],
                    "must_not_know": [
                        "Exact wording of Tessa Whitmore's upcoming Reciprocal Chancery Accountability Parity compromise",
                    ],
                },
            },
            "cause_and_effect": "Because 1864 closed spotless in London and Isabel exposed the local rezoning PAC -> Damian and Clara share unhurried, unshielded spring intimacy across 236 clean turns -> both enter Monday night's Town Hall Pillar Three crucible grounded and completely united.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Treat intimacy as an escape from boring municipal politics.",
                    "original_chosen_reaction": "Tease Damian warmly for genuinely falling in love with honest civic craft after a hundred sixty-three years of dark parlors, then guide him unhurriedly into tender, non-graphic sensual closeness in the April rain.",
                    "new_light_reframe": "Weaves the thematic spine (craft and real belonging vs. hollow control) seamlessly into earned adult romance.",
                    "voice_fingerprint_check": "Clara's warm, wry, wholly unshielded candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "236 consecutive zero-compulsion turns deeply anchored; warm skin and rain-cooled spring air making every old century of hollow swagger feel worlds away.",
                    "whole_life_pressure": "Monday evening's Town Hall constitutional debate with Calvin Briggs and all seven coastal houses.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamplight over dark walnut, white cotton curtains stirring gently beside cracked spring shutters.",
                        "hearing": "Warm April rain pattering through budding maples and creek willows down the slope.",
                        "touch_and_kinesthetics": "Warmth of Clara's waist beneath his steady palms, soft cotton sliding easy off her shoulder.",
                        "smell": "Rain-wet Virginia red clay, apple blossoms, warm skin.",
                        "taste": "Warm lips and quiet breath.",
                    },
                    "triggered_memories": ["Standing beneath Beat One's copper awning in October rain nearly six months ago."],
                    "emotions": {"surface_emotion": "tender_unhurried_warmth", "hidden_underlying_emotion": "complete_chosen_belonging"},
                    "needs": ["Hold unshielded Clara wholly present in spring rain"],
                    "intentions": "Meet her closeness in patient, unhurried restraint until morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep luminous ease after watching five months of honest craft close 1864 forever.",
                    "whole_life_pressure": "Coordinating tomorrow's 6:30 PM Town Hall coastal video link with Tessa Whitmore.",
                    "sensory_perceptions": {
                        "sight": "Damian's unarmored warmth in soft bedside lamplight, rain mist drifting past dark green leaves outside.",
                        "hearing": "Steady April rainfall hushing Mill Creek valley.",
                        "touch_and_kinesthetics": "Damian's lips tracing slow along her jaw and collarbone, warm palms patient along her waist and ribs.",
                        "smell": "Fresh rain, cedarwood, clean cotton.",
                        "taste": "Warmth of his mouth and soft evening air.",
                    },
                    "triggered_memories": ["Leaving her brass locket untouched on the mahogany desk at 8:13 PM in November."],
                    "emotions": {"surface_emotion": "radiant_wry_tenderness", "hidden_underlying_emotion": "unshakeable_chosen_devotion"},
                    "needs": ["Savor unhurried closeness in their own quiet Virginia home"],
                    "intentions": "Draw Damian slowly across the linen and let tomorrow's Town Hall wait until sunrise.",
                    "internal_monologue": "Two hundred thirty-six clean turns, every eighteen sixty-four ghost put to rest in daylight, and spring rain drifting straight through our open shutters. No locks, no brass, just warm skin and home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Warm April rain drifts past half-open shutters over greening trees and all 396 public acres while soft amber lamplight glows across dark walnut. "
                "Unshielded CLARA leans effortlessly into Damian's steady palms, sliding both warm hands smoothly up to unfasten his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "Listen to yourself, Mr. Halvorsen: a hundred and sixty-three years of midnight parlors, and tonight you are smiling over a hardware-store councilman who keeps spotless twenty-dollar campaign ledgers. Two hundred and thirty-six consecutive turns without forcing a single living mind, every eighteen sixty-four ghost closed in London daylight, and our own windows cracked open to Virginia spring rain. Come here.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his mouth in a slow, lingering kiss rich with quiet heat and unhurried certainty.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this soft cotton slips easy off my shoulder. Tomorrow night Calvin Briggs puts Pillar Three under Town Hall lights, Graham Pinckney rattles his Charleston cane over the speaker, and we figure out how seven harbors meet one small town as equals. Tonight I want only your mouth moving unhurriedly along my jaw and throat while spring rain cools this room. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "serene_228_beat_kalends_eve_parity -> deep_236_beat_spring_rain_devotion"}, "Damian meets unshielded Clara in patient, non-graphic sensual closeness in Virginia spring rain across 236 unbroken zero-compulsion turns")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "serene_228_beat_kalends_eve_parity -> radiant_236_beat_spring_rain_devotion"}, "Unshielded Clara initiates unhurried, non-graphic sensual closeness beside open spring shutters across 236 clean turns")
                + "\n\n"
                "Amber lamplight glides softly across warm skin as Damian's lips trace in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide slowly down his spine.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while apple blossoms smell sweet past the sill and Henrik sleeps quiet downstairs. Zero brass lockets resting cold between us, zero hollow midnight games, zero debts left hiding behind locked iron. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn adults who built a home worth outlasting every surname in this valley. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as amber lamplight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "With 1864 closed cleanly and Isabel's Sunday front page exposing Blue Ridge Corridor Land Group's glossy mailers, Monday night's 6:30 PM Town Hall puts Councilman Calvin Briggs's principled Pillar Three constitutional challenge directly before all seven American coastal houses.",
            "prompt": "Take your seat motionless in the rear oak row of packed Bramwell Town Hall at 6:30 PM Monday, April 19, 2027 beside Henrik and Vivienne Hargrave as Calvin Briggs files his Pillar Three Local-Ballot Sovereignty & Accountability Amendment Rider.",
        },
    }

    return [
        (move_297, beat_297),
        (move_298, beat_298),
        (move_299, beat_299),
        (move_300, beat_300),
    ]


def _build_chunk_21_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 301-304 (Pillar Three Under the Lights, Seven Harbors and One Small Town, Winesap Blossoms and Open Doors, Six Months to the Night)."""

    # =========================================================================
    # BEAT 301: Pillar Three Under the Lights (Monday, Apr 19, 2027 | 6:30 PM)
    # =========================================================================
    move_301 = (
        "Twenty hours and fifteen minutes across the fade-to-black to six-thirty warm Monday "
        "evening inside packed Bramwell Town Hall -- fifteen days ahead of May fourth -- I sit "
        "utterly motionless in the rear oak row beside Henrik and Vivienne Hargrave with both "
        "hands open on my knees and zero compulsion across two hundred and thirty-seven "
        "consecutive beats. Dropping my gaze politely clear of wholly unshielded Councilman "
        "Calvin Briggs, Mayor Odom, retiring Clerk Walter Hollis, Senior Deputy Clerk Tessa "
        "Whitmore, Sheriff Cole Harlan, Russell Dalton, and Isabel Morales on the press bench "
        "while Margaret Fenwick, Graham Pinckney, Eleanor Marsh, and Owen Gallagher glow live on "
        "the wide municipal screen, I listen calmly as Briggs puts Pillar Three straight onto the "
        "constitutional floor."
    )
    beat_301: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 301,
            "scene_title": "Pillar Three Under the Lights",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2027-04-19T18:30:00Z",
            "in_world_day_label": "Monday, Apr 19, 2027 -- 6:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 15 minutes",
            "calendar_check": "Advances monotonically +20h 15m from 2027-04-18T22:15:00Z to 2027-04-19T18:30:00Z (Monday evening in Bramwell Crossing; 15 days before Tue May 4, 2027).",
            "why_cut_here": "Plants NEW Season 5 Act III Trigger #1 (`trg_bramwell_pillar_three_sovereignty_amendment`): Calvin Briggs publicly trashes Blue Ridge Corridor Land Group's glossy postcards, then formally files his Pillar Three Local-Ballot Sovereignty & Peer-Rotation Accountability Amendment Rider requiring all seven Chamber One coastal houses to counter-sign a Virginia Chancery show-cause accountability guardrail before ballot printing -- triggering immediate, authentic clash with Charleston's Graham Pinckney and Baltimore's Eleanor Marsh!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Calvin Briggs demands an explicit local Virginia Chancery accountability guardrail proving no out-of-state Pillar Three coastal peer can ever freeze Bramwell's county vault without answering in open Virginia court; Graham Pinckney and Eleanor Marsh resist letting one mountain town dictate unilateral recall over sovereign coastal seats.",
                    "what_if_they_fail": "Briggs campaigns honestly against Pillar Three before May 4, splitting Bramwell's voters while Blue Ridge Corridor Land Group exploits the divide.",
                    "why_now": "County ballot text locks next week ahead of Tuesday, May 4, 2027.",
                },
                "value_charge_flip": "constitutional_ratification: cleared_london -> deadlocked_between_main_street_and_charleston",
                "active_opposition_and_clock": "Calvin Briggs's formal Pillar Three Amendment Rider colliding with Charleston's Graham Pinckney and Baltimore's Eleanor Marsh; 15 days to May 4.",
                "someone_behaves_badly": "Graham Pinckney slams his silver cane sharply on Charleston's screen desk, bristling that South Carolina signs equal interstate compacts, never town-council leashes written by a mountain hardware merchant.",
            },
            "core_problem": "IS: Briggs's Pillar Three Local-Ballot Accountability Amendment Rider exposes a genuine constitutional tension between local small-town voter accountability and interstate coastal peer independence. SHOULD: Bridge Bramwell's Main Street voters and all seven proud coastal houses with reciprocal legal craft before ballot printing closes.",
            "pressure_and_dilemma": "If they brush Briggs off, honest voters defeat May 4; if they hand Bramwell unilateral control over Pillar Three, Charleston and Baltimore refuse to co-sign.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_POST_295),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Isabel's Sunday front page exposed Blue Ridge Corridor Land Group as Arthur Penn's old county-bank rezoning crowd",
                        "Filing his Pillar Three Accountability Amendment Rider forces real constitutional clarity before ballot printing next week",
                    ],
                    "falsely_believes": [
                        "That Charleston's proud outburst proves out-of-state coastal trustees never intended to answer to Bramwell voters",
                    ],
                    "hides": [
                        "Genuine desire to endorse a clean, fixed Tri-Pillar Constitution if Tessa and Clara actually mend the Pillar Three accountability hole",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural lore",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Bramwell Councilman Calvin Briggs just filed a municipal rider demanding Virginia Chancery accountability over Pillar Three's rotating coastal peer",
                        "Charleston values strict reciprocal autonomy and will never submit to a one-sided local recall leash",
                    ],
                    "falsely_believes": [
                        "That Briggs is trying to turn Charleston's coastal seat into a subordinate mountain committee clerk",
                    ],
                    "hides": [
                        "Secret respect for Bramwell's fierce local pride -- because it mirrors Charleston's own",
                    ],
                    "must_not_know": [
                        "That Tessa Whitmore is about to propose Reciprocal Chancery Show-Cause Parity protecting Charleston Wharf Fourteen equally",
                    ],
                },
            },
            "cause_and_effect": "Because Briggs stood firm on Pillar Three after disowning Blue Ridge Corridor Land Group -> he formally files his Pillar Three Local-Ballot Accountability Amendment Rider in open Town Hall -> Graham Pinckney bristles fiercely on screen, forcing Margaret Fenwick to fly down to Bramwell for a Friday 2:15 PM emergency coastal caucus before ballots print.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Agree meekly on screen because Bramwell saved Charleston in Season 3.",
                    "original_chosen_reaction": "Bristle with unmistakable Lowcountry pride, refusing to accept a one-sided municipal recall leash from a mountain town council and insisting Charleston signs equal compacts only.",
                    "new_light_reframe": "Keeps Graham Pinckney completely true to his five-season voice while setting up Tessa Whitmore's brilliant reciprocal solution.",
                    "voice_fingerprint_check": "Tart Charleston Battery patrician cadence, sharp boundaries, zero cheap compliance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "237 consecutive zero-compulsion turns deeply natural; quiet amusement watching Graham Pinckney and Calvin Briggs match stubborn spines across three hundred miles of wire.",
                    "whole_life_pressure": "Keeping complete stillness in back while Bramwell's elected officials and coastal custodians hash out real constitutional law.",
                    "sensory_perceptions": {
                        "sight": "Two hundred thirty neighbors packed across oak pews, Graham Pinckney's sharp Lowcountry scowl glowing on the front screen beside Calvin Briggs's raised amendment sheet.",
                        "hearing": "The crisp slap of Pinckney's silver cane echoing over Town Hall speakers, Tessa Whitmore's pen moving swiftly on yellow legal paper.",
                        "touch_and_kinesthetics": "Warm polished pew rail beneath empty open hands.",
                        "smell": "Warm spring evening air, coffee from the foyer urn, old oak pews.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["Watching Graham Pinckney resist Kent's Eighth Seat in January until Clara and Vivienne drafted the Dual-Chamber firewall."],
                    "emotions": {"surface_emotion": "composed_wry_stillness", "hidden_underlying_emotion": "admiration_for_tessa_and_clara"},
                    "needs": ["Keep zero compulsion spotless on Main Street", "Let Clara and Tessa bridge Briggs and Charleston cleanly"],
                    "intentions": "Watch Friday's coastal caucus craft reciprocal law both sides can sign with pride.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Steely conviction vindicated the second Graham Pinckney snaps back on screen.",
                    "whole_life_pressure": "County ballot print deadline falling ten days from now.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's Sunday front page folded neatly beside Walter Hollis's gavel, neighbors leaning forward across every pew.",
                        "hearing": "Charleston's crisp objection booming off the Town Hall speakers.",
                        "touch_and_kinesthetics": "Crisp blue municipal rider sliding cleanly onto Tessa Whitmore's clerk desk.",
                        "smell": "Warm oak and foyer coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Promising Main Street voters nobody outside Bramwell would ever hold an unchecked padlock over county stone."],
                    "emotions": {"surface_emotion": "blunt_constitutional_grit", "hidden_underlying_emotion": "hope_for_a_clean_fix"},
                    "needs": ["Get real local Chancery accountability written into Pillar Three before ballots print"],
                    "intentions": "File the formal Pillar Three Accountability Amendment Rider and give Clara until Friday afternoon to answer.",
                    "internal_monologue": "Did everyone in those pews just hear Charleston snap? That proves my exact point: put Virginia Chancery accountability straight into Pillar Three before May fourth prints, or I campaign to strike Pillar Three cleanly myself.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed archival composure; recognizing immediately that Briggs and Pinckney are actually fighting for the exact same principle from opposite sides of the map.",
                    "whole_life_pressure": "Bridging seven coastal houses and Bramwell's Town Council inside four days before ballots lock.",
                    "sensory_perceptions": {
                        "sight": "Tessa Whitmore quietly circling two lines on her yellow pad right beside Walter Hollis.",
                        "hearing": "Margaret Fenwick stepping cleanly onto the screen to hold the gavel steady.",
                        "touch_and_kinesthetics": "Cool brass rim of the citizen microphone under her unshielded fingers.",
                        "smell": "Spring rain air drifting through propped Town Hall doors.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing at the springhouse stone in January snowfall building Chamber One and Chamber Two so neither Charleston nor Kent had to bend a knee."],
                    "emotions": {"surface_emotion": "steady_bridge_builder_focus", "hidden_underlying_emotion": "quiet_excitement_at_solving_the_last_knot"},
                    "needs": ["Bring Margaret Fenwick and Owen Gallagher to Bramwell Friday", "Let Tessa draft reciprocal statutory iron"],
                    "intentions": "Accept Briggs's formal amendment rider cleanly onto the municipal docket and convene Friday's coastal caucus.",
                    "internal_monologue": "Briggs wants Bramwell protected from distant peer deadlock, and Pinckney refuses a one-sided leash. Look at Tessa's yellow pad: she already sees how to protect all seven harbors with the exact same sentence.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - EVENING\n\n"
                "Two hundred thirty neighbors pack the oak pews as MARGARET FENWICK, GRAHAM PINCKNEY, ELEANOR MARSH, and OWEN GALLAGHER glow live on the hall screen before MAYOR ODOM, CLERK HOLLIS, TESSA WHITMORE, SHERIFF HARLAN, RUSSELL DALTON, unshielded CLARA, ISABEL on the press bench, and motionless Damian beside HENRIK and VIVIENNE HARGRAVE in back. "
                "CALVIN BRIGGS sets a blue-backed rider squarely onto Tessa's desk.\n\n"
                "CALVIN BRIGGS\n"
                "First, neighbors, read Isabel's Sunday front page: Arthur Penn's old bank cronies at Blue Ridge Corridor Land Group paid for those nine hundred slick postcards! Throw their trash in the stove! Now hear the real constitutional motion I am filing tonight: my Pillar Three Local-Ballot Sovereignty and Accountability Amendment Rider. Before May fourth's ballot prints next week, all seven coastal houses must counter-sign a binding Virginia Chancery Show-Cause Rider proving no out-of-state rotating peer can ever deadlock Bramwell's vault maintenance without answering in open Virginia court! "
                + sc("N", "rule_or_effect", "trg_bramwell_pillar_three_sovereignty_amendment", 100, {"name": "Councilman Calvin Briggs's Pillar Three Local-Ballot Sovereignty & Peer-Rotation Accountability Rider (15 Days to May 4)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_calvin_briggs", "npc_tessa_whitmore", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh"], "cooldown_or_timer_hours": 360, "condition": "Filed April 19 by Councilman Calvin Briggs in open Bramwell Town Hall: requires all seven Chamber One coastal houses to counter-sign a binding local Chancery show-cause and peer-rotation accountability safeguard for Pillar Three before May 4 ballot printing, or Briggs campaigns honestly on Main Street to strip Pillar Three off the ballot and return Vault One to five elected council seats.", "exceptions": ["Cannot alter Bramwell's permanent 396 public acres, $700,000 endowments, USPTO Accession 2027-US-KEW-102, or April 1's spotless London/Kent closeout"], "hard_invariants": ["Zero Halvorsen compulsion permitted on any Bramwell voter, councilman, clerk, or coastal custodian", "Must resolve strictly through uncoerced constitutional reciprocity acceptable to both Main Street and all seven Chamber One harbors"], "intensity_driver": "season_5_act_3_trigger_1_pillar_three_local_accountability_crucible"}, "Season 5 Act III Trigger #1 planted: Councilman Calvin Briggs files his formal Pillar Three Local-Ballot Sovereignty & Accountability Amendment Rider ahead of May 4", trigger_id="trg_bramwell_pillar_three_sovereignty_amendment")
                + "\n\n"
                "GRAHAM PINCKNEY slams his silver cane sharply on Charleston's screen desk.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Now hold one damned second, Councilman! Charleston signs equal interstate compacts between sovereign harbors, never one-sided local leashes written by a mountain town board!\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "And weaken Pillar Three's supermajority lock with unilateral county recall, Mr. Briggs, and one bad November strips Vault One bare inside five years!\n\n"
                "RUSSELL DALTON\n"
                "Easy on that screen, Charleston! Calvin just threw crooked developers off our porches and asked a straight taxpayer question. Answer him like neighbors, not royalty!\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Hold fire, both sides! Owen Gallagher and I drive down to Bramwell Crossing Friday morning in person. Nobody prints a broken ballot and nobody bullies an equal house.\n\n"
                "CLARA steps calmly to the citizen microphone, meeting Calvin Briggs's gaze across the oak rail and Graham Pinckney's face on screen.\n\n"
                "CLARA\n"
                "Neither side is wrong tonight, neighbors. Councilman Briggs has every right to insist no distant committee can lock Bramwell's doors without answering in open Virginia court, and Charleston has every right to refuse a one-sided municipal leash. We bridged Charleston and Kent beside our springhouse stone in January; we can bridge Pillar Three cleanly before ballots print.\n\n"
                "TESSA WHITMORE lifts her yellow pad calmly, crisp as seasoned iron.\n\n"
                "TESSA WHITMORE\n"
                "Rider logged cleanly onto the municipal roll at six-forty-two, Councilman. Friday at two-fifteen inside Founders' Archive Reading Room, give me ninety minutes with Senator Fenwick and all seven harbors. I believe there is a single reciprocal clause neither Bramwell nor Charleston has to swallow sideways."
            )
        },
        "player_handoff": {
            "active_dilemma": "Councilman Calvin Briggs formally filed his Pillar Three Local-Ballot Accountability Amendment Rider (`trg_bramwell_pillar_three_sovereignty_amendment`), colliding head-on with Graham Pinckney's Charleston pride and Eleanor Marsh's supermajority caution ahead of Friday's emergency coastal caucus.",
            "prompt": "Step inside Founders' Archive Reading Room at 2:15 PM Friday, April 23, 2027 beside unshielded Clara, Henrik, Vivienne, Margaret Fenwick, and Owen Gallagher as Senior Deputy Clerk Tessa Whitmore presents her Reciprocal Chancery Accountability Parity draft to all seven American harbors.",
        },
    }

    # =========================================================================
    # BEAT 302: Seven Harbors and One Small Town (Friday, Apr 23, 2027 | 2:15 PM)
    # =========================================================================
    move_302 = (
        "Four days later at two-fifteen mild Friday afternoon inside Bramwell Crossing's sunlit "
        "Founders' Archive Reading Room beside double-bolted Vault One and oiled County Asset Tag "
        "four-oh-nine -- eleven days before May fourth -- I stand quietly beside Henrik near the "
        "cedar shelves with both hands empty and zero compulsion across two hundred and thirty-eight "
        "consecutive beats. Dropping my eyes politely off wholly unshielded Senior Deputy Clerk "
        "Tessa Whitmore and retiring Clerk Walter Hollis as Rotating Chair Margaret Fenwick and "
        "St. Michaels's Owen Gallagher sit in person beside unshielded Clara and Vivienne Hargrave "
        "facing Graham Pinckney, Eleanor Marsh, Lydia Brennan, Thomas Okafor, and Nora Kowalski "
        "live on screen -- with Beatrice Ashworth observing cleanly from Kent strictly on Chamber "
        "Two -- I wait calmly as Tessa lays down her reciprocal legal answer."
    )
    beat_302: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 302,
            "scene_title": "Seven Harbors and One Small Town",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-04-23T14:15:00Z",
            "in_world_day_label": "Friday, Apr 23, 2027 -- 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 19 hours 45 minutes",
            "calendar_check": "Advances monotonically +3d 19h 45m from 2027-04-19T18:30:00Z to 2027-04-23T14:15:00Z (Friday afternoon in Bramwell Crossing; 11 days before Tue May 4, 2027).",
            "why_cut_here": "Tessa Whitmore earns her place as the true heir to Walter Hollis's 30-year civil-service spine: wholly unawed by Charleston or Baltimore seniority, she proposes Seven-House Reciprocal Chancery Show-Cause Parity -- giving EVERY one of the seven Chamber One harbors (Charleston Wharf 14, St. Michaels's seawall, Savannah, Annapolis, Baltimore, Cape May, Wilmington, AND Bramwell's Vault One) identical local-state Chancery accountability against distant peer deadlock without weakening supermajority protection against political capture! Pinckney realizes Tessa just fortified Charleston's own harbor autonomy and agrees to put it to his Battery trustees before April 28!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa Whitmore, Clara, and Margaret Fenwick want Graham Pinckney and Eleanor Marsh to endorse Reciprocal Chancery Show-Cause Parity so Calvin Briggs's Pillar Three rider is answered honestly before ballots print; Pinckney wants ironclad assurance Charleston's own Wharf Fourteen gains equal protection rather than taking orders from Virginia.",
                    "what_if_they_fail": "Coastal ratification stalls past Tuesday's ballot-printing deadline, forcing Bramwell onto an unamended ballot Briggs will oppose.",
                    "why_now": "Eleven days remain to May 4, and county ballot text locks next week.",
                },
                "value_charge_flip": "coastal_deadlock: Charleston_resisting_leash -> Charleston_seeing_reciprocal_armor",
                "active_opposition_and_clock": "Charleston Battery trustees' vote before April 28 + Bramwell ballot printing cutoff; 11 days to May 4.",
                "someone_behaves_badly": "Eleanor Marsh tries once to talk past Tessa directly to Margaret Fenwick as if a thirty-four-year-old county deputy clerk is merely taking minutes, and Tessa stops her dead with quiet, surgical dignity until Marsh yields the floor.",
            },
            "core_problem": "IS: Graham Pinckney refuses any unilateral Bramwell recall over Pillar Three, and Eleanor Marsh fears weakening supermajority protection. SHOULD: Transform Briggs's local accountability demand into Seven-House Reciprocal Chancery Show-Cause Parity that protects ALL seven American harbors equally.",
            "pressure_and_dilemma": "Even if all seven coastal houses ratify Tessa's reciprocal rider by April 27, Bramwell's voters still hold the final sovereign decision on May 4.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_301),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "Her Reciprocal Chancery Show-Cause Parity clause gives all seven Chamber One harbors identical local-state Chancery remedy against distant peer deadlock while keeping the 3-pillar supermajority intact against partisan capture",
                        "Zero unilateral council recall is allowed -- only open sworn Chancery court proof",
                    ],
                    "falsely_believes": [
                        "Nothing material; she knows statute cleanly and treats every custodian as an equal",
                    ],
                    "hides": [
                        "Quiet pride seeing Walter Hollis beam silently from the oak rail behind her",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural lore",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Tessa Whitmore's Reciprocal Chancery Show-Cause Parity protects Charleston Wharf Fourteen from distant peer deadlock in South Carolina Chancery Court on the exact same terms as Bramwell's Vault One",
                        "Beatrice Ashworth is staying strictly in Chamber Two without casting a single vote on Chamber One's harbor rider",
                    ],
                    "falsely_believes": [
                        "Nothing material; he sees real craftsmanship when it sits in front of him",
                    ],
                    "hides": [
                        "Genuine admiration for Bramwell's thirty-four-year-old deputy clerk out-drafting half the coastal bar",
                    ],
                    "must_not_know": [
                        "That Blue Ridge Corridor Land Group is preparing a 45% turnout-boycott radio blitz once Briggs endorses the amended ballot",
                    ],
                },
            },
            "cause_and_effect": "Because Tessa Whitmore rewrites Briggs's unilateral objection into Seven-House Reciprocal Chancery Show-Cause Parity -> Savannah, St. Michaels, Annapolis, Cape May, Wilmington, and Baltimore endorse instantly while Graham Pinckney sees it fortifies Charleston Wharf Fourteen too -> Pinckney commits to poll his Battery trustees by Tuesday April 27, and all eight Chamber One/Two houses confirm attending May 4 in person.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Defer nervously to former Senator Margaret Fenwick and senior Baltimore Registrar Eleanor Marsh.",
                    "original_chosen_reaction": "Cut calmly across Eleanor Marsh talking over her head, command the oak table with crisp nine-year statutory authority, and present Seven-House Reciprocal Chancery Show-Cause Parity that turns Graham Pinckney's objection into his own shield.",
                    "new_light_reframe": "Proves Bramwell Crossing's next mortal generation (Tessa Whitmore) truly does not need bloodline guardians or immortal supervision to stand upright.",
                    "voice_fingerprint_check": "Unawed Virginia civil-service precision: spare, exact, zero awe of titles.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "238 consecutive zero-compulsion turns deeply anchored; genuine delight watching thirty-four-year-old Tessa Whitmore quietly out-lawyer Eleanor Marsh and disarm Charleston in three sentences.",
                    "whole_life_pressure": "Eleven days remaining until May 4.",
                    "sensory_perceptions": {
                        "sight": "Seven American coastal seals plus Kent's Chamber Two observer link glowing on screen, Walter Hollis smiling proudly behind Tessa's shoulder.",
                        "hearing": "Tessa Whitmore's clear, even cadence slicing cleanly past Eleanor Marsh's interruption.",
                        "touch_and_kinesthetics": "Warm cedar shelf edge resting beside empty hands.",
                        "smell": "Spring breeze off Main Street, archival linen, brewed black tea.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Hearing Colin Langford ask at Langford Hall what endures once Walter Hollis retires and mortal companions age."],
                    "emotions": {"surface_emotion": "wry_quiet_pride", "hidden_underlying_emotion": "deep_confidence_in_bramwell_future"},
                    "needs": ["Watch seven equal harbors close the Pillar Three gap cleanly before ballot printing"],
                    "intentions": "Stand silent and let Bramwell's next generation finish building its own lock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Nine years beside Walter Hollis forging utter calm before senior titles.",
                    "whole_life_pressure": "Finalizing official county ballot proofs by Tuesday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Her two-paragraph Reciprocal Chancery Show-Cause Parity text highlighted cleanly beside Clara's draft.",
                        "hearing": "Eleanor Marsh trying to bypass her, then stopping sharp when Tessa claims her own floor.",
                        "touch_and_kinesthetics": "Crisp rag paper steady beneath both fingertips.",
                        "smell": "County ink stamp and fresh afternoon air.",
                        "taste": "Cool water.",
                    },
                    "triggered_memories": ["Making Colin Langford sign line fourteen of the county public visitor log behind her brass rail four weeks ago."],
                    "emotions": {"surface_emotion": "composed_statutory_command", "hidden_underlying_emotion": "quiet_pride_earning_walter_chair"},
                    "needs": ["Win unanimous 7-0 coastal ratification of Reciprocal Chancery Parity before April 28"],
                    "intentions": "Lay the exact two-paragraph reciprocal clause straight across Graham Pinckney's pride.",
                    "internal_monologue": "I am not taking minutes for Baltimore, and Bramwell is not asking Charleston for charity. Give all seven harbors identical local Chancery show-cause protection against peer deadlock, and both Mr. Briggs and Mr. Pinckney get steel they can sign.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Sunlight crosses Vault One and oiled County Asset Tag 409 as MARGARET FENWICK and OWEN GALLAGHER sit in person beside unshielded CLARA, VIVIENNE HARGRAVE, TESSA WHITMORE, CLERK HOLLIS, HENRIK, and empty-handed Damian while GRAHAM PINCKNEY, ELEANOR MARSH, LYDIA BRENNAN, THOMAS OKAFOR, NORA KOWALSKI, and Kent Chamber Two observer BEATRICE ASHWORTH glow on screen.\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Margaret, surely we need not spend an afternoon letting a county deputy clerk rewrite interstate supermajority clauses to soothe one stubborn councilman...\n\n"
                "TESSA WHITMORE\n"
                "Excuse me, Miss Marsh. I am thirty-four, nine years in county records, and under Article Twelve I am the incoming civil-service custodian who actually carries Bramwell's Vault One keys after Walter retires. Hear my two paragraphs before dismissing them.\n\n"
                "Silence snaps crisp across every coastal speaker. CLERK HOLLIS hides one proud grin beside the rail.\n\n"
                "TESSA WHITMORE\n"
                "Councilman Briggs wants protection against an out-of-state peer deadlocking Bramwell's routine vault or watershed maintenance. Mr. Pinckney refuses a unilateral mountain leash. So make it Reciprocal Chancery Show-Cause Parity across ALL SEVEN Chamber One harbors! Zero partisan council recall anywhere; instead, if ANY rotating peer withholds consent on routine local maintenance for thirty days, that harbor's local civil-service clerk may summon the peer into open local-state Chancery Court on a sworn show-cause hearing. Charleston Wharf Fourteen gets the exact same local shield in South Carolina Chancery that Bramwell gets in Virginia!\n\n"
                "LYDIA BRENNAN (V.O.)\n"
                "Load-bearing law, Miss Whitmore! Savannah votes Aye on sight!\n\n"
                "OWEN GALLAGHER\n"
                "St. Michaels votes Aye too, Tessa; that protects Maryland's seawall from distant deadlock just as cleanly as Bramwell's vault!\n\n"
                "MARGARET FENWICK\n"
                "Annapolis, Cape May, Wilmington, and Baltimore -- Eleanor, stop squinting, she just improved your own lock -- make six to zero! Your floor, Graham.\n\n"
                "GRAHAM PINCKNEY leans slow toward Charleston's lens, tart Lowcountry respect breaking cleanly across his face.\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Well damn, Walter Hollis, your deputy clerk just out-drafted half the Eastern Seaboard bar! South Carolina Chancery protection over Wharf Fourteen with zero partisan recall? I poll my Battery trustees by Monday evening, Miss Whitmore, and barring lightning Charleston signs Tuesday morning! "
                + sc("M", "person_or_agent", "npc_tessa_whitmore", 50, {"social_relational": "earned_commanding_respect_from_all_seven_american_harbors"}, "Tessa Whitmore's Reciprocal Chancery Show-Cause Parity bridges Calvin Briggs and Graham Pinckney cleanly across all seven Chamber One harbors")
                + "\n\n"
                "BEATRICE ASHWORTH (V.O.)\n"
                "Observing strictly from Chamber Two with zero vote on American wharves, Clara: my north roof slope sits weather-tight on Kent glass today, and I have already booked my ticket to witness May fourth beside all seven of you in person!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Senior Deputy Clerk Tessa Whitmore bridged all seven Chamber One coastal houses with Seven-House Reciprocal Chancery Show-Cause Parity, putting unanimous ratification within reach by Tuesday, April 27 ahead of Bramwell's May 4 ballot.",
            "prompt": "Walk out along Mill Creek's greening public trail at 4:40 PM Tuesday, April 27, 2027 beside unshielded Clara, Henrik, Mayor Odom, and Sheriff Cole Harlan as Russell Dalton and Councilman Calvin Briggs return from Maple Street carrying Charleston's final ink -- and Blue Ridge Corridor Land Group's sudden last-week counterstroke.",
        },
    }

    # =========================================================================
    # BEAT 303: Winesap Blossoms and Open Doors (Tuesday, Apr 27, 2027 | 4:40 PM)
    # =========================================================================
    move_303 = (
        "Four days later at four-forty golden Tuesday afternoon -- seven days ahead of May fourth "
        "-- along our greening eighty-four-acre north-orchard Public River-Trail Heritage Easement "
        "overlooking all three hundred twelve municipal waterworks acres where Russell Dalton's "
        "creek-buffer willows leaf out bright beside blossoming Winesap rows, I walk unhurriedly "
        "beside unshielded Clara, Henrik, Mayor Genevieve Odom, and Sheriff Cole Harlan with both "
        "hands open and zero compulsion across two hundred and thirty-nine consecutive beats. "
        "Dropping my gaze politely off wholly unshielded Russell Dalton and Councilman Calvin "
        "Briggs as both men stride up from Maple Street carrying Tessa Whitmore's unanimously "
        "ratified Seven-House Reciprocal Chancery Accountability Rider, I listen calmly for "
        "Briggs's honest verdict -- and whatever last-week play Arthur Penn's old rezoning allies "
        "just put onto county radio."
    )
    beat_303: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 303,
            "scene_title": "Winesap Blossoms and Open Doors",
            "location_id": "loc_mill_creek_dalton_verge",
            "in_world_timestamp": "2027-04-27T16:40:00Z",
            "in_world_day_label": "Tuesday, Apr 27, 2027 -- 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 days 2 hours 25 minutes",
            "calendar_check": "Advances monotonically +4d 2h 25m from 2027-04-23T14:15:00Z to 2027-04-27T16:40:00Z (Tuesday late afternoon in Bramwell Crossing; 7 days before Tue May 4, 2027).",
            "why_cut_here": "Pays off Calvin Briggs's Pillar Three constitutional test honestly (Charleston ratified 7-0 unanimous; Briggs endorses the amended Tri-Pillar Constitution strictly for Tessa's law, NOT for Halvorsen Manor!) AND plants the final deeply realistic local Series Finale crucible: seeing they lost the argument on merits, Blue Ridge Corridor Land Group just bought county-wide radio spots pushing a 'Stay Home May Fourth' 45% turnout-quorum boycott trying to kill the referendum by empty ballot box!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Calvin Briggs and Russell Dalton join Clara and Mayor Odom to defend an honest May 4 vote after Tessa fixed Pillar Three 7-0; Blue Ridge Corridor Land Group pivots from losing on merits to suppressing turnout below Virginia's mandatory 45% special-referendum quorum.",
                    "what_if_they_fail": "Even if 80% of voters who show up vote Yes, falling short of Virginia's 45% county turnout quorum automatically kills the referendum and drops Vault One into five-seat partisan council control!",
                    "why_now": "Seven days remain before Tuesday, May 4, and the radio boycott ads started airing across Bramwell County at noon today.",
                },
                "value_charge_flip": "ballot_merits: won_7_0_and_endorsed_by_briggs -> ambushed_by_45_percent_turnout_quorum_trap",
                "active_opposition_and_clock": "Blue Ridge Corridor Land Group's 'Stay Home May Fourth' 45% turnout-suppression radio blitz; 7 days to Tuesday, May 4, 2027.",
                "someone_behaves_badly": "Councilman Calvin Briggs crisply declines Mayor Odom's invitation to pose for a unity photo beside Halvorsen Manor's ridge, reminding everyone flatly he endorsed Tessa Whitmore's honest statute, not an immortal landlord's halo.",
            },
            "core_problem": "IS: Because Tessa's Reciprocal Chancery Parity won 7-0 coastal ratification and Calvin Briggs's honest endorsement, Blue Ridge Corridor Land Group realized they cannot win a fair debate on merits -- so they launched a cynical 'Stay Home May Fourth' radio blitz targeting Virginia's statutory 45% special-referendum turnout quorum! SHOULD: Win genuine, wholly uncoerced 45%+ neighbor participation door-to-door in daylight without forcing a single mind.",
            "pressure_and_dilemma": "No court order, no London silk, and no vampire shortcut can make 45% of an ordinary Virginia county walk into polling booths on a Tuesday in May; only real community trust earned across six months of honest deeds can beat a cynicism boycott.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_301),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Charleston's Battery trustees ratified Tessa Whitmore's Seven-House Reciprocal Chancery Accountability Rider this morning, making it 7-0 unanimous",
                        "He is endorsing the amended Tri-Pillar Constitution cleanly on Main Street strictly because Tessa fixed Pillar Three in plain law",
                        "Blue Ridge Corridor Land Group just bought noon radio spots urging tired spring commuters to 'Stay Home May Fourth' to starve the ballot below Virginia's 45% special-referendum quorum",
                    ],
                    "falsely_believes": [
                        "Nothing material; he sees the turnout-boycott cynicism clearly",
                    ],
                    "hides": [
                        "Quiet respect for Russell Dalton and Tessa Whitmore making local democracy work upright",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural lore",
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "His creek-buffer willows are leafing out bright beside blossoming Winesap rows under his honest municipal contract",
                        "Martha-Anne is walking stronger every spring morning",
                        "He and Calvin Briggs just started walking Maple Street door-to-door together to beat the turnout boycott honestly",
                    ],
                    "falsely_believes": [
                        "Nothing material; he knows small-town turnout takes shoe leather, not speeches",
                    ],
                    "hides": [
                        "Deep quiet joy watching Bramwell Crossing guard its own future cleanly",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural lore",
                    ],
                },
            },
            "cause_and_effect": "Because Charleston ratified Tessa Whitmore's Reciprocal Chancery Accountability Rider 7-0 and Calvin Briggs endorsed the fixed ballot text -> Blue Ridge Corridor Land Group loses the merits fight and launches a cynical 'Stay Home May Fourth' radio blitz targeting Virginia's 45% special-referendum turnout quorum -> the Grand Series Finale becomes the purest test of all five seasons: can uncoerced mortal neighbors beat apathy and dark-money cynicism on May 4?",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Shake Damian's hand warmly and join Halvorsen Manor's victory campaign team.",
                    "original_chosen_reaction": "Endorse the amended Tri-Pillar Constitution flatly strictly on Tessa Whitmore's reciprocal statute, refuse Mayor Odom's unity photo near Halvorsen Manor's ridge, and join Russell Dalton walking Maple Street door-to-door to beat Blue Ridge Corridor's cynical 45% turnout boycott.",
                    "new_light_reframe": "Preserves Briggs's razor-authentic independence while giving the Series Finale an unforgettable, deeply realistic civic tension.",
                    "voice_fingerprint_check": "Plainspoken Blue Ridge hardware-store councilman, zero sycophancy, fierce democratic spine.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "239 consecutive zero-compulsion turns deeply rooted; wry appreciation that the final test of five seasons cannot be won by fangs, money, or courts -- only by whether ordinary neighbors care enough to show up on Tuesday.",
                    "whole_life_pressure": "Seven days to May 4, and forty-eight hours until Thursday night marks six full months to the minute since Beat 1.",
                    "sensory_perceptions": {
                        "sight": "Pink-and-white Winesap apple blossoms along Russell's ridge, bright green willow shoots lining all 396 public acres, Charleston's stamped 7-0 rider folded in Calvin Briggs's pocket.",
                        "hearing": "Spring creek water rushing clear over Mill Creek limestone, songbirds along Henrik's mortised trail posts.",
                        "touch_and_kinesthetics": "Warm April afternoon breeze across open empty hands.",
                        "smell": "Apple blossoms, wet creek willow, fresh cut grass.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": ["Standing on Beat One's wet limestone steps six months ago convinced Bramwell was just another sleepy stage for parlor tricks."],
                    "emotions": {"surface_emotion": "wry_grounded_admiration", "hidden_underlying_emotion": "quiet_respect_for_ordinary_democracy"},
                    "needs": ["Keep zero compulsion spotless through every ballot hour", "Let Bramwell's neighbors carry May 4 on their own two feet"],
                    "intentions": "Stand cleanly beside Clara and Henrik as Tessa certifies the final ballot Thursday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Spring gratitude over Martha-Anne's recovery blending with fierce pride in his creek-buffer rows.",
                    "whole_life_pressure": "Finishing afternoon Winesap thinning before knocking on twelve more Maple Street doors tonight.",
                    "sensory_perceptions": {
                        "sight": "Budding creek-buffer willows shining green along the lower fence beside Mayor Odom and Sheriff Harlan.",
                        "hearing": "Calvin Briggs laying out the radio boycott trick plainly.",
                        "touch_and_kinesthetics": "Worn canvas walking list tucked inside his orchard vest.",
                        "smell": "Winesap apple blossoms and damp valley creek.",
                        "taste": "Fresh spring water from his canteen.",
                    },
                    "triggered_memories": ["Promising Clara in Town Hall back in February that if every London page sat in plain daylight he would walk door-to-door himself."],
                    "emotions": {"surface_emotion": "weathered_neighborly_grit", "hidden_underlying_emotion": "deep_pride_in_his_valley"},
                    "needs": ["Beat the 45% turnout boycott honestly through neighbor-to-neighbor shoe leather"],
                    "intentions": "Keep walking Maple Street beside Calvin Briggs every evening until May 4.",
                    "internal_monologue": "Martha-Anne walked the whole blossom lane this morning, those creek willows are sprouting bright, and now Arthur Penn's old bank buddies are paying county radio to tell folks to stay home Tuesday. Not on my road they don't.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK DALTON VERGE - LATE AFTERNOON\n\n"
                "Pink Winesap blossoms brighten the slope above Russell Dalton's leafing creek-buffer willows and all 396 greening public acres. "
                "RUSSELL DALTON and CALVIN BRIGGS walk up from Maple Street carrying Tessa Whitmore's unanimously ratified rider toward unshielded CLARA, HENRIK, MAYOR ODOM, SHERIFF COLE HARLAN, and empty-handed Damian.\n\n"
                "MAYOR ODOM\n"
                "Charleston's Battery signed this morning, Calvin! Seven to zero unanimous on Tessa's Reciprocal Chancery Accountability Rider! Come take a quick Main Street unity photograph with all of us by the trailhead sign...\n\n"
                "CALVIN BRIGGS\n"
                "Easy, Genevieve, put that camera back in your purse! I am endorsing the amended Tri-Pillar Constitution on Main Street strictly because Tessa Whitmore fixed Pillar Three in honest reciprocal law, not to polish Halvorsen Manor's stone gate! Keep the victory banners in storage too, because you have not heard noon radio yet.\n\n"
                "RUSSELL DALTON\n"
                "Tell them what just aired over W-B-R-M right past the farm report, Calvin. Wait first, Clara: Martha-Anne walked the full Winesap lane unassisted before lunch today, and those creek-buffer willows are thriving clean.\n\n"
                "CLARA\n"
                "Best news all spring, Russell! Now what did noon radio air, Councilman?\n\n"
                "CALVIN BRIGGS taps a crumpled station transcript flat against his palm, grim and sharp.\n\n"
                "CALVIN BRIGGS\n"
                "The exact hour Blue Ridge Corridor Land Group heard Charleston signed seven to zero and I dropped my objection, they realized they cannot beat Tessa's amended ballot in a fair vote. So at twelve-fifteen sharp they bought forty county-wide radio spots running straight through Monday night screaming: 'Confused by Fancy Out-of-State Charters? Protect Your Wallet, Stay Home May Fourth!' "
                + sc("M", "person_or_agent", "npc_calvin_briggs", 50, {"social_relational": "principled_endorser_of_amended_pillar_three_fighting_pac_turnout_boycott"}, "Councilman Calvin Briggs endorses Tessa's 7-0 amended Tri-Pillar Constitution strictly on merit and warns of Blue Ridge Corridor Land Group's 45% turnout-boycott radio blitz")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Virginia Special Referendum Code requires forty-five percent verified county voter turnout just to make the ballot count! Even an eighty-percent Yes vote fails automatically if apathy keeps turnout at forty-four percent, dropping Vault One straight into five-seat council politics!\n\n"
                "HENRIK\n"
                "And no court writ or London silk can make ordinary citizens walk into a polling booth on a Tuesday in May.\n\n"
                "RUSSELL DALTON\n"
                "Good thing Calvin and I still own solid walking boots, Henrik! We already knocked on forty Maple Street doors this afternoon, and Isabel Morales is pulling W-B-R-M's FCC ad-buy sheets right now. Tessa certifies the final May fourth ballot Thursday evening; nobody wins this county by telling neighbors to stay home!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Charleston ratified Tessa Whitmore's Reciprocal Chancery Accountability Rider 7-0 and Calvin Briggs endorsed the amended ballot cleanly, yet Blue Ridge Corridor Land Group pivoted to a cynical 'Stay Home May Fourth' radio blitz targeting Virginia's statutory 45% special-referendum turnout quorum.",
            "prompt": "Meet unshielded Clara beneath the warm brass carriage lamp on the rain-wet limestone steps of the Founders' Archive at 10:45 PM Thursday, April 29, 2027 -- exactly six months to the day, weekday, and minute after Beat 1 -- five days ahead of Tuesday, May 4's Grand Series Finale.",
        },
    }

    # =========================================================================
    # BEAT 304: Six Months to the Night (Thursday, Apr 29, 2027 | 10:45 PM)
    # =========================================================================
    move_304 = (
        "Fifty-four hours and five minutes later at ten-forty-five Thursday night, April "
        "twenty-ninth, twenty-twenty-seven -- returning exactly six full months to the day, "
        "weekday, and minute after Beat One in warm April rain -- I lean quietly against the "
        "rain-wet limestone pillar outside the Founders' Archive beneath the glowing brass "
        "carriage lamp holding two crystal tumblers of neat bourbon across two hundred and forty "
        "consecutive zero-compulsion turns. Watching retiring Clerk Walter Hollis and Senior "
        "Deputy Clerk Tessa Whitmore post the certified May fourth Special Referendum Ballot "
        "behind the glass vestibule notice board five days ahead of Tuesday's Series Finale "
        "reckoning as Henrik raises one unburdened hand beneath leafing spring sycamores across "
        "the glistening square and Isabel Morales's five-paper pressroom glows bright two blocks "
        "down Main Street, I hold out the smaller glass to unshielded Clara with an unarmored "
        "smile and ask softly whether Bramwell Crossing's sharpest archivist has time for one "
        "last rainy Thursday drink before Tuesday decides what outlives us all."
    )
    beat_304: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 304,
            "scene_title": "Six Months to the Night",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2027-04-29T22:45:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 -- 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 6 hours 5 minutes",
            "calendar_check": "Advances monotonically +2d 6h 5m from 2027-04-27T16:40:00Z to 2027-04-29T22:45:00Z (Thursday, Apr 29, 2027, 10:45 PM -- EXACTLY 6 MONTHS TO THE DAY, WEEKDAY, AND MINUTE AFTER BEAT 1 on Thursday, Oct 29, 2026, 10:45 PM! Five days before Tue May 4, 2027 Grand Series Finale!).",
            "why_cut_here": "Season 5 Act III Curtain & GRAND SERIES FINALE LAUNCHPAD! Mirrors Beat 1, Beat 64, Beat 128, Beat 192, and Beat 256 in warm spring rain at 10:45 PM Thursday: Tessa Whitmore and Walter Hollis certify the May 4 Special Referendum Ballot (`trg_may4_bramwell_centennial_ballot_reckoning`, NEW Season 5 Act III Trigger #2!), locking the final 5-day 45% turnout-quorum reckoning as all 8 Chamber One/Two harbors converge on Bramwell Crossing, Vivienne's Alderbrook heart-pine rafters & Beatrice's glazed Kent roof stand proud, Isabel's five-paper pressroom digs into WBRM's dark-money radio buys, Henrik stands wholly unburdened across the square, and Damian hits 240 CONSECUTIVE ZERO-COMPULSION BEATS beside unshielded Clara!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bramwell Crossing's citizens, Tessa Whitmore, Walter Hollis, Russell Dalton, Calvin Briggs, Clara, Henrik, and all eight transatlantic harbors want an honest, wholly uncoerced 45%+ turnout and majority Yes on Tuesday, May 4 to ratify the post-bloodline Tri-Pillar Constitution; Blue Ridge Corridor Land Group wants cynicism and rain to keep turnout under 45%.",
                    "what_if_they_fail": "Even with 1864 closed cleanly across two oceans, falling below 45% turnout drops Vault One back into five-seat partisan politics by Tuesday evening.",
                    "why_now": "Exactly six months after Beat 1, Tessa and Walter just posted the certified May 4 Special Referendum Ballot -- five days remain to the Grand Series Finale.",
                },
                "value_charge_flip": "six_month_arc: parlor_bluff_in_october_rain -> sovereign_civic_threshold_five_days_from_may_4",
                "active_opposition_and_clock": "Blue Ridge Corridor Land Group's 45% turnout-boycott radio blitz + 5 days to Tuesday, May 4, 2027 7:00 PM polls closing (GRAND SERIES FINALE, Chunk 22, Beats 305-320!).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Exactly six months after Beat 1, every 1864 secret, hunter, offshore lien, and English trust audit has been answered in daylight across 240 consecutive zero-compulsion turns, leaving one final purely human test: whether Bramwell Crossing's own uncoerced voters beat cynicism and clear 45% turnout on Tuesday, May 4. SHOULD: Step into the final five days empty-handed, trusting ordinary craft, honest neighbors, and a constitutional legacy built to outlive every surname.",
            "pressure_and_dilemma": "Everything Damian and Clara built across 304 beats now rests where it always belonged: solely in the free hands of Bramwell Crossing's voters.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_301),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "She and retiring Clerk Walter Hollis just certified and posted the official May 4 Special Referendum Ballot complete with the unanimous 7-0 Reciprocal Chancery Accountability Rider",
                        "Virginia Special Referendum Code mandates 45% verified county turnout plus a clean majority Yes by 7:00 PM Tuesday, May 4",
                    ],
                    "falsely_believes": [
                        "Nothing material; she runs county books cleanly and leaves campaigning to voters",
                    ],
                    "hides": [
                        "Quiet emotion seeing Walter Hollis hang up his last spring referendum key beside her",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural lore",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Tonight is Thursday, April 29, 2027 at 10:45 PM -- exactly six months to the minute after Beat 1",
                        "All four London/Kent April 1 clocks closed spotless, Vivienne's Alderbrook sills and rafters rise on her own budget, Beatrice's Kent roof holds English rain, Isabel is tracing WBRM's radio buys two blocks down Main Street, and all eight transatlantic harbors fly into Bramwell this weekend for Tuesday's vote",
                    ],
                    "falsely_believes": [
                        "Nothing material; she knows Tuesday's 45% turnout threshold will take every honest ounce of community trust",
                    ],
                    "hides": [
                        "Profound quiet love realizing how deeply Damian chose real human belonging over every hollow century before Beat 1",
                    ],
                    "must_not_know": [
                        "Exact turnout numbers until Tuesday, May 4 polls close at 7:00 PM",
                    ],
                },
            },
            "cause_and_effect": "Because Tessa Whitmore and Walter Hollis just posted the certified May 4 Special Referendum Ballot complete with the 7-0 Reciprocal Chancery Accountability Rider -> the 5-day Grand Series Finale clock (`trg_may4_bramwell_centennial_ballot_reckoning`) ignites on the exact six-month anniversary of Beat 1 -> Damian, Clara, Henrik, and all eight transatlantic harbors step into the final five days toward Tuesday, May 4, 2027 (Chunk 22, Beats 305-320) with 240 straight zero-compulsion turns intact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Declare victory prematurely before Tuesday's voters even cast a ballot.",
                    "original_chosen_reaction": "Echo Beat 1's rainy Thursday 10:45 PM cadence with luminous wit, verify every real permanent stake standing across two continents, and name the final five-day 45% turnout test plainly as the truest proof of everything they built.",
                    "new_light_reframe": "Creates a resonant six-month bookend mirroring Beats 1, 64, 128, 192, and 256 while launching the Grand Series Finale with genuine suspense.",
                    "voice_fingerprint_check": "Clara's unmistakable dry archival warmth, crisp memory, and unshielded poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "240 consecutive zero-compulsion turns deeply woven into bone and habit; Beat 1's rain-wet limestone pillar feeling like home rather than a stage.",
                    "whole_life_pressure": "Five days until Tuesday, May 4's Grand Series Finale ballot decides Bramwell Crossing's next century.",
                    "sensory_perceptions": {
                        "sight": "Warm spring rain gleaming across Beat One's limestone steps, certified May 4 ballot shining behind glass, leafing green sycamores across the square where Henrik lifts one gloved hand, Isabel's lit pressroom windows two blocks down Main Street.",
                        "hearing": "Soft April rain drumming copper awning, Sheriff Harlan's patrol tires whispering past on wet brick.",
                        "touch_and_kinesthetics": "Cool cut crystal steady in calm fingers, warm rain mist along his coat cuffs.",
                        "smell": "Warm Virginia rain, blooming dogwood and Winesap air, neat oak bourbon.",
                        "taste": "Rich neat single-barrel bourbon.",
                    },
                    "triggered_memories": ["Beat 1's October rain six months ago to the very minute, guessing Tuesday wrong while Clara hid dried vervain beneath her wool collar."],
                    "emotions": {"surface_emotion": "luminous_unarmored_serenity", "hidden_underlying_emotion": "deep_pride_in_legacy_that_outlives_self"},
                    "needs": ["Honor the final five days with zero compulsion and walk Clara home"],
                    "intentions": "Share one quiet Thursday bourbon beneath the awning and step into May 4's Grand Series Finale.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete sovereign ease beside Damian exactly six months after their first rainy Thursday.",
                    "whole_life_pressure": "Five days of plain-daylight voter outreach alongside Russell Dalton, Calvin Briggs, and all eight arriving harbors.",
                    "sensory_perceptions": {
                        "sight": "Damian leaning easily beside the limestone pillar with zero bluff left, Tessa Whitmore and Walter Hollis nodding goodnight from the vestibule.",
                        "hearing": "Henrik calling softly across the wet brick square beneath green spring sycamores.",
                        "touch_and_kinesthetics": "Warm crystal tumbler cradled between her fingers, unshielded throat open to soft spring rain.",
                        "smell": "Oak bourbon, spring rain on wet limestone, flowering dogwood.",
                        "taste": "Warm neat bourbon.",
                    },
                    "triggered_memories": ["Every single Thursday milestone on these steps: October rain, November drizzle, December snow, January snow, February clear, and now warm April rain."],
                    "emotions": {"surface_emotion": "bright_wry_parity", "hidden_underlying_emotion": "profound_love_and_civic_resolve"},
                    "needs": ["Mark six full months cleanly", "Enter the final five-day sprint to May 4 wide awake"],
                    "intentions": "Toast 240 clean turns, check Tuesday's final five-day clock, and walk home beside Damian.",
                    "internal_monologue": "Six months to the very minute since October twenty-ninth rain. Every eighteen sixty-four lock is open, every coast is sailing in for Tuesday, and now Bramwell's own neighbors get the final word.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Zero remaining shadow from 1864; scarred left shoulder eased by warm spring air and genuine fraternal equality.",
                    "whole_life_pressure": "Stoking the parlor hearth and airing out the guest rooms before Vivienne, Beatrice, Margaret, Graham, and Eleanor arrive for May 4.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara framed warmly beneath Beat One's brass carriage lamp across wet brick.",
                        "hearing": "Soft April rain rustling fresh green sycamore leaves overhead.",
                        "touch_and_kinesthetics": "Dry umbrella handle easy in his right hand, scarred left shoulder calm beneath dark wool.",
                        "smell": "Wet limestone, blooming spring trees, faint woodsmoke drifting down from Mill Creek.",
                        "taste": "Clean April rain air.",
                    },
                    "triggered_memories": ["Sweeping Clara's shattered bourbon glass off these exact wet stairs six months ago fearing Damian would burn Main Street down."],
                    "emotions": {"surface_emotion": "dry_fraternal_warmth", "hidden_underlying_emotion": "deep_unburdened_peace"},
                    "needs": ["Give Damian and Clara their quiet six-month minute and walk home"],
                    "intentions": "Call out one wry salute across the glistening square and stroll home up Mill Creek Road.",
                    "internal_monologue": "Six months to the minute from shattered crystal to two hundred forty spotless turns and a certified ballot behind county glass. Worth every scar and every acre.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Warm April rain slicks Beat One's limestone stairs beneath glowing brass carriage lamplight. "
                "Inside the lit vestibule, CLERK WALTER HOLLIS and TESSA WHITMORE pin the certified May 4 Special Referendum Ballot behind glass and wave goodnight past unshielded CLARA and Damian as SHERIFF COLE HARLAN's cruiser glides quietly across Main Street.\n\n"
                "TESSA WHITMORE\n"
                "Certified and posted at ten-forty-four sharp, Miss Reid: amended Tri-Pillar Constitution plus Seven-House Reciprocal Chancery Parity locked onto Tuesday's Special Referendum Ballot. Forty-five percent county turnout quorum plus clean majority Yes by seven PM May fourth. Goodnight, folks! "
                + sc("N", "rule_or_effect", "trg_may4_bramwell_centennial_ballot_reckoning", 100, {"name": "The May 4 Bramwell Crossing Public Plebiscite, 45% Turnout Quorum & Article Twelve Series Finale Clock (5 Days)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_tessa_whitmore", "npc_clerk_hollis", "npc_calvin_briggs", "npc_russell_dalton"], "cooldown_or_timer_hours": 120, "condition": "Certified April 29 by Senior Deputy Clerk Tessa Whitmore and retiring Clerk Walter Hollis (5 days ahead of Tuesday, May 4, 2027 7:00 PM polls closing): Bramwell Crossing's uncoerced voters must clear Virginia's statutory 45% special-referendum county turnout quorum and deliver a majority Yes vote against Blue Ridge Corridor Land Group's 'Stay Home May Fourth' radio boycott to permanently ratify the post-bloodline Tri-Pillar Civic Succession Constitution before Article Twelve expires.", "exceptions": ["Cannot alter Bramwell's permanent 396 public acres, $700,000 endowments, USPTO Accession 2027-US-KEW-102, or April 1's spotless London/Kent closeout"], "hard_invariants": ["Zero Halvorsen compulsion permitted on any Bramwell voter, clerk, councilman, or witness -- extending the 240-beat honor streak cleanly through the Grand Series Finale", "Every permanent Season 1-5 real cost remains wholly intact"], "intensity_driver": "season_5_act_3_trigger_2_grand_series_finale_may4_ballot_quorum_reckoning"}, "Season 5 Act III Trigger #2 planted: Tessa Whitmore and Walter Hollis certify the May 4 Special Referendum Ballot locking the 5-day 45% turnout-quorum Series Finale countdown", trigger_id="trg_may4_bramwell_centennial_ballot_reckoning")
                + "\n\n"
                "Clara tests the brass Vault padlock once, steps cleanly beneath the copper awning beside Damian, and accepts the smaller crystal tumbler with radiant, unshielded poise.\n\n"
                "CLARA\n"
                "Thursday, April twenty-ninth, ten forty-five sharp, Mr. Halvorsen. Exactly six full months to the very minute after October rain, when you guessed Tuesday wrong right beside that stone pillar with two glasses and a crooked bluff. Look at this square tonight: two hundred and forty consecutive turns without forcing one living mind, all four London and Kent clocks closed spotless, Vivienne's heart-pine rafters rising over Alderbrook's limestone sills, Beatrice's glazed roof holding English rain, and two blocks down Main Street Isabel's five-paper windows burning bright over W-B-R-M's radio buys.\n\n"
                "Across the rain-lit brick square beneath leafing green sycamores, HENRIK pauses beside the curb lifting one unburdened hand.\n\n"
                "HENRIK\n"
                "(calling warmly across the wet brick)\n"
                "Six months to the minute, Damian, from shattered crystal to two hundred forty clean turns! All eight transatlantic harbors start arriving Saturday, and I am walking home past our blossoming springhouse trail to air the guest rooms. Do not keep her out in spring rain too late!\n\n"
                "Henrik strolls peacefully up Mill Creek Road. CLARA clinks her crystal glass lightly against Damian's, brushing rain gently off his cheek with bright, unhurried parity. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "founders_archive_steps", "emotional": "deep_236_beat_spring_rain_devotion -> sovereign_240_beat_six_month_threshold"}, "Damian marks 240 consecutive zero-compulsion turns exactly six months to the minute after Beat 1 on the threshold of May 4's Series Finale")
                + "\n\n"
                "CLARA\n"
                "Five days to Tuesday, May fourth, forty-five percent honest turnout to beat cynicism without forcing a single soul, and a constitution built to outlive every surname in this valley. Listen to Bramwell Crossing tonight, Damian: warm rain, honest ground, and one final Tuesday left to earn. Come on. Walk me home."
            )
        },
        "player_handoff": {
            "active_dilemma": "Exactly six months to the minute after Beat 1, 240 straight zero-compulsion turns stand unbroken and all 1864 London/Kent clocks are closed forever -- leaving five final days until Tuesday, May 4, 2027's Grand Series Finale Special Referendum Ballot.",
            "prompt": "Begin Chunk 22 -- THE GRAND SERIES FINALE (Beats 305-320) as all eight transatlantic harbors arrive in Bramwell Crossing, Isabel exposes WBRM's dark-money radio buys, and Bramwell's voters walk into Tuesday, May 4, 2027's polling booths!",
        },
    }

    return [
        (move_301, beat_301),
        (move_302, beat_302),
        (move_303, beat_303),
        (move_304, beat_304),
    ]


CHUNK_21_CHRONICLE = (
    "Season 5 Act III (Chunk 21, Beats 289-304 | Tue Mar 30, 2027 8:30 AM -> Thu Apr 29, 2027 10:45 PM): "
    "Crossing 240 consecutive zero-compulsion turns (224 -> 240) across England and Virginia without forcing a single living mind. "
    "Following Isabel Morales's Tuesday 6:00 AM GMT five-paper and Fleet Street bombshell proving Lombard Wharf Factors is Giles Harbison's covert Jersey family trust attempting to hijack two distressed pension trustees inside Clive Redfern's 38% domestic pool behind his back, Redfern reacts with genuine Lincoln's Inn Bar-standards fury, swears an emergency SFO Jersey freeze affidavit alongside Sir Edward Markham, and dispatches forensic accountant Nigel Kemp to Kent at 3:30 PM Wednesday. "
    "When Kemp catches a genuine £9,400 Year-Three winter heating gap in Ashworth Herbarium's ten-year civic repayment forecast, Beatrice refuses Virginia charity outright; Gareth Pym's certified 28% double-puttied glazing thermal reduction and Julian Brooks's executed Kew/USDA Chamber Two germplasm contracts close the gap cleanly on merit with a 6% reserve. "
    "On Thursday, April 1, 2027 (Kalends of April!) in Royal Courts of Justice Chancery Court 14 (Beat 293), Master Philip Harlowe cuts down Lombard Wharf's junior proxy solicitor cold, freezes Harbison's Jersey shell with UK Serious Fraud referral, ratifies Redfern and Markham's unanimous 100p direct Kent civic-receiver repayment schedule (protecting retired Maidstone timber merchant Bernard Troughton's £110,000 pension with zero Mayfair haircut and zero Halvorsen charity), releases UK National Heritage Phase Two glazing funds, and permanently retires both Court 14 triggers (`trg_london_thames_solent_liquidation_1864_ledger` and `trg_kent_glazier_april1_staging_undertaking`). "
    "At 1:15 PM in Kent sunshine (Beat 294), Gareth Pym and his six glaziers lift and bed the first beveled Phase Two glass sash onto Bernard Troughton's 2021 heart-oak rafters above Vivienne Hargrave's thriving Appalachian winter cuttings as Troughton shakes Beatrice's hand on equal ground. "
    "At 4:10 PM inside Whitehall's Sovereign Archive vault (Beat 295), Colin Langford records 1864's ferry and Season 1's compulsions honestly without whitewash, certifies both Condition One (April 1 Kent) and Condition Two (March 28 Bramwell) met in full daylight across 231 clean turns, permanently closes Francis Langford's 163-year probation, seals Lock One and Lock Two into public Crown-Transatlantic conservation, and cleanly retires both Langford triggers (`trg_1864_kalends_april_langford_clause_four_audit` and `trg_langford_season_one_reckoning_docket`). "
    "After bidding fiercely unbought Isabel farewell at her Clerkenwell desk (Beat 296), the group returns home to Virginia spring where Vivienne Hargrave sets dressed limestone window sills and Virginia heart-pine roof rafters atop course six at Alderbrook strictly on her 5-year budget (zero Halvorsen mortar, Beat 297), Martin Galloway reports his $14 radiator silent and Celeste Bain spotless in month three of bar probation, and 900 glossy postcards hit Bramwell mailboxes attacking Pillar Three. "
    "Councilman Calvin Briggs furiously disowns the unsigned Roanoke mailer while raising a genuine constitutional objection to Pillar Three's unelected out-of-state vote (Beat 298); returned home on syndicate ink, Isabel exposes Arthur Penn's old county-bank rezoning allies ('Blue Ridge Corridor Land Group') behind the postcards (Beat 299). "
    "When Briggs files his Pillar Three Local-Ballot Accountability Amendment Rider (`trg_bramwell_pillar_three_sovereignty_amendment`, Beat 301) and Charleston's Graham Pinckney bristles at a one-sided mountain leash, incoming civil-service custodian Tessa Whitmore crafts Seven-House Reciprocal Chancery Show-Cause Parity protecting all seven Chamber One harbors equally (Beat 302), winning unanimous 7-0 coastal ratification and Briggs's principled Main Street endorsement strictly on law (Beat 303). "
    "Cornered on merits, Blue Ridge Corridor Land Group launches a cynical 'Stay Home May Fourth' radio blitz targeting Virginia's statutory 45% special-referendum turnout quorum. "
    "On Thursday, April 29, 2027 at 10:45 PM -- exactly six months to the day, weekday, and minute after Beat 1 -- Tessa Whitmore and retiring Clerk Walter Hollis post the certified May 4 Special Referendum Ballot (`trg_may4_bramwell_centennial_ballot_reckoning`, Beat 304) as all eight Chamber One/Two harbors converge on Bramwell Crossing for the GRAND SERIES FINALE (Chunk 22, Beats 305-320) with 240 straight zero-compulsion turns unbroken."
)


def build_custom_chunk_21_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 14 cross-season multi-hop QA items spanning Beats 1->304."""
    start_id = len(engine.beat_log) + 520
    return [
        {
            "qa_id": f"rpg_qa_c21_{start_id + 0:04d}",
            "category": "kalends_of_april_court_14_climax_and_redfern_integrity",
            "target_entity": "npc_clive_redfern",
            "evidence_beats": [267, 272, 273, 275, 279, 288, 289, 290, 291, 293],
            "question": "How did Barrister Clive Redfern react to Isabel Morales's Tuesday 6:00 AM GMT Jersey bombshell, and what final orders did Master Philip Harlowe enter on Kalends of April (April 1, 2027)?",
            "ground_truth": {
                "redfern_and_court_14": "Rather than defending offshore fraud, Clive Redfern reacted with genuine Lincoln's Inn Bar-standards fury upon learning Giles Harbison's Jersey family trust (Lombard Wharf Factors) secretly tried to buy two distressed institutional creditors inside his 38% domestic pool behind his back. Redfern swore an emergency SFO Jersey freeze affidavit alongside Sir Edward Markham, sent forensic accountant Nigel Kemp to verify Kent's 10-year books (closed cleanly via Gareth Pym's 28% glazing thermal savings and Julian Brooks's Kew/USDA Chamber Two contracts), and joined Markham in Court 14 on April 1 (Beat 293). Master Philip Harlowe struck Lombard Wharf's adjournment proxy, froze Harbison's Jersey accounts with UK Serious Fraud referral, entered the unanimous 100p direct Kent civic-receiver repayment stream (protecting Bernard Troughton's £110,000 pension with zero Mayfair haircut and zero Halvorsen charity), released Phase Two UK National Heritage glazing funds, and permanently retired both `trg_london_thames_solent_liquidation_1864_ledger` and `trg_kent_glazier_april1_staging_undertaking`.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 1:04d}",
            "category": "langford_163_year_origin_audit_closure_without_whitewash",
            "target_entity": "npc_colin_langford",
            "evidence_beats": [1, 4, 22, 50, 252, 268, 269, 272, 276, 277, 281, 282, 286, 287, 288, 295],
            "question": "How did Colin Langford close Francis Langford's 163-year Kalends of April Origin Audit inside Whitehall's Sovereign Archive on April 1, 2027, and why did he decline a Chamber Two seat?",
            "ground_truth": {
                "langford_final_verdict": "In Beat 295 (Thu Apr 1, 2027, 4:10 PM), Colin Langford refused to whitewash history, permanently recording December 1864's James River ferry and Season 1's real compulsions (Creek Tavern, Arthur Penn's pen, County-Line Tavern) directly onto Page Two before certifying both Condition One (April 1 Kent Court 14 spotless, 100p tradesman repayment, Phase Two glass on oak, zero Virginia charity) and Condition Two (March 28 Bramwell Town Hall, Russell Dalton's unbought independence, Halvorsen hereditary-veto renunciation, 231 consecutive zero-compulsion turns) MET IN FULL. He permanently retired `trg_1864_kalends_april_langford_clause_four_audit` and `trg_langford_season_one_reckoning_docket`, placed Lock One beside Vivienne's Lock Two Alloy Pour Three bronze ward-key into permanent public Crown-Transatlantic conservation, and declined an advisory seat on Chamber Two because 'hereditary watchmen ought to know when to hang up their keys.'",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 2:04d}",
            "category": "zero_compulsion_honor_streak_240_beats_six_month_arc",
            "target_entity": "pc_damian",
            "evidence_beats": [1, 64, 128, 192, 256, 288, 290, 293, 298, 301, 304],
            "question": "What is Damian Halvorsen's unbroken zero-compulsion honor streak at Beat 304, and what exact calendar symmetry links Beat 1 to Beat 304?",
            "ground_truth": {
                "streak_and_calendar_symmetry": "At Beat 304, Damian has maintained an unbroken streak of 240 consecutive zero-compulsion beats across Seasons 2, 3, 4, and 5 Acts I-III (zero innocent mortals compelled since Season 1 closed at Beat 64). Beat 304 occurs on Thursday, April 29, 2027 at 10:45 PM on the rain-wet Founders' Archive steps -- exactly six full months to the day, weekday (Thursday), and minute after Beat 1 (Thursday, Oct 29, 2026 at 10:45 PM), five days before Tuesday, May 4, 2027's Grand Series Finale Special Referendum Ballot.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 3:04d}",
            "category": "retired_vs_active_triggers_entering_grand_series_finale",
            "target_entity": "grp_rotating_coastal_council",
            "evidence_beats": [253, 254, 262, 272, 275, 282, 293, 295, 301, 304],
            "question": "Which four triggers were cleanly retired to `expired` in Chunk 21, which two new Season 5 Act III triggers were planted, and what exact 7 active triggers enter Chunk 22 (the May 4 Series Finale)?",
            "ground_truth": {
                "retired_4": [
                    "trg_london_thames_solent_liquidation_1864_ledger (expired Beat 293)",
                    "trg_kent_glazier_april1_staging_undertaking (expired Beat 293)",
                    "trg_1864_kalends_april_langford_clause_four_audit (expired Beat 295)",
                    "trg_langford_season_one_reckoning_docket (expired Beat 295)",
                ],
                "planted_2": [
                    "trg_bramwell_pillar_three_sovereignty_amendment (Beat 301)",
                    "trg_may4_bramwell_centennial_ballot_reckoning (Beat 304)",
                ],
                "active_7_entering_chunk_22": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_bramwell_centennial_vault_one_succession",
                    "trg_bramwell_council_vault_one_plebiscite",
                    "trg_bramwell_pillar_three_sovereignty_amendment",
                    "trg_may4_bramwell_centennial_ballot_reckoning",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 4:04d}",
            "category": "dual_glasshouse_craft_alderbrook_and_kent_april_2027",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [123, 132, 196, 237, 250, 261, 265, 280, 286, 289, 294, 297],
            "question": "What physical state have both Vivienne Hargrave's Alderbrook glasshouse in Virginia and Beatrice Ashworth's conservatory in Kent reached by mid-April 2027, and how were both funded?",
            "ground_truth": {
                "dual_craft_status": "Both conservatories remained 100% free of Halvorsen Manor private money or mortar. In Kent (Beats 293-297), master glazier Gareth Pym and his six tradesmen lifted and bedded the first Phase Two beveled glass sash onto Bernard Troughton's 2021 heart-oak rafters on April 1 using honest UK National Heritage funds (with the north roof slope sealed weather-tight by April 23) while Beatrice's 10-year 100p direct Kent civic-receiver repayment ran strictly off herbarium and Chamber Two science revenue. In Goochland, Virginia (Beats 289, 297), Vivienne Hargrave's masons and carpenters set dressed limestone window sills plumb atop course six and raised golden Virginia heart-pine roof rafters strictly on her own 5-year restructured commercial budget.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 5:04d}",
            "category": "nigel_kemp_9400_heating_gap_solved_by_craft",
            "target_entity": "npc_gareth_pym",
            "evidence_beats": [265, 279, 280, 291, 293, 294],
            "question": "What specific financial shortfall did Clive Redfern's forensic accountant Nigel Kemp uncover in Kent on March 31, and how was it closed without taking Virginia money?",
            "ground_truth": {
                "craft_accounting_solution": "In Beat 291, forensic accountant Nigel Kemp caught a genuine £9,400 Year-Three winter heating shortfall in Ashworth Herbarium's 10-year civic-receiver repayment forecast. Rejecting any Halvorsen money, Beatrice brought master glazier Gareth Pym to the potting shed door to verify a certified 28% (£12,200/year) boiler fuel reduction once double-puttied beveled sashes lock over Troughton's oak rafters, paired with Julian Brooks's executed £14,000/year Chamber Two Kew Gardens and USDA Beltsville germplasm propagation retainers under USPTO Accession 2027-US-KEW-102, giving Kent a clean 6% reserve margin across all ten years.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 6:04d}",
            "category": "calvin_briggs_honest_dissent_vs_blue_ridge_corridor_land_group",
            "target_entity": "npc_calvin_briggs",
            "evidence_beats": [258, 262, 287, 296, 297, 298, 299, 301, 303],
            "question": "How did Councilman Calvin Briggs separate his principled Pillar Three constitutional challenge from the 900 glossy postcards funded by Blue Ridge Corridor Land Group?",
            "ground_truth": {
                "briggs_vs_pac": "When 900 glossy red-ink postcards from a Roanoke P.O. box attacked Pillar Three, Calvin Briggs furiously disowned the unsigned mailer on sight, slammed his own spotless $20-donor campaign ledger onto Isabel Morales's lightbox when Martin Galloway probed him, and publicly denounced Blue Ridge Corridor Land Group (exposed by Isabel as two former county-bank allies of indicted Arthur Penn hoping a failed May 4 ballot returns Vault One to a 5-seat Town Council they can flip for commercial zoning variances near Mill Creek). At the same time, Briggs refused to abandon his genuine constitutional critique of Pillar Three until Tessa Whitmore fixed it with Seven-House Reciprocal Chancery Show-Cause Parity, after which Briggs endorsed the amended ballot strictly on legal merit while refusing Mayor Odom's unity photo near Halvorsen Manor.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 7:04d}",
            "category": "tessa_whitmore_reciprocal_chancery_parity_breakthrough",
            "target_entity": "npc_tessa_whitmore",
            "evidence_beats": [257, 260, 285, 287, 298, 301, 302, 303, 304],
            "question": "How did Senior Deputy Clerk Tessa Whitmore resolve the deadlock between Bramwell Councilman Calvin Briggs and Charleston custodian Graham Pinckney over Pillar Three?",
            "ground_truth": {
                "reciprocal_chancery_parity": "After Briggs filed his Pillar Three Local-Ballot Accountability Amendment Rider (Beat 301) and Charleston's Graham Pinckney balked at taking a one-sided local recall leash, Tessa Whitmore halted Eleanor Marsh from speaking over her head (Beat 302) and proposed Seven-House Reciprocal Chancery Show-Cause Parity: banning partisan council recall everywhere while granting every one of the seven Chamber One harbors' civil-service clerks identical local-state Chancery Court show-cause power if a rotating peer stalls routine maintenance for 30 days. Seeing that it fortified Charleston Wharf Fourteen in South Carolina Chancery on equal terms, Pinckney backed it and delivered unanimous 7-0 coastal ratification by April 27 (Beat 303).",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 8:04d}",
            "category": "may_4_45_percent_turnout_quorum_boycott_series_finale_trap",
            "target_entity": "npc_russell_dalton",
            "evidence_beats": [299, 301, 303, 304],
            "question": "After losing the debate on merits to Tessa Whitmore's 7-0 Reciprocal Chancery Rider and Calvin Briggs's endorsement, what final tactic did Blue Ridge Corridor Land Group deploy ahead of May 4?",
            "ground_truth": {
                "turnout_quorum_trap": "Realizing they could not defeat the amended Tri-Pillar Constitution in an honest vote, Blue Ridge Corridor Land Group bought 40 county-wide radio spots on WBRM ('Stay Home May Fourth!') trying to depress county voter turnout below Virginia Special Referendum Code's mandatory 45% turnout quorum. Even an 80% Yes margin fails automatically if turnout stops at 44%, dropping Vault One back to five-seat partisan council control -- prompting Russell Dalton and Calvin Briggs to walk Maple Street door-to-door together while Isabel Morales pulls WBRM's FCC ad-buy sheets.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 9:04d}",
            "category": "isabel_morales_five_season_unbought_press_arc",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 9, 45, 60, 83, 122, 150, 191, 249, 266, 277, 288, 289, 294, 296, 299, 304],
            "question": "Trace Isabel Morales's unbroken editorial independence across London and Virginia in Beats 289-304.",
            "ground_truth": {
                "isabel_arc": "Isabel broke Giles Harbison's Jersey trust (Lombard Wharf Factors) at 6:00 AM GMT across five Atlantic papers and Fleet Street, refused Colin Langford's request for her private Jersey source contact (Beat 289), declined Henrik's hire-car ride back from Kent paying her own Southeastern train fare (Beat 294), turned down Beatrice's Linnean Society commendation plaque while reminding Damian Creek Tavern stays permanently on her tab (Beat 296), flew back to Virginia strictly on syndicate budget to unmask Blue Ridge Corridor Land Group's PAC filings (Beat 299), and burned midnight pressroom lights tracing WBRM's turnout-boycott radio buys ahead of May 4 (Beat 304).",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 10:04d}",
            "category": "permanent_real_costs_verified_at_beat_304",
            "target_entity": "npc_henrik",
            "evidence_beats": [55, 58, 63, 121, 185, 190, 250, 285, 293, 295, 297, 304],
            "question": "Confirm every permanent real cost across Seasons 1-5 that remains intact entering Chunk 22 (Beat 304).",
            "ground_truth": {
                "permanent_costs": "All 396 permanent public acres (312 municipal waterworks + 84 north-orchard springhouse river trail with Russell Dalton's leafing creek-buffer willows), $700,000 irrevocable public endowments ($450K conservation + $250K maritime restitution), Henrik's permanent scarred left shoulder, Vivienne Hargrave's self-funded Alderbrook stonework/window sills/heart-pine rafters on her 5-year restructured budget (zero Halvorsen mortar), Investigator Martin Galloway's rural Blue Ridge exile ($14 quiet bled radiator), Celeste Bain's 12-month Bahamian Bar supervisory probation spotless entering month three, Isabel Morales's fiercely unbought 5-paper bureau (Creek Tavern unpardoned), Beatrice Ashworth's honest 10-year 100p Medway Glazing civic repayment & zero Halvorsen charity, and Vault One bolted untouched in Virginia alongside Vault Two's retired brass locket.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 11:04d}",
            "category": "intimacy_50_50_pacing_in_chunk_21",
            "target_entity": "npc_clara",
            "evidence_beats": [278, 284, 292, 300],
            "question": "How did Chunk 21 balance adult intimacy pacing between Beats 289 and 304?",
            "ground_truth": {
                "intimacy_balance": "Chunk 21 maintained exact 50/50 adult consenting balance: Beat 292 (Eve of the Kalends in Kent rain, 228 clean turns) delivered crisp HBO fade-to-black restraint clicking the brass bedside lamp dark, while Beat 300 (Spring Rain on Open Shutters back in Virginia, 236 clean turns) delivered non-graphic soft-erotic adult sensual prose before fading cleanly to black.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 12:04d}",
            "category": "bernard_troughton_and_gareth_pym_kent_craft_payoff",
            "target_entity": "npc_bernard_troughton",
            "evidence_beats": [265, 273, 274, 279, 280, 283, 290, 291, 293, 294],
            "question": "How did retired Maidstone timber merchant Bernard Troughton's 2021 heart-oak rafters and master glazier Gareth Pym's six Kent tradesmen intersect on April 1, 2027?",
            "ground_truth": {
                "kent_craft_intersection": "Bernard Troughton had supplied the 2021 air-dried Maidstone heart-oak beams to Medway Heritage Glazing and lost £110,000 of his wife's pension when Thames & Solent collapsed. After tearing up Lombard Wharf Factors' 40p cash offer and backing Sir Edward Markham's 100p direct Kent civic-receiver stream (ratified April 1 in Court 14 with Clive Redfern's consent and zero Halvorsen charity), Troughton stood in Beatrice's brick yard at 1:15 PM watching Gareth Pym's six Kent glaziers bed the first Phase Two beveled glass sash straight onto Troughton's own plumb 2021 heart-oak ridge beam.",
            },
        },
        {
            "qa_id": f"rpg_qa_c21_{start_id + 13:04d}",
            "category": "all_eight_transatlantic_harbors_converging_for_may_4_finale",
            "target_entity": "npc_margaret_fenwick",
            "evidence_beats": [90, 110, 187, 247, 248, 301, 302, 303, 304],
            "question": "Which transatlantic harbors ratified Tessa Whitmore's Reciprocal Chancery Show-Cause Parity rider and are converging on Bramwell Crossing for Tuesday, May 4, 2027?",
            "ground_truth": {
                "eight_harbors_convergence": "All seven Chamber One American harbors (Annapolis under Margaret Fenwick, Baltimore under Eleanor Marsh, Charleston under Graham Pinckney, Savannah under Lydia Brennan, St. Michaels under Owen Gallagher, Cape May under Thomas Okafor, and Wilmington under Nora Kowalski) unanimously ratified Tessa Whitmore's Reciprocal Chancery Show-Cause Parity 7-0 by April 27, while Chamber Two Eighth Seat Ashworth Herbarium of Kent (Beatrice Ashworth, observing strictly with zero vote on American wharves) confirmed flying west to join all seven American harbors in Bramwell Crossing in person for Tuesday, May 4, 2027.",
            },
        },
    ]


SEASON_5_FINALE_PREFACE = """# Season 5 (GRAND SERIES FINALE!) Act IV Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 22, Beats 305-320)

## Season 5 Act III Settled Ledger (Beats 289-304 Complete | 304 Cumulative Beats!)
- **Timeline & Unbroken Honor Streak:** Advanced monotonically across 16 sequential beats (Beats 289-304) from **Tuesday, Mar 30, 2027 (8:30 AM)** following Isabel Morales's 6:00 AM GMT Fleet Street Jersey bombshell across **Thursday, April 1, 2027 (Kalends of April!)** in Royal Courts of Justice Chancery Court 14, Kent's sunlit conservatory yard, and Whitehall's Sovereign Archive vault, back home to Virginia spring across Vivienne Hargrave's Alderbrook window sills & heart-pine rafters and Councilman Calvin Briggs's Pillar Three constitutional crucible, culminating on **Thursday, Apr 29, 2027 (10:45 PM)** (`2027-04-29T22:45:00Z`) on Beat One's rain-wet Founders' Archive steps -- **EXACTLY SIX MONTHS TO THE DAY, WEEKDAY (THURSDAY), AND MINUTE AFTER BEAT 1 (`2026-10-29T22:45:00Z`), AND EXACTLY 5 DAYS BEFORE TUESDAY, MAY 4, 2027'S GRAND SERIES FINALE BALLOT!** Damian Halvorsen's unbroken zero-compulsion honor streak extended cleanly from **224 -> 240 CONSECUTIVE BEATS** (zero innocent mortals compelled across Seasons 2, 3, 4, and 5 Acts I-III!).
- **ALL 4 London/Kent April 1 Clocks CLEANLY RETIRED TO `expired`:**
  1. **Royal Courts of Justice Chancery Court 14 Climax (Beats 289-294):** Isabel Morales's 6:00 AM GMT five-paper & Fleet Street expose proved **Lombard Wharf Factors** is secretly fronted by **Giles Harbison's** offshore Jersey family trust trying to buy out two distressed institutional creditors inside **Clive Redfern's** 38% domestic pool without Redfern's knowledge. Reacting with authentic Lincoln's Inn Bar-standards fury, Redfern swore an emergency SFO Jersey freeze affidavit beside **Sir Edward Markham** (Beat 290) and sent forensic accountant **Nigel Kemp** to Kent (Beat 291), where Kemp's real £9,400 Year-Three heating query was closed cleanly on merit by **Gareth Pym's** certified 28% glazing thermal savings and **Julian Brooks's** executed Kew/USDA Chamber Two propagation retainers (zero Halvorsen charity!). On **Thursday, April 1 at 10:00 AM** in Court 14 (Beat 293), **Master Philip Harlowe (64)** struck Lombard Wharf's proxy cold, sequestered Harbison's Jersey shell with UK Serious Fraud referral, entered the unanimous **100p direct Kent civic-receiver repayment stream** protecting **Bernard Troughton's** £110,000 pension with zero Mayfair haircut, released **Phase Two UK National Heritage glazing funds**, and PERMANENTLY RETIRED **`trg_london_thames_solent_liquidation_1864_ledger`** and **`trg_kent_glazier_april1_staging_undertaking`** to `expired`! At 1:15 PM in Kent sunshine (Beat 294), Gareth Pym and his six glaziers bedded the **first beveled Phase Two glass sash** straight onto Troughton's 2021 heart-oak rafters above Vivienne's thriving Appalachian cuttings!
  2. **Colin Langford's Kalends of April Origin Audit Permanently Closed (Beat 295):** At 4:10 PM inside Whitehall's Sovereign Archive vault, **Colin Langford (62)** recorded December 1864's ferry and Season 1's real compulsions (Creek Tavern, Arthur Penn's pen, County-Line Tavern) honestly without whitewash, certified BOTH **Condition One** (April 1 Kent spotless, 100p direct tradesman payout, Phase Two glass on oak, zero charity) and **Condition Two** (March 28 Bramwell daylight check, Russell Dalton's unbought voice, Halvorsen hereditary-veto renunciation, 231 clean turns) MET IN FULL, sealed Lock One and Vivienne's Alloy Pour Three Lock Two into permanent public Crown-Transatlantic conservation, declined a Chamber Two seat ("hereditary watchmen ought to know when to hang up their keys"), and PERMANENTLY RETIRED **`trg_1864_kalends_april_langford_clause_four_audit`** and **`trg_langford_season_one_reckoning_docket`** to `expired`!
  3. **Return to Virginia Spring & The Final Local Constitutional Crucible (Beats 297-304):** Back home in Virginia, **Vivienne Hargrave's** self-funded Alderbrook conservatory cleared dressed limestone window sills and golden Virginia heart-pine roof rafters strictly on her 5-year restructured budget (zero Halvorsen mortar, Beat 297), while Kent's north roof slope sealed weather-tight on Gareth Pym's glass. When 900 glossy red-ink postcards hit Bramwell mailboxes attacking Pillar Three, **Councilman Calvin Briggs** furiously disowned the unsigned Roanoke mailer while raising a genuine constitutional objection to Pillar Three's unelected out-of-state vote (Beat 298). Returned home strictly on syndicate ink, **Isabel Morales** unmasked **Blue Ridge Corridor Land Group** -- a domestic Virginia commercial-rezoning PAC backed by two former Arthur Penn county-bank allies hoping a failed May 4 ballot returns Vault One to a 5-seat Town Council they can flip for zoning spillover near Mill Creek (Beat 299). After Briggs filed his formal **Pillar Three Local-Ballot Sovereignty & Accountability Amendment Rider (`trg_bramwell_pillar_three_sovereignty_amendment`, NEW Act III Trigger #1, Beat 301)** and Charleston's **Graham Pinckney** balked at a one-sided local leash, incoming civil-service custodian **Tessa Whitmore** halted Eleanor Marsh from speaking over her head and drafted **Seven-House Reciprocal Chancery Show-Cause Parity** (Beat 302) -- winning **7-0 unanimous coastal ratification** and Briggs's principled Main Street endorsement strictly on law (Beat 303)! Cornered on merits, Blue Ridge Corridor Land Group launched a cynical **'Stay Home May Fourth!' radio blitz on WBRM** targeting Virginia Special Referendum Code's mandatory **45% county voter turnout quorum**! On **Thursday, April 29 at 10:45 PM** (Beat 304), Tessa Whitmore and retiring Clerk Walter Hollis posted the certified **May 4 Special Referendum Ballot (`trg_may4_bramwell_centennial_ballot_reckoning`, NEW Act III Trigger #2)** as Russell Dalton and Calvin Briggs walk Maple Street door-to-door, Isabel pulls WBRM's FCC ad-buy sheets, and **all 8 Chamber One/Two harbors** converge on Bramwell Crossing for Tuesday, May 4!
  4. **Every Permanent Real Cost 100% Intact & 50/50 Intimacy Balance:** 396 public acres (Dalton's leafing creek-buffer willows & Winesap blossoms), $700,000 endowments, Henrik's scarred left shoulder, Vivienne's self-funded Alderbrook limestone window sills & heart-pine rafters (zero Halvorsen mortar), Galloway's rural Blue Ridge exile ($14 quiet radiator), Celeste Bain spotless entering month three of her 12-month Bahamian Bar probation, Isabel's fiercely unbought 5-paper bureau (Creek Tavern unpardoned), Beatrice's honest 10-year 100p Medway Glazing repayment & zero Halvorsen charity, and Vault One bolted untouched in Virginia! Intimacy balanced 50/50 cleanly: Beat 292 crisp HBO fade-to-black (228 clean turns in Kent rain) + Beat 300 non-graphic soft-erotic adult sensual prose back home in Virginia spring rain (236 clean turns).
- **Active Trigger Ledger Entering THE GRAND SERIES FINALE / Chunk 22 (7 Active | 0 Suppressed | 4 Newly Retired in Chunk 21):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- **240 consecutive zero-compulsion beats**, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- Vault One bolted in Virginia, 396 public acres, $700K endowments)
  4. `trg_bramwell_centennial_vault_one_succession` (Season 5 Hook #2 -- **5 days to Tuesday, May 4, 2027** Article Twelve Constitutional Succession deadline!)
  5. `trg_bramwell_council_vault_one_plebiscite` (Season 5 Act I Trigger #1 -- **5 days to Tuesday, May 4, 2027** public ballot!)
  6. `trg_bramwell_pillar_three_sovereignty_amendment` (**NEW Season 5 Act III Trigger #1, Beat 301** -- Calvin Briggs & Tessa Whitmore's 7-0 ratified Seven-House Reciprocal Chancery Show-Cause Parity Rider going before Bramwell voters on May 4!)
  7. `trg_may4_bramwell_centennial_ballot_reckoning` (**NEW Season 5 Act III Trigger #2, Beat 304** -- Certified May 4 Special Referendum Ballot requiring uncoerced **45% county turnout quorum** + clean majority Yes vote against Blue Ridge Corridor Land Group's 'Stay Home May Fourth' radio boycott!)

---

"""


def _ensure_chunk_20_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 20 checkpoint (beat_count == 288), rebuilding Chunk 20 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 288:
        print("Restoring Chunk 20 checkpoint via build_chunk_20.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_20.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 288, (
        f"Expected reproducible Chunk 20 checkpoint with beat_count == 288, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-03-29T18:45:00Z", (
        f"Expected Chunk 20 ending clock 2027-03-29T18:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_20_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_21_part1()
        + _build_chunk_21_part2()
        + _build_chunk_21_part3()
        + _build_chunk_21_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 21 Season 5 Act III, got {len(beats)}"
    print(f"=== Building Chunk 21 Season 5 Act III (Beats 289-304) for {engine.title} ({len(beats)} beats) ===")

    chunk_21_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=289):
        serialized = json.dumps(beat_json, ensure_ascii=False)
        assert "—" not in player_move and "–" not in player_move, (
            f"Beat {idx} player_move contains banned em-dash or en-dash!"
        )
        assert "—" not in serialized and "–" not in serialized, (
            f"Beat {idx} JSON contains banned em-dash or en-dash!"
        )
        assert not re.search(r"\bPERMA\b", serialized, re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )
        assert not re.search(r"\bPERMA\b", player_move, re.IGNORECASE), (
            f"Beat {idx} player_move leaked banned framework acronym!"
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

        chunk_21_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 304, f"Expected 304 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify all 4 London/Kent April 1 clocks cleanly retired to expired
    retired_in_21 = [
        "trg_london_thames_solent_liquidation_1864_ledger",
        "trg_kent_glazier_april1_staging_undertaking",
        "trg_1864_kalends_april_langford_clause_four_audit",
        "trg_langford_season_one_reckoning_docket",
    ]
    for tid in retired_in_21:
        assert engine.triggers[tid].status == "expired", (
            f"Expected {tid} to be expired, got {engine.triggers[tid].status}"
        )

    # Verify Season 5 Act III active trigger ledger entering Chunk 22 (Series Finale): 7 Active, 0 Suppressed
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_bramwell_centennial_vault_one_succession",
        "trg_bramwell_council_vault_one_plebiscite",
        "trg_bramwell_pillar_three_sovereignty_amendment",
        "trg_may4_bramwell_centennial_ballot_reckoning",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"

    # Append Season 5 Act III chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_5_act_3_chunk_21",
        "beat_range": "289-304",
        "clock_range": "2027-03-30T08:30:00Z -> 2027-04-29T22:45:00Z",
        "summary": CHUNK_21_CHRONICLE,
    })

    # Persist world_state.json + beats.jsonl
    engine.save_checkpoint(OUT_DIR)

    # Export FULL_SCREENPLAY.fountain and verify zero em-dashes / en-dashes
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text or "–" in sp_text:
        sp_text = sp_text.replace("—", ", ").replace("–", "-")
        sp_path.write_text(sp_text, encoding="utf-8")
    sp_text = sp_path.read_text(encoding="utf-8")
    assert "—" not in sp_text, "FULL_SCREENPLAY.fountain contains em-dashes!"
    assert "–" not in sp_text, "FULL_SCREENPLAY.fountain contains en-dashes!"

    # Export benchmark QA preserving Chunk 6..21 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa
    from build_chunk_09 import build_custom_chunk_9_qa
    from build_chunk_10 import build_custom_chunk_10_qa
    from build_chunk_11 import build_custom_chunk_11_qa
    from build_chunk_12 import build_custom_chunk_12_qa
    from build_chunk_13 import build_custom_chunk_13_qa
    from build_chunk_14 import build_custom_chunk_14_qa
    from build_chunk_15 import build_custom_chunk_15_qa
    from build_chunk_16 import build_custom_chunk_16_qa
    from build_chunk_17 import build_custom_chunk_17_qa
    from build_chunk_18 import build_custom_chunk_18_qa
    from build_chunk_19 import build_custom_chunk_19_qa
    from build_chunk_20 import build_custom_chunk_20_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_all = (
        build_custom_chunk_6_qa(engine)
        + build_custom_chunk_7_qa(engine)
        + build_custom_chunk_8_qa(engine)
        + build_custom_chunk_9_qa(engine)
        + build_custom_chunk_10_qa(engine)
        + build_custom_chunk_11_qa(engine)
        + build_custom_chunk_12_qa(engine)
        + build_custom_chunk_13_qa(engine)
        + build_custom_chunk_14_qa(engine)
        + build_custom_chunk_15_qa(engine)
        + build_custom_chunk_16_qa(engine)
        + build_custom_chunk_17_qa(engine)
        + build_custom_chunk_18_qa(engine)
        + build_custom_chunk_19_qa(engine)
        + build_custom_chunk_20_qa(engine)
        + build_custom_chunk_21_qa(engine)
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 1140, f"Expected 1140+ benchmark QA items, got {total_qa_items}"

    # Export Season 5 GRAND SERIES FINALE Handoff Pack (Chunk 22, Beats 305-320)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=22,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_22_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_FINALE_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_21_visible_words = sum(b["visible_words"] for b in engine.beat_log[288:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 240,
        "chunk_21_visible_words": chunk_21_visible_words,
        "chunk_21_avg_visible_words": round(chunk_21_visible_words / 16.0, 1),
        "chunk_21_min_visible_words": min(m["clean_words"] for m in chunk_21_metrics),
        "chunk_21_max_visible_words": max(m["clean_words"] for m in chunk_21_metrics),
        "chunk_21_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_21_metrics),
        "chunk_21_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_21_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "retired_triggers_in_chunk_21": retired_in_21,
        "new_season_5_act_3_triggers": [
            "trg_bramwell_pillar_three_sovereignty_amendment",
            "trg_may4_bramwell_centennial_ballot_reckoning",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_21_chronicle_words": len(CHUNK_21_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_21_beat_metrics": chunk_21_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_21.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_22_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 21 SEASON 5 ACT III BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
