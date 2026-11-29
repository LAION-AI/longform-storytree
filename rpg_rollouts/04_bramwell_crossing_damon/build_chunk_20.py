"""Build Chunk 20 -- Season 5 (FINAL SEASON) Act II: The Origin Audit & The Two Continents (Beats 273-288)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 19 Season 5 Act I checkpoint
(`beat_count == 272` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 19 if needed), advances 16 sequential beats
(Beats 273-288) monotonically from Monday, Mar 15, 2027 (10:00 AM) inside
London's Royal Courts of Justice Chambers across Master Philip Harlowe's
March 24 glazier staging order, Colin Langford's devastating Kalends of April
Origin Audit of Season 1 (Beats 1-64), Gareth Pym's cleared March 24 payroll
cutoff in Kent, and their transatlantic return for Councilman Calvin Briggs's
Sunday, Mar 28 Interim Town Hall Plebiscite Check in Bramwell Crossing,
culminating on Monday, Mar 29, 2027 (6:45 PM) on Halvorsen Manor's west
portico exactly 72 hours ahead of April 1, 2027's Kalends of April reckoning.

Validates every beat with zero errors, zero warnings, 350-500 visible screenplay
words, and >=0.80 dialogue ratio, folds world/mind/narrative state
deterministically, extends the unbroken zero-compulsion honor streak from 208
to 224 consecutive beats across Seasons 2, 3, 4, and 5 Acts I-II, preserves
every permanent real cost intact (396 public acres with Russell Dalton's
budding creek-buffer saplings, $700,000 public endowments, Henrik's scarred
left shoulder, Vivienne's self-funded Alderbrook stonework advancing cleanly
past course six, Galloway's rural Blue Ridge exile with his $14 quiet radiator,
Celeste Bain's 12-month Bahamian Bar probation entering month three spotless,
Isabel's fiercely unbought Clerkenwell London five-paper & Fleet Street desk,
Beatrice Ashworth's honest 10-year Medway Glazing repayment & zero Halvorsen
charity, and Vault One bolted untouched in Virginia), plants 2 tightly plotted
Season 5 Act II conditional triggers (`trg_kent_glazier_april1_staging_undertaking`
and `trg_langford_season_one_reckoning_docket`), appends a Season 5 Act II
chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (288 cumulative beats)
  - beats.jsonl (288 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 288 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-20 cross-season QA items)
  - chunk_21_handoff.md (Season 5 Act III handoff for Beats 289-304)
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
            "Whitehall archivists, Beatrice Ashworth, Vivienne Hargrave, Colin Langford, and rotating coastal custodians maintain hereditary vervain discipline while Clara stands wholly unshielded and English/Virginia court, tradesman, and municipal mortals remain unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian maintains unbroken zero compulsion across every unshielded mortal in London, Kent, and Bramwell Crossing (Master Philip Harlowe, Clive Redfern, Bernard Troughton, Gareth Pym, Sir Edward Markham, Isabel Morales, Tessa Whitmore, Councilman Calvin Briggs, Russell Dalton, Walter Hollis, Sheriff Harlan, Mayor Odom) with Clara's 'Close the ledger' live.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One stays bolted untouched in Bramwell Crossing beside 312 municipal waterworks acres, 84 north-orchard public river-trail acres, and $700,000 in public endowments.",
        ),
        "trg_london_thames_solent_liquidation_1864_ledger": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch", "npc_isabel"],
            "firing",
            "Countdown to April 1, 2027 Royal Courts Consolidated Liquidation Contest: Page One Crown Fiduciary Bailment shields the 1864 Master Ledger while Clive Redfern presses his 38% domestic British creditors' priority claim over Kent's £180,000 Medway escrow.",
        ),
        "trg_bramwell_centennial_vault_one_succession": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_clerk_hollis", "npc_vivienne_hargrave", "npc_margaret_fenwick", "npc_eleanor_marsh"],
            "firing",
            "90-day Article Twelve constitutional succession clock expiring May 4, 2027 triggered by Clerk Walter Hollis's 30-year retirement filing: ratifying the post-bloodline Tri-Pillar Civic Succession Constitution with Tessa Whitmore's Chancery Supermajority Lock.",
        ),
        "trg_bramwell_council_vault_one_plebiscite": (
            ["pc_damian", "npc_clara", "npc_clerk_hollis", "npc_tessa_whitmore", "npc_calvin_briggs", "npc_mayor_odom", "npc_russell_dalton"],
            "firing",
            "Councilman Calvin Briggs's 45-day Bramwell Town Council Article Twelve Public Plebiscite & Charter Freeze requiring plain-daylight voter disclosure of London's unsealed 1864 Master Ledger and March 28 interim Town Hall review ahead of the May 4 ballot.",
        ),
        "trg_1864_kalends_april_langford_clause_four_audit": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch"],
            "firing",
            "Colin Langford's 18-day Kalends of April (April 1, 2027) Origin Audit under Page Two examining whether Clause Four endures through self-sustaining mortal civic governance without bloodline monopoly, Season 1 coercion relapses, or private bailout charity.",
        ),
        "trg_kent_glazier_april1_staging_undertaking": (
            ["npc_beatrice_ashworth", "npc_gareth_pym", "npc_clive_redfern", "npc_bernard_troughton", "npc_alistair_finch"],
            "firing",
            "Master Philip Harlowe's March 15 High Court Interim Staging Undertaking releasing UK National Heritage Stage One draw past Gareth Pym's March 24 payroll cutoff while holding Kent's £180,000 Medway escrow and Phase Two glazing release strictly for April 1 domestic-creditor priority adjudication.",
        ),
        "trg_langford_season_one_reckoning_docket": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_isabel", "npc_clerk_hollis", "npc_calvin_briggs"],
            "firing",
            "Colin Langford's March 24 Mid-Audit Stipulation auditing Season 1's actual compulsions (Beats 1-64) and requiring open uncoerced daylight proof at Bramwell's March 28 Town Hall plus clean April 1 Kent resolution before closing Francis Langford's 163-year probation.",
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


SEVEN_START = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_london_thames_solent_liquidation_1864_ledger",
    "trg_bramwell_centennial_vault_one_succession",
    "trg_bramwell_council_vault_one_plebiscite",
    "trg_1864_kalends_april_langford_clause_four_audit",
]

EIGHT_POST_275 = SEVEN_START + [
    "trg_kent_glazier_april1_staging_undertaking",
]

NINE_POST_282 = EIGHT_POST_275 + [
    "trg_langford_season_one_reckoning_docket",
]


def _build_chunk_20_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 273-276 (Crown Bailment in Court Fourteen, The Burned Merchant From Medway, The March Twenty-Fourth Staging Order, The First Sixty-Four Turns)."""

    # =========================================================================
    # BEAT 273: Crown Bailment in Court Fourteen (Monday, Mar 15, 2027 | 10:00 AM)
    # =========================================================================
    move_273 = (
        "Seventeen hours and twenty minutes after Sunday's stand-off on the Strand steps, I sit "
        "motionless in the oak gallery of London's Royal Courts of Justice Chambers Court Fourteen "
        "beside Henrik, Vivienne Hargrave, and unshielded Clara with both hands open on my knees "
        "and zero compulsion across two hundred and nine consecutive beats. Keeping my gaze cleanly "
        "clear of wholly unshielded Insolvency Master Philip Harlowe, Barrister Clive Redfern, and "
        "a weathered British tradesman seated behind Redfern's silk gown, I listen steadily as Sir "
        "Edward Markham calls Colin Langford to swear on Page One of the unsealed eighteen "
        "sixty-four Master Ledger."
    )
    beat_273: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 273,
            "scene_title": "Crown Bailment in Court Fourteen",
            "location_id": "loc_rcj_chancery_court_14",
            "in_world_timestamp": "2027-03-15T10:00:00Z",
            "in_world_day_label": "Monday, Mar 15, 2027 -- 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 20 minutes",
            "calendar_check": "Advances monotonically +17h 20m from 2027-03-14T16:40:00Z to 2027-03-15T10:00:00Z (Monday morning; 9 days to Gareth Pym's March 24 payroll cutoff, 17 days to April 1).",
            "why_cut_here": "Pays off Sunday's cliffhanger immediately in Chancery Court 14: Colin Langford's sworn bailment testimony wrecks Redfern's 1864 ledger claim, yet Redfern cleanly pivots to genuine domestic British creditors led by retired Medway timber supplier Bernard Troughton, forcing a midday judicial recess.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sir Edward Markham and Beatrice Ashworth want Master Philip Harlowe to dismiss Clive Redfern's liquidation freeze before March 24; Redfern wants to preserve his 38% domestic British creditors' priority over Kent's £180,000 Medway escrow.",
                    "what_if_they_fail": "Gareth Pym's six Kent glaziers lose their March 24 payroll slot and move to Canterbury, leaving Beatrice's 1840s roof open to April rain.",
                    "why_now": "Monday 10:00 AM Chambers is the sole interim window before Gareth Pym's March 24 payroll cutoff.",
                },
                "value_charge_flip": "ledger_exposure: threatened -> shielded_but_escrow_still_contested",
                "active_opposition_and_clock": "Clive Redfern's 38% domestic British creditors (including retired Kent supplier Bernard Troughton); 9 days to March 24, 17 days to April 1.",
                "someone_behaves_badly": "Clive Redfern slices sharply across Sir Edward Markham's nineteenth-century flourish, pointing straight at retired timber supplier Bernard Troughton so nobody in Chambers can dismiss his syndicate as offshore ghosts.",
            },
            "core_problem": "IS: Page One proves the 1864 Master Ledger belongs strictly to Crown Fiduciary Bailment, yet Clive Redfern's pruned 38% domestic British creditors represent genuinely burned English tradesmen with real claims inside Thames & Solent's liquidation. SHOULD: Separate nineteenth-century bailment from modern commercial escrow without crushing honest British creditors or freezing Kent's roof.",
            "pressure_and_dilemma": "Celebrating Harbison's downfall does not put £110,000 back into Bernard Troughton's retirement fund, yet freezing Beatrice's roof draw destroys six Kent glaziers' spring wages.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_master_harlowe": {
                    "knows": [
                        "Page One of the unsealed 1864 Master Ledger is authenticated by Whitehall and Julian Brooks as a Crown Fiduciary Bailment exempt from partnership seizure",
                        "Clive Redfern severed 62% Bayshore offshore nominees Sunday morning and now represents 38% domestic British creditors including Bernard Troughton",
                    ],
                    "falsely_believes": [
                        "That the 1864 Master Ledger is solely a historical maritime and botanical bailment trust",
                    ],
                    "hides": [
                        "Deep impatience with Mayfair liquidation tactics mixed with genuine judicial duty to protect small domestic pensioners",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain lore",
                    ],
                },
                "npc_clive_redfern": {
                    "knows": [
                        "Colin Langford's sworn bailment testimony defeats his claim over the 1864 Master Ledger and American harbors",
                        "Kent's 2021 £180,000 Medway Glazing note remains a modern commercial receivable whose liquidation priority still binds Master Harlowe",
                    ],
                    "falsely_believes": [
                        "That Virginia allies may still bend behind closed doors if March 24 pinches hard enough",
                    ],
                    "hides": [
                        "Quiet professional respect for Sir Edward Markham's swift bailment ambush",
                    ],
                    "must_not_know": [
                        "Vampire biology, vervain shields, or Colin Langford's Clause Four Origin Audit",
                    ],
                },
            },
            "cause_and_effect": "Because Isabel exposed 62% Bayshore nominees Sunday and Colin Langford agreed to swear to Page One -> Redfern pivots cleanly to honest domestic British creditor Bernard Troughton -> Master Harlowe strips the 1864 ledger off Redfern's docket while recessing until 2:15 PM over Kent's £180,000 Medway escrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive_redfern",
                    "obvious_cliche_reaction": "Bluster angrily like a cartoon villain after losing the 1864 ledger claim.",
                    "original_chosen_reaction": "Concede Page One cleanly in two crisp sentences, then pivot straight onto modern 2021 commercial debt and introduce genuinely burned Medway timber supplier Bernard Troughton.",
                    "new_light_reframe": "Elevates the courtroom clash from good-vs-evil into a true tragic collision of honest English tradesmen against honest Kent heritage.",
                    "voice_fingerprint_check": "Dry Mayfair Chancery silk: economical, respectful to the bench, devastatingly practical.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Deliver a warm speech endorsing Halvorsen Manor alongside his bailment testimony.",
                    "original_chosen_reaction": "Testify with razor Victorian detachment strictly on Francis Langford's 1864 Crown Fiduciary Bailment, making clear he protects nineteenth-century law rather than Virginia landlords.",
                    "new_light_reframe": "Keeps Colin Langford completely formidable and independent ahead of his own Origin Audit.",
                    "voice_fingerprint_check": "Austere Medway barrister cadence, exact historical precision, zero warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "209 consecutive zero-compulsion turns steady; old impatience muted by watching honest British law collide with real human loss.",
                    "whole_life_pressure": "Tracking both March 24's Kent glazier cutoff and Langford's looming audit without crossing a single mortal eye.",
                    "sensory_perceptions": {
                        "sight": "Oak Chancery paneling, Colin Langford's gray hair in the witness box, Bernard Troughton's calloused hands gripping a worn tweed cap behind Redfern.",
                        "hearing": "Fountain pens scratching court blotters, distant Strand bus rumble behind tall frosted glass.",
                        "touch_and_kinesthetics": "Cool polished oak beneath open palms, wool coat resting still.",
                        "smell": "Beeswax floor polish, damp wool, faint crushed garden vervain drifting from Colin Langford's cuff.",
                        "taste": "Bitter morning black tea.",
                    },
                    "triggered_memories": ["Standing motionless behind Bramwell's oak rail during Season 2 and Season 4 hearings while honest strangers carried the weight of real law."],
                    "emotions": {"surface_emotion": "composed_stillness", "hidden_underlying_emotion": "sharp_respect_for_troughton_dilemma"},
                    "needs": ["Keep zero compulsion spotless", "Protect Beatrice's roof without crushing an honest Kent supplier"],
                    "intentions": "Listen completely still and let Markham, Langford, and Beatrice face Master Harlowe in plain daylight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_master_harlowe",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years on Chancery insolvency benches make him instinctively skeptical of offshore shells yet fiercely protective of burned small tradesmen.",
                    "whole_life_pressure": "Three afternoon corporate wind-ups stacked behind this docket and a stiff right wrist from writing bench minutes.",
                    "sensory_perceptions": {
                        "sight": "Authenticated 1864 vellum under cotton gloves beside a thick modern liquidation ledger.",
                        "hearing": "Sir Edward Markham's crisp baritone alternating with Redfern's silk poise.",
                        "touch_and_kinesthetics": "Heavy fountain pen poised over cream court foolscap.",
                        "smell": "Old calfskin statutes and damp London morning.",
                        "taste": "Dry mint lozenge.",
                    },
                    "triggered_memories": ["Liquidating a Kent shipyard supplier in 2019 where small tradesmen waited six years for thirty pence on the pound."],
                    "emotions": {"surface_emotion": "dry_judicial_precision", "hidden_underlying_emotion": "quiet_distaste_for_harbison_mess"},
                    "needs": ["Clear the 1864 bailment question cleanly", "Verify UK Heritage staging terms before 2:15 PM"],
                    "intentions": "Separate nineteenth-century bailment from Kent's £180,000 Medway escrow and recess to inspect Gareth Pym's schedule.",
                    "internal_monologue": "Langford's bailment proof kills the ledger claim dead, and Redfern knows it. Yet that retired timber merchant behind Redfern's shoulder is not an offshore shell; I will inspect every pound of that staging draw before lifting a freeze.",
                },
                {
                    "character_id": "npc_clive_redfern",
                    "entity_type": "human",
                    "unconscious_effects": "Stung by Sunday's Fleet Street expose of his severed Bayshore nominees, determined to rebuild spotless Chancery authority.",
                    "whole_life_pressure": "Three domestic pension trustees phoning his clerk every hour since Sunday's newspaper dropped.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's pen flying on the press bench, Colin Langford stepping down with immaculate calm.",
                        "hearing": "Master Harlowe's pen tapping foolscap twice.",
                        "touch_and_kinesthetics": "Crisp linen bands tight at his collar.",
                        "smell": "Damp courtroom wool and fresh print ink.",
                        "taste": "Cold black coffee.",
                    },
                    "triggered_memories": ["His first pupillage master warning him never to defend a dead point when a live one sits two pages deeper."],
                    "emotions": {"surface_emotion": "urbane_command", "hidden_underlying_emotion": "fierce_professional_focus"},
                    "needs": ["Concede the 1864 ledger gracefully", "Anchor the £180,000 Medway escrow to Bernard Troughton's honest domestic loss"],
                    "intentions": "Force Master Harlowe to hold Kent's escrow past March 24 on genuine British creditor priority.",
                    "internal_monologue": "Drop the 1864 ledger without losing a single syllable of dignity. The moment I put Bernard Troughton's ruined retirement fund beside that 2021 Medway note, nobody in this room can call my clients Mayfair vultures.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Deep hereditary fidelity to Francis Langford's 1864 law paired with iron skepticism toward immortal houses.",
                    "whole_life_pressure": "Late afternoon train back to Medway valley and a stacked crate of Virginia 2026 court transcripts waiting on his study table.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen keeping his eyes strictly off every unshielded mortal in court.",
                        "hearing": "His own crisp voice echoing across Chancery oak.",
                        "touch_and_kinesthetics": "Cool brass witness rail beneath gloved fingertips.",
                        "smell": "Fresh crushed vervain oil tucked inside his breast pocket.",
                        "taste": "Bitter herbal tea from breakfast.",
                    },
                    "triggered_memories": ["Reading Francis Langford's 1864 diary warning that vampires love clean courtrooms right up until a real emergency hits."],
                    "emotions": {"surface_emotion": "austere_detachment", "hidden_underlying_emotion": "watchful_historical_scrutiny"},
                    "needs": ["Kill Redfern's claim over the 1864 Master Ledger cleanly", "Keep his own Origin Audit completely separate from Markham's brief"],
                    "intentions": "Deliver airtight Crown Fiduciary Bailment testimony and reserve full audit scrutiny for Wednesday.",
                    "internal_monologue": "There goes Redfern's nineteenth-century piracy, buried cleanly on Page One. Now let us see how Halvorsen Manor handles a genuinely wronged Kent tradesman in the hallway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gareth_pym",
                    "entity_type": "human",
                    "unconscious_effects": "Practical tradesman anxiety over six men's April mortgages.",
                    "whole_life_pressure": "Canterbury cathedral clerk phoned again at nine asking for a yes-or-no by March 24.",
                    "sensory_perceptions": {"sight": "Blue rain tarps over stacked oak trusses in Kent.", "hearing": "Drizzle on corrugated tin.", "touch_and_kinesthetics": "Cold chalk line.", "smell": "Damp oak and linseed putty.", "taste": "Strong builder's tea."},
                    "triggered_memories": ["His father refusing to leave a Victorian glasshouse half-glazed in 1994."],
                    "emotions": {"surface_emotion": "patient_grit", "hidden_underlying_emotion": "tight_payroll_worry"},
                    "needs": ["Lawful Stage One staging clearance before March 24"],
                    "intentions": "Keep his crew's oak trusses dry and wait for Beatrice's afternoon call from London.",
                    "internal_monologue": "Nine days left. Give me a signed court order on honest Kent paper and Canterbury can wait.",
                    "offscreen_activity": "Checks the damp-proof tarps over Ashworth Herbarium's oak roof trusses in Kent while keeping his six glaziers' March 24 calendar slot open.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ROYAL COURTS OF JUSTICE, CHANCERY COURT 14 - MORNING\n\n"
                "Oak paneling frames tall frosted windows. Unshielded MASTER PHILIP HARLOWE, sixty-four, listens as COLIN LANGFORD testifies beside SIR EDWARD MARKHAM, JULIAN BROOKS, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and motionless Damian opposite CLIVE REDFERN and weathered Kent supplier BERNARD TROUGHTON, fifty-nine, while ISABEL writes fast at the press rail.\n\n"
                "COLIN LANGFORD\n"
                "Francis Langford deposited the eighteen sixty-four Master Ledger strictly under Crown Fiduciary Bailment, Master Harlowe. Thames and Solent held a locked brass cabinet, never a penny of beneficial title. Neither the ledger nor seven American coastal charters constitute bankrupt corporate equity. "
                + sc("M", "person_or_agent", "npc_master_harlowe", 50, {"location": "rcj_chancery_court_14", "age": 64, "role": "high_court_chancery_insolvency_master", "vervain_protected": False, "emotional": "crisp_judicial_attention"}, "Master Philip Harlowe takes Colin Langford's sworn bailment testimony on Page One")
                + "\n\n"
                "SIR EDWARD MARKHAM\n"
                "Confirmed to four decimals by Chief Chemist Brooks and Whitehall's seal, Master. We move to strike Threadneedle and Bishopsgate's entire nineteen-century ledger claim with prejudice right now.\n\n"
                "CLIVE REDFERN rises smoothly without blinking, bowing one precise inch toward the bench.\n\n"
                "CLIVE REDFERN\n"
                "Save your Victorian flourish, Sir Edward; after inspecting Mr. Langford's bailment proof, my chambers concede the eighteen sixty-four Master Ledger cleanly. Keep your antique book. Now address the living man seated behind my gown. "
                + sc("M", "person_or_agent", "npc_clive_redfern", 50, {"location": "rcj_chancery_court_14", "emotional": "urbane_strategic_pivot"}, "Clive Redfern concedes the 1864 ledger cleanly and pivots straight onto genuine domestic British creditors")
                + "\n\n"
                "Redfern gestures politely toward BERNARD TROUGHTON, whose calloused fingers grip a worn wool cap.\n\n"
                "CLIVE REDFERN\n"
                "Mr. Bernard Troughton ran a family timber mill in Medway for thirty-eight years, sold seasoned oak to Medway Heritage Glazing in twenty-twenty-one, and lost one hundred ten thousand pounds of his retirement fund when Thames and Solent collapsed. He is not an offshore nominee. My remaining thirty-eight percent domestic British creditors hold clean statutory priority over Kent's one-hundred-eighty-thousand-pound Medway escrow, and we oppose releasing a single staging pound until April first!\n\n"
                "BEATRICE ASHWORTH\n"
                "Master Harlowe, Ashworth Herbarium paid every single quarter current! Freezing UK National Heritage's separate roof draw past March twenty-fourth costs six Kent glaziers their spring wages without paying Mr. Troughton one penny sooner!\n\n"
                "MASTER HARLOWE\n"
                "Both points carry real weight, Dr. Ashworth, Mr. Redfern. I strike all liquidation claims over the eighteen sixty-four Master Ledger immediately. Regarding Kent's escrow and Mr. Gareth Pym's March twenty-fourth payroll cutoff, I recess until two-fifteen sharp to inspect UK National Heritage's zero-charity staging accounts line by line. Adjourned! "
                + sc("N", "rule_or_effect", "trg_london_thames_solent_liquidation_1864_ledger", 50, {"intensity_level": "1864_master_ledger_cleared_medway_escrow_contested"}, "Master Harlowe strikes Redfern's 1864 Master Ledger claim under Page One Crown Fiduciary Bailment while holding Kent's £180,000 Medway escrow for 2:15 PM review", trigger_id="trg_london_thames_solent_liquidation_1864_ledger")
                + "\n\n"
                "CLARA\n"
                "Page One held, and Redfern just turned this into an honest Kent merchant's pension versus six glaziers' wages. Come outside; Mr. Troughton is walking straight toward the press alcove."
            )
        },
        "player_handoff": {
            "active_dilemma": "Colin Langford's sworn bailment testimony killed Clive Redfern's 1864 Master Ledger claim cleanly, yet Redfern pivoted straight onto retired Medway timber merchant Bernard Troughton's genuine £110,000 loss ahead of Master Harlowe's 2:15 PM staging ruling.",
            "prompt": "Step out into the Royal Courts stone corridor beside unshielded Clara, Beatrice, Vivienne, Henrik, and Isabel at 12:20 PM as Bernard Troughton confronts Beatrice directly.",
        },
    }

    # =========================================================================
    # BEAT 274: The Burned Merchant From Medway (Monday, Mar 15, 2027 | 12:20 PM)
    # =========================================================================
    move_274 = (
        "Two hours and twenty minutes later during the midday Chambers recess at twelve-twenty inside "
        "the Gothic stone corridor outside Court Fourteen, I step quietly two paces clear beside "
        "Henrik and unshielded Clara with both hands empty and zero compulsion across two hundred "
        "and ten consecutive beats. Deliberately lowering my eyes off wholly unshielded retired "
        "Medway timber merchant Bernard Troughton as he marches straight past Isabel Morales's open "
        "press notebook to confront Beatrice Ashworth face to face, I stay completely silent while "
        "two proud Kent neighbors speak plain truth."
    )
    beat_274: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 274,
            "scene_title": "The Burned Merchant From Medway",
            "location_id": "loc_rcj_chancery_corridor",
            "in_world_timestamp": "2027-03-15T12:20:00Z",
            "in_world_day_label": "Monday, Mar 15, 2027 -- 12:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h 20m from 2027-03-15T10:00:00Z to 2027-03-15T12:20:00Z (Monday midday recess, 1h 55m before Master Harlowe reconvenes at 2:15 PM).",
            "why_cut_here": "Delivers raw, human working-class friction mirroring Russell Dalton in Virginia: Bernard Troughton is no villain, and Beatrice's blunt honesty opens a real legal crack between Troughton's honest repayment interest and Mayfair's liquidation fees.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bernard Troughton wants plain truth from Beatrice Ashworth on why freezing Giles Harbison's firm shouldn't wipe out his wife's pension; Beatrice wants Troughton to see that her 10-year civic repayment plan actually pays tradesmen more cleanly than Mayfair liquidation.",
                    "what_if_they_fail": "Troughton hardens behind Clive Redfern's April 1 freeze and tells Isabel on the record that Virginia allies are crushing Kent pensioners.",
                    "why_now": "Midday recess before Master Harlowe rules at 2:15 PM on UK National Heritage's Stage One draw.",
                },
                "value_charge_flip": "creditor_hostility: hardened -> cracked_open_by_plain_truth",
                "active_opposition_and_clock": "1h 55m to Master Harlowe's 2:15 PM staging ruling; Isabel Morales covering every word strictly on the record.",
                "someone_behaves_badly": "Bernard Troughton snaps bluntly at Henrik and Beatrice alike, refusing smooth manners from wealthy out-of-town spectators while his family's pension sits frozen, and Isabel refuses to lower her notebook for Beatrice's comfort.",
            },
            "core_problem": "IS: Bernard Troughton genuinely lost £110,000 when Thames & Solent collapsed after buying Medway Glazing's debt, and he sees Beatrice's Virginia friends as rich outsiders crowding his court. SHOULD: Honor Troughton's legitimate commercial grievance without offering disqualifying Halvorsen charity or sacrificing Gareth Pym's six glaziers.",
            "pressure_and_dilemma": "One penny of private Virginia buyout money voids Beatrice's £420,000 UK National Heritage grant instantly, yet dismissing Troughton's pension loss turns a clean court fight cruel.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_bernard_troughton": {
                    "knows": [
                        "He supplied seasoned Kent heart-oak to Medway Heritage Glazing in 2021 and held £110,000 in commercial paper swept into Thames & Solent's liquidation",
                        "Beatrice Ashworth paid every single quarter current before Giles Harbison bought the note",
                    ],
                    "falsely_believes": [
                        "That Henrik and Damian are wealthy American heritage donors trying to freeze liquidation payouts indefinitely",
                    ],
                    "hides": [
                        "Exhaustion from his wife's nursing-home bills and quiet suspicion that Mayfair lawyers take their own silk fees off the top before paying small suppliers",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain lore",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Troughton is a genuine retired Medway supplier representing the real 38% domestic creditor core left after she exposed Redfern's Bayshore nominees",
                        "Her five-paper and Fleet Street editors want the human cost of Thames & Solent's collapse reported straight, without sparing anyone",
                    ],
                    "falsely_believes": [
                        "That Clive Redfern's entire 38% domestic pool consists purely of retired tradesmen like Troughton (she has not yet uncovered the City debt broker targeting Troughton's claim)",
                    ],
                    "hides": [
                        "A quiet respect for Beatrice refusing to talk down to an angry neighbor",
                    ],
                    "must_not_know": [
                        "Colin Langford's private supernatural audit motives",
                    ],
                },
            },
            "cause_and_effect": "Because Redfern placed Bernard Troughton's ruined pension directly on the court record -> Troughton confronts Beatrice and Henrik in the corridor -> Beatrice proves her honest 10-year civic repayment stream protects tradesmen better than liquidation fees, catching both Troughton's and Isabel's sharp attention.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bernard_troughton",
                    "obvious_cliche_reaction": "Instantly forgive Beatrice and switch sides after one speech.",
                    "original_chosen_reaction": "Keep his guard high, snap at Henrik for speaking out of turn, yet listen sharply when Beatrice mentions Mayfair liquidation fees versus direct Kent civic-receiver repayment.",
                    "new_light_reframe": "Establishes Troughton as an authentic English counterpart to Virginia's Russell Dalton -- proud, skeptical, unbought.",
                    "voice_fingerprint_check": "Blunt Kent timber-mill vernacular: plain pounds and shillings, zero legal polish.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Apologize timidly or let Sir Edward Markham handle the confrontation.",
                    "original_chosen_reaction": "Meet Troughton eye to eye as a fellow Kent resident, cite his own 2021 timber lot by name, and expose how liquidation lawyers take 30% off the top while her civic receiver pays honest principal.",
                    "new_light_reframe": "Shows why Beatrice earned Vivienne's and Graham Pinckney's respect -- she owns her obligations without flinching.",
                    "voice_fingerprint_check": "Crisp Kent scholar-steward cadence, dry directness, exact craft memory.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "210 consecutive clean turns; instantly recognizes Russell Dalton's proud working-class backbone inside Bernard Troughton.",
                    "whole_life_pressure": "Keeping complete silence and lowered eyes beside unshielded Troughton while Colin Langford watches from the far arch.",
                    "sensory_perceptions": {
                        "sight": "Gothic vaulted ceiling, Troughton's weathered knuckles, Colin Langford pausing calmly twenty feet away under a brass sconce.",
                        "hearing": "Echoing shoes on stone flags, Isabel's pen scratching crisp shorthand.",
                        "touch_and_kinesthetics": "Hands tucked calm inside wool pockets.",
                        "smell": "Wet limestone, old wood oil from Troughton's coat, bitter tea.",
                        "taste": "Dry London air.",
                    },
                    "triggered_memories": ["Standing silent beside Russell Dalton's refrigerator magnets in Beat 198 while a neighbor defended his own dignity."],
                    "emotions": {"surface_emotion": "quiet_respect", "hidden_underlying_emotion": "deep_admiration_for_beatrice_spine"},
                    "needs": ["Honor zero compulsion and zero Virginia interference", "Let Kent neighbors speak plain"],
                    "intentions": "Remain wholly silent and watchful while Beatrice answers Troughton honestly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bernard_troughton",
                    "entity_type": "human",
                    "unconscious_effects": "Grief and stubborn pride after watching thirty-eight years of mill sawdust vanish inside a Mayfair scandal.",
                    "whole_life_pressure": "Needs to catch the 4:10 PM Charing Cross train back to Maidstone before his wife's evening carer clocks off.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's mud-flecked tweed hems, Henrik's stiff left shoulder, Isabel's poised press pad.",
                        "hearing": "Beatrice naming his 2021 Maidstone timber yard accurately.",
                        "touch_and_kinesthetics": "Twisting his wool cap brim between stiff thumbs.",
                        "smell": "Floor wax and wet London wool.",
                        "taste": "Sour station coffee.",
                    },
                    "triggered_memories": ["Loading twelve beams of air-dried English oak onto Gareth Pym's cousin's flatbed in winter 2021."],
                    "emotions": {"surface_emotion": "blunt_anger", "hidden_underlying_emotion": "weary_fear_for_his_wife_bills"},
                    "needs": ["Honest repayment of his £110,000 commercial principal", "Zero condescending speeches from rich bystanders"],
                    "intentions": "Demand straight answers from Beatrice and leave before Clive Redfern pulls him back inside.",
                    "internal_monologue": "She actually remembered my Maidstone yard and the exact winter oak beams. And if Mayfair liquidators chew thirty pence off every pound before I see a shilling, maybe I ought to read that Kent civic-receiver sheet myself.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Kent pride; refuses to let Giles Harbison pit two honest Medway neighbors against each other.",
                    "whole_life_pressure": "Gareth Pym waiting on her phone call at 3:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Troughton's honest, tired eyes, Clive Redfern watching quietly from the robing-room arch.",
                        "hearing": "Troughton snapping at Henrik before turning squarely on her.",
                        "touch_and_kinesthetics": "Standing upright with hands clasped calmly over her ledger folder.",
                        "smell": "Wet tweed and stone corridor dust.",
                        "taste": "Cold water from the court fountain.",
                    },
                    "triggered_memories": ["Walking her father's damp glasshouse aisles in 1998 making sure every local joiner got paid on Friday."],
                    "emotions": {"surface_emotion": "unflinching_candor", "hidden_underlying_emotion": "genuine_anger_at_harbison_wreckage"},
                    "needs": ["Show Troughton that Ashworth Herbarium honors its debts", "Keep zero Virginia charity near her roof"],
                    "intentions": "Tell Troughton plainly that Kent's civic receiver pays honest principal without Mayfair haircut fees.",
                    "internal_monologue": "Bernard Troughton cut the very beams holding my north gable upright. He deserves every honest pound he is owed, and he deserves to know Clive Redfern's liquidation pool is not the only road home.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp civil-service focus on keeping Bramwell's public plebiscite record airtight.",
                    "whole_life_pressure": "Printing and binding fifty plain-English packets of Pages One and Two before morning counter traffic.",
                    "sensory_perceptions": {"sight": "Warm stacks of fresh copies on Bramwell's marble clerk counter.", "hearing": "Laser copier humming steady.", "touch_and_kinesthetics": "Paper crisp between thumbs.", "smell": "Warm toner and cedar vault air.", "taste": "Hot black coffee."},
                    "triggered_memories": ["Walter Hollis teaching her never to staple a public packet crooked."],
                    "emotions": {"surface_emotion": "brisk_efficiency", "hidden_underlying_emotion": "quiet_pride"},
                    "needs": ["Deliver spotless plain-English London disclosure to Bramwell voters before Councilman Briggs inspects"],
                    "intentions": "Place all fifty plain-English copies on Main Street counter ahead of Briggs's afternoon walk-in.",
                    "internal_monologue": "Calvin Briggs asked for plain daylight on London's 1864 pages. He gets fifty numbered copies before breakfast.",
                    "offscreen_activity": "Places fifty bound plain-English copies of Whitehall's certified Pages One and Two onto Bramwell Crossing's public clerk counter beside untouched Vault One.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. ROYAL COURTS OF JUSTICE CORRIDOR - MIDDAY\n\n"
                "Gothic arches echo with midday footsteps. BERNARD TROUGHTON halts squarely before BEATRICE ASHWORTH, HENRIK, unshielded CLARA, VIVIENNE HARGRAVE, and silent, empty-handed Damian while ISABEL keeps her press notebook open and COLIN LANGFORD observes quietly twenty feet down the hall.\n\n"
                "BERNARD TROUGHTON\n"
                "Save your polite courtroom nods, Dr. Ashworth. Easy for your rich American friends here to cheer freezing Giles Harbison's bank accounts while my wife's nursing-home pension sits locked inside that exact same escrow! Thirty-eight years running Maidstone oak, and now I sit in London begging barristers for my own invoice! "
                + sc("M", "person_or_agent", "npc_bernard_troughton", 50, {"location": "rcj_chancery_corridor", "age": 59, "role": "retired_medway_timber_supplier_domestic_creditor", "vervain_protected": False, "emotional": "blunt_aggrieved_pride"}, "Retired Kent timber merchant Bernard Troughton confronts Beatrice and Henrik directly over his frozen £110,000 pension loss")
                + "\n\n"
                "HENRIK\n"
                "Mr. Troughton, nobody from Virginia wants your pension frozen, and if there were a lawful way to ease...\n\n"
                "BERNARD TROUGHTON\n"
                "Hold your tongue, sir! I did not ask Virginia for sympathy or charity! I sold twelve beams of air-dried heart-oak to Gareth Pym's cousin in winter twenty-twenty-one, and I want plain English from the woman whose roof those beams held up!\n\n"
                "BEATRICE ASHWORTH steps calmly past Henrik, meeting Troughton eye to eye without flinching.\n\n"
                "BEATRICE ASHWORTH\n"
                "Fair hit, Mr. Troughton; your Maidstone oak held my north gable straight through five storms, and Henrik knows better than to touch his wallet anyway. Hear two plain facts. First, Ashworth Herbarium paid every shilling current until Giles Harbison stole our note out of liquidation. Second, ask Mr. Redfern what percentage Mayfair insolvency receivers skim off before a small Kent tradesman sees a penny! My ten-year Kent civic repayment order pays one hundred pence on the pound straight into court escrow, zero Mayfair haircut, provided my roof stays dry enough to keep our doors open!\n\n"
                "Troughton pauses two taut seconds, his rough thumb stopping dead on his cap brim.\n\n"
                "ISABEL\n"
                "On the record, Mr. Troughton: did Mr. Redfern's syndicate disclose its liquidation administration fee schedule to small domestic creditors before filing today's freeze? "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"knowledge_gained": "troughton_authentic_kent_tradesman_caught_between_escrow_and_liquidation_fees"}, "Isabel records Troughton's honest grievance strictly on the record without softening anyone's angle")
                + "\n\n"
                "BERNARD TROUGHTON\n"
                "Put my name in your paper if you like, miss, just spell Troughton right. And Dr. Ashworth, I still back my legal claim at two-fifteen, yet you have given me a pointed question to put to Clive Redfern over lunch. Good day."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bernard Troughton refused Virginia sympathy yet left visibly shaken by Beatrice's blunt math comparing Mayfair liquidation fees against her honest 10-year Kent civic repayment stream; Master Philip Harlowe reconvenes Court Fourteen at 2:15 PM.",
            "prompt": "Return to Chancery Court Fourteen at 2:15 PM beside Clara, Henrik, Vivienne, Beatrice, Sir Edward Markham, and Dr. Alistair Finch as Master Harlowe rules on Gareth Pym's March 24 staging draw.",
        },
    }

    # =========================================================================
    # BEAT 275: The March Twenty-Fourth Staging Order (Monday, Mar 15, 2027 | 2:15 PM)
    # =========================================================================
    move_275 = (
        "One hour and fifty-five minutes later at two-fifteen Monday afternoon back inside Chancery "
        "Court Fourteen, I take my seat motionless beside Henrik and unshielded Clara with both "
        "hands open on my knees and zero compulsion across two hundred and eleven consecutive "
        "beats. Keeping my eyes strictly clear of unshielded Master Philip Harlowe, Clive Redfern, "
        "and Bernard Troughton as Sir Edward Markham hands up UK National Heritage's zero-charity "
        "staging audit alongside Gareth Pym's March twenty-fourth payroll schedule, I wait calmly "
        "for English law to split Kent's roof from April first's reckoning."
    )
    beat_275: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 275,
            "scene_title": "The March Twenty-Fourth Staging Order",
            "location_id": "loc_rcj_chancery_court_14",
            "in_world_timestamp": "2027-03-15T14:15:00Z",
            "in_world_day_label": "Monday, Mar 15, 2027 -- 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from 2027-03-15T12:20:00Z to 2027-03-15T14:15:00Z (Monday afternoon Chambers ruling; 9 days to Gareth Pym's March 24 cutoff, 17 days to April 1).",
            "why_cut_here": "Plants Season 5 Act II Trigger #1 (`trg_kent_glazier_april1_staging_undertaking`): Master Harlowe releases strictly Stage One UK National Heritage funds to save Gareth Pym's March 24 payroll cutoff without a penny of Halvorsen charity, while locking Phase Two glazing and Kent's £180,000 Medway escrow strictly into April 1's domestic-creditor priority contest -- and Colin Langford hands Clara his Wednesday Origin Audit summons.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Ashworth and Sir Edward Markham need Master Harlowe to release UK National Heritage's Stage One draw before March 24; Clive Redfern insists on locking Phase Two and the £180,000 escrow until April 1 priority proof.",
                    "what_if_they_fail": "Either Pym walks to Canterbury on March 24 or Redfern's April 1 priority challenge freezes Beatrice's glazing mid-rafter.",
                    "why_now": "Master Harlowe's 2:15 PM ruling sets the binding court calendar between March 24 and April 1.",
                },
                "value_charge_flip": "kent_roof_build: blocked -> stage_one_cleared_phase_two_hostage_to_april_1",
                "active_opposition_and_clock": "Clive Redfern's April 1 domestic-creditor priority contest + Colin Langford's Wednesday 4:30 PM Origin Audit summons.",
                "someone_behaves_badly": "Colin Langford slides his Wednesday 4:30 PM Langford Hall summons onto Clara's folder before the courtroom ink even dries, dryly telling Damian to bring a fresh memory of October and November 2026.",
            },
            "core_problem": "IS: Master Harlowe's balanced Stage One ruling saves Gareth Pym's March 24 payroll cutoff strictly on lawful UK National Heritage terms, yet leaves Phase Two glazing and £180,000 Medway escrow hanging on April 1 while Colin Langford pivots immediately to auditing Halvorsen Manor's Season 1 past. SHOULD: Execute Stage One cleanly on Kent revenue and face Langford's Origin Audit without evasion.",
            "pressure_and_dilemma": "Saving Pym's March 24 crew buys nine precious days, yet winning Stage One raises the stakes of April 1: if Beatrice loses Phase Two escrow on April 1, her freshly framed oak rafters stand roofless in English spring rain.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_master_harlowe": {
                    "knows": [
                        "UK National Heritage's £420,000 roof match carries zero private Virginia funds and strictly funds Stage One timber/scaffolding framing",
                        "Gareth Pym's six Kent glaziers must lock their slot by March 24 or depart for Canterbury",
                        "Bernard Troughton and the 38% domestic British creditors hold legitimate unextinguished commercial claims over Kent's £180,000 Medway escrow",
                    ],
                    "falsely_believes": [
                        "That Colin Langford's further meeting with Clara and Damian is purely routine historic trust administration",
                    ],
                    "hides": [
                        "Quiet satisfaction at crafting an order that lets six Kent joiners work while forcing Redfern to prove every penny of domestic creditor priority",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or Clause Four lore",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "His sworn bailment testimony killed Redfern's 1864 Master Ledger claim cleanly",
                        "He already holds certified Virginia public transcripts covering Damian's Season 1 compulsions (Beats 1-64)",
                    ],
                    "falsely_believes": [
                        "That Damian Halvorsen expects the 211-beat streak to erase Season 1's November shortcuts",
                    ],
                    "hides": [
                        "The exact stack of Season 1 transcripts waiting inside Langford Hall's walnut study",
                    ],
                    "must_not_know": [
                        "Private bedroom conversations between Clara and Damian",
                    ],
                },
            },
            "cause_and_effect": "Because Markham proved UK National Heritage carries zero Virginia charity while Redfern anchored genuine domestic creditors -> Master Harlowe enters Interim Staging Undertaking 2027-CH-14 (`trg_kent_glazier_april1_staging_undertaking`) freeing Stage One past March 24 while locking Phase Two to April 1 -> Langford immediately summons Damian, Clara, Henrik, and Vivienne to Langford Hall Wednesday at 4:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_master_harlowe",
                    "obvious_cliche_reaction": "Give Beatrice a sweeping total victory and dismiss Redfern completely.",
                    "original_chosen_reaction": "Split the order with crisp Chancery realism: clear Stage One strictly on UK Heritage merit so six Kent tradesmen keep working past March 24, yet lock Phase Two glazing and the £180,000 Medway escrow for April 1 priority proof.",
                    "new_light_reframe": "Delivers a true 'yes, but at a steep cost' judicial hinge that keeps Redfern razor-sharp through Act III.",
                    "voice_fingerprint_check": "Exact Chancery statutory diction, zero emotional flourishes.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Wait politely for a letter before beginning his audit.",
                    "original_chosen_reaction": "Hand Clara a crisp handwritten appointment card right at the wooden rail naming Wednesday 4:30 PM and wryly reminding Damian to refresh his memory of October and November 2026.",
                    "new_light_reframe": "Snaps tension immediately from London insolvency straight onto Season 1's moral ledger.",
                    "voice_fingerprint_check": "Dry, surgical Victorian-English restraint.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "211 consecutive clean turns; instant alert stillness at Langford's dry mention of October and November 2026.",
                    "whole_life_pressure": "Weighing both Beatrice's Stage One relief and the sudden chill of Season 1's actual receipts resurfacing.",
                    "sensory_perceptions": {
                        "sight": "Master Harlowe's crimson bench stamp hitting foolscap, Langford's stiff cream appointment card sliding across oak.",
                        "hearing": "Beatrice exhaling quiet relief beside Vivienne, Redfern snapping his leather briefcase shut.",
                        "touch_and_kinesthetics": "Warmth of Clara's wool sleeve brushing his elbow.",
                        "smell": "Beeswax, wet coat wool, faint garden vervain from Langford's hand.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Standing outside County-Line Tavern six-tenths of a mile past Bramwell's granite boundary marker in Beat 50."],
                    "emotions": {"surface_emotion": "steady_composure", "hidden_underlying_emotion": "sober_readiness_for_season_one_reckoning"},
                    "needs": ["Honor every word of Langford's Origin Audit without dodging Season 1"],
                    "intentions": "Accept Wednesday 4:30 PM cleanly without a trace of defensiveness.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, fierce relief for Gareth Pym's six lads mixed with sharp vigilance over Phase Two.",
                    "whole_life_pressure": "Calling Pym's yard the instant she clears the Strand doors so he rejects Canterbury.",
                    "sensory_perceptions": {
                        "sight": "Harlowe's signed Stage One Undertaking stamped clean.",
                        "hearing": "Markham confirming wire release inside forty-eight hours.",
                        "touch_and_kinesthetics": "Gripping her stamped court order neatly.",
                        "smell": "Courtroom beeswax and cold rain outside.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Gareth Pym tapping blue rain tarps in Kent Saturday morning."],
                    "emotions": {"surface_emotion": "crisp_relief", "hidden_underlying_emotion": "taut_april_1_urgency"},
                    "needs": ["Lock Gareth Pym's six Kent glaziers past March 24", "Prove her 10-year civic repayment stream holds water before April 1"],
                    "intentions": "Phone Gareth Pym at 3:00 PM sharp and prepare full Kent revenue schedules for April 1.",
                    "internal_monologue": "Stage One clears Gareth's March 24 cutoff without one Virginia penny. Now we have seventeen days to prove Ashworth Herbarium's own ten-year revenue pays honest men cleanly.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded sovereign clarity; instantly grasps why Langford named October and November 2026.",
                    "whole_life_pressure": "Coordinating Tessa Whitmore's Bramwell Main Street disclosure alongside Wednesday's audit.",
                    "sensory_perceptions": {
                        "sight": "Langford's neat ink card reading 'Langford Hall, Wednesday 4:30 PM'.",
                        "hearing": "Redfern's crisp closing bow to Master Harlowe.",
                        "touch_and_kinesthetics": "Stiff cream card cool between her ungloved fingers.",
                        "smell": "Damp limestone and ink.",
                        "taste": "Clear air.",
                    },
                    "triggered_memories": ["Speaking 'Close the ledger' into Bramwell Town Hall's brass microphone in Beat 58."],
                    "emotions": {"surface_emotion": "poised_resolve", "hidden_underlying_emotion": "sharp_protectiveness_tempered_by_honesty"},
                    "needs": ["Stand beside Damian honestly without whitewashing Season 1"],
                    "intentions": "Meet Langford Wednesday afternoon with zero hidden pages.",
                    "internal_monologue": "He did not come all this way to applaud a clean winter. He wants to audit October and November 2026, and the only way through Francis Langford's door is straight truth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ROYAL COURTS OF JUSTICE, CHANCERY COURT 14 - AFTERNOON\n\n"
                "Rain streaks tall glass. Unshielded MASTER PHILIP HARLOWE lowers his fountain pen across UK National Heritage's zero-charity audit and Gareth Pym's payroll schedule before SIR EDWARD MARKHAM, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, Damian, CLIVE REDFERN, BERNARD TROUGHTON, and COLIN LANGFORD.\n\n"
                "MASTER HARLOWE\n"
                "Interim ruling on Chancery Undertaking Twenty-Twenty-Seven-C-H-Fourteen. First: Whitehall's certified accounts prove UK National Heritage's Stage One scaffolding draw carries zero private American funds and strictly preserves a listed eighteen-forties conservatory. I therefore release Stage One draw forthwith so master glazier Gareth Pym's six Kent tradesmen lock onto Ashworth Herbarium's oak rafters past March twenty-fourth. "
                + sc("N", "rule_or_effect", "trg_kent_glazier_april1_staging_undertaking", 100, {"name": "High Court Interim Staging Undertaking & April 1 Domestic Creditor Priority Clock (17 Days)", "activation_status": "active", "targets": ["npc_beatrice_ashworth", "npc_gareth_pym", "npc_clive_redfern", "npc_bernard_troughton", "npc_alistair_finch"], "cooldown_or_timer_hours": 408, "condition": "Entered March 15 by Master Philip Harlowe: releases strictly UK National Heritage's lawful Stage One roof-scaffolding draw so Gareth Pym's six Kent glaziers stay booked past March 24 (zero Halvorsen charity), while locking Beatrice Ashworth's £180,000 Medway escrow and Phase Two glazing release for final April 1 High Court adjudication of Clive Redfern's 38% domestic British creditors.", "exceptions": ["Cannot touch Bramwell's 396 permanent public acres, $700,000 endowments, Vault One, or the Crown-bailed 1864 Master Ledger", "Zero private Virginia funds permitted in Kent's roof financing"], "hard_invariants": ["Zero Halvorsen compulsion on any British court officer, creditor, glazier, or witness", "Beatrice Ashworth's honest 10-year Medway Glazing repayment from Kent revenue remains intact"], "intensity_driver": "season_5_act_2_trigger_1_march_24_stage_one_cleared_april_1_phase_two_locked"}, "Season 5 Act II Trigger #1 planted: Master Harlowe enters Interim Staging Undertaking 2027-CH-14 saving Gareth Pym's March 24 cutoff while holding Phase Two glazing for April 1", trigger_id="trg_kent_glazier_april1_staging_undertaking")
                + "\n\n"
                "MASTER HARLOWE\n"
                "Second, Mr. Redfern: your remaining thirty-eight percent domestic British creditors, including Mr. Troughton here, hold genuine priority standing over Kent's one-hundred-eighty-thousand-pound Medway escrow. Phase Two glazing release remains strictly frozen pending full priority accounting on Thursday, April first at ten AM sharp. Neither side may touch that escrow principal until this bench verifies every shilling owed to small English tradesmen. Adjourned!\n\n"
                "CLIVE REDFERN\n"
                "Grateful for a fair split, Master. Enjoy framing bare rafters next week, Dr. Ashworth; without Phase Two glass on April first, spring rain still finds your frames, and my domestic creditors will examine every pound of your ten-year revenue projection. Good afternoon, Sir Edward.\n\n"
                "BEATRICE ASHWORTH\n"
                "Gareth Pym keeps his six lads off Canterbury on honest UK Heritage money, Mr. Redfern, and we will bring you Kent's full ten-year civic revenue schedule on April first alongside Mr. Troughton's own questions about Mayfair fees. Excuse me; I have a glazier to ring before three! "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 50, {"emotional": "fierce_pragmatic_relief", "knowledge_gained": "stage_one_draw_released_past_march_24_phase_two_locked_to_april_1"}, "Beatrice secures Stage One staging clearance for Gareth Pym's March 24 cutoff without a penny of Halvorsen charity")
                + "\n\n"
                "SIR EDWARD MARKHAM\n"
                "Clean judicial footing, Beatrice; Treasury wire clears within forty-eight hours, and our Chambers clerk is already logging your quarterly Medway receipts cleanly. Now mind April first.\n\n"
                "Beside the oak gallery rail, COLIN LANGFORD slides a crisp cream card squarely onto unshielded Clara's folder, his cool gray gaze resting evenly on Damian.\n\n"
                "COLIN LANGFORD\n"
                "My bailment duty to this court is finished, Sir Edward. Wednesday afternoon at four-thirty sharp inside Langford Hall, Miss Reid, Dr. Hargrave, gentlemen. Phase One of our Kalends of April Origin Audit begins then, Mr. Halvorsen. Do refresh your memory of October and November twenty-twenty-six before you cross my threshold; recent winter manners never erase an autumn docket."
            )
        },
        "player_handoff": {
            "active_dilemma": "Master Harlowe's Interim Staging Undertaking (`trg_kent_glazier_april1_staging_undertaking`) saved Gareth Pym's March 24 payroll cutoff cleanly without Halvorsen charity while locking Phase Two glazing to April 1, and Colin Langford just summoned Damian, Clara, Henrik, and Vivienne to Langford Hall Wednesday at 4:30 PM specifically citing October and November 2026.",
            "prompt": "Step into Langford Hall's coal-warmed walnut study at 4:30 PM Wednesday beside unshielded Clara, Henrik, Vivienne, and Dr. Alistair Finch as Colin Langford opens Phase One of his Kalends of April Origin Audit.",
        },
    }

    # =========================================================================
    # BEAT 276: The First Sixty-Four Turns (Wednesday, Mar 17, 2027 | 4:30 PM)
    # =========================================================================
    move_276 = (
        "Fifty hours and fifteen minutes later at four-thirty misty Wednesday afternoon inside "
        "Langford Hall's coal-warmed walnut study six miles down Kent's Medway valley, I take my "
        "chair quietly beside unshielded Clara, Henrik, Vivienne Hargrave, and Dr. Alistair Finch "
        "with both hands open and zero compulsion across two hundred and twelve consecutive beats. "
        "Catching the sharp scent of crushed garden vervain steeped across the hearth air as Colin "
        "Langford unties a ribboned stack of certified October and November twenty-twenty-six "
        "Virginia court transcripts, I meet his probing Victorian gaze cleanly without a single "
        "rehearsed excuse."
    )
    beat_276: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 276,
            "scene_title": "The First Sixty-Four Turns",
            "location_id": "loc_langford_hall_walnut_study",
            "in_world_timestamp": "2027-03-17T16:30:00Z",
            "in_world_day_label": "Wednesday, Mar 17, 2027 -- 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "50 hours 15 minutes",
            "calendar_check": "Advances monotonically +50h 15m from 2027-03-15T14:15:00Z to 2027-03-17T16:30:00Z (Wednesday afternoon; 7 days to Gareth Pym's March 24 cutoff, 15 days to April 1).",
            "why_cut_here": "Delivers the devastating Season 1->5 thematic crucible: Colin Langford refuses to be dazzled by 212 clean turns and forces Damian, Henrik, and Clara to confront Season 1's actual compulsions (Creek Tavern Beat 4, Arthur Penn Beat 22, Walter Hollis Beat 31, County-Line Tavern Beat 50) directly under Francis Langford's Clause Four audit.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Colin Langford wants unvarnished proof of whether Damian's 212-turn restraint is permanent moral character or merely an easy winter between Season 1-style emergencies; Clara and Henrik want Langford to judge the full record honestly rather than cherry-picking November.",
                    "what_if_they_fail": "Langford certifies Clause Four breached by opportunistic relapse risk and invokes permanent termination of 1864 transatlantic reciprocity on April 1.",
                    "why_now": "Phase One of the 18-day Kalends of April Origin Audit; fifteen days left before April 1.",
                },
                "value_charge_flip": "moral_confidence: earned_winter_pride -> raw_season_one_scrutiny",
                "active_opposition_and_clock": "Colin Langford's 18-day Kalends of April Origin Audit (`trg_1864_kalends_april_langford_clause_four_audit`), 15 days to April 1.",
                "someone_behaves_badly": "Colin Langford brushes aside Alistair Finch's polite summary of the 212-beat streak and reads Garrett Boone's Creek Tavern testimony, Arthur Penn's sworn pen-compulsion account, and Leland Pruitt's County-Line Tavern loophole straight into the quiet room.",
            },
            "core_problem": "IS: Across Seasons 2-5 Act I Damian kept 212 straight zero-compulsion turns, yet in Season 1 (Beats 1-64) he DID compel Isabel Morales at Creek Tavern, Deputy Harlan in the boxwood alley, Arthur Penn on the bridge, Walter Hollis in the Law Library, and Leland Pruitt six-tenths of a mile east of Bramwell's granite boundary marker. SHOULD: Own Season 1's actual moral ledger without denial and prove why 'Close the ledger' and post-bloodline law permanently ended the loophole era.",
            "pressure_and_dilemma": "Minimizing Season 1 proves Langford's thesis that immortals rewrite history when convenient; owning every single November act exposes how thin the margin was before Beat 65.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_POST_275),
            "who_knows_what": {
                "npc_colin_langford": {
                    "knows": [
                        "Public Bramwell County and Virginia Circuit transcripts from Oct-Nov 2026 document Garrett Boone's tavern observation, Arthur Penn's sworn courtroom claim, Magistrate Fletcher's Nov 4 Clause Four Compliance Probation, and Town Hall video of Leland Pruitt abruptly stopping when Clara said 'Close the ledger'",
                        "Damian maintained 212 spotless zero-compulsion turns since November 2026",
                    ],
                    "falsely_believes": [
                        "That Clara Reid may have rationalized Season 1's County-Line Tavern loophole out of romantic loyalty rather than facing its chill",
                    ],
                    "hides": [
                        "That tomorrow morning he already scheduled an unchaperoned Clerkenwell interview with Isabel Morales herself",
                    ],
                    "must_not_know": [
                        "Private details of Damian and Clara's unshielded library discussions unless voluntarily stated",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Damian compelled Nathaniel Hargrave onto December 1864 river ice and counter-initialed plain English admitting it in Beat 121",
                        "Her own Goochland mason crew started course six March 10 on her own five-year budget",
                    ],
                    "falsely_believes": [
                        "That Langford will focus mostly on 1864 rather than Season 1's modern November docket",
                    ],
                    "hides": [
                        "Quiet surprise at how thoroughly Langford combed Bramwell's November 2026 county transcripts",
                    ],
                    "must_not_know": [
                        "Exact clauses of Walter Hollis's expired Nov 2 Clerk's Counter rule",
                    ],
                },
            },
            "cause_and_effect": "Because Langford pulled certified Season 1 Virginia transcripts -> he confronts Damian, Clara, and Henrik directly with Creek Tavern, Arthur Penn, and County-Line Tavern -> Clara owns her own Town Hall 'Close the ledger' chill honestly, prompting Langford to reveal he is interviewing Isabel Morales in Clerkenwell tomorrow at 11:20 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Focus only on vague gothic morality or forgive Damian after one heroic speech.",
                    "original_chosen_reaction": "Cite exact Season 1 public records -- Creek Tavern, Arthur Penn's fountain pen, and six-tenths of a mile east of the granite marker -- arguing sharply that clever immortals always invent a noble emergency when restraint hurts.",
                    "new_light_reframe": "Turns the entire five-season series back on its own roots, rewarding deep continuity with breathtaking moral stakes.",
                    "voice_fingerprint_check": "Cross-examining Lincoln's Inn barrister: precise dates, exact distances, zero theatrical heat.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Defend Damian reflexively and tell Langford he has no right to judge November.",
                    "original_chosen_reaction": "Refuse to shield Damian from November's truth, stating plainly that watching County-Line Tavern chilled her blood and that speaking 'Close the ledger' on live television was the exact line that ended loopholes forever.",
                    "new_light_reframe": "Proves Clara is a sovereign equal who holds the moral mirror straight rather than a 'velvet prisoner'.",
                    "voice_fingerprint_check": "Unflinching municipal archivist clarity, crisp candor, zero sentimentality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old defensive pride flickers once at hearing Creek Tavern and County-Line Tavern read aloud, then settles into clean, unarmored accountability.",
                    "whole_life_pressure": "212 spotless turns behind him, yet Season 1's sixty-four turns sit open on walnut wood right under his chin.",
                    "sensory_perceptions": {
                        "sight": "Red clerk's ribbon untied around Virginia 2026 transcripts, orange coal glow across dark bookshelves.",
                        "hearing": "Rain pattering on leaded Medway glass, Langford's calm voice reading 'six-tenths of a mile'.",
                        "touch_and_kinesthetics": "Open palms resting flat on dark walnut armrests.",
                        "smell": "Coal smoke, leather bindings, sharp crushed garden vervain.",
                        "taste": "Dry warmth.",
                    },
                    "triggered_memories": ["Isabel slapping her press badge against his tuxedo lapel on the Gala veranda in Beat 8; Clara whispering 'Close the ledger' in Beat 58."],
                    "emotions": {"surface_emotion": "unflinching_stillness", "hidden_underlying_emotion": "deep_sober_accountability"},
                    "needs": ["Refuse every cheap excuse for Season 1", "Stand straight while Clara and Henrik speak honestly"],
                    "intentions": "Let Langford audit every single line of Season 1 without flinching or interrupting.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Deep respect for evidentiary precision; genuinely testing whether Clara's unshielded posture hides subtle compliance.",
                    "whole_life_pressure": "Morning London train booked at 9:15 AM to meet Isabel Morales in Clerkenwell.",
                    "sensory_perceptions": {
                        "sight": "Clara refusing to smooth over County-Line Tavern, Damian sitting silent without a flash of parlor charm.",
                        "hearing": "Coal settling inside the iron grate.",
                        "touch_and_kinesthetics": "Dry parchment margins crisp under his fingers.",
                        "smell": "Steeped garden vervain and damp coal smoke.",
                        "taste": "Bitter vervain tisane.",
                    },
                    "triggered_memories": ["Cross-examining a charming City trustee in 1999 whose smooth poise hid twenty years of quiet self-dealing."],
                    "emotions": {"surface_emotion": "cool_forensic_gravity", "hidden_underlying_emotion": "startled_grudging_curiosity"},
                    "needs": ["Audit Season 1 without flattery", "Hear an unbought Season 1 witness who still resents Halvorsen Manor"],
                    "intentions": "Press Season 1's loophole directly, then announce tomorrow's 11:20 AM Clerkenwell interview with Isabel Morales.",
                    "internal_monologue": "She did not excuse County-Line Tavern by a single syllable. Good. Now let us hear what the reporter from Creek Tavern has to say in Clerkenwell tomorrow morning.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet brotherhood; remembers warning Damian on the porch in Beat 49 that six-tenths of a mile past the stone was still a parlor trick.",
                    "whole_life_pressure": "Damp Kent chill nagging faintly along his Season 1 scarred left shoulder.",
                    "sensory_perceptions": {
                        "sight": "Langford's yellow tabs sticking out of November 2026 court pages.",
                        "hearing": "Clara speaking with crystal-clear sovereignty.",
                        "touch_and_kinesthetics": "Left shoulder stiff beneath heavy gray wool.",
                        "smell": "Coal hearth and bitter vervain.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Slapping his palm onto Halvorsen Manor's porch rail in Beat 49 arguing against the County-Line Tavern loophole."],
                    "emotions": {"surface_emotion": "level_candor", "hidden_underlying_emotion": "fierce_pride_in_how_far_damian_walked"},
                    "needs": ["Own his own November silence honestly", "Let Langford see the real divide before and after Beat 65"],
                    "intentions": "Speak plain truth about Beat 49 and Beat 65 without begging Langford for a passing mark.",
                    "internal_monologue": "Langford is right to read those pages aloud. I hated that County-Line loophole in November too, and watching my brother walk two hundred twelve clean turns since is the only answer worth giving.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. LANGFORD HALL WALNUT STUDY, KENT - DUSK\n\n"
                "Coal firelight warms dark shelves scented with crushed garden vervain. COLIN LANGFORD unties a crimson clerk's ribbon over certified Virginia court transcripts from autumn twenty-twenty-six opposite Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, and DR. ALISTAIR FINCH.\n\n"
                "ALISTAIR FINCH\n"
                "Colin, Whitehall already certified two hundred and twelve consecutive turns without a single forced mind across Virginia, Charleston, Nassau, and London...\n\n"
                "COLIN LANGFORD\n"
                "Put down your Whitehall scorecard for five minutes, Alistair. Two hundred and twelve clean turns are admirable winter discipline. Now account for the sixty-four turns BEFORE December, Mr. Halvorsen. "
                + sc("M", "person_or_agent", "npc_colin_langford", 50, {"emotional": "razor_forensic_scrutiny", "knowledge_gained": "audited_season_one_virginia_public_transcripts_beats_1_to_64"}, "Colin Langford bypasses the 212-beat streak to audit Damian's actual Season 1 compulsions from October-November 2026")
                + "\n\n"
                "Langford lays three tabbed Virginia transcripts squarely onto dark walnut.\n\n"
                "COLIN LANGFORD\n"
                "October twenty-ninth, Creek Tavern: bartender Garrett Boone's sworn account of Miss Isabel Morales going flat quiet beneath your stare. November first, Old Mill Creek Bridge: Councilman Arthur Penn swearing under oath his tongue ran loose whenever ink touched paper. And November fifth: Bramwell Town Hall broadcast video showing Richmond banker Leland Pruitt reciting Schedule C until Miss Reid spoke 'Close the ledger', six-tenths of a mile east of your county boundary stone! Francis Langford wrote Clause Four because clever immortals ALWAYS invent a noble emergency when restraint grows expensive!\n\n"
                "HENRIK\n"
                "I slapped my palm on our own porch rail November fifth and told my brother the exact same thing, Mr. Langford: six-tenths of a mile past a granite marker was still a parlor trick. Neither of us denies a word on those pages.\n\n"
                "CLARA meets Langford's cool gray gaze cleanly, wholly unshielded and steady.\n\n"
                "CLARA\n"
                "Do not think I glossed over County-Line Tavern out of affection, Mr. Langford. Watching Damian turn Leland Pruitt inside out in four seconds chilled my blood straight through, even when it saved Bramwell Elementary's payroll. That is why I spoke 'Close the ledger' on live television, why Damian dropped his eyes to cedar wood beside unshielded witnesses across four states and two oceans ever since, and why both brothers just signed away their hereditary veto over Vault One forever. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"emotional": "unflinching_season_one_candor"}, "Clara owns the chill of Season 1's County-Line Tavern loophole plainly without excusing it")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "He also counter-initialed plain English admitting he drowned my great-great-uncle Nathaniel Hargrave in eighteen sixty-four without asking to soften one comma. Judge the man standing here, not a convenient fairy tale.\n\n"
                "COLIN LANGFORD\n"
                "Rare to hear an unshielded custodian refuse to pretty up November, Miss Reid. Still, I do not grade an estate solely on its own household's testimony. Tomorrow at eleven-twenty sharp I am calling on Miss Isabel Morales at her Clerkenwell press desk to hear Creek Tavern straight from the woman who still refuses your favors. Good evening."
            )
        },
        "player_handoff": {
            "active_dilemma": "Colin Langford tore open Season 1's actual moral ledger (Creek Tavern, Arthur Penn, County-Line Tavern) and announced an unvarnished 11:20 AM Clerkenwell interview tomorrow with Isabel Morales -- the one Season 1 witness who has never forgiven Creek Tavern.",
            "prompt": "Arrive outside Isabel Morales's Clerkenwell bureau desk in London at 11:20 AM Thursday beside unshielded Clara and Dr. Alistair Finch as Colin Langford puts Creek Tavern squarely on the table.",
        },
    }

    return [
        (move_273, beat_273),
        (move_274, beat_274),
        (move_275, beat_275),
        (move_276, beat_276),
    ]


def _build_chunk_20_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 277-280 (Creek Tavern Across an Ocean, After the Sixty-Four Turns, Timber Slate and Honest Debt, March Twenty-Fourth at Half Past Nine)."""

    # =========================================================================
    # BEAT 277: Creek Tavern Across an Ocean (Thursday, Mar 18, 2027 | 11:20 AM)
    # =========================================================================
    move_277 = (
        "Eighteen hours and fifty minutes later at eleven-twenty gray Thursday morning outside the "
        "frosted glass doorway of Isabel Morales's narrow Clerkenwell press desk two blocks off "
        "Fleet Street, I remain respectfully behind the outer sill beside unshielded Clara and "
        "Dr. Alistair Finch with empty hands and zero compulsion across two hundred and thirteen "
        "consecutive beats. Letting Colin Langford step inside alone to ask fiercely unbought "
        "Isabel Morales about Creek Tavern strictly on public-record grounds, I hold wholly still "
        "without offering a single pleading glance as she delivers her unvarnished verdict."
    )
    beat_277: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 277,
            "scene_title": "Creek Tavern Across an Ocean",
            "location_id": "loc_isabel_clerkenwell_bureau_desk",
            "in_world_timestamp": "2027-03-18T11:20:00Z",
            "in_world_day_label": "Thursday, Mar 18, 2027 -- 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 50 minutes",
            "calendar_check": "Advances monotonically +18h 50m from 2027-03-17T16:30:00Z to 2027-03-18T11:20:00Z (Thursday morning; 6 days to Gareth Pym's March 24 cutoff, 14 days to April 1).",
            "why_cut_here": "Pays off Isabel Morales's five-season independence arc directly inside Colin Langford's Origin Audit (preserving strict Fog of War on supernatural lore!) AND drops a major London Companies House revelation about a City debt broker targeting Bernard Troughton's £110,000 claim at forty pence on the pound.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Colin Langford wants an unvarnished, unbought human assessment of Damian Halvorsen from the Season 1 witness who still holds a grudge; Isabel wants Langford to respect her pressroom and wants to break her City debt-broker lead cleanly.",
                    "what_if_they_fail": "If Isabel dismissed Damian's last four months as theatre, Langford's audit hardens toward April 1 termination; if nobody flags the predatory 40-pence debt broker, hostile money quietly buys back into Clive Redfern's 38% domestic pool.",
                    "why_now": "Six days before Gareth Pym's March 24 cutoff and fourteen days before April 1 High Court adjudication.",
                },
                "value_charge_flip": "langford_skepticism: granite -> visibly_dented_by_unbought_truth",
                "active_opposition_and_clock": "Langford's 14-day audit clock + hidden City debt broker moving on Bernard Troughton's £110,000 claim before April 1.",
                "someone_behaves_badly": "Isabel snaps sharply at Colin Langford for treating her Fleet Street desk like a witness box AND tells Damian coldly through the open doorway that four clean months never erase Creek Tavern.",
            },
            "core_problem": "IS: Isabel Morales will never forgive Damian for Creek Tavern in October, yet her unbought honesty is also the single witness testimony Colin Langford cannot dismiss as household loyalty -- while a hidden City broker tries buying up Bernard Troughton's honest claim cheap before April 1. SHOULD: Stand through Isabel's blunt truth without flinching and protect Kent's small creditors from predatory debt buyers.",
            "pressure_and_dilemma": "Damian must absorb Isabel's permanent resentment in front of his fiercest judge with zero defense, trusting that unvarnished truth weighs more than flattering endorsements.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_POST_275),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Damian crossed an unforgivable personal and journalistic line behind Creek Tavern in October (framed strictly as psychological manipulation/memory gap on her Gala tape, zero supernatural vampire knowledge)",
                        "Since Clara spoke 'Close the ledger' in Bramwell Town Hall in November, Damian walked four straight months across Virginia, Charleston, Nassau, and London taking every court hit cleanly without pulling strings",
                        "A City debt-recovery broker named Lombard Wharf Factors just offered retired Kent supplier Bernard Troughton forty pence on the pound cash for his £110,000 Thames & Solent claim ahead of April 1",
                    ],
                    "falsely_believes": [
                        "That Colin Langford is solely an austere English trust barrister auditing nineteenth-century property ethics",
                    ],
                    "hides": [
                        "She is already tracing Lombard Wharf Factors' offshore Jersey director filings ahead of next week's Fleet Street print run",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion mechanics, or vervain shields",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Isabel Morales is wholly unshielded, fiercely unbought, and refuses Halvorsen money or favors",
                        "Her dual testimony -- still angry over October, yet swearing to four spotless months of restraint -- carries ten times the weight of a polite endorsement",
                    ],
                    "falsely_believes": [
                        "That Bramwell Crossing's March 28 Town Hall may still fold passively beneath old manor prestige",
                    ],
                    "hides": [
                        "Genuine surprise at hearing a hostile reporter vouch for Damian Halvorsen's four-month change strictly on factual grounds",
                    ],
                    "must_not_know": [
                        "Exact details of Isabel's unpublished Jersey filings until she prints or shares public corporate numbers",
                    ],
                },
            },
            "cause_and_effect": "Because Langford sought out the one Season 1 witness who still resents Halvorsen Manor -> Isabel delivers unsparing truth about Creek Tavern alongside four verified months of spotless restraint AND reveals Lombard Wharf Factors trying to buy Bernard Troughton's claim at 40 pence on the pound -> Langford's skepticism cracks a millimeter while Beatrice and Clara gain urgent warning ahead of Monday in Kent.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Deliver a heartwarming forgiveness speech vouching for Damian's redemption.",
                    "original_chosen_reaction": "Scold Colin Langford for marching into her Clerkenwell desk unannounced, state bluntly that she has NOT forgiven Creek Tavern, and then vouch purely as a factual journalist for four spotless months of empty-handed conduct before pivoting straight to her City debt-broker scoop.",
                    "new_light_reframe": "Proves why Isabel's unbought anger is actually Damian's strongest moral witness -- nobody could ever call her bought or charmed.",
                    "voice_fingerprint_check": "Rapid-fire Fleet Street / Atlantic investigative desk cadence, zero sentiment, crisp numbers.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Declare the audit won right on the spot.",
                    "original_chosen_reaction": "Acknowledge Isabel's stinging candor with dry English gravity, then note that a single London pressroom still does not answer how Bramwell's voters behave in Virginia.",
                    "new_light_reframe": "Seeds Langford's pivotal decision to examine Bramwell Crossing itself before April 1.",
                    "voice_fingerprint_check": "Economical, iron-disciplined Medway barrister syntax.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "213 clean turns; hears Isabel's permanent Creek Tavern indictment without flinching, recognizing it as an earned permanent cost.",
                    "whole_life_pressure": "Standing outside the frosted glass door keeping zero pressure on either Isabel or Langford.",
                    "sensory_perceptions": {
                        "sight": "Five Atlantic mastheads pinned over Clerkenwell pine, Isabel tapping her blue pencil sharp at Langford, rain running down Fleet Street glass.",
                        "hearing": "Isabel's crisp, uncompromising voice carrying clearly past the open transom.",
                        "touch_and_kinesthetics": "Cool brass stair rail under empty fingertips.",
                        "smell": "Fresh newsprint ink, strong espresso, wet London brick.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Isabel telling him on Bramwell Courthouse steps in Beat 60 that she would keep a live notebook trained on his gate forever."],
                    "emotions": {"surface_emotion": "steady_humility", "hidden_underlying_emotion": "quiet_gratitude_for_her_unbought_honesty"},
                    "needs": ["Absorb Creek Tavern's permanent cost without self-pity", "Alert Beatrice to Lombard Wharf Factors immediately"],
                    "intentions": "Listen completely still behind the doorway and carry Isabel's public debt-broker warning straight back to Kent.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce journalistic autonomy; refuses to let either an English estate barrister or Halvorsen Manor script her column.",
                    "whole_life_pressure": "Three o'clock Fleet Street syndication copy deadline and a lukewarm paper espresso cooling beside Companies House sheets.",
                    "sensory_perceptions": {
                        "sight": "Langford's immaculate tweed overcoat, Damian standing two yards back outside the glass without crossing her sill.",
                        "hearing": "Clerkenwell printers humming downstairs.",
                        "touch_and_kinesthetics": "Blue grease pencil brisk against damp proof paper.",
                        "smell": "Toner, rain, bitter espresso.",
                        "taste": "Cold dark roast.",
                    },
                    "triggered_memories": ["Walking out of Bramwell's Town Hall after 'Close the ledger' realizing real sunlight beats every secret deal."],
                    "emotions": {"surface_emotion": "brisk_prickly_command", "hidden_underlying_emotion": "fierce_craft_pride"},
                    "needs": ["Keep her independence 100% intact", "Expose Lombard Wharf Factors targeting small Kent tradesmen"],
                    "intentions": "Give Langford exact unvarnished facts on Creek Tavern and the last four months, then get back to tracing Lombard Wharf's Jersey owners.",
                    "internal_monologue": "Nobody gets a soft-focus character witness out of my desk, least of all Damian Halvorsen. Yet facts are facts, and watching a City vulture try buying Bernard Troughton's pension at forty pence makes my blood boil.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Deeply trained to distinguish rehearsed praise from genuinely reluctant factual testimony.",
                    "whole_life_pressure": "Evaluating both Clause Four's historical integrity and whether Bramwell's voters truly stand free.",
                    "sensory_perceptions": {
                        "sight": "Isabel's five mastheads, Damian waiting politely behind the glass door with lowered eyes.",
                        "hearing": "Isabel's refusal to pardon Creek Tavern paired with her strict factual log of four spotless months.",
                        "touch_and_kinesthetics": "Gloved hand resting on his rolled umbrella crook.",
                        "smell": "Newsprint ink and wet wool.",
                        "taste": "Dry London mist.",
                    },
                    "triggered_memories": ["Francis Langford writing in 1864 that the truest test of power is how a man behaves beside the critic who refuses to forgive him."],
                    "emotions": {"surface_emotion": "cool_gravity", "hidden_underlying_emotion": "deep_reluctant_respect"},
                    "needs": ["Weigh Isabel's testimony honestly", "Test Bramwell's public civic record next"],
                    "intentions": "Log Isabel's unvarnished account and watch how Kent handles Monday's debt broker.",
                    "internal_monologue": "She despises what he did in October, takes zero Virginia rent, and still vouches under her own press code for four unbroken months of empty hands. Francis himself would have stopped and taken a note.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ISABEL'S CLERKENWELL BUREAU DESK, LONDON - MORNING\n\n"
                "Rain streaks narrow Clerkenwell panes beside five pinned Atlantic mastheads. ISABEL leans across her pine desk opposite COLIN LANGFORD while Damian waits two paces outside the open glass doorway beside unshielded CLARA and DR. ALISTAIR FINCH.\n\n"
                "ISABEL\n"
                "First ground rule, Mr. Langford: my Fleet Street syndication desk is not your estate witness box, and I pay every pound of this rent off my own five-paper ink. You want my honest record on October twenty-ninth behind Creek Tavern? Print it in bold: Damian Halvorsen crossed an unforgivable line trying to steer a reporter's head, and I have NEVER forgiven him for it! "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"emotional": "unforgiving_unbought_candor"}, "Isabel states bluntly to Colin Langford that she never forgave Creek Tavern while keeping her journalism fiercely independent")
                + "\n\n"
                "COLIN LANGFORD\n"
                "Refreshingly plain English, Miss Morales. Which leads straight to my second question: if a man crosses that line once in October, why should any English trust believe he will not cross it again the next time pressure bites?\n\n"
                "ISABEL\n"
                "Because I kept a live notebook trained straight on Halvorsen Manor's gate ever since Clara Reid stopped the floor cold in November! Four straight months across Virginia courtrooms, Charleston wharves, Nassau admiralty, and Monday's High Court here in London, my bureau audited every public dollar and watched every unshielded witness walk past him untouched. He paid three hundred ninety-six acres and seven hundred thousand public dollars without asking a single reporter for a puff piece. Facts are facts, Mr. Langford, whether I like the man or not!\n\n"
                "Langford holds dead still two quiet seconds, then inclines his silver head one crisp millimeter.\n\n"
                "COLIN LANGFORD\n"
                "Reluctant testimony from an unforgiving witness weighs ten times heavier than polite praise, Miss Morales. Thank you for ten minutes of your deadline. "
                + sc("M", "person_or_agent", "npc_colin_langford", 50, {"emotional": "austere_skepticism -> dented_historical_respect", "knowledge_gained": "isabel_vouched_factually_for_four_months_spotless_restraint_despite_unforgiven_creek_tavern"}, "Isabel's unbought dual testimony visibly dents Colin Langford's Victorian skepticism")
                + "\n\n"
                "ISABEL\n"
                "Wait before you three clear my stairs, Clara. Public Companies House alert breaking Monday: a City debt-recovery broker named Lombard Wharf Factors just offered retired Kent timber merchant Bernard Troughton forty pence on the pound cash to buy his one-hundred-ten-thousand-pound Thames and Solent claim before April first! "
                + sc("M", "person_or_agent", "npc_clara", 25, {"knowledge_gained": "lombard_wharf_factors_offered_troughton_40p_buyout_before_april_1"}, "Clara learns a City debt broker is targeting Bernard Troughton's £110,000 claim ahead of April 1")
                + "\n\n"
                "CLARA\n"
                "Forty pence on the pound to buy up small domestic claims right before April first? Thank you, Isabel. We drive straight down to Kent before Monday."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's fiercely unbought testimony about both Creek Tavern and four spotless months visibly dented Colin Langford's skepticism, while revealing that City debt broker Lombard Wharf Factors is trying to buy Bernard Troughton's £110,000 claim at forty pence on the pound before April 1.",
            "prompt": "Return upstairs to your quiet timber-framed Kent coaching inn suite at 10:15 PM Friday beside unshielded Clara as March rain softens over Medway orchards after the hardest week of Season 5.",
        },
    }

    # =========================================================================
    # BEAT 278: After the Sixty-Four Turns (Friday, Mar 19, 2027 | 10:15 PM)
    # INTIMACY BEAT #1 OF CHUNK 20 -- CRISP HBO FADE-TO-BLACK (50/50 BALANCE)
    # =========================================================================
    move_278 = (
        "Thirty-four hours and fifty-five minutes later at ten-fifteen quiet Friday night upstairs "
        "in our timber-framed Kent coaching inn suite overlooking misty Medway orchards, crossing "
        "two hundred and fourteen consecutive zero-compulsion turns while Henrik and Vivienne wind "
        "down beside the downstairs coal fire after verifying Beatrice's UK National Heritage Stage "
        "One wire cleared cleanly for Gareth Pym's Monday framing, I drape my rain-chilled wool "
        "coat neatly across the oak chair. Stepping unhurriedly to unshielded Clara beside the "
        "diamond-leaded window sash, I rest my warm palm lightly over hers and admit quietly that "
        "standing silent outside Isabel's frosted glass yesterday while she told the unvarnished "
        "truth about Creek Tavern stung harder, and cleaner, than any blade I ever took."
    )
    beat_278: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 278,
            "scene_title": "After the Sixty-Four Turns",
            "location_id": "loc_kent_coaching_inn_suite",
            "in_world_timestamp": "2027-03-19T22:15:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 -- 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "34 hours 55 minutes",
            "calendar_check": "Advances monotonically +34h 55m from 2027-03-18T11:20:00Z to 2027-03-19T22:15:00Z (Friday night; Stage One wire cleared for Monday framing, 5 days to March 24 cutoff, 13 days to April 1).",
            "why_cut_here": "Delivers Chunk 20's first consenting adult intimacy beat as a crisp HBO fade-to-black (balancing Beat 284's upcoming non-graphic soft-erotic sensual prose 50/50!), grounding Season 1's moral reckoning between Damian and unshielded Clara before March 24's Kent climax.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want an honest, unarmored breath after Colin Langford and Isabel Morales laid Season 1's sixty-four turns raw across London and Kent.",
                    "what_if_they_fail": "Carrying defensive pride or unspoken guilt into March 24 and March 28 fractures their clear-eyed parity.",
                    "why_now": "Friday night after Stage One UK Heritage wire cleared cleanly and before Gareth Pym unloads oak rafters Monday.",
                },
                "value_charge_flip": "season_one_sting: raw_exposure -> anchored_mature_parity",
                "active_opposition_and_clock": "5 days to Gareth Pym's March 24 payroll cutoff, 9 days to Calvin Briggs's March 28 Town Hall check, 13 days to April 1.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 1's real mistakes (Creek Tavern, County-Line Tavern) never magically vanish into fairy-tale absolution even after 214 clean turns. SHOULD: Accept permanent accountability without collapsing into cynicism, anchoring love in real conduct rather than illusions.",
            "pressure_and_dilemma": "Loving someone cleanly means refusing to rewrite October while still choosing the person they proved themselves to be across two hundred fourteen unforced turns.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_POST_275),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "UK National Heritage's Stage One wire cleared Kent's bank today, securing Gareth Pym's Monday rafter delivery without a penny of Halvorsen money",
                        "Isabel Morales vouched factually for Damian's four spotless months strictly while refusing to forgive Creek Tavern",
                        "Tessa Whitmore placed fifty plain-English copies of Pages One and Two on Bramwell's Main Street counter",
                    ],
                    "falsely_believes": [
                        "That Colin Langford will conduct the rest of his Origin Audit strictly in England",
                    ],
                    "hides": [
                        "Quiet awe watching Damian absorb Isabel's blunt verdict without a flicker of old parlor defensiveness",
                    ],
                    "must_not_know": [
                        "Lombard Wharf Factors' exact Jersey offshore parent behind the 40-pence offer",
                    ],
                },
            },
            "cause_and_effect": "Because Langford forced Season 1's sixty-four turns into daylight and Isabel delivered unvarnished dual truth -> Damian and Clara share unarmored, mature parity in Kent rain -> crisp HBO fade-to-black carries them rested into Monday's oak-rafter framing and Bernard Troughton's showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Soothe Damian with melodramatic reassurances that Season 1 never mattered.",
                    "original_chosen_reaction": "Meet his candor with crisp, affectionate realism: she never loved a stainless monument, she loves the man who stood silent outside frosted glass owning every honest scar of how he got here -- then share one unhurried kiss and click the brass lamp dark cleanly.",
                    "new_light_reframe": "Balances Chunk 20's adult intimacy 50/50 with crisp HBO restraint while deepening their five-season emotional bond.",
                    "voice_fingerprint_check": "Warm, dry, unsentimental Clara Reid voice -- zero clichés, zero rolling lexicon tics.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "214 clean turns; deep unhurried peace replacing century-old armor.",
                    "whole_life_pressure": "Three converging clocks across two continents waiting past sunrise.",
                    "sensory_perceptions": {
                        "sight": "Rain beading on diamond-leaded orchard glass, coal glow across low oak ceiling beams.",
                        "hearing": "English rain hushed against stone eaves, faint clink of downstairs hearth tongs.",
                        "touch_and_kinesthetics": "Warmth of Clara's fingers curling beneath his palm on the dark wood sill.",
                        "smell": "Coal smoke, damp orchard earth, faint wool and soap.",
                        "taste": "Warmth on her lips.",
                    },
                    "triggered_memories": ["Standing on Beat 1's wet limestone steps in October rain before he understood what staying meant."],
                    "emotions": {"surface_emotion": "quiet_unarmored_warmth", "hidden_underlying_emotion": "deep_chosen_steadiness"},
                    "needs": ["Rest in genuine parity beside Clara before Monday's framing"],
                    "intentions": "Set tomorrow's courts outside the latch and follow her into quiet rest.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unshielded, sovereign, and deeply grounded in earned trust.",
                    "whole_life_pressure": "Tracking both Monday's oak delivery in Kent and Calvin Briggs's March 28 Town Hall back in Virginia.",
                    "sensory_perceptions": {
                        "sight": "Damian's open hands, soft amber coal light across low Georgian timbers.",
                        "hearing": "Steady orchard rain outside the leaded casement.",
                        "touch_and_kinesthetics": "His warm palm resting steady over hers, crisp linen collar under her fingertips.",
                        "smell": "Coal fire and rain-washed Kent ivy.",
                        "taste": "Clean evening warmth.",
                    },
                    "triggered_memories": ["Watching Damian stand empty-handed outside Isabel's frosted Clerkenwell glass without flinching once."],
                    "emotions": {"surface_emotion": "dry_luminous_fondness", "hidden_underlying_emotion": "unshakeable_chosen_devotion"},
                    "needs": ["Honor the real weight of Season 1 without letting it steal tonight's peace"],
                    "intentions": "Share one unhurried kiss, latch the door, click the bedside lamp dark cleanly.",
                    "internal_monologue": "I never signed on for a marble saint. Watching him stand silently outside Isabel's glass and take every honest word without a single sarcastic shield meant more than any vow ever written in wax.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. KENT COACHING INN UPSTAIRS SUITE - NIGHT\n\n"
                "March rain hushes diamond-leaded orchard panes while coal firelight warms low oak beams. Unshielded CLARA curls her warm fingers beneath Damian's palm on the dark wood sill, dry fondness steadying her smile.\n\n"
                "CLARA\n"
                "Do not let that sting turn into drama, Mr. Halvorsen. Back in October rain I never wanted a stainless marble statue on those limestone steps, and I certainly do not expect Isabel Morales to hand out pardons over Clerkenwell coffee. Watching you stand two paces outside her frosted glass yesterday without defending yourself by one syllable told Colin Langford more than ten court affidavits ever could. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "kent_coaching_inn_suite", "emotional": "radiant_206_beat_kent_belonging -> anchored_214_beat_season_one_parity"}, "Clara anchors Damian in mature, unsentimental parity after Colin Langford and Isabel's Season 1 audit")
                + "\n\n"
                "She turns cleanly from the rain-wet sash, resting one warm hand lightly against Damian's dark linen collar.\n\n"
                "CLARA\n"
                "Two hundred and fourteen consecutive turns without forcing a single living mind. UK National Heritage's Stage One wire cleared Kent's bank before tea today without one penny of Halvorsen charity, Vivienne's foreman wired word that course six cleared half-wall plumb back in Goochland on her own budget, and Tessa Whitmore laid fifty plain-English copies of Pages One and Two straight onto Bramwell's counter.\n\n"
                "Her smile eases half a degree into candid, clear-eyed stillness beneath the amber coal glow.\n\n"
                "CLARA\n"
                "Still, Monday morning Gareth Pym unloads oak rafters onto Beatrice's brick yard while some City debt broker tries buying Bernard Troughton's pension at forty pence on the pound, and nine days from tonight Councilman Calvin Briggs puts our whole hundred-sixty-three-year ledger on Bramwell's Town Hall mic. Real life never really runs out of sharp corners, Damian, and honestly I would not trade a single one of them for an easy parlor trick.\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, unhurried kiss wholly free of haste or armor. Drawing back half an inch, she reaches past his dark linen cuff, turns the brass door latch softly, and clicks the bedside lamp dark. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "kent_coaching_inn_suite", "emotional": "deep_206_beat_kent_sensual_devotion -> serene_214_beat_unarmored_parity"}, "Damian settles into crisp HBO fade-to-black stillness beside unshielded Clara across 214 clean turns")
                + "\n\n"
                "CLARA\n"
                "Until sunrise, though, Fleet Street, Langford Hall, and every Mayfair broker stay outside this oak latch. Leave tomorrow in the rain, Damian, and come to bed.\n\n"
                "Warm coals glow low across dark oak floorboards as the room falls quiet.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Stage One UK Heritage funds cleared cleanly for Monday's oak-rafter delivery, yet Lombard Wharf Factors is closing in on Bernard Troughton's £110,000 claim ahead of April 1.",
            "prompt": "Step out into Ashworth Herbarium's conservatory yard in Kent at 3:10 PM Monday beside unshielded Clara, Henrik, Vivienne, Julian Brooks, and Beatrice as Gareth Pym's six Kent glaziers unload seasoned oak trusses and Bernard Troughton pulls up the lane.",
        },
    }

    # =========================================================================
    # BEAT 279: Timber, Slate, and Honest Debt (Monday, Mar 22, 2027 | 3:10 PM)
    # =========================================================================
    move_279 = (
        "Sixty-four hours and fifty-five minutes across the fade-to-black to three-ten crisp Monday "
        "afternoon inside Ashworth Herbarium's brick conservatory yard in Kent, forty-eight hours "
        "ahead of Gareth Pym's March twenty-fourth payroll cutoff, I step calmly aside beside Henrik "
        "and unshielded Clara with both hands open and zero compulsion across two hundred and "
        "fifteen consecutive beats. Watching Gareth Pym's six Kent joiners hoist seasoned oak "
        "rafters onto steel scaffolding paid strictly off UK National Heritage's Stage One draw "
        "while Vivienne checks her Goochland course-six photos beside Julian Brooks, I drop my gaze "
        "cleanly off wholly unshielded Bernard Troughton as his battered Maidstone van brakes right "
        "behind Clive Redfern's black town car."
    )
    beat_279: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 279,
            "scene_title": "Timber, Slate, and Honest Debt",
            "location_id": "loc_ashworth_herbarium_yard_kent",
            "in_world_timestamp": "2027-03-22T15:10:00Z",
            "in_world_day_label": "Monday, Mar 22, 2027 -- 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "64 hours 55 minutes",
            "calendar_check": "Advances monotonically +64h 55m from 2027-03-19T22:15:00Z to 2027-03-22T15:10:00Z (Monday afternoon; 2 days to Gareth Pym's March 24 payroll cutoff, 10 days to April 1).",
            "why_cut_here": "Pays off Isabel's Clerkenwell debt-broker tip live in Kent: Bernard Troughton arrives waving Lombard Wharf Factors' predatory 40-pence cash buyout offer right in front of Clive Redfern and Beatrice, forcing Redfern to confront the gap between honest Kent tradesmen and institutional liquidators.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bernard Troughton wants straight answers from both Beatrice Ashworth and his own barrister Clive Redfern about Lombard Wharf Factors' 40-pence cash buyout; Beatrice wants Troughton to hold his claim inside Kent's honest 10-year civic repayment stream rather than selling out to a shark.",
                    "what_if_they_fail": "If Lombard Wharf Factors buys Troughton's £110,000 claim cheap, hostile money regains voting control inside Redfern's 38% creditor pool before April 1.",
                    "why_now": "Lombard Wharf's 40-pence buyout offer expires Wednesday noon, two days from now -- the exact morning of Gareth Pym's March 24 payroll cutoff.",
                },
                "value_charge_flip": "domestic_creditor_bloc: unified_against_kent -> fracturing_between_tradesmen_and_brokers",
                "active_opposition_and_clock": "Lombard Wharf Factors' 48-hour 40-pence buyout clock + 2 days to Gareth Pym's March 24 payroll cutoff + 10 days to April 1.",
                "someone_behaves_badly": "Bernard Troughton waves the 40-pence buyout envelope straight under Clive Redfern's nose in front of six Kent joiners, demanding to know why his own London silk never warned him a shark was circling his claim.",
            },
            "core_problem": "IS: Lombard Wharf Factors is trying to buy out exhausted small Kent tradesmen like Bernard Troughton at forty pence on the pound cash before April 1 so hostile capital can hijack Redfern's domestic pool. SHOULD: Protect Troughton's full 100-pence principal strictly through Kent's honest court-supervised 10-year civic receiver without one penny of Virginia charity.",
            "pressure_and_dilemma": "Troughton needs cash for his wife's care bills now, yet selling at 40 pence forfeits £66,000 of his life's work AND hands Beatrice's roof over to a predatory City broker.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_POST_275),
            "who_knows_what": {
                "npc_bernard_troughton": {
                    "knows": [
                        "Lombard Wharf Factors mailed him a 48-hour offer of £44,000 cash (40 pence on the pound) for his £110,000 Thames & Solent claim",
                        "Beatrice's Kent civic receiver stream pays honest 100-pence principal without Mayfair liquidation haircuts if Master Harlowe certifies direct tradesman priority on April 1",
                    ],
                    "falsely_believes": [
                        "That Clive Redfern may have tipped Lombard Wharf Factors off to his financial strain",
                    ],
                    "hides": [
                        "Pride refusing to let a City broker pick his pocket while Gareth Pym's lads are lifting his own 2021 oak beams twenty feet away",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain shields",
                    ],
                },
                "npc_clive_redfern": {
                    "knows": [
                        "He came to Kent legitimately to inspect Stage One compliance under Master Harlowe's order and had ZERO knowledge of Lombard Wharf Factors approaching his client Troughton",
                        "If a covert broker buys out Troughton, his remaining institutional clients stay aggressive for April 1",
                    ],
                    "falsely_believes": [
                        "That Lombard Wharf Factors is merely an opportunistic secondary distressed-debt buyer rather than Giles Harbison's covert family vehicle",
                    ],
                    "hides": [
                        "Genuine professional irritation at an outside broker poaching his domestic client behind his back",
                    ],
                    "must_not_know": [
                        "Isabel's ongoing Jersey corporate trace on Lombard Wharf Factors",
                    ],
                },
            },
            "cause_and_effect": "Because Isabel flagged Lombard Wharf Factors and Master Harlowe released Stage One -> Gareth Pym's crew frames Beatrice's oak trusses cleanly while Bernard Troughton confronts Redfern and Beatrice with the 40-pence offer -> Troughton rejects Lombard Wharf's 40-pence vulture bid in daylight, deepening the split between honest Kent tradesmen and Redfern's institutional creditors.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive_redfern",
                    "obvious_cliche_reaction": "Secretly encourage Troughton to sell to Lombard Wharf like a corrupt schemer.",
                    "original_chosen_reaction": "Display authentic barrister anger at a City debt broker poaching his client behind his back, advising Troughton cleanly that 40 pence is a bad deal while still maintaining his professional duty to his remaining domestic institutional creditors for April 1.",
                    "new_light_reframe": "Keeps Clive Redfern 100% three-dimensional, principled, and razor-sharp -- a true worthy legal adversary.",
                    "voice_fingerprint_check": "Polished Mayfair silk precision, genuine professional ethics, zero villainous sneering.",
                },
                {
                    "character_id": "npc_bernard_troughton",
                    "obvious_cliche_reaction": "Drop his legal claim out of charity for Beatrice.",
                    "original_chosen_reaction": "Tear Lombard Wharf's 40-pence letter neatly in half and tell BOTH Beatrice and Redfern he expects every honest shilling of his £110,000 paid straight through Master Harlowe's Kent civic receiver -- zero charity, zero Mayfair haircut.",
                    "new_light_reframe": "Turns Troughton into the moral anchor of Kent's April 1 hearing.",
                    "voice_fingerprint_check": "Sturdy Kent millwright cadence, exact math, blunt integrity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "215 clean turns; quiet appreciation watching honest English timber craft rise overhead without a single shortcut.",
                    "whole_life_pressure": "Two days until March 24 payroll cutoff; keeping complete distance from unshielded Pym, Troughton, and Redfern.",
                    "sensory_perceptions": {
                        "sight": "Seasoned oak rafters swinging cleanly above 1840s brick, Vivienne showing Clara fresh course-six Goochland photos, Troughton waving a cream broker letter.",
                        "hearing": "Wooden mallets tapping oak pegs, Gareth Pym calling plumb measurements from the scaffold.",
                        "touch_and_kinesthetics": "Cool breeze over brick yard cobbles, hands calm in wool pockets.",
                        "smell": "Fresh-planed oak shavings, damp loam, warm glasshouse herbs.",
                        "taste": "Crisp March air.",
                    },
                    "triggered_memories": ["Bracing white-oak trail posts beside Henrik's scarred shoulder in Virginia snow in Beat 252."],
                    "emotions": {"surface_emotion": "composed_attention", "hidden_underlying_emotion": "quiet_pleasure_in_honest_craft"},
                    "needs": ["Keep zero compulsion spotless", "Let Beatrice and Troughton close ranks lawfully"],
                    "intentions": "Watch calmly with lowered eyes as Troughton faces Redfern and Beatrice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gareth_pym",
                    "entity_type": "human",
                    "unconscious_effects": "Pure tradesman flow hoisting real heart-oak into Victorian iron shoes.",
                    "whole_life_pressure": "Two days until Wednesday's March 24 payroll check clears his six lads' wages.",
                    "sensory_perceptions": {
                        "sight": "Bernard Troughton's old Maidstone van rolling up the brick drive.",
                        "hearing": "Oak tenons seating snug with a solid thump.",
                        "touch_and_kinesthetics": "Chalk dust and rough pine scaffold planks under leather boots.",
                        "smell": "Seasoned oak and damp mortar.",
                        "taste": "Weak mint sweet.",
                    },
                    "triggered_memories": ["Unloading Troughton's twelve oak beams beside his late cousin in 2021."],
                    "emotions": {"surface_emotion": "sturdy_craft_focus", "hidden_underlying_emotion": "warm_loyalty_to_troughton"},
                    "needs": ["Get Wednesday's March 24 ridge beam bolted and payroll cleared clean"],
                    "intentions": "Greet Troughton cleanly from the scaffold and keep his crew moving before dusk.",
                    "internal_monologue": "Stage One cleared on the nail, and look who pulled in -- Bernard Troughton himself. Good man; never sold a twisted stick of oak in forty years.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride seeing both her own Goochland course six and Beatrice's Kent oak rising without Halvorsen debt.",
                    "whole_life_pressure": "Reviewing her Goochland mason foreman's mortar cure photos before dark.",
                    "sensory_perceptions": {
                        "sight": "Thriving Appalachian frost-vervain leaves inside Beatrice's cold-frames beside Julian Brooks's green Kew mirror screen.",
                        "hearing": "Redfern's crisp objection to Lombard Wharf Factors poaching his client.",
                        "touch_and_kinesthetics": "Wool coat warm in brisk valley sun.",
                        "smell": "Fresh oak chips and greenhouse soil.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Laying course four of Alderbrook lime stone under January frost in Beat 196."],
                    "emotions": {"surface_emotion": "dry_eyed_pride", "hidden_underlying_emotion": "fierce_solidarity_with_beatrice"},
                    "needs": ["Keep both glasshouses funded strictly on honest craft"],
                    "intentions": "Verify Julian's Kew mirrors and watch Redfern's face when Troughton tears that letter.",
                    "internal_monologue": "Course six holding plumb in Goochland, Gareth's oak rising here in Kent, and not one Halvorsen penny in either wall. Watch how fast a real Kent tradesman handles a City shark.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ASHWORTH HERBARIUM CONSERVATORY YARD, KENT - AFTERNOON\n\n"
                "March sun warms rising oak trusses as GARETH PYM's six joiners peg roof beams paid off Stage One UK National Heritage funds. VIVIENNE HARGRAVE shows JULIAN BROOKS course-six Goochland photos beside unshielded CLARA, HENRIK, and empty-handed Damian as BERNARD TROUGHTON steps from his Maidstone van waving a cream letter straight at CLIVE REDFERN and BEATRICE ASHWORTH.\n\n"
                "GARETH PYM\n"
                "(calling down warm from the scaffold)\n"
                "Afternoon, Bernard! Your twenty-twenty-one Maidstone oak still sits plumb to the millimeter up here! Stage One cleared right on time, Doctor; ridge beam bolts Wednesday morning!\n\n"
                "BERNARD TROUGHTON\n"
                "Glad to see my timber earned its keep, Gareth. Now explain this, Mr. Redfern! Lombard Wharf Factors dropped a forty-eight-hour letter through my Maidstone slot offering forty-four thousand cash, forty pence on the pound, to buy my whole Thames and Solent claim before April first! Did your London clerks sell my address to debt vultures?\n\n"
                "CLIVE REDFERN's immaculate composure snaps sharp with genuine professional anger as he scans the letterhead.\n\n"
                "CLIVE REDFERN\n"
                "Certainly not, Mr. Troughton! My chambers gave zero consent for any secondary broker to contact my domestic clients, and I advise you squarely as your silk: forty pence on the pound is an insult! Keep your claim intact! "
                + sc("M", "person_or_agent", "npc_clive_redfern", 25, {"emotional": "sharp_professional_indignation", "knowledge_gained": "lombard_wharf_factors_poaching_domestic_creditors_at_40p"}, "Clive Redfern genuinely rejects Lombard Wharf Factors poaching his domestic creditor client")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "And notice WHO benefits if a vulture buys small Kent tradesmen out cheap before April first, Mr. Troughton: whoever wants to force foreclosure on my Phase Two glass instead of letting Kent's civic receiver pay you one hundred pence on the pound out of honest herbarium revenue!\n\n"
                "Bernard Troughton studies Beatrice's rising oak rafters, then tears Lombard Wharf's cream offer cleanly in half and tucks the pieces into his coat.\n\n"
                "BERNARD TROUGHTON\n"
                "Tell Lombard Wharf to keep their forty pence, Mr. Redfern. I still expect every honest shilling of my hundred ten thousand pounds on April first, Dr. Ashworth, zero Virginia charity and zero Mayfair haircut. If Sir Edward Markham puts direct tradesman repayment in black and white for Master Harlowe, I will stand right beside you in Court Fourteen! "
                + sc("M", "person_or_agent", "npc_bernard_troughton", 50, {"emotional": "blunt_aggrieved_pride -> fierce_independent_resolve", "social_relational": "refused_40p_broker_buyout_demands_100p_civic_receiver_stream"}, "Bernard Troughton tears up Lombard Wharf Factors' 40p buyout offer and demands honest 100p direct civic-receiver repayment")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Six courses of my own lime stone rising in Goochland, six Kent glaziers framing honest oak here, and one Maidstone millwright who refuses to sell cheap. Wednesday morning arrives soon, Mr. Redfern.\n\n"
                "CLIVE REDFERN\n"
                "Indeed it does, Dr. Hargrave. My remaining institutional domestic creditors still hold priority accounting rights on April first, and I intend to test every pound of Kent's ten-year cash flow cleanly. Good afternoon."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bernard Troughton tore up Lombard Wharf Factors' 40-pence buyout offer in daylight, yet Clive Redfern's remaining institutional domestic creditors still challenge Phase Two glazing ahead of Gareth Pym's Wednesday, March 24 payroll cutoff.",
            "prompt": "Step back into Ashworth Herbarium's conservatory yard at 9:30 AM Wednesday, March 24 -- Gareth Pym's hard payroll cutoff -- as his six glaziers lift the main ridge beam and Sir Edward Markham arrives off the London train.",
        },
    }

    # =========================================================================
    # BEAT 280: March Twenty-Fourth at Half Past Nine (Wednesday, Mar 24, 2027 | 9:30 AM)
    # MIDPOINT PAYOFF (MARCH 24 PAYROLL CUTOFF CLEARED!) + DOUBLE REVERSAL!
    # =========================================================================
    move_280 = (
        "Forty-two hours and twenty minutes later at nine-thirty bright Wednesday morning, March "
        "twenty-fourth -- master glazier Gareth Pym's hard payroll cutoff -- I stand calmly beside "
        "Henrik, unshielded Clara, and Vivienne Hargrave at the edge of Ashworth Herbarium's brick "
        "yard with both hands open and zero compulsion across two hundred and sixteen consecutive "
        "beats. Dropping my eyes politely off unshielded Gareth Pym as his six Kent joiners bolt "
        "the seasoned oak ridge beam plumb over Beatrice's eighteen-forties conservatory walls "
        "strictly on UK National Heritage Stage One funds, I turn calmly toward the iron garden "
        "gate as Sir Edward Markham and Dr. Alistair Finch step off the London cab carrying two "
        "grave cables from opposite sides of the Atlantic."
    )
    beat_280: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 280,
            "scene_title": "March Twenty-Fourth at Half Past Nine",
            "location_id": "loc_ashworth_herbarium_yard_kent",
            "in_world_timestamp": "2027-03-24T09:30:00Z",
            "in_world_day_label": "Wednesday, Mar 24, 2027 -- 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "42 hours 20 minutes",
            "calendar_check": "Advances monotonically +42h 20m from 2027-03-22T15:10:00Z to 2027-03-24T09:30:00Z (Wednesday morning, March 24 -- Gareth Pym's payroll cutoff met! 4 days to Calvin Briggs's March 28 Town Hall, 8 days to April 1).",
            "why_cut_here": "Season 5 Act II Midpoint: celebrates a genuinely earned triumph -- Gareth Pym's six Kent glaziers clear March 24 payroll strictly on lawful UK National Heritage Stage One & Kent revenue (zero Halvorsen charity!) -- and immediately pivots 'yes, but worse' with BOTH Clive Redfern's April 1 Priority Accounting Challenge AND Calvin Briggs escalating Sunday's March 28 Bramwell Town Hall into a full 163-year public cross-examination.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice and Gareth Pym lock in Stage One framing past March 24; Sir Edward Markham and Alistair Finch need Clara, Damian, and Beatrice to meet BOTH Redfern's April 1 accounting challenge in London and Councilman Calvin Briggs's escalated March 28 Town Hall reckoning in Virginia.",
                    "what_if_they_fail": "Redfern freezes Phase Two glazing mid-rafter on April 1 while Calvin Briggs kills Bramwell's Tri-Pillar Constitution on March 28, causing Colin Langford to terminate 1864 transatlantic reciprocity.",
                    "why_now": "March 24 payroll cutoff clears at 9:30 AM; only 4 days remain to March 28 in Virginia and 8 days to April 1 in London.",
                },
                "value_charge_flip": "march_24_crisis: cleared_cleanly -> transatlantic_double_pinch_live",
                "active_opposition_and_clock": "8 days to April 1 High Court Priority Accounting Challenge + 4 days to Sunday, March 28 Bramwell Interim Town Hall Check.",
                "someone_behaves_badly": "Dr. Alistair Finch interrupts Beatrice's brief ridge-beam relief with cold Whitehall urgency, laying Councilman Calvin Briggs's escalated Virginia Town Hall agenda straight beside Clive Redfern's accounting brief.",
            },
            "core_problem": "IS: Gareth Pym's six Kent glaziers cleared March 24 cleanly on lawful UK Heritage & Kent funds, yet Clive Redfern's remaining institutional creditors just filed an April 1 Priority Accounting Challenge to lock Phase Two glass AND Councilman Calvin Briggs escalated March 28's Bramwell Town Hall after reading Page Two alongside Isabel's Clerkenwell report citing Season 1's County-Line Tavern friction. SHOULD: Hold Kent's Phase Two roof accounting airtight while answering Bramwell Crossing's democratic scrutiny in person.",
            "pressure_and_dilemma": "Four days separate London's audit from Virginia's Town Hall -- ignoring Briggs hands Redfern and Langford proof of civic instability, while leaving Kent unguarded risks Beatrice's Phase Two glazing.",
            "active_triggers_and_rules_audit": _audit_triggers(
                EIGHT_POST_275,
                overrides={
                    "trg_kent_glazier_april1_staging_undertaking": (
                        "firing",
                        "Stage One UK National Heritage payroll cleared Gareth Pym's March 24 cutoff cleanly (zero Halvorsen charity); Phase Two glazing release and £180,000 Medway escrow now face Clive Redfern's April 1 Priority Accounting Challenge.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_gareth_pym": {
                    "knows": [
                        "Stage One UK National Heritage payroll cleared his firm's Medway bank at 8:45 AM sharp",
                        "He formally turned down Canterbury's church nave contract so his six Kent glaziers stay on Ashworth Herbarium through April glazing",
                    ],
                    "falsely_believes": [
                        "That once April 1's High Court clears paperwork, Phase Two glazing glass rolls straight off the lorry without drama",
                    ],
                    "hides": [
                        "Quiet pride bolting Bernard Troughton's 2021 oak line flush under fresh rafters",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or Colin Langford's Origin Audit",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Councilman Calvin Briggs read Tessa Whitmore's plain-English Page Two copies alongside Isabel's Clerkenwell report referencing Season 1's November Town Hall friction",
                        "Briggs escalated Sunday's March 28 Bramwell Town Hall Interim Check into a formal three-point public cross-examination before putting the Tri-Pillar Constitution onto the May 4 ballot",
                    ],
                    "falsely_believes": [
                        "That Clara and Damian might try answering Briggs strictly over video link from Kent",
                    ],
                    "hides": [
                        "Deep worry that Colin Langford's 5:15 PM Phase Two audit tonight will demand in-person Virginia verification",
                    ],
                    "must_not_know": [
                        "Who secretly backs Lombard Wharf Factors in Jersey",
                    ],
                },
            },
            "cause_and_effect": "Because Master Harlowe released Stage One draw -> Gareth Pym's six Kent glaziers clear March 24 payroll cleanly off UK Heritage funds and turn down Canterbury -> Markham and Finch immediately land Redfern's April 1 Priority Accounting Challenge AND Calvin Briggs's escalated March 28 Bramwell Town Hall summons ahead of Colin Langford's 5:15 PM audit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gareth_pym",
                    "obvious_cliche_reaction": "Give a tearful speech thanking Beatrice and the Americans for saving his family.",
                    "original_chosen_reaction": "Confirm his bank cleared at 8:45 AM, tell Beatrice plainly he already rang Canterbury to release their nave job, and remind her dryly to have Phase Two glass clear by April 1 so his lads aren't standing on bare rafters in spring drizzle.",
                    "new_light_reframe": "Grounds the March 24 victory in honest tradesman craft and keeps April 1's physical deadline tactile.",
                    "voice_fingerprint_check": "Crisp Medway glazier cadence: bank timestamps, timber pitch, dry humor.",
                },
                {
                    "character_id": "npc_sir_edward_markham",
                    "obvious_cliche_reaction": "Promise an easy courtroom win on April 1.",
                    "original_chosen_reaction": "Lay Redfern's April 1 Priority Accounting Challenge straight onto the potting bench with clinical Whitehall realism: Redfern's institutional creditors are demanding line-by-line ten-year Kent revenue solvency proof.",
                    "new_light_reframe": "Keeps April 1 sharply contested on real financial craft rather than cheap legal shortcuts.",
                    "voice_fingerprint_check": "Economical Treasury Solicitor precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "216 clean turns; genuine quiet satisfaction watching Pym's ridge beam lock home followed by sharp strategic focus on Briggs's March 28 Town Hall.",
                    "whole_life_pressure": "Phase Two of Colin Langford's Origin Audit sits at 5:15 PM tonight six miles down the valley.",
                    "sensory_perceptions": {
                        "sight": "Oak ridge beam seated straight against bright Kent sky, Markham unfolding two crisp folders over the brick garden wall.",
                        "hearing": "Hammer taps echoing clean, Alistair Finch reading Calvin Briggs's Virginia agenda aloud.",
                        "touch_and_kinesthetics": "March breeze cool across his collar, empty hands steady.",
                        "smell": "Fresh-cut oak, damp moss, petrol exhaust fading down the gravel lane.",
                        "taste": "Morning black tea.",
                    },
                    "triggered_memories": ["Sitting silent in Bramwell Town Hall's rear oak row in Beat 262 while Calvin Briggs demanded every London page in plain English."],
                    "emotions": {"surface_emotion": "steady_alertness", "hidden_underlying_emotion": "quiet_respect_for_briggs_persistence"},
                    "needs": ["Keep Beatrice's Phase Two accounting airtight", "Prepare for Colin Langford at 5:15 PM and Bramwell on March 28"],
                    "intentions": "Listen cleanly to both transatlantic blows without flinching.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated by seeing real oak framing overhead, instantly steeling for April 1's cash-flow audit.",
                    "whole_life_pressure": "Six glaziers counting on Phase Two glass delivery right after April 1.",
                    "sensory_perceptions": {
                        "sight": "The ridge beam plumb against pale blue English clouds.",
                        "hearing": "Gareth Pym confirming Canterbury is off his books.",
                        "touch_and_kinesthetics": "Crisp white payroll confirmation slip tucked into her tweed pocket.",
                        "smell": "Sawdust and wet Kent loam.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Standing on Bramwell Courthouse steps in Beat 249 promising Graham Pinckney she would pay her glaziers cleanly on schedule."],
                    "emotions": {"surface_emotion": "flinty_resolve", "hidden_underlying_emotion": "deep_craft_pride"},
                    "needs": ["Certify Ashworth Herbarium's 10-year civic revenue schedule with Bernard Troughton's direct payout"],
                    "intentions": "Lock down her Kent accounting books with Sir Edward Markham ahead of April 1.",
                    "internal_monologue": "March twenty-fourth cleared without a single penny of Virginia charity. Now let Clive Redfern inspect every honest herbarium shilling from Kent.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate recognition that Bramwell Crossing's March 28 Town Hall cannot be answered by remote video.",
                    "whole_life_pressure": "Balancing Colin Langford's 5:15 PM audit with Tessa Whitmore's urgent Bramwell municipal call.",
                    "sensory_perceptions": {
                        "sight": "Calvin Briggs's printed three-point Town Hall notice clipped to Finch's cable.",
                        "hearing": "Oak pegs tapping solid above her head.",
                        "touch_and_kinesthetics": "Warmth of Damian's sleeve beside hers.",
                        "smell": "Fresh oak and damp clay.",
                        "taste": "Clean spring air.",
                    },
                    "triggered_memories": ["Promising Russell Dalton and Calvin Briggs in Beat 262 that Bramwell Crossing would decide its own future with wide-open eyes."],
                    "emotions": {"surface_emotion": "clear_eyed_command", "hidden_underlying_emotion": "fierce_commitment_to_bramwell_voters"},
                    "needs": ["Face Colin Langford tonight and answer Bramwell Crossing's March 28 Town Hall in person"],
                    "intentions": "Coordinate with Tessa Whitmore and hold steady for Langford's 5:15 PM audit.",
                    "internal_monologue": "Calvin Briggs read Page Two and Isabel's Clerkenwell wire and did exactly what an honest small-town councilman should do. We do not answer Bramwell Crossing over a speakerphone.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ASHWORTH HERBARIUM CONSERVATORY YARD, KENT - MORNING\n\n"
                "Bright March sun hits the newly bolted oak ridge beam above 1840s brick walls. GARETH PYM climbs down the ladder wiping chalk off his hands beside BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and empty-handed Damian just as SIR EDWARD MARKHAM and DR. ALISTAIR FINCH stride through the iron gate with twin folders.\n\n"
                "GARETH PYM\n"
                "March twenty-fourth, half past nine, and UK National Heritage's Stage One wire hit my Medway bank at eight-forty-five sharp, Doctor! I rang Canterbury cathedral five minutes ago and turned down their nave contract cleanly. My six Kent lads stay right on your rafters through spring; just make sure Phase Two glazing clears April first so we are not standing under bare oak in April rain! "
                + sc("M", "person_or_agent", "npc_gareth_pym", 50, {"location": "ashworth_herbarium_yard_kent", "emotional": "pragmatic_craft_satisfaction", "knowledge_gained": "stage_one_payroll_cleared_march_24_canterbury_declined"}, "Gareth Pym clears his March 24 payroll cutoff strictly on lawful UK National Heritage Stage One funds and locks his six Kent glaziers onto Beatrice's roof")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "Zero Virginia charity, honest Kent wages, and a straight ridge beam, Gareth. Now Sir Edward, Alistair, you did not ride down from Waterloo just to admire oak joinery.\n\n"
                "SIR EDWARD MARKHAM lays a crisp Chancery filing flat onto the brick parapet.\n\n"
                "SIR EDWARD MARKHAM\n"
                "Congratulations on March twenty-fourth, Beatrice, and now read the sharp turn: thirty minutes ago Clive Redfern's remaining institutional domestic creditors filed a formal April First Priority Accounting Challenge. Unless we prove line by line on April first that Ashworth Herbarium's own ten-year Kent revenue pays one hundred pence on the pound to the civic receiver without a penny of outside subsidy, Master Harlowe keeps Phase Two glazing frozen mid-rafter! "
                + sc("N", "rule_or_effect", "trg_kent_glazier_april1_staging_undertaking", 50, {"intensity_level": "march_24_stage_one_cleared_april_1_priority_accounting_challenge_filed"}, "Stage One cleared March 24 cleanly while Redfern's institutional domestic creditors file an April 1 Priority Accounting Challenge over Phase Two glazing", trigger_id="trg_kent_glazier_april1_staging_undertaking")
                + "\n\n"
                "ALISTAIR FINCH\n"
                "And a sharper blow from across the Atlantic, Clara. Councilman Calvin Briggs read Tessa Whitmore's fifty plain-English copies of Page One and Page Two alongside Miss Morales's Clerkenwell wire mentioning November's old Bramwell controversies. Briggs just escalated Sunday's March twenty-eighth Interim Town Hall into a full public three-point cross-examination before putting your Tri-Pillar Constitution onto May fourth's ballot! "
                + sc("N", "rule_or_effect", "trg_bramwell_council_vault_one_plebiscite", 50, {"intensity_level": "briggs_escalated_march_28_interim_town_hall_cross_examination"}, "Councilman Calvin Briggs escalates Sunday's March 28 Interim Town Hall into a formal three-point public cross-examination", trigger_id="trg_bramwell_council_vault_one_plebiscite")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Both oceans pinching inside eight days! And five-fifteen tonight Colin Langford convenes Phase Two of his Origin Audit six miles down the valley.\n\n"
                "CLARA\n"
                "Then we answer Mr. Langford straight at five-fifteen tonight, Beatrice locks her ten-year Kent revenue books with Sir Edward and Bernard Troughton, and nobody answers Bramwell Crossing's voters over a scratchy telephone."
            )
        },
        "player_handoff": {
            "active_dilemma": "Gareth Pym's six Kent glaziers cleared March 24 payroll cleanly without a penny of Halvorsen charity, yet Redfern's April 1 Priority Accounting Challenge threatens Phase Two glazing AND Councilman Calvin Briggs escalated Sunday's March 28 Bramwell Town Hall -- right before Colin Langford's 5:15 PM Phase Two Origin Audit.",
            "prompt": "Return to Langford Hall's walnut study at 5:15 PM Wednesday beside unshielded Clara, Henrik, Vivienne, Beatrice, and Dr. Alistair Finch as Colin Langford presses Francis Langford's deepest question about what outlives mortal companions.",
        },
    }

    return [
        (move_277, beat_277),
        (move_278, beat_278),
        (move_279, beat_279),
        (move_280, beat_280),
    ]


def _build_chunk_20_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 281-284 (The Audit of Bloodlines, The Dual-Witness Condition, Two Continents One Week, Home Soil Clear Pulse)."""

    # =========================================================================
    # BEAT 281: The Audit of Bloodlines (Wednesday, Mar 24, 2027 | 5:15 PM)
    # =========================================================================
    move_281 = (
        "Seven hours and forty-five minutes later at five-fifteen misty Wednesday dusk back inside "
        "Langford Hall's coal-warmed walnut study after watching Gareth Pym's oak ridge beam stand "
        "framed against Kent clouds, I sit calmly beside unshielded Clara, Henrik, Vivienne "
        "Hargrave, Beatrice Ashworth, and Dr. Alistair Finch with open hands and zero compulsion "
        "across two hundred and seventeen consecutive beats. Catching the sharp garden-vervain "
        "scent beside Colin Langford's leather-bound eighteen sixty-four diary as he sets Isabel "
        "Morales's Clerkenwell notes flat on the desk, I meet his probing gray eyes without a "
        "flicker of parlor defense as he asks Francis Langford's hardest question about finite "
        "mortal years."
    )
    beat_281: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 281,
            "scene_title": "The Audit of Bloodlines",
            "location_id": "loc_langford_hall_walnut_study",
            "in_world_timestamp": "2027-03-24T17:15:00Z",
            "in_world_day_label": "Wednesday, Mar 24, 2027 -- 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 45 minutes",
            "calendar_check": "Advances monotonically +7h 45m from 2027-03-24T09:30:00Z to 2027-03-24T17:15:00Z (Wednesday dusk; 4 days to Bramwell's March 28 Town Hall, 8 days to April 1).",
            "why_cut_here": "Brings the entire five-season philosophical core straight to the surface without naming any framework: what endures when mortal companions age and bloodlines end -- coercive immortal paternalism, or civic constitutions owned by ordinary free neighbors?",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Colin Langford demands to know what prevents two immortal brothers from drifting back into Season 1 shortcuts fifty years after Walter Hollis and Clara Reid's generation pass; Henrik, Vivienne, and Clara must prove the Tri-Pillar Constitution binds Halvorsen Manor externally rather than relying on romantic promises.",
                    "what_if_they_fail": "Langford rules that Clause Four cannot survive past one mortal lifetime and prepares April 1 termination.",
                    "why_now": "Phase Two of the Kalends of April Origin Audit, eight days before April 1 and four days before Bramwell's March 28 Town Hall.",
                },
                "value_charge_flip": "immortal_legacy: personal_restraint -> structural_civic_permanence_tested",
                "active_opposition_and_clock": "Colin Langford's 18-day Kalends of April Origin Audit (`trg_1864_kalends_april_langford_clause_four_audit`), 8 days to April 1.",
                "someone_behaves_badly": "Colin Langford slices cleanly past sentimentality to name Clara Reid's mortality straight across the table, asking Henrik and Damian what happens fifty years after Clara is buried beside Evelyn Reid.",
            },
            "core_problem": "IS: Personal devotion to Clara Reid and 217 clean turns anchored Damian through one extraordinary winter, yet immortal lifespans outlast every human generation and mortal bloodlines end. SHOULD: Prove that Halvorsen Manor's signed hereditary-veto renunciation and Bramwell's Tri-Pillar Constitution lock accountability permanently into mortal civic institutions rather than immortal willpower.",
            "pressure_and_dilemma": "Facing Clara's finite mortal horizon aloud hurts both brothers deeply, yet flinching away from mortality proves Francis Langford's 1864 warning right.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_POST_275),
            "who_knows_what": {
                "npc_colin_langford": {
                    "knows": [
                        "Isabel Morales's reluctant Clerkenwell testimony confirmed four spotless months without forgiving Creek Tavern",
                        "Gareth Pym cleared his March 24 payroll strictly off UK National Heritage Stage One funds without Halvorsen charity",
                        "Councilman Calvin Briggs escalated Sunday's March 28 Bramwell Town Hall into a three-point public cross-examination",
                    ],
                    "falsely_believes": [
                        "That Bramwell's ordinary voters may still defer reflexively to old family prestige behind closed doors",
                    ],
                    "hides": [
                        "His growing respect for Clara and Henrik's willingness to surrender hereditary power outright",
                    ],
                    "must_not_know": [
                        "What Bernard Troughton's broker trace will uncover next week",
                    ],
                },
            },
            "cause_and_effect": "Because Langford verified Isabel's testimony and Pym's honest wages -> he strikes straight at Francis Langford's deepest question about what outlives mortal generations -> Henrik, Clara, and Vivienne prove that renouncing hereditary veto and putting Bramwell's keys into mortal civic hands is the entire point, driving Langford to test Bramwell Crossing directly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Deliver a generic vampire-hunter speech about monsters never changing.",
                    "original_chosen_reaction": "Ask the hauntingly adult question Francis Langford wrote in 1864: not whether Damian loves Clara tonight, but what stops two immortal brothers from drifting back to dark parlors fifty years after her mortal generation is gone.",
                    "new_light_reframe": "Elevates the final season into profound adult drama about time, mortality, and constitutional legacy.",
                    "voice_fingerprint_check": "Quiet, unsentimental English barrister cadence carrying a century and a half of family ink.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Promise melodramatically that they will stay virtuous forever.",
                    "original_chosen_reaction": "Admit plainly that immortal willpower alone is NOT trustworthy across a century, which is the exact reason he and Damian signed away every hereditary Halvorsen veto forever so ordinary neighbors hold the locks.",
                    "new_light_reframe": "Completes Henrik's five-season arc from guarding secrets behind stone walls to building open civic masonry.",
                    "voice_fingerprint_check": "Grounded older-brother candor, zero preachiness, exact structural metaphors.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "217 clean turns; hearing Clara's mortality spoken aloud cuts deep, yet strengthens rather than weakens his resolve to leave Bramwell clean forever.",
                    "whole_life_pressure": "Eight days to April 1, four days to Bramwell's March 28 Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Langford's antique 1864 diary open beside coal light, Clara's steady unshielded fingers resting lightly over his wrist on the chair arm.",
                        "hearing": "Rain returning softly on Medway glass, Henrik's deep steady voice.",
                        "touch_and_kinesthetics": "Warmth of Clara's hand grounding him without flinching.",
                        "smell": "Coal hearth, old leather, garden vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Walter Hollis laying his 30-year retirement notice beside Vault One in Beat 254."],
                    "emotions": {"surface_emotion": "grave_stillness", "hidden_underlying_emotion": "fierce_determination_to_honor_finite_time"},
                    "needs": ["Leave a civic constitution that outlives immortal solitude and mortal surnames alike"],
                    "intentions": "Meet Langford's question without flinching and back Henrik and Clara completely.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete peace with surrendering hereditary privilege; scarred left shoulder stiff in evening damp.",
                    "whole_life_pressure": "Planning travel logistics if Bramwell's March 28 Town Hall demands their presence.",
                    "sensory_perceptions": {
                        "sight": "Vivienne nodding dry approval across the brass reading lamp.",
                        "hearing": "Langford's quiet clinical honesty.",
                        "touch_and_kinesthetics": "Scarred shoulder resting back against dark oak.",
                        "smell": "Coal smoke and bitter herb.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Signing away the hereditary Halvorsen veto beside Clara's draft in Beat 260."],
                    "emotions": {"surface_emotion": "calm_structural_clarity", "hidden_underlying_emotion": "quiet_gratitude_for_brotherhood"},
                    "needs": ["Show Langford why external civic law beats private immortal oaths"],
                    "intentions": "Answer Francis Langford's 1864 question directly with structural truth.",
                    "internal_monologue": "He is right. A hundred and sixty years taught me better than anyone that two immortals locked behind private walls cannot police themselves forever. Handing Bramwell's locks to ordinary free citizens is the only masonry that lasts.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded clarity; wholly unafraid of hearing her own finite lifespan named aloud.",
                    "whole_life_pressure": "Tracking Tessa Whitmore's Bramwell voter packets ahead of Sunday.",
                    "sensory_perceptions": {
                        "sight": "Langford studying her face expecting discomfort and finding calm parity instead.",
                        "hearing": "Beatrice murmuring quiet agreement from the hearth chair.",
                        "touch_and_kinesthetics": "Damian's steady hand warm beneath her fingers.",
                        "smell": "Coal fire and rain.",
                        "taste": "Clear air.",
                    },
                    "triggered_memories": ["Telling Damian in Beat 255 that ordinary finite years deepen when shared cleanly."],
                    "emotions": {"surface_emotion": "luminous_steadiness", "hidden_underlying_emotion": "quiet_fierce_love"},
                    "needs": ["Prove Bramwell's post-bloodline constitution stands independent of any single lifetime"],
                    "intentions": "Answer Langford's mortality test directly and invite him to judge Bramwell Crossing in daylight.",
                    "internal_monologue": "Yes, my years are finite, just like Walter Hollis's thirty years behind that marble counter. That is why we are building a vault Tessa Whitmore and Calvin Briggs's grandchildren own outright.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. LANGFORD HALL WALNUT STUDY, KENT - DUSK\n\n"
                "Rain patters against leaded glass while coal firelight warms dark shelves. COLIN LANGFORD lays Isabel Morales's Clerkenwell notes beside Francis Langford's open 1864 diary before Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, and DR. ALISTAIR FINCH.\n\n"
                "COLIN LANGFORD\n"
                "Miss Morales vouched reluctantly for four spotless months, and Mr. Gareth Pym bolted honest oak on Kent wages today without a Virginia penny. Now answer Francis Langford's hardest question cleanly, gentlemen. Mr. Henrik Halvorsen buried Nathaniel Hargrave's drowning and Evelyn Reid's timber deed for a hundred sixty-two years out of protective arrogance. Mr. Damian Halvorsen leaned over an archivist's steps in October convinced smooth control outlasted plain truth. Once Clerk Walter Hollis retires, once Miss Reid's mortal generation grows old and lies beside Evelyn Reid, what stops two immortal brothers from drifting back into dark parlors fifty years from now?\n\n"
                "HENRIK\n"
                "Nothing inside our own bloodline, Mr. Langford. If a hundred sixty-three years taught me one plain lesson, it is that immortal willpower behind private walls is terrible collateral. That is precisely why Damian and I signed an irrevocable renunciation of every hereditary Halvorsen veto over Vault One forever. We do not ask Bramwell Crossing to trust our mood in twenty-seventy-seven; we put three hundred ninety-six acres, seven hundred thousand public dollars, and Tessa Whitmore's Chancery Supermajority Lock straight into mortal hands we cannot override! "
                + sc("M", "person_or_agent", "npc_henrik", 25, {"emotional": "unburdened_fraternal_belonging -> serene_post_bloodline_conviction"}, "Henrik answers Francis Langford's mortality test by affirming why external mortal civic law outlasts immortal willpower")
                + "\n\n"
                "CLARA rests her warm fingers lightly across Damian's steady wrist, meeting Langford's cool gray gaze without blinking.\n\n"
                "CLARA\n"
                "Do not whisper around finite mortal years as if they were a weakness, Mr. Langford. Ordinary lifetimes end; honest institutions endure. Neither Reid nor Halvorsen owns Bramwell's future once voters ratify our Tri-Pillar Constitution on May fourth.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Nor does Hargrave blood. Six self-funded courses of lime stone are rising in Goochland with zero heirs behind me, and USPTO Accession One-Zero-Two keeps winter vervain open worldwide forever.\n\n"
                "BEATRICE ASHWORTH\n"
                "And Kent's glasshouse stands beside them on equal Chamber Two footing, paying its own honest ten-year Medway debt with zero Virginia charity.\n\n"
                "COLIN LANGFORD closes Francis Langford's diary slowly, iron poise sharpening into sudden decision.\n\n"
                "COLIN LANGFORD\n"
                "Splendid structural prose in a Kent study, all four of you. Meet me at your coaching inn parlor at eight-ten tonight, Alistair, with Sir Edward on speaker; I am setting my formal Mid-Audit Stipulation before April first closes."
            )
        },
        "player_handoff": {
            "active_dilemma": "Henrik, Clara, Vivienne, and Beatrice answered Francis Langford's deepest mortality test squarely on post-bloodline civic terms, prompting Colin Langford to call an 8:10 PM sitting at the Kent coaching inn parlor to deliver his binding Mid-Audit Stipulation.",
            "prompt": "Meet Colin Langford, Dr. Alistair Finch, Beatrice Ashworth, Vivienne Hargrave, Henrik, and unshielded Clara inside the Kent coaching inn parlor at 8:10 PM Wednesday as Langford delivers his stipulation and Isabel calls urgent from Clerkenwell.",
        },
    }

    # =========================================================================
    # BEAT 282: The Dual-Witness Condition (Wednesday, Mar 24, 2027 | 8:10 PM)
    # PLANTS SEASON 5 ACT II TRIGGER #2: trg_langford_season_one_reckoning_docket
    # =========================================================================
    move_282 = (
        "Two hours and fifty-five minutes later at eight-ten rainy Wednesday night inside the "
        "oak-beamed parlor of our Georgian Kent coaching inn, I stand calmly beside Henrik and "
        "unshielded Clara with open hands and zero compulsion across two hundred and eighteen "
        "consecutive beats while Sir Edward Markham joins live on speakerphone opposite Beatrice "
        "Ashworth, Vivienne Hargrave, and Dr. Alistair Finch. Watching Colin Langford lay a "
        "crimson-sealed Mid-Audit Stipulation squarely onto the oak table right as Isabel Morales's "
        "urgent Clerkenwell wire buzzes across Clara's phone, I listen without a flicker of evasion "
        "as both sides of the Atlantic lock straight into Sunday's Virginia Town Hall."
    )
    beat_282: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 282,
            "scene_title": "The Dual-Witness Condition",
            "location_id": "loc_kent_coaching_inn_parlor",
            "in_world_timestamp": "2027-03-24T20:10:00Z",
            "in_world_day_label": "Wednesday, Mar 24, 2027 -- 8:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 2027-03-24T17:15:00Z to 2027-03-24T20:10:00Z (Wednesday night; 4 days to Bramwell's March 28 Town Hall, 8 days to April 1).",
            "why_cut_here": "Plants Season 5 Act II Trigger #2 (`trg_langford_season_one_reckoning_docket`): Colin Langford announces he is buying his own coach ticket west to inspect Bramwell's March 28 Interim Town Hall in person AND Isabel breaks news that Clive Redfern's clerk just pulled Bramwell's March 28 Town Hall agenda off Virginia feeds to weaponize any municipal dissent inside Court Fourteen on April 1!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Colin Langford demands to witness Bramwell's March 28 Town Hall with his own eyes alongside clean April 1 Kent resolution; Clara and Damian must cross the Atlantic and back inside seven days without letting Clive Redfern weaponize Calvin Briggs's dissent in London.",
                    "what_if_they_fail": "If Bramwell's March 28 Town Hall implodes or folds passively, BOTH Langford's Origin Audit AND Redfern's April 1 High Court stability argument strike simultaneously.",
                    "why_now": "Sunday's March 28 Town Hall sits only 90 hours away across the Atlantic, and April 1 sits 8 days away.",
                },
                "value_charge_flip": "transatlantic_fronts: separate -> violently_interlocked",
                "active_opposition_and_clock": "90 hours to March 28 Bramwell Town Hall + 8 days to April 1 High Court + Clive Redfern's clerk monitoring Virginia municipal feeds.",
                "someone_behaves_badly": "Isabel cuts across Sir Edward Markham's diplomatic shock on speakerphone, reminding everyone coldly that public Virginia agendas sit on public servers and Clive Redfern's chambers read faster than Whitehall committees.",
            },
            "core_problem": "IS: Colin Langford refuses to grade Bramwell Crossing from Kent and insists on flying west to witness Calvin Briggs's March 28 Town Hall himself, while Clive Redfern's clerk just pulled Bramwell's March 28 agenda to use any Virginia municipal fracture against Chamber Two in London on April 1. SHOULD: Split cleanly across both continents -- leaving Beatrice, Markham, Finch, and Brooks holding Kent's April 1 accounting while Clara, Damian, Henrik, Vivienne, and Langford fly west for Sunday's democratic reckoning.",
            "pressure_and_dilemma": "Seven brutal days, two Atlantic flights, zero compulsion on Calvin Briggs or Bernard Troughton, and every public sentence spoken in Bramwell Town Hall echoing straight into London High Court four days later.",
            "active_triggers_and_rules_audit": _audit_triggers(EIGHT_POST_275),
            "who_knows_what": {
                "npc_colin_langford": {
                    "knows": [
                        "Isabel's reluctant Clerkenwell testimony and Gareth Pym's cleared March 24 payroll passed Phase One and Phase Two on English soil",
                        "Councilman Calvin Briggs escalated Sunday's March 28 Town Hall in Bramwell Crossing into a three-point public cross-examination",
                        "He already booked his own economy return ticket to Dulles Friday morning strictly at Langford Charter Trust expense",
                    ],
                    "falsely_believes": [
                        "That Bramwell's ordinary townspeople might fold into polite silence when Halvorsen Manor walks into the room",
                    ],
                    "hides": [
                        "Quiet curiosity to see Francis Langford's `KAL. APR.` chisel mark on Mill Creek's 1864 springhouse stone with his own eyes",
                    ],
                    "must_not_know": [
                        "Who secretly backs Lombard Wharf Factors behind Jersey nominees",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Clive Redfern's junior clerk pulled Bramwell's March 28 Town Hall public agenda off Virginia county servers at 6:00 PM London time",
                        "Redfern intends to cite any Bramwell municipal revolt against Chamber Two on April 1 as proof Beatrice's UK Heritage treaty parity is unstable",
                    ],
                    "falsely_believes": [
                        "That Colin Langford is flying to Virginia purely to inspect county land deeds",
                    ],
                    "hides": [
                        "Her Jersey corporate registry query on Lombard Wharf Factors clears Monday afternoon",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain lore",
                    ],
                },
            },
            "cause_and_effect": "Because Langford refuses to trust parlor assurances without seeing Bramwell's mortal voters govern freely -> he serves `trg_langford_season_one_reckoning_docket` and books his own Friday flight west -> Isabel immediately confirms Redfern's clerk pulled Bramwell's March 28 agenda to weaponize municipal dissent on April 1, forcing a razor-tight two-continent split.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Wait passively in Kent for Clara to bring back a signed certificate.",
                    "original_chosen_reaction": "Announce dryly that he already purchased his own coach ticket to Dulles Friday morning on Langford Trust funds so he can sit in row two of Bramwell Town Hall Sunday and judge Walter Hollis, Tessa Whitmore, and Calvin Briggs with his own eyes.",
                    "new_light_reframe": "Brings the 1864 English co-drafter's descendant straight onto Bramwell Crossing's own Mill Creek stone in a breathtaking Act II climax!",
                    "voice_fingerprint_check": "Dry, self-funded English barrister economy -- 'I travel coach, Miss Reid, and pay my own inn bill.'",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Offer to join the Virginia trip as part of Clara's team.",
                    "original_chosen_reaction": "Refuse to budge an inch from her Clerkenwell London desk because her Jersey corporate trace on Lombard Wharf Factors clears Monday and Fleet Street is where the money trail lives.",
                    "new_light_reframe": "Keeps Isabel fiercely autonomous on London's front while driving Beat 288's bombshell payoff.",
                    "voice_fingerprint_check": "Sharp, impatient bureau-chief cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "218 clean turns; quiet respect for Langford buying his own coach ticket to walk Mill Creek himself.",
                    "whole_life_pressure": "Flying west Friday morning, facing Calvin Briggs Sunday, and returning for April 1 Thursday.",
                    "sensory_perceptions": {
                        "sight": "Langford's crimson-sealed Mid-Audit Stipulation resting on dark Georgian oak, Clara's lit phone vibrating beside Markham's speaker.",
                        "hearing": "Rain drumming hard outside the inn sign, Isabel's rapid Clerkenwell warning cutting through static.",
                        "touch_and_kinesthetics": "Warmth from the coal hearth at his back, hands open and steady.",
                        "smell": "Woodsmoke, rain-wet tweed, bitter garden vervain.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Walter Hollis announcing Safe-Deposit Box Nineteen over the clerk's intercom in Beat 33 -- now Walter will speak freely with zero compulsion."],
                    "emotions": {"surface_emotion": "composed_resolve", "hidden_underlying_emotion": "quiet_pride_in_bramwell_neighbors"},
                    "needs": ["Let Bramwell Crossing speak wholly unforced before Colin Langford Sunday", "Keep Beatrice backed on Kent's accounting front"],
                    "intentions": "Welcome Langford's inspection of Bramwell cleanly without offering him a single favor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Thorough barrister discipline; refuses hearsay when primary observation sits seven hours away by air.",
                    "whole_life_pressure": "Packing his own small leather valise and vervain tin before Friday's Heathrow departure.",
                    "sensory_perceptions": {
                        "sight": "Clara accepting his crimson stipulation without blinking once.",
                        "hearing": "Isabel warning that Redfern's clerk already pulled Bramwell's March 28 Town Hall docket.",
                        "touch_and_kinesthetics": "Dry parchment seal beneath his thumb.",
                        "smell": "Coal fire and rain.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Francis Langford's 1864 journal entry describing Mill Creek limestone under spring thaw."],
                    "emotions": {"surface_emotion": "austere_exactness", "hidden_underlying_emotion": "quiet_anticipation_of_seeing_bramwell_stone"},
                    "needs": ["Verify Bramwell's uncoerced mortal governance directly on March 28"],
                    "intentions": "Serve the Mid-Audit Stipulation cleanly and board Friday morning's Heathrow flight west.",
                    "internal_monologue": "If Clive Redfern's clerks are already reading Bramwell's Sunday agenda, then Sunday afternoon inside that Virginia hall settles both continents at once. Let us see what kind of town Halvorsen Manor really built.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce focus on locking Phase Two glazing and Bernard Troughton's 100p direct stream while the Americans fly home.",
                    "whole_life_pressure": "Gareth Pym's six glaziers waiting on April 1's High Court finish.",
                    "sensory_perceptions": {
                        "sight": "Markham's phone glowing on the table, Vivienne nodding solid understanding across the parlor.",
                        "hearing": "Isabel confirming she stays planted in Clerkenwell chasing Lombard Wharf Factors.",
                        "touch_and_kinesthetics": "Fingers resting briskly atop her Kent accounting ledger.",
                        "smell": "Coal smoke and damp wool.",
                        "taste": "Strong black tea.",
                    },
                    "triggered_memories": ["Watching Gareth Pym bolt the ridge beam plumb against pale blue clouds this morning."],
                    "emotions": {"surface_emotion": "brisk_command", "hidden_underlying_emotion": "deep_solidarity"},
                    "needs": ["Hold Kent and London rock-steady until Clara, Damian, Henrik, Vivienne, and Langford return Tuesday"],
                    "intentions": "Lock Kent's 10-year civic repayment proof alongside Sir Edward Markham, Julian Brooks, and Bernard Troughton.",
                    "internal_monologue": "Go win your own neighbors cleanly in Virginia on Sunday. Alistair, Sir Edward, Julian, and I will have Ashworth Herbarium's revenue ledger bulletproof by the time your plane touches Heathrow.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. KENT COACHING INN PARLOR - NIGHT\n\n"
                "Rain drums past leaded inn glass. COLIN LANGFORD lays a crimson-sealed Mid-Audit Stipulation squarely onto dark oak before Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, and DR. ALISTAIR FINCH as SIR EDWARD MARKHAM and ISABEL connect live on twin speakerphones.\n\n"
                "COLIN LANGFORD\n"
                "Formal Mid-Audit Stipulation under Page Two, Miss Reid, Mr. Halvorsen. Having weighed both Season One's public record and Miss Morales's unbought Clerkenwell account, Langford Charter Trust sets two binding daylight verifications before April first closes. First: Beatrice Ashworth's April first High Court escrow closes cleanly with Kent's tradesmen protected strictly off honest herbarium revenue, zero Virginia charity. Second: Bramwell Crossing's March twenty-eighth Interim Town Hall clears Councilman Calvin Briggs's plain-daylight audit wholly unforced, with retiring Clerk Walter Hollis and Deputy Clerk Tessa Whitmore speaking free on the record. "
                + sc("N", "rule_or_effect", "trg_langford_season_one_reckoning_docket", 100, {"name": "Langford Season One Reckoning & Dual-Witness Transatlantic Docket (8 Days)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_isabel", "npc_clerk_hollis", "npc_calvin_briggs"], "cooldown_or_timer_hours": 192, "condition": "Served March 24 by Colin Langford following his Season 1 audit and Clerkenwell interview: requires (1) clean April 1 Kent High Court settlement honoring Bernard Troughton and Kent's honest 10-year repayment stream with zero Halvorsen charity, AND (2) uncoerced daylight passage of Councilman Calvin Briggs's March 28 Bramwell Interim Town Hall Check witnessed in person by Colin Langford before April 1 termination closes.", "exceptions": ["Cannot alter Bramwell's 396 permanent public acres, $700,000 endowments, USPTO Accession 2027-US-KEW-102, or Chamber One's American harbors", "Vault One remains physically bolted untouched in Virginia"], "hard_invariants": ["Zero Halvorsen compulsion on any Bramwell voter, councilman, clerk, Kent tradesman, or British court officer", "Every Season 1-4 permanent real cost stays wholly intact"], "intensity_driver": "season_5_act_2_trigger_2_langford_dual_witness_march_28_and_april_1_docket"}, "Season 5 Act II Trigger #2 planted: Colin Langford serves his binding Mid-Audit Stipulation linking Bramwell's March 28 Town Hall directly to April 1", trigger_id="trg_langford_season_one_reckoning_docket")
                + "\n\n"
                "COLIN LANGFORD\n"
                "Do not offer me a guest room or airfare, Henrik. I travel economy on Langford Trust funds and pay my own inn bill. I already booked my ticket to Dulles Friday morning so I can sit quiet in row two of Bramwell Town Hall myself and walk Francis Langford's springhouse stone with my own boots.\n\n"
                "ISABEL (V.O.)\n"
                "And before Sir Edward chokes on his tea over transatlantic flights, listen sharp! Public Virginia agendas sit on public county servers, and Clive Redfern's junior clerk reads faster than Whitehall committees! Two hours ago Redfern's clerk pulled Bramwell's March twenty-eighth Town Hall agenda straight off Virginia feeds. If Calvin Briggs triggers a public revolt Sunday, Redfern waves that transcript in Court Fourteen April first claiming Chamber Two's treaty parity is collapsing! "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"knowledge_gained": "redfern_clerk_pulled_bramwell_march_28_town_hall_agenda_for_april_1_leverage"}, "Isabel warns from Clerkenwell that Redfern's clerk pulled Bramwell's March 28 Town Hall agenda to weaponize municipal dissent on April 1")
                + "\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Sharp silk, Redfern. Beatrice, Julian, Alistair, and I hold London and lock Bernard Troughton's direct one-hundred-pence tradesman schedule airtight here so Master Harlowe sees spotless English arithmetic.\n\n"
                "BEATRICE ASHWORTH\n"
                "Go answer your own town square cleanly, Clara; Kent's rafters and books stay steady right under my own eyes until you land back.\n\n"
                "ISABEL (V.O.)\n"
                "And I am staying planted right here at my Clerkenwell desk; my Jersey registry query on Lombard Wharf Factors clears Monday. Go face your own town clean, Clara.\n\n"
                "CLARA\n"
                "Then Friday morning Henrik, Vivienne, Damian, Mr. Langford, and I fly west into Virginia thaw. Sunday we answer Calvin Briggs face to face in daylight, and Tuesday night we fly straight back for Kalends of April."
            )
        },
        "player_handoff": {
            "active_dilemma": "Colin Langford served his binding Dual-Witness Mid-Audit Stipulation (`trg_langford_season_one_reckoning_docket`) and booked his own coach flight west for Sunday's Bramwell Town Hall, while Redfern's clerk pulled Bramwell's agenda to weaponize any Virginia fracture on April 1.",
            "prompt": "Meet Beatrice Ashworth, Gareth Pym, Julian Brooks, and Dr. Alistair Finch at Ashworth Herbarium's conservatory gate at 2:40 PM Thursday before your Friday morning Atlantic crossing back to Virginia.",
        },
    }

    # =========================================================================
    # BEAT 283: Two Continents, One Week (Thursday, Mar 25, 2027 | 2:40 PM)
    # =========================================================================
    move_283 = (
        "Eighteen hours and thirty minutes later at two-forty brisk Thursday afternoon beside "
        "Ashworth Herbarium's iron conservatory gate in Kent with seven days remaining until "
        "Kalends of April, I load two wool satchels into our Heathrow hire car beside Henrik, "
        "unshielded Clara, and Vivienne Hargrave with empty hands and zero compulsion across two "
        "hundred and nineteen consecutive beats. Dropping my gaze politely off unshielded master "
        "glazier Gareth Pym as his six joiners test wind-bracing along Beatrice's newly framed oak "
        "roof, I pause calmly while Beatrice, Julian Brooks, and Dr. Alistair Finch lock down "
        "Kent's seven-day defense ahead of our dawn flight west alongside Colin Langford."
    )
    beat_283: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 283,
            "scene_title": "Two Continents, One Week",
            "location_id": "loc_ashworth_herbarium_yard_kent",
            "in_world_timestamp": "2027-03-25T14:40:00Z",
            "in_world_day_label": "Thursday, Mar 25, 2027 -- 2:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 30 minutes",
            "calendar_check": "Advances monotonically +18h 30m from 2027-03-24T20:10:00Z to 2027-03-25T14:40:00Z (Thursday afternoon; 3 days to March 28 Bramwell Town Hall, 7 days to April 1).",
            "why_cut_here": "Locks down the Kent/London flank cleanly before crossing west: Beatrice's 10-year civic repayment schedule + Bernard Troughton's direct payout proof stay airtight under Markham/Brooks/Finch, Vivienne checks in on her self-funded course six in Goochland, and Colin Langford arrives punctual with his battered tweed valise.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Ashworth and Julian Brooks want ironclad coordination across seven tight days so Kent's April 1 High Court books and Virginia's March 28 Town Hall reinforce rather than undermine each other.",
                    "what_if_they_fail": "Either Kent's Phase Two glazing stalls under Redfern's priority accounting challenge or Bramwell's Town Hall splinters in front of Colin Langford.",
                    "why_now": "Seven days to April 1; dawn Heathrow flight leaves in sixteen hours.",
                },
                "value_charge_flip": "atlantic_distance: obstacle -> coordinated_two_front_craft",
                "active_opposition_and_clock": "7 days to April 1 High Court & Kalends of April; 3 days to March 28 Bramwell Town Hall; Lombard Wharf Factors active in London.",
                "someone_behaves_badly": "Beatrice crisply refuses Vivienne's half-joking offer to stay behind for Kent's accounting review, reminding Vivienne that Alderbrook's course six and Bramwell's voters need her standing upright in Virginia.",
            },
            "core_problem": "IS: Seven days separate two simultaneous reckonings across an ocean -- Kent's £180,000 Medway priority accounting in London and Calvin Briggs's March 28 plebiscite check in Bramwell Crossing. SHOULD: Trust equal peers on both shores so nobody plays patron or savior.",
            "pressure_and_dilemma": "Leaving Beatrice alone to face Clive Redfern's pre-April 1 accounting crunch tests true peer trust, just as bringing Colin Langford straight into Calvin Briggs's Town Hall puts every Virginia seam under floodlights.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_POST_282),
            "who_knows_what": {
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Gareth Pym's six Kent joiners finished wind-bracing the oak rafters cleanly on UK National Heritage Stage One funds",
                        "Bernard Troughton confirmed this morning he is signing a joint creditor support sheet with Sir Edward Markham demanding direct 100p Kent civic-receiver repayment",
                    ],
                    "falsely_believes": [
                        "That Lombard Wharf Factors backed off permanently after Troughton tore up their letter",
                    ],
                    "hides": [
                        "A quiet ache seeing Vivienne leave Kent just as both botanists became true equals",
                    ],
                    "must_not_know": [
                        "That Lombard Wharf Factors is quietly trying to buy out two OTHER small domestic creditors behind Troughton's back",
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Both Kew Gardens and USDA Beltsville mirrors for USPTO Accession 2027-US-KEW-102 stay certified green",
                        "Ashworth Herbarium's botanical seed-exchange and archival revenue contracts fully cover its honest 10-year Medway Glazing repayment without outside subsidy",
                    ],
                    "falsely_believes": [
                        "That Redfern's priority accounting challenge is strictly a dry spreadsheet battle",
                    ],
                    "hides": [
                        "Quiet fatigue from flying three transatlantic legs since December",
                    ],
                    "must_not_know": [
                        "Vampire biology or vervain compulsion lore",
                    ],
                },
            },
            "cause_and_effect": "Because Langford served his Dual-Witness Stipulation and Redfern's clerk pulled Bramwell's Sunday agenda -> Beatrice, Brooks, Finch, and Markham lock down Kent's 10-year civic repayment proof and Bernard Troughton's direct support sheet -> Clara, Damian, Henrik, Vivienne, and Langford depart cleanly for Friday's Heathrow crossing back to Virginia.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Deliver a sentimental farewell hug at the garden gate.",
                    "original_chosen_reaction": "Hand Vivienne a crisp pruning note for Alderbrook's transplanted Kent rhizomes, remind Henrik dryly to keep his wallet shut over the Atlantic, and confirm Bernard Troughton is signing Sir Edward's direct 100p schedule tomorrow.",
                    "new_light_reframe": "Highlights the unsentimental, equal-craft dignity uniting both botanists.",
                    "voice_fingerprint_check": "Crisp Kent naturalist voice, practical botanical precision, warm dry wit.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Sit stiffly silent in the back seat acting sinister.",
                    "original_chosen_reaction": "Arrive punctual with a worn tweed valise and a thermos of garden vervain, complimenting Gareth Pym's oak joinery honestly before reminding Clara he expects zero special seating in Bramwell Town Hall.",
                    "new_light_reframe": "Shows Langford's authentic fairness: severe on principles, deeply appreciative of honest mortal craft.",
                    "voice_fingerprint_check": "Measured Medway barrister dryness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "219 clean turns; genuine quiet eagerness to see Virginia thaw and their own stone house tomorrow night.",
                    "whole_life_pressure": "Seven days to Kalends of April; two oceans to bridge cleanly.",
                    "sensory_perceptions": {
                        "sight": "Gareth Pym's oak roof grid framed sharp against bright Kent sky, Colin Langford walking up the gravel carrying a battered leather valise.",
                        "hearing": "Wood saws humming cleanly, Julian Brooks rattling off Kew mirror metrics.",
                        "touch_and_kinesthetics": "Heavy wool satchel leather warm in his hand.",
                        "smell": "Sawdust, wet Kent ivy, damp gravel.",
                        "taste": "Clean country air.",
                    },
                    "triggered_memories": ["Standing on Halvorsen Manor's west portico in Beat 263 watching Russell Dalton's creek-buffer saplings before crossing east."],
                    "emotions": {"surface_emotion": "steady_readiness", "hidden_underlying_emotion": "quiet_longing_for_home_soil"},
                    "needs": ["Get Clara, Henrik, Vivienne, and Langford cleanly west for Sunday's Town Hall"],
                    "intentions": "Stow the bags calmly and trust Beatrice and Sir Edward to hold Kent until Tuesday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Eager to lay eyes on her self-funded course six masonry in Goochland Saturday before Sunday's Town Hall.",
                    "whole_life_pressure": "Foreman texted asking for her mortar-cap signoff Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Her three transplanted Appalachian frost-vervain cuttings thriving rich green behind Beatrice's cold-frame sash.",
                        "hearing": "Beatrice teasing Henrik one last time about his bolted checkbook.",
                        "touch_and_kinesthetics": "Thomas Hargrave's Alloy Pour Three ward-key resting safely inside her zipped satchel.",
                        "smell": "Fresh oak shavings and rich potting soil.",
                        "taste": "Crisp English tea.",
                    },
                    "triggered_memories": ["Cutting yellow USDA plastic off Alderbrook's iron gate beside Beatrice in Beat 237."],
                    "emotions": {"surface_emotion": "crisp_equal_warmth", "hidden_underlying_emotion": "fierce_pride_in_both_glasshouses"},
                    "needs": ["Inspect course six in Goochland Saturday", "Stand beside Clara at Sunday's Bramwell Town Hall"],
                    "intentions": "Accept Beatrice's pruning notes and leave Kent in capable hands.",
                    "internal_monologue": "Beatrice does not need anybody holding her elbow in Court Fourteen, and my foreman needs my eyes on course six Saturday. Seven days until we finish both roofs clean.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Quietly impressed watching an eight-house transatlantic compact function without Whitehall micromanagement.",
                    "whole_life_pressure": "Keeping Whitehall's Permanent Secretary briefed ahead of April 1.",
                    "sensory_perceptions": {
                        "sight": "Langford's worn coach valise resting beside Henrik's canvas bag.",
                        "hearing": "Gareth Pym calling down steady greetings from the wind-bracing.",
                        "touch_and_kinesthetics": "Leather portfolio tucked neat under his arm.",
                        "smell": "Fresh timber and Kent breeze.",
                        "taste": "Dry chamomile.",
                    },
                    "triggered_memories": ["Standing in Virginia snow beside Bramwell's springhouse stone in Beat 252 uncovering Kalends of April."],
                    "emotions": {"surface_emotion": "urbane_oxford_calm", "hidden_underlying_emotion": "guarded_hope"},
                    "needs": ["Hold Whitehall and Kent's April 1 books clean while Langford observes Virginia"],
                    "intentions": "See the travelers cleanly off and return straight to Sir Edward Markham's chambers.",
                    "internal_monologue": "Colin Langford buying his own coach seat to listen to a Virginia town councilman is the best sign Whitehall could have prayed for. Keep Monday's books spotless, Beatrice.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ASHWORTH HERBARIUM CONSERVATORY GATE, KENT - AFTERNOON\n\n"
                "Wind-braced oak rafters gleam above 1840s brick where GARETH PYM waves once from the ridge. BEATRICE ASHWORTH hands VIVIENNE HARGRAVE a folded botanical slip beside JULIAN BROOKS, DR. ALISTAIR FINCH, unshielded CLARA, HENRIK, and empty-handed Damian as COLIN LANGFORD walks punctual up the gravel with a worn tweed valise.\n\n"
                "BEATRICE ASHWORTH\n"
                "Stop offering to miss Goochland course six for my spreadsheets, Vivienne! Your foreman needs your plumb eye Saturday, and my own books stand square. Bernard Troughton rang Sir Edward at noon agreeing to co-sign our direct one-hundred-pence Kent civic-receiver repayment schedule for Master Harlowe! Keep your wallet bolted shut over the Atlantic, Henrik Halvorsen, and bring me back a clean Virginia ballot!\n\n"
                "JULIAN BROOKS\n"
                "Verified both Kew and USDA Beltsville mirrors green this morning, Clara, and our certified Chamber Two seed-exchange contracts cover every quarterly pound of Beatrice's ten-year Medway repayment without one outside penny. Redfern's institutional accountants will not find a loose shilling.\n\n"
                "ALISTAIR FINCH\n"
                "Sir Edward and I stay anchored in London with Beatrice and Miss Morales at her Clerkenwell desk. Mind your jet lag, Colin; Virginia mountain air runs sharper than Medway drizzle.\n\n"
                "COLIN LANGFORD sets his worn tweed valise neatly beside the car boot, glancing up once at Gareth Pym's straight oak ridge beam.\n\n"
                "COLIN LANGFORD\n"
                "Solid mortise work up there, Dr. Ashworth; Francis would have approved of every peg. And spare yourself any special seating inside Bramwell Town Hall Sunday, Miss Reid. I booked a plain room at your Blue Ridge Inn on Langford Trust funds, and I intend to sit quiet in row two while Councilman Calvin Briggs speaks his piece. "
                + sc("M", "person_or_agent", "npc_colin_langford", 25, {"location": "kent_en_route_heathrow_to_virginia", "emotional": "austere_fairness_grounded_in_craft"}, "Colin Langford appreciates Gareth Pym's honest Kent joinery and departs strictly on his own funds to observe Bramwell Crossing's March 28 Town Hall")
                + "\n\n"
                "HENRIK\n"
                "Our eighty-four-acre north-orchard springhouse trail stands open to every neighbor whenever you want to inspect eighteen sixty-four stone Saturday afternoon, Mr. Langford. Bring sturdy boots for the creek thaw.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Hold the line until Tuesday night, Beatrice; I check my Goochland course six Saturday morning, stand beside Clara Sunday afternoon, and we land back at Heathrow Wednesday morning straight for Court Fourteen.\n\n"
                "CLARA\n"
                "Seven days to Kalends of April across two continents, Beatrice, and Tessa Whitmore has all fifty plain-English London copies waiting on Main Street. Ring us the second Isabel's Jersey trace clears Monday, and tell Gareth those oak rafters look built for another century."
            )
        },
        "player_handoff": {
            "active_dilemma": "Kent's April 1 flank is locked safely under Beatrice, Sir Edward Markham, Julian Brooks, and Alistair Finch while Isabel holds Clerkenwell; Friday's Atlantic flight carries Clara, Damian, Henrik, Vivienne, and Colin Langford straight home to Bramwell Crossing ahead of Sunday's March 28 Town Hall.",
            "prompt": "Cross back over the Atlantic into Virginia spring rain at 10:30 PM Friday upstairs inside Halvorsen Manor's familiar firelit bedroom beside unshielded Clara, reaching 220 consecutive zero-compulsion turns.",
        },
    }

    # =========================================================================
    # BEAT 284: Home Soil, Clear Pulse (Friday, Mar 26, 2027 | 10:30 PM)
    # INTIMACY BEAT #2 OF CHUNK 20 -- NON-GRAPHIC SOFT-EROTIC SENSUAL PROSE (50/50 BALANCE!)
    # =========================================================================
    move_284 = (
        "Thirty-one hours and fifty minutes across the Atlantic flight west to ten-thirty quiet "
        "Friday night upstairs inside Halvorsen Manor's firelit bedroom, reaching two hundred and "
        "twenty consecutive turns without compelling a single living soul while Virginia spring "
        "rain taps familiar leaded panes over our three hundred ninety-six thawing public acres "
        "and Henrik sleeps peacefully downstairs after dropping Colin Langford at the Blue Ridge "
        "Inn and waving Vivienne east toward Goochland's course six. Hanging my travel coat neatly "
        "inside our oak wardrobe, I cross unhurriedly to unshielded Clara beside the warm stone "
        "hearth, slide both gentle palms smoothly along her waist, and tell her softly that after "
        "three weeks across an ocean, hearing Mill Creek rain on our own glass feels like finally "
        "breathing whole."
    )
    beat_284: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 284,
            "scene_title": "Home Soil, Clear Pulse",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-03-26T22:30:00Z",
            "in_world_day_label": "Friday, Mar 26, 2027 -- 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "31 hours 50 minutes",
            "calendar_check": "Advances monotonically +31h 50m from 2027-03-25T14:40:00Z to 2027-03-26T22:30:00Z (Friday night back in Bramwell Crossing, Virginia; 2 days to Sunday's March 28 Town Hall, 6 days to April 1).",
            "why_cut_here": "Delivers Chunk 20's second consenting adult intimacy beat as patient, non-graphic soft-erotic adult sensual prose (balancing Beat 278's crisp HBO fade-to-black cleanly 50/50!), marking 220 unbroken zero-compulsion turns back on home soil before Bramwell's decisive weekend.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara claim one unhurried, deeply physical night home inside Halvorsen Manor after three weeks of London courts and Atlantic crossings.",
                    "what_if_they_fail": "Letting transatlantic urgency crowd out the actual chosen home they spent five seasons building.",
                    "why_now": "220 consecutive zero-compulsion turns; first night back in Virginia before Saturday's Archive review and Sunday's March 28 Town Hall.",
                },
                "value_charge_flip": "transatlantic_exhaustion: travel_worn -> deeply_rooted_home_devotion",
                "active_opposition_and_clock": "40 hours to Calvin Briggs's March 28 Interim Town Hall Check; 6 days to April 1 in London.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow Colin Langford inspects Vault One and walks Mill Creek's springhouse trail before Sunday's packed Bramwell Town Hall, yet tonight they are finally standing back inside the quiet home they earned without shortcuts. SHOULD: Savor unhurried, unshielded closeness fully in the present before the final spring sprint.",
            "pressure_and_dilemma": "Finite mortal nights are precious precisely because tomorrow's ballots and April courtrooms never stop knocking.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_POST_282),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Vault One, Vault Two's retired locket, Deed Book C, and County Asset Tag 409 stayed untouched under Tessa Whitmore, Walter Hollis, and Sheriff Harlan",
                        "Colin Langford checked quietly into the Blue Ridge Inn tonight and meets them at Founders' Archive at 10:15 AM tomorrow",
                        "Vivienne drove straight east to Goochland to inspect her self-funded course six stonework before returning Saturday afternoon",
                    ],
                    "falsely_believes": [
                        "That Calvin Briggs's three-point Town Hall challenge will focus primarily on financial liability rather than also reviving Season 1's November controversies",
                    ],
                    "hides": [
                        "Pure, unguarded joy at waking up in Virginia rain beside Damian again",
                    ],
                    "must_not_know": [
                        "The exact Jersey corporate owner behind Lombard Wharf Factors",
                    ],
                },
            },
            "cause_and_effect": "Because they crossed the Atlantic to answer Bramwell Crossing face to face -> arriving home triggers 220 turns of earned, unshielded sensual presence beside their own oak hearth -> both step clear-eyed into Saturday's Founders' Archive and Mill Creek walk with Colin Langford.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Use melodramatic romance tropes or stock body clichés.",
                    "original_chosen_reaction": "Greet their return with grounded wry tenderness over Colin Langford unpacking his vervain thermos at the Blue Ridge Inn, then draw Damian into unhurried, non-graphic sensual closeness in warm amber hearthlight -- lips, throat, collarbone, warm skin, steady restraint.",
                    "new_light_reframe": "Completes Chunk 20's exact 50/50 adult intimacy pacing (Beat 278 crisp fade-to-black + Beat 284 non-graphic sensual prose) with zero stock clichés and zero rolling lexicon tics.",
                    "voice_fingerprint_check": "Unmistakable Clara Reid warmth: sharp local humor sliding seamlessly into fearless, sovereign intimacy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "220 consecutive clean turns; deep unhurried devotion anchored in home hearthlight.",
                    "whole_life_pressure": "Saturday 10:15 AM Founders' Archive check with Tessa Whitmore, Walter Hollis, and Colin Langford.",
                    "sensory_perceptions": {
                        "sight": "Virginia spring rain glazing dark leaded panes, amber oak coals glowing across familiar walnut wainscoting.",
                        "hearing": "Rain murmuring over cedar eaves, soft crackle of seasoned oak logs.",
                        "touch_and_kinesthetics": "Warmth of Clara's waist and ribs beneath gentle palms, soft wool easing off her shoulder.",
                        "smell": "White-oak woodsmoke, rain-soaked Blue Ridge cedar, warm skin.",
                        "taste": "Soft warmth on her mouth and collarbone.",
                    },
                    "triggered_memories": ["Their first unshielded night upstairs in Beat 26 -- now 220 clean turns deep with zero armor left."],
                    "emotions": {"surface_emotion": "unhurried_devoted_warmth", "hidden_underlying_emotion": "deep_gratitude_for_home"},
                    "needs": ["Hold Clara in unhurried, patient closeness before Sunday's Town Hall"],
                    "intentions": "Savor every unforced breath beside Clara in firelight until morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unshielded, sovereign, and deeply comforted by being home inside Halvorsen Manor.",
                    "whole_life_pressure": "Tessa Whitmore's 10:15 AM briefing and Sunday's 2:00 PM packed Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Amber hearth glow softening Damian's dark collar and quiet stillness.",
                        "hearing": "Familiar Virginia rain against the eaves above Mill Creek.",
                        "touch_and_kinesthetics": "His warm palms steady along her waist and spine, his lips tracing gently along her jaw and collarbone.",
                        "smell": "Oak smoke, mountain rain, clean linen.",
                        "taste": "Quiet evening heat.",
                    },
                    "triggered_memories": ["Watching Damian stand empty-handed across London, Kent, and Virginia without once reaching for a shortcut."],
                    "emotions": {"surface_emotion": "radiant_chosen_tenderness", "hidden_underlying_emotion": "deep_unshakeable_belonging"},
                    "needs": ["Claim tonight wholly for the two of them on home soil"],
                    "intentions": "Draw Damian slowly into unhurried closeness beside the oak fire.",
                    "internal_monologue": "Two hundred and twenty straight turns, an English barrister sleeping down at the Blue Ridge Inn, and our own Virginia rain singing on the eaves. Tonight belongs completely to us.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Virginia spring rain murmurs past leaded panes over all 396 thawing public acres while oak logs glow amber inside the stone hearth. Unshielded CLARA leans effortlessly into Damian's steady palms, sliding both warm hands smoothly up to unfasten his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "Admit it cleanly, Mr. Halvorsen: watching austere Colin Langford unpack his little brass vervain thermos at the Blue Ridge Inn desk while Henrik carried his own tweed valise upstairs was worth every hour on that Heathrow plane. Two hundred and twenty consecutive turns without forcing a single living mind, and we are finally standing back inside our own house listening to Mill Creek rain. Come here. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "anchored_214_beat_season_one_parity -> radiant_220_beat_homecoming_devotion"}, "Clara welcomes Damian home to Virginia soil in radiant, unshielded parity across 220 clean turns")
                + "\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his lips in a slow, lingering kiss full of quiet heat and unhurried certainty.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this soft wool slips easy off my shoulder. Tomorrow morning Tessa Whitmore opens the public comment log, Colin Langford walks our springhouse stone, and Sunday Calvin Briggs tests every clause we wrote in daylight. Tonight I want only your mouth moving unhurriedly along my jaw and throat while Virginia rain hushes every road outside.\n\n"
                "Amber firelight glides softly across warm skin as Damian's lips trace in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide slowly down his spine. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "serene_214_beat_unarmored_parity -> deep_220_beat_home_soil_devotion"}, "Damian meets unshielded Clara in patient, non-graphic sensual closeness back home in Virginia across 220 clean turns")
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the oak fire settles low and our own hillside sleeps outside these shutters. Zero brass lockets resting cold between us, zero hollow parlor tricks, zero oceans left to cross before sunrise. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn adults who earned every honest inch of this home. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as amber hearthlight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After 220 consecutive zero-compulsion turns and a quiet homecoming night in Virginia rain, Colin Langford arrives at Founders' Archive at 10:15 AM Saturday to inspect Vault One and Tessa Whitmore's public plebiscite ledger before Sunday's March 28 Town Hall.",
            "prompt": "Step into Founders' Archive Reading Room at 10:15 AM Saturday beside unshielded Clara, Henrik, and Colin Langford as Tessa Whitmore, retiring Clerk Walter Hollis, Sheriff Cole Harlan, and Investigator Martin Galloway lay Calvin Briggs's three-point Town Hall challenge straight onto the oak table.",
        },
    }

    return [
        (move_281, beat_281),
        (move_282, beat_282),
        (move_283, beat_283),
        (move_284, beat_284),
    ]


def _build_chunk_20_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 285-288 (Fifty Plain-English Copies, The English Barrister Walks Mill Creek, March Twenty-Eighth in Plain Daylight, Seventy-Two Hours to Kalends of April)."""

    # =========================================================================
    # BEAT 285: Fifty Plain-English Copies (Saturday, Mar 27, 2027 | 10:15 AM)
    # =========================================================================
    move_285 = (
        "Eleven hours and forty-five minutes across the fade-to-black to ten-fifteen bright Saturday "
        "morning inside Bramwell Crossing's sunlit Founders' Archive Reading Room, I step quietly "
        "past the oak counter beside Henrik, unshielded Clara, and newly arrived Colin Langford "
        "with both hands open and zero compulsion across two hundred and twenty-one consecutive "
        "beats. Dropping my eyes politely off wholly unshielded Senior Deputy Clerk Tessa Whitmore "
        "and retiring Clerk Walter Hollis as they display untouched Vault One and oiled County "
        "Asset Tag four-oh-nine beside Sheriff Cole Harlan and Investigator Martin Galloway, I "
        "listen calmly as Tessa lays Councilman Calvin Briggs's three-point Sunday challenge onto "
        "the oak blotter."
    )
    beat_285: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 285,
            "scene_title": "Fifty Plain-English Copies",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-03-27T10:15:00Z",
            "in_world_day_label": "Saturday, Mar 27, 2027 -- 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 45 minutes",
            "calendar_check": "Advances monotonically +11h 45m from 2027-03-26T22:30:00Z to 2027-03-27T10:15:00Z (Saturday morning; 27h 45m to Sunday's March 28 Town Hall, 5 days to April 1).",
            "why_cut_here": "Re-anchors every permanent Virginia cost intact (Vault One untouched, County Asset Tag 409 oiled, Galloway's quiet $14 radiator, Celeste Bain entering month three spotless, Russell Dalton's budding saplings) while introducing unawed civil servant Tessa Whitmore directly to austere Colin Langford ahead of Sunday's Town Hall.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa Whitmore wants Clara and Colin Langford to face Councilman Calvin Briggs's exact three-point challenge honestly without expecting county staff to shelter Halvorsen Manor; Langford wants to test whether Bramwell's civil service is truly sovereign.",
                    "what_if_they_fail": "If anyone dismisses Briggs's three-point docket tomorrow, Bramwell voters freeze Vault One into five partisan council seats.",
                    "why_now": "Twenty-eight hours before Sunday's March 28 Interim Town Hall Plebiscite Check.",
                },
                "value_charge_flip": "local_custody: assumed_routine -> sharpened_civil_service_accountability",
                "active_opposition_and_clock": "28 hours to Councilman Calvin Briggs's March 28 Interim Town Hall; 5 days to April 1 in London.",
                "someone_behaves_badly": "Tessa Whitmore refuses to let Colin Langford step behind her clerk's rail without signing the standard public visitor log like any out-of-state tourist, crisply informing an English Queen's-Bench-trained barrister that Virginia statutes do not bow to London crests.",
            },
            "core_problem": "IS: Bramwell voters read all fifty plain-English copies of Pages One and Two, and Councilman Calvin Briggs circulated three hard, legitimate public questions about London liability, November's old controversies, and why an unelected English trustee is sitting in row two tomorrow. SHOULD: Answer every single democratic question plainly in daylight without a shred of evasion.",
            "pressure_and_dilemma": "Even Colin Langford's physical presence in Bramwell feeds Calvin Briggs's suspicion of outside aristocratic meddling unless Langford stays strictly a quiet public observer.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_POST_282),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "All fifty plain-English packets of Whitehall's certified Pages One and Two were checked out and read by Bramwell voters over the past two weeks",
                        "Councilman Calvin Briggs filed a formal three-point public question list for Sunday 2:00 PM Town Hall: London financial reach, November 2026's old controversies, and outside English trustee presence",
                        "Master Harlowe's March 15 dismissal order proves London cannot touch Bramwell's 396 public acres or $700,000 endowments",
                    ],
                    "falsely_believes": [
                        "That Colin Langford is merely a stiff British historic-trust barrister inspecting an antique county parchment",
                    ],
                    "hides": [
                        "Quiet pleasure watching an austere London barrister wait his turn behind her brass rail to sign a county visitor book",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain immunity",
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Celeste Bain cleared month two and entered month three of her 12-month Bahamian Bar probation spotless",
                        "Simon Pritchard's Richmond plea dates hold steady and his quiet $14 bled Blue Ridge radiator has not clanked once in two months",
                    ],
                    "falsely_believes": [
                        "That Calvin Briggs's Town Hall challenge is purely domestic small-town skepticism rather than also being monitored by Clive Redfern's London clerk",
                    ],
                    "hides": [
                        "Genuine respect for Tessa Whitmore's no-nonsense backbone beside Walter Hollis",
                    ],
                    "must_not_know": [
                        "Lombard Wharf Factors' Jersey parent until Isabel breaks it Monday",
                    ],
                },
            },
            "cause_and_effect": "Because Langford flew west to verify whether Bramwell's mortal governance stands genuinely independent -> Tessa Whitmore enforces strict Virginia visitor protocol straight on Langford himself and lays out Briggs's three-point Town Hall challenge -> Langford registers quiet approval at seeing an unbought municipal clerk who bows neither to Halvorsen Manor nor to London.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Treat the visiting English barrister with impressed small-town deference.",
                    "original_chosen_reaction": "Stop Colin Langford calmly at the brass rail, slide him the ordinary blue visitor sign-in clipboard, and hand him Calvin Briggs's three-point Town Hall challenge pointing out that Briggs already spotted his name on the Blue Ridge Inn register.",
                    "new_light_reframe": "Proves directly to Colin Langford that Bramwell's next-generation civil service is genuinely unbought and fearless.",
                    "voice_fingerprint_check": "Crisp Virginia Deputy Clerk efficiency -- zero awe, exact statutory citations.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Stay silent in the background letting Clara handle everything.",
                    "original_chosen_reaction": "Chuckle warmly at Tessa making an English barrister sign the public log, confirm Vault One and County Asset Tag 409 stayed untouched, and announce quietly he intends to take the Town Hall microphone himself tomorrow after thirty years behind this counter.",
                    "new_light_reframe": "Sets up Walter Hollis's deeply earned Season 1->5 civic testimony in Beat 287.",
                    "voice_fingerprint_check": "Warm, proud thirty-year county clerk cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "221 clean turns; amused warmth watching Tessa Whitmore hold Colin Langford strictly behind her brass rail.",
                    "whole_life_pressure": "Afternoon Mill Creek walk with Langford before Sunday's 2:00 PM Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Untouched steel Vault One door, oiled County Asset Tag 409, fifty well-thumbed plain-English packets in the public tray.",
                        "hearing": "Tessa tapping her ballpoint cleanly on the visitor log, Galloway's dry Virginia drawl.",
                        "touch_and_kinesthetics": "Hands open and relaxed beside Clara's shoulder.",
                        "smell": "Cedar vault shelves, fresh rain outside, faint garden vervain from Langford's pocket.",
                        "taste": "Morning coffee.",
                    },
                    "triggered_memories": ["Walter Hollis nervously clutching his rubber stamp in Beat 31 -- now standing tall beside the successor he trained."],
                    "emotions": {"surface_emotion": "quiet_amusement", "hidden_underlying_emotion": "deep_pride_in_bramwell_civil_service"},
                    "needs": ["Keep zero compulsion spotless", "Let Tessa, Walter, and Bramwell shine naturally"],
                    "intentions": "Stand back cleanly and let Tessa Whitmore run her own archive floor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Iron civil-service pride; treats every visitor equally whether they own a hilltop manor or a Kent estate.",
                    "whole_life_pressure": "Printing certified copies of Master Harlowe's March 15 dismissal order before Sunday's Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Langford's tailored English tweed stopping smoothly behind her brass rail.",
                        "hearing": "Walter chuckling softly beside Vault One.",
                        "touch_and_kinesthetics": "Crisp yellow three-point challenge sheet under her thumb.",
                        "smell": "Paper, cedar, clean winter floor soap.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Catching the Virginia Code 15.2 gap in Clara's draft in Beat 260."],
                    "emotions": {"surface_emotion": "crisp_impartial_command", "hidden_underlying_emotion": "quiet_determination_to_win_on_merit"},
                    "needs": ["Keep tomorrow's Town Hall grounded strictly in certified statutory fact"],
                    "intentions": "Hand Clara and Langford Calvin Briggs's three-point list and prepare Master Harlowe's certified dismissal.",
                    "internal_monologue": "Nice tweed coat, Mr. Langford, and you still sign line fourteen of Bramwell County's public visitor book like everybody else. Tomorrow we answer Calvin Briggs straight off the law.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely disarmed in the best way by seeing Tessa Whitmore hold a brass rail against him without blinking.",
                    "whole_life_pressure": "Walking Francis Langford's 1864 springhouse stone at 3:40 PM today.",
                    "sensory_perceptions": {
                        "sight": "Vault One double-bolted, County Asset Tag 409 gleaming oiled, Tessa's unimpressed gaze.",
                        "hearing": "Walter Hollis's quiet announcement that he will testify freely tomorrow.",
                        "touch_and_kinesthetics": "Ordinary county ballpoint pen clicking cleanly in his gloved hand.",
                        "smell": "Cedar archival shelves and damp Virginia thaw.",
                        "taste": "Bitter vervain from breakfast.",
                    },
                    "triggered_memories": ["Francis Langford writing that a good county clerk is worth ten hereditary lords."],
                    "emotions": {"surface_emotion": "dry_composed_surprise", "hidden_underlying_emotion": "deep_grudging_approval"},
                    "needs": ["Sign the public log respectfully", "Inspect Mill Creek's 1864 stone this afternoon"],
                    "intentions": "Observe without interfering and prepare to walk Halvorsen Manor's public river trail at 3:40 PM.",
                    "internal_monologue": "She stopped me at the brass rail and handed me a county ballpoint like I was a visiting surveyor. Francis would have hired Miss Whitmore on the spot.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "Spring sun brightens untouched Vault One and oiled County Asset Tag 409. TESSA WHITMORE halts COLIN LANGFORD smoothly behind the brass clerk's rail with a blue visitor clipboard beside CLERK WALTER HOLLIS, SHERIFF COLE HARLAN, INVESTIGATOR GALLOWAY, unshielded CLARA, HENRIK, and empty-handed Damian.\n\n"
                "TESSA WHITMORE\n"
                "Hold right behind the brass rail, Mr. Langford, and sign line fourteen of Bramwell County's public visitor log first. Virginia statutes treat English trust barristers and local farmers on the exact same sheet. Vault One, Vault Two's retired brass locket, Deed Book C, and Asset Tag four-oh-nine stayed double-bolted untouched the entire time you were across the ocean. "
                + sc("M", "person_or_agent", "npc_tessa_whitmore", 50, {"location": "founders_archive_reading_room", "emotional": "crisp_unawed_civil_service_command"}, "Tessa Whitmore enforces strict Virginia visitor protocol straight on Colin Langford without a flicker of deference")
                + "\n\n"
                "COLIN LANGFORD signs neatly with the county ballpoint, dry amusement touching his gray gaze.\n\n"
                "COLIN LANGFORD\n"
                "Splendidly kept rail, Miss Whitmore. Francis Langford would have approved.\n\n"
                "CLERK HOLLIS\n"
                "Told you she earned my chair cleanly, Clara. All fifty plain-English copies of Whitehall's Page One and Page Two went straight into neighbors' hands over the last two weeks, and tomorrow at two o'clock I am stepping up to that Town Hall microphone myself to put my thirty years behind Tessa's Chancery Supermajority Lock.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Quick house update from my quiet fourteen-dollar radiator desk too: Nassau confirmed Counselor Celeste Bain enters month three of her twelve-month bar probation spotless, and Simon Pritchard's Richmond plea dates hold solid. Now let Tessa read Calvin Briggs's paper.\n\n"
                "TESSA WHITMORE slides a crisp yellow three-point sheet squarely onto the oak table.\n\n"
                "TESSA WHITMORE\n"
                "Councilman Briggs read both London pages carefully and posted three sharp public questions for Sunday's two PM Interim Check: first, whether London's April first High Court contest can ever attach Bramwell's three hundred ninety-six public acres or seven-hundred-thousand-dollar endowments; second, plain answers regarding November's old Town Hall controversies; and third, why an unelected English barrister just signed into the Blue Ridge Inn. I am printing fifty certified copies of Master Harlowe's March fifteenth dismissal order before noon so Point One dies on wet ink. "
                + sc("M", "person_or_agent", "npc_colin_langford", 25, {"location": "bramwell_founders_archive", "knowledge_gained": "bramwell_civil_service_and_briggs_actively_auditing_london_pages_in_daylight"}, "Colin Langford witnesses Bramwell's independent civil service preparing transparent statutory proof for voters")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Main Street is calm, Clara, and Russell Dalton is already pruning creek-buffer saplings down by your fence.\n\n"
                "CLARA\n"
                "Thank you, Tessa, Walter, Cole, Martin. Three-forty sharp on our eighty-four-acre north-orchard trail, Mr. Langford; Vivienne drives back from Goochland's course six by three, and we walk Francis Langford's stone together."
            )
        },
        "player_handoff": {
            "active_dilemma": "Tessa Whitmore proved Bramwell's civil service bows neither to Halvorsen Manor nor to London while laying out Calvin Briggs's sharp three-point Sunday docket; at 3:40 PM Colin Langford walks Halvorsen Manor's 84-acre public river trail to inspect Francis Langford's 1864 springhouse stone.",
            "prompt": "Walk out along Halvorsen Manor's 84-acre public north-orchard springhouse trail at 3:40 PM Saturday beside unshielded Clara, Henrik, Vivienne (fresh back from Goochland's course six), and Colin Langford as Russell Dalton works his lower creek-buffer saplings.",
        },
    }

    # =========================================================================
    # BEAT 286: The English Barrister Walks Mill Creek (Saturday, Mar 27, 2027 | 3:40 PM)
    # =========================================================================
    move_286 = (
        "Five hours and twenty-five minutes later at three-forty mild Saturday afternoon along "
        "Halvorsen Manor's thawed eighty-four-acre north-orchard Public River-Trail Heritage "
        "Easement overlooking Bramwell's three hundred twelve orange-staked municipal waterworks "
        "acres, I walk unhurriedly beside Henrik, unshielded Clara, and Vivienne Hargrave -- "
        "fresh back from Goochland with course six standing plumb on her own budget -- with empty "
        "hands and zero compulsion across two hundred and twenty-two consecutive beats. Watching "
        "Colin Langford kneel beside our eighteen sixty-four limestone springhouse lintel to trace "
        "Francis Langford's carved Kalends of April chisel mark with his own bare fingers, I step "
        "calmly back as sixty-two-year-old orchardist Russell Dalton climbs up from his budding "
        "creek-buffer saplings wearing mud-spattered boots."
    )
    beat_286: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 286,
            "scene_title": "The English Barrister Walks Mill Creek",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-03-27T15:40:00Z",
            "in_world_day_label": "Saturday, Mar 27, 2027 -- 3:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "Advances monotonically +5h 25m from 2027-03-27T10:15:00Z to 2027-03-27T15:40:00Z (Saturday afternoon; 22h 20m to Sunday's March 28 Town Hall, 5 days to April 1).",
            "why_cut_here": "Brings Francis Langford's descendant face to face with BOTH his ancestor's physical 1864 `KAL. APR.` stone AND the living human fruit of five seasons of restraint: Russell Dalton tending budding creek-buffer saplings on an honest market-rate contract, zero deference, zero hilltop charity -- shaking Colin Langford deeper than any courtroom argument.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "reframing_reveal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Colin Langford wants physical, unscripted ground truth along Mill Creek before Sunday's vote; Russell Dalton wants to speak plainly as a free neighbor who owes neither Halvorsen Manor nor an English visitor a bowed hat.",
                    "what_if_they_fail": "If Mill Creek looked like a staged private estate or deferred to manor landlords, Langford would reject Bramwell's civic durability.",
                    "why_now": "Afternoon before Sunday's decisive March 28 Interim Town Hall Plebiscite Check.",
                },
                "value_charge_flip": "langford_origin_doubt: skeptical_of_mortal_autonomy -> deeply_moved_by_unforced_stewardship",
                "active_opposition_and_clock": "22 hours to Sunday's March 28 Town Hall; 5 days to April 1 High Court & Kalends of April.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Colin Langford spent 163 years of family memory expecting immortal estates to turn surrounding towns into fearful or bought dependents. SHOULD: Witness directly how 396 open public acres, Vivienne's self-funded course six, and Russell Dalton's proud creek-buffer stewardship stand upright on their own legs.",
            "pressure_and_dilemma": "Real civic autonomy cannot be rehearsed or forced; it only proves itself when an unscripted neighbor speaks freely across a mud-spattered wire fence.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_POST_282),
            "who_knows_what": {
                "npc_russell_dalton": {
                    "knows": [
                        "Martha-Anne's Roanoke recovery is holding strong and his budding red-maple and willow creek-buffer saplings took March rain cleanly",
                        "His honest market-rate municipal watershed stewardship contract keeps his orchard 100% his without owing Halvorsen Manor or Roanoke a penny",
                        "Councilman Calvin Briggs is bringing sharp questions to Town Hall tomorrow, and Russell respects Briggs asking them while backing the Tri-Pillar Constitution himself",
                    ],
                    "falsely_believes": [
                        "That Colin Langford is an English historical inspector checking the 1864 limestone boundary survey",
                    ],
                    "hides": [
                        "Quiet fondness watching Henrik's freshly mortised white-oak trail posts hold firm above his fence",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain shields",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Francis Langford's exact `MDCCCLXIV - LXIII / KAL. APR.` chisel mark sits intact beside the Crown Broad Arrow on an unlocked public path",
                        "Vivienne Hargrave's self-funded course six cleared plumb in Goochland today with zero Halvorsen mortar",
                        "Russell Dalton refuses hilltop charity, speaks straight without fear, and treats all 396 acres as Bramwell Crossing's own watershed",
                    ],
                    "falsely_believes": [
                        "That Sunday's Town Hall might still stall if Calvin Briggs rejects the Tri-Pillar ballot entirely",
                    ],
                    "hides": [
                        "Deep unexpected emotion tracing his great-great-grandfather's 1864 limestone lettering in spring sunlight",
                    ],
                    "must_not_know": [
                        "What Isabel's Jersey corporate trace uncovers Monday",
                    ],
                },
            },
            "cause_and_effect": "Because Langford insisted on walking Mill Creek's 1864 springhouse stone himself -> he touches Francis Langford's `KAL. APR.` mark on an open public path and meets fiercely independent orchardist Russell Dalton tending budding saplings -> Langford's 163-year skepticism cracks wide open ahead of Sunday's Town Hall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_russell_dalton",
                    "obvious_cliche_reaction": "Deliver a flowery speech praising Damian and Clara as town heroes.",
                    "original_chosen_reaction": "Wipe mud off his pruning shears, nod dryly at Henrik's white-oak post, and tell the English visitor plainly that Halvorsen Manor stays off his lane, the town owns its own 396 watershed acres, and tomorrow he is going to tell Calvin Briggs to stop talking like neighbors can't read plain English.",
                    "new_light_reframe": "Gives Colin Langford an unscripted, wholly unforced glimpse of living Virginia democracy.",
                    "voice_fingerprint_check": "Plainspoken Blue Ridge orchardist rhythm: shears, saplings, straight fencelines.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Get teary-eyed and declare the audit passed early.",
                    "original_chosen_reaction": "Trace Francis Langford's 1864 chisel groove quietly, thank Russell Dalton as an equal, and tell Damian dryly that seeing an unbought neighbor look two immortals in the eye without flinching is the first genuine surprise of his sixty-two years -- while still reserving final judgment for tomorrow's Town Hall.",
                    "new_light_reframe": "Preserves Langford's austere dignity while landing a deeply earned emotional turn.",
                    "voice_fingerprint_check": "Restrained English gravity, economical warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "222 clean turns; quiet awe watching green spring buds push along Russell Dalton's saplings across the land they gave back.",
                    "whole_life_pressure": "Twenty-two hours until Bramwell Town Hall decides whether Tri-Pillar goes onto May 4's ballot.",
                    "sensory_perceptions": {
                        "sight": "Pale spring sunlight warming budding red-maple creek saplings, orange waterworks stakes gleaming down the valley, Langford kneeling beside mossy 1864 limestone.",
                        "hearing": "Clear spring snowmelt rushing over granite, pruning shears snapping cleanly downhill.",
                        "touch_and_kinesthetics": "Warm March air on his face, empty hands easy at his sides.",
                        "smell": "Thawed Virginia earth, wet limestone, cedar trail posts.",
                        "taste": "Clean mountain breeze.",
                    },
                    "triggered_memories": ["Standing on Beat 127's stone bridge watching waterworks engineers drive the first orange stakes across snow."],
                    "emotions": {"surface_emotion": "settled_warmth", "hidden_underlying_emotion": "deep_quiet_fulfillment"},
                    "needs": ["Keep zero compulsion spotless", "Let Mill Creek speak for itself"],
                    "intentions": "Stand quietly beside Clara and Henrik while Langford speaks with Russell Dalton.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh lime dust still faintly visible on her driving boots from inspecting Goochland's course six.",
                    "whole_life_pressure": "Flying back to Heathrow Tuesday night ahead of April 1 in Court Fourteen.",
                    "sensory_perceptions": {
                        "sight": "Bright creek water clearing cleanly through Russell's buffer zone.",
                        "hearing": "Dalton teasing Langford about English raincoats.",
                        "touch_and_kinesthetics": "Sturdy leather boots gripping thawed gravel.",
                        "smell": "Wet Appalachian clay and creek moss.",
                        "taste": "Crisp hill air.",
                    },
                    "triggered_memories": ["Standing beside this exact creek verge in January snow checking potassium-chloride brine sabotage."],
                    "emotions": {"surface_emotion": "dry_satisfaction", "hidden_underlying_emotion": "proud_stewardship_kinship"},
                    "needs": ["Report Goochland course six plumb", "Stand beside Clara tomorrow in Town Hall"],
                    "intentions": "Confirm course six cleared on her own budget and let Langford take in Mill Creek.",
                    "internal_monologue": "Course six stands plumb on my own five-year ledger, Beatrice's oak rafters sit bolted in Kent, and Russell Dalton's saplings are leafing out right where Piedmont dumped poison two months ago. That is how craft answers greed.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded relief with Martha-Anne recovering cleanly and his orchard debt-free.",
                    "whole_life_pressure": "Finishing forty more creek-buffer willow stakes before Sunday's Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Five visitors walking the open public cedar-posted river trail.",
                        "hearing": "Henrik asking kindly after Martha-Anne without stepping past his wire fence.",
                        "touch_and_kinesthetics": "Worn wooden pruning-shear handles warm in calloused palms.",
                        "smell": "Wet bark, fresh spring mud, cedar.",
                        "taste": "Cold canteen water.",
                    },
                    "triggered_memories": ["Signing Mayor Odom's honest market-rate municipal buffer contract in Beat 252."],
                    "emotions": {"surface_emotion": "sturdy_neighborly_bluntness", "hidden_underlying_emotion": "quiet_gratitude_for_clean_water"},
                    "needs": ["Speak plain truth to the visiting Englishman", "Back the Tri-Pillar ballot tomorrow"],
                    "intentions": "Tell Langford straight how Bramwell Crossing works and head back to his saplings.",
                    "internal_monologue": "Good to see Clara and Vivienne back off that airplane. Let this English lawyer see with his own eyes that nobody up on that hill owns a single inch of my fence or my vote.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - AFTERNOON\n\n"
                "Spring sun warms all 396 thawing public acres and budding saplings below Henrik's mortised trail posts. COLIN LANGFORD kneels beside the 1864 limestone springhouse tracing `MDCCCLXIV - LXIII / KAL. APR.` with bare fingers before Damian, unshielded CLARA, HENRIK, and lime-dusted VIVIENNE HARGRAVE as RUSSELL DALTON climbs from his lower fence carrying pruning shears.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Before anybody asks, course six of Alderbrook's lime stone cleared plumb before lunch strictly on my five-year budget, zero Halvorsen mortar, and my foreman starts window sills Monday. Afternoon, Russell; those creek-buffer willows took March rain cleanly!\n\n"
                "RUSSELL DALTON\n"
                "Good to see you back from England, Vivienne, Clara. Martha-Anne walked half the Winesap lane with me before lunch, thank heaven. And who is the gentleman inspecting our springhouse moss in a London coat?\n\n"
                "COLIN LANGFORD rises calmly, brushing damp stone dust off his sleeve.\n\n"
                "COLIN LANGFORD\n"
                "Colin Langford, Mr. Dalton; my great-great-grandfather helped draft this valley's eighteen sixty-four covenant. Tell me honestly, man to man: do neighbors down this creek feel beholden to Halvorsen Manor up on the ridge?\n\n"
                "RUSSELL DALTON lets out one short, blunt Blue Ridge laugh, wiping his shears on canvas.\n\n"
                "RUSSELL DALTON\n"
                "Beholden? Mister, two months ago I told Henrik Halvorsen right at my kitchen table to keep his wallet shut, and neither brother ever stepped across my wire uninvited! All three hundred ninety-six acres along this creek belong to Bramwell's waterworks and trail now, my orchard contract pays honest public wages, and tomorrow at two o'clock I am telling Councilman Calvin Briggs myself to put Tessa Whitmore's three pillars onto May fourth's ballot! Good afternoon, folks; forty more saplings before dusk. "
                + sc("M", "person_or_agent", "npc_russell_dalton", 25, {"location": "mill_creek_dalton_verge", "emotional": "sturdy_unbought_independence"}, "Russell Dalton greets Colin Langford with blunt Blue Ridge independence tending budding saplings on his honest municipal contract")
                + "\n\n"
                "Dalton hikes briskly back down his fenceline. Silence holds three warm seconds above rushing creek water. COLIN LANGFORD turns slowly back toward Damian and Clara.\n\n"
                "COLIN LANGFORD\n"
                "Sixty-two years reading nineteenth-century law, Mr. Halvorsen, and watching an unbought Virginia orchardist tell an immortal household to keep off his wire without a shred of fear is the first genuine surprise of my audit. "
                + sc("M", "person_or_agent", "npc_colin_langford", 50, {"emotional": "dented_historical_respect -> deeply_moved_cautious_hope"}, "Witnessing Russell Dalton's unforced independence beside Francis Langford's 1864 springhouse stone shakes Colin Langford's 163-year skepticism")
                + "\n\n"
                "HENRIK\n"
                "Wait until you hear Councilman Calvin Briggs tomorrow at two o'clock, Mr. Langford; Russell is the polite one.\n\n"
                "CLARA\n"
                "Two PM sharp inside Bramwell Town Hall, everyone. Every single page in plain daylight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Walking Francis Langford's 1864 springhouse stone and meeting fiercely independent orchardist Russell Dalton shook Colin Langford's 163-year skepticism; now Sunday's 2:00 PM Bramwell Town Hall Interim Plebiscite Check puts the entire Tri-Pillar Constitution under Councilman Calvin Briggs's microphone.",
            "prompt": "Take your seat motionless in the rear oak row of packed Bramwell Town Hall at 2:00 PM Sunday beside Henrik and Vivienne as Councilman Calvin Briggs opens his three-point public cross-examination in front of 240 neighbors and Colin Langford.",
        },
    }

    # =========================================================================
    # BEAT 287: March Twenty-Eighth in Plain Daylight (Sunday, Mar 28, 2027 | 2:00 PM)
    # CLIMAX OF ACT II: CALVIN BRIGGS'S MARCH 28 INTERIM TOWN HALL CHECK!
    # =========================================================================
    move_287 = (
        "Twenty-two hours and twenty minutes later at two o'clock sharp bright Sunday afternoon "
        "inside packed Bramwell Town Hall with two hundred and forty neighbors filling every oak "
        "pew, I sit utterly motionless in the rear row beside Henrik and Vivienne Hargrave with "
        "both hands open on my knees and zero compulsion across two hundred and twenty-three "
        "consecutive beats. Dropping my eyes politely off wholly unshielded Councilman Calvin "
        "Briggs as Mayor Genevieve Odom bangs her gavel beside retiring Clerk Walter Hollis, "
        "Senior Deputy Clerk Tessa Whitmore, Sheriff Cole Harlan, Investigator Martin Galloway, "
        "and unshielded Clara while Colin Langford observes silently from row two, I let Bramwell "
        "Crossing weigh its own post-bloodline constitution in plain daylight."
    )
    beat_287: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 287,
            "scene_title": "March Twenty-Eighth in Plain Daylight",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2027-03-28T14:00:00Z",
            "in_world_day_label": "Sunday, Mar 28, 2027 -- 2:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 20 minutes",
            "calendar_check": "Advances monotonically +22h 20m from 2027-03-27T15:40:00Z to 2027-03-28T14:00:00Z (Sunday afternoon, March 28 -- Calvin Briggs's Interim Town Hall Plebiscite Check! 4 days to April 1, 37 days to May 4).",
            "why_cut_here": "Pays off Calvin Briggs's March 28 Interim Town Hall Check with principled small-town realism (ZERO easy conversion!): Tessa Whitmore kills Point One with Master Harlowe's March 15 dismissal, retiring Clerk Walter Hollis delivers an unforgettable 30-year civil-service testimony, Clara puts Halvorsen Manor's signed veto renunciation straight onto the ballot, and Briggs clears the Tri-Pillar Constitution onto May 4's public ballot while promising a sharp, fair democratic debate contingent on a clean April 1 finish in London!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Councilman Calvin Briggs wants bulletproof proof that London's April 1 contest cannot touch Bramwell's $700K/396 acres and that November's old controversies won't repeat behind closed doors; Clara, Tessa Whitmore, and Walter Hollis want interim clearance to place the Tri-Pillar Constitution squarely onto May 4's public voter ballot.",
                    "what_if_they_fail": "Briggs locks Vault One into five partisan council votes, Clive Redfern waves a Bramwell municipal revolt in London Court Fourteen on April 1, and Colin Langford terminates 1864 reciprocity.",
                    "why_now": "Sunday, March 28 is the hard statutory Interim Plebiscite Check posted under `trg_bramwell_council_vault_one_plebiscite` and audited live by Colin Langford.",
                },
                "value_charge_flip": "plebiscite_ballot: frozen_under_suspicion -> cleared_onto_may_4_ballot_under_strict_april_1_condition",
                "active_opposition_and_clock": "Councilman Calvin Briggs's principled fiscal-democratic scrutiny + Clive Redfern's clerk awaiting the public transcript + 4 days to April 1 + 37 days to May 4.",
                "someone_behaves_badly": "Councilman Calvin Briggs refuses polite applause after Walter Hollis speaks, cutting sharply straight to the brass microphone to remind everyone he STILL opposes unelected coastal peers and will argue hard against Pillar Three unless April 1 closes spotless in London.",
            },
            "core_problem": "IS: Principled fiscal-populist Councilman Calvin Briggs genuinely doubts whether ordinary voters should share custody with a coastal peer while London High Court is still open. SHOULD: Earn lawful interim ballot clearance purely through transparent statutory facts and retiring Clerk Walter Hollis's uncoerced 30-year witness -- respecting Briggs's right to keep debating fairly until May 4.",
            "pressure_and_dilemma": "Real democracy never produces unanimous sycophants; winning Colin Langford's respect requires letting Calvin Briggs stay stubbornly skeptical and beating his objections strictly on public record.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_POST_282),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Master Harlowe's certified March 15 dismissal order permanently bars London creditors from touching the 1864 Master Ledger, Bramwell's 396 public acres, or $700,000 endowments",
                        "Retiring Clerk Walter Hollis vouches after thirty spotless years that Tessa Whitmore's Chancery Supermajority Lock protects taxpayers better than five partisan votes",
                        "Halvorsen Manor voluntarily renounced every hereditary veto forever and placed Pages One and Two verbatim on the public counter",
                    ],
                    "falsely_believes": [
                        "That Colin Langford is purely a stiff British historic-trust lawyer verifying Bramwell's land covenants",
                    ],
                    "hides": [
                        "Genuine grudging respect for Tessa Whitmore's statutory rigor and Clara's refusal to duck his hardest questions",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain shields",
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "His thirty years behind Bramwell's counter end next winter and every county ledger sits balanced to the penny",
                        "Vault One stayed uncoerced and untouched while Bramwell's own neighbors built a real post-bloodline charter",
                    ],
                    "falsely_believes": [
                        "That his Nov 2 Clerk's Counter intercom outburst was simply his own sudden civil-service backbone waking up (he never knew Damian planted a temporary guardrail in Beat 31!)",
                    ],
                    "hides": [
                        "Warm emotion knowing his thirty years end handing the keys cleanly to Tessa Whitmore",
                    ],
                    "must_not_know": [
                        "Vampire biology or Beat 31's expired compulsion",
                    ],
                },
            },
            "cause_and_effect": "Because Tessa Whitmore puts Master Harlowe's certified March 15 dismissal onto the record, Walter Hollis speaks freely on 30 years of spotless custody, and Clara places Halvorsen Manor's veto renunciation plus Pages One and Two directly onto the public docket -> Councilman Calvin Briggs clears the Tri-Pillar Constitution cleanly onto May 4's public ballot while pledging tough, fair debate contingent on a spotless April 1 London finish -> denying Redfern a Bramwell revolt and satisfying Langford's Virginia witness condition.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Suddenly flip into a cheering supporter of Clara and Damian after one heartfelt speech.",
                    "original_chosen_reaction": "Concede Point One strictly on Master Harlowe's certified March 15 court stamp, honor Walter Hollis's 30-year record, lift the interim charter freeze so voters get the Tri-Pillar Constitution on May 4's ballot, AND warn loudly he will still debate every comma fairly if one Virginia dollar leaks across the pond before April 1.",
                    "new_light_reframe": "Delivers deeply authentic small-town democracy -- no cartoon villain, no cheap conversion, pure principled accountability.",
                    "voice_fingerprint_check": "Blunt, fiscal-populist Virginia councilman voice: taxpayer ledgers, plain ballots, zero flattery.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Deliver a generic sentimental retirement speech.",
                    "original_chosen_reaction": "Speak plainly about thirty years guarding county paper, citing Arthur Penn's old seat directly and testifying that neither Halvorsen brother nor any outside lawyer ever bought a stamp behind his brass grille.",
                    "new_light_reframe": "Pays off Walter Hollis's full Season 1->5 arc right in front of Colin Langford.",
                    "voice_fingerprint_check": "Dry, sturdy small-county clerk dignity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "223 clean turns; quiet awe watching ordinary free neighbors run Bramwell Crossing cleanly while he sits empty-handed in the back row.",
                    "whole_life_pressure": "Flying straight back across the Atlantic tomorrow night for April 1 in London.",
                    "sensory_perceptions": {
                        "sight": "Two hundred forty Bramwell faces leaning forward, Walter Hollis resting one hand lightly on Tessa Whitmore's binder, Colin Langford taking crisp notes in row two.",
                        "hearing": "Calvin Briggs's blunt baritone carrying clean off oak rafters, neighbors murmuring sharp approval at Master Harlowe's dismissal stamp.",
                        "touch_and_kinesthetics": "Open palms steady on worn oak knees.",
                        "smell": "Old church-pew varnish, raincoats, warm coffee from the lobby urn.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing at this exact rear oak rail in Beat 58 nodding calmly as Clara spoke 'Close the ledger'."],
                    "emotions": {"surface_emotion": "composed_stillness", "hidden_underlying_emotion": "profound_quiet_pride_in_his_town"},
                    "needs": ["Keep zero compulsion spotless", "Let Bramwell Crossing own its May 4 ballot completely"],
                    "intentions": "Sit motionless through every tough word from Calvin Briggs without a flicker of resentment.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Principled populist integrity; refuses both rubber-stamping elites and obstructing fair voter access once facts check out.",
                    "whole_life_pressure": "County road-repair budget committee meets at six tonight.",
                    "sensory_perceptions": {
                        "sight": "Master Harlowe's certified March 15 dismissal stamped in red London ink, Walter Hollis standing straight beside Tessa Whitmore.",
                        "hearing": "Russell Dalton nodding solid from row two, two hundred neighbors listening intently.",
                        "touch_and_kinesthetics": "Yellow legal pad crisp under his palm.",
                        "smell": "Warm hall air and damp wool coats.",
                        "taste": "Bitter lobby coffee.",
                    },
                    "triggered_memories": ["Promising Main Street voters in January he would never hide a single municipal contract behind closed doors."],
                    "emotions": {"surface_emotion": "sharp_civic_skepticism", "hidden_underlying_emotion": "grudging_respect_for_tessa_and_walter"},
                    "needs": ["Keep Bramwell's $700K and 396 acres untouchable", "Ensure May 4 is an honest open debate rather than a back-room coronation"],
                    "intentions": "Clear the Tri-Pillar Constitution cleanly onto May 4's ballot while locking his April 1 condition onto the public record.",
                    "internal_monologue": "Master Harlowe's March fifteenth stamp kills my London attachment worry clean, and thirty years of Walter Hollis's word still means something in this town. Let the voters decide May fourth fair and square -- and God help them if one Virginia penny sneaks into England before April first.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Calvin Briggs argue sharply with zero fear while Damian sits empty-handed in back resolves the deepest doubt of Francis Langford's 1864 diary.",
                    "whole_life_pressure": "Flying back east tomorrow night for Thursday's April 1 Royal Courts sitting.",
                    "sensory_perceptions": {
                        "sight": "Damian motionless in the back pew, Briggs refusing easy flattery, Walter Hollis speaking clear-eyed beside Tessa Whitmore.",
                        "hearing": "Unforced, loud, messy, honest Virginia democracy.",
                        "touch_and_kinesthetics": "Silver fountain pen clicking shut cleanly over his leather notebook.",
                        "smell": "Oak pews and damp Virginia spring coats.",
                        "taste": "Dry herbal tea.",
                    },
                    "triggered_memories": ["Francis Langford writing in April 1864: 'You will know Clause Four succeeded only when ordinary mortals argue freely under their own roof without once glancing toward the manor.'"],
                    "emotions": {"surface_emotion": "austere_composure", "hidden_underlying_emotion": "quiet_historical_awe"},
                    "needs": ["Record Bramwell's March 28 interim passage cleanly", "Verify April 1 Kent roof finish back in London"],
                    "intentions": "Observe silently to the gavel and speak plainly with Clara and Damian on Halvorsen Manor's porch tomorrow evening.",
                    "internal_monologue": "Not one quiet servant in the hall. A stubborn councilman arguing back, an unbought deputy clerk citing London court stamps, and Damian Halvorsen sitting silently in the rear pew with empty hands. Francis never dreamed it would actually look like this.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - AFTERNOON\n\n"
                "Two hundred forty neighbors pack the oak pews. MAYOR ODOM gavels the March 28 Interim Plebiscite Check beside CLERK HOLLIS, TESSA WHITMORE, SHERIFF HARLAN, INVESTIGATOR GALLOWAY, and unshielded CLARA opposite CALVIN BRIGGS while COLIN LANGFORD observes silent in row two and Damian sits motionless beside HENRIK and VIVIENNE HARGRAVE in back.\n\n"
                "CALVIN BRIGGS\n"
                "Plain daylight, neighbors, zero speeches. Miss Whitmore, Miss Reid: London High Court is still open over an eighteen sixty-four ledger, last November saw sharp questions about private strings in this very hall, and an English trust lawyer is sitting right there in row two! Prove why Bramwell voters should even put an unamendable three-pillar charter on May fourth's ballot!\n\n"
                "TESSA WHITMORE holds up Master Harlowe's certified March 15 dismissal order crisp beneath the hall lights.\n\n"
                "TESSA WHITMORE\n"
                "Point One answered on wet High Court ink, Councilman: Master Philip Harlowe struck London's eighteen sixty-four ledger claim with prejudice on March fifteenth. Neither English creditors nor Whitehall can touch one inch of Bramwell's three hundred ninety-six public acres or seven-hundred-thousand-dollar endowments. Fifty certified copies sit on the foyer rail right now.\n\n"
                "CLERK HOLLIS steps steadily up to the brass microphone, thirty years of county quiet settling the pews.\n\n"
                "CLERK HOLLIS\n"
                "Thirty years behind that marble counter, Calvin, and I hang up my keys next winter with every ledger balanced to the cent. Nobody in Halvorsen Manor or London ever bought a stamp off my desk, and Arthur Penn's old chair proved why five partisan votes alone cannot guard a hundred-year vault. Put Tessa's Chancery Supermajority Lock on May fourth's ballot and trust our neighbors to read it. "
                + sc("M", "person_or_agent", "npc_clerk_hollis", 50, {"location": "bramwell_town_hall", "emotional": "quiet_thirty_year_civil_service_authority"}, "Retiring Clerk Walter Hollis delivers uncoerced 30-year testimony endorsing Tessa Whitmore's Chancery Supermajority Lock before 240 neighbors and Colin Langford")
                + "\n\n"
                "CLARA\n"
                "And Point Two and Point Three straight from me, Councilman: Pages One and Two from Whitehall sit verbatim in your hands, Mr. Langford is here strictly as a quiet public observer paying his own inn bill, and Halvorsen Manor signed an irrevocable renunciation of every hereditary veto forever so neither my surname nor theirs ever owns Vault One.\n\n"
                "CALVIN BRIGGS studies Master Harlowe's red stamp, glances once at RUSSELL DALTON nodding solid in row two, and lowers his pad without softening his blunt spine.\n\n"
                "CALVIN BRIGGS\n"
                "Do not mistake clearing a ballot for handing you my vote, Miss Reid; I still have sharp questions about Pillar Three, and I intend to debate every comma fair on Main Street! Still, Master Harlowe's stamp is real law, Walter's thirty years earned a straight answer, and voters deserve their say. I hereby lift the interim freeze so the Tri-Pillar Constitution advances cleanly onto May fourth's public ballot, provided April first closes spotless in London with ZERO Virginia money leaking across the pond! "
                + sc("N", "rule_or_effect", "trg_bramwell_council_vault_one_plebiscite", 75, {"intensity_level": "march_28_interim_check_passed_advancing_cleanly_to_may_4_public_ballot"}, "Councilman Calvin Briggs clears the Tri-Pillar Constitution onto May 4's public ballot following March 28's plain-daylight Town Hall check", trigger_id="trg_bramwell_council_vault_one_plebiscite")
                + "\n\n"
                "MAYOR ODOM\n"
                "Entered unanimously onto Bramwell's May fourth municipal docket! Court adjourned!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Bramwell Crossing cleared Councilman Calvin Briggs's March 28 Interim Town Hall Check cleanly onto May 4's public ballot in front of Colin Langford without a single forced mind, stripping Clive Redfern of any Virginia revolt -- now only 72 hours remain until Thursday, April 1's Kalends of April reckoning in London.",
            "prompt": "Step out onto Halvorsen Manor's rebuilt white-oak west portico at 6:45 PM Monday dusk beside unshielded Clara, Henrik, Vivienne, and Colin Langford -- reaching 224 consecutive zero-compulsion turns -- as Kent, London, and Isabel Morales's Clerkenwell desk link live 72 hours ahead of April 1.",
        },
    }

    # =========================================================================
    # BEAT 288: Seventy-Two Hours to Kalends of April (Monday, Mar 29, 2027 | 6:45 PM)
    # SEASON 5 ACT II CURTAIN -- 224 CONSECUTIVE ZERO-COMPULSION BEATS!
    # =========================================================================
    move_288 = (
        "Twenty-eight hours and forty-five minutes later at six-forty-five violet Monday dusk out on "
        "Halvorsen Manor's rebuilt white-oak west portico overlooking all three hundred ninety-six "
        "thawing public acres and Russell Dalton's budding creek-buffer saplings, reaching two "
        "hundred and twenty-four consecutive turns without compelling a single living soul seventy-"
        "two hours ahead of Kalends of April and thirty-six days ahead of May fourth, I stand "
        "calmly beside unshielded Clara, Henrik's damp-stiff scarred shoulder, Vivienne Hargrave, "
        "and Colin Langford with both hands open. Listening steadily as Beatrice Ashworth, Sir "
        "Edward Markham, Dr. Alistair Finch, Rotating Chair Margaret Fenwick, and fiercely unbought "
        "Isabel Morales link live across the Atlantic from Kent and Clerkenwell ahead of our "
        "overnight return to Heathrow, I hold completely still as Isabel drops her Monday Jersey "
        "bombshell straight into April first's lap."
    )
    beat_288: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 288,
            "scene_title": "Seventy-Two Hours to Kalends of April",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2027-03-29T18:45:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 -- 6:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "28 hours 45 minutes",
            "calendar_check": "Advances monotonically +28h 45m from 2027-03-28T14:00:00Z to 2027-03-29T18:45:00Z (Monday evening, March 29 -- exactly 72 hours ahead of Thursday, April 1, 2027 Kalends of April and 36 days ahead of Tuesday, May 4, 2027!).",
            "why_cut_here": "Season 5 Act II Cliffhanger & Launchpad straight into Act III (Chunk 21, Beats 289-304): marks 224 unbroken zero-compulsion turns, confirms every permanent real cost intact, delivers Isabel Morales's massive Clerkenwell Jersey corporate bombshell tying Lombard Wharf Factors straight to Giles Harbison's family trust trying to hijack Redfern's 38% domestic creditors before Thursday, and sets Colin Langford's final April 1 gavel directly inside Royal Courts of Justice Court Fourteen!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel breaks Giles Harbison's covert Jersey debt-buying raid on Redfern's 38% domestic pool 72 hours before Court Fourteen; Colin Langford acknowledges Bramwell's March 28 democratic triumph while holding April 1's final verdict strictly to Thursday morning in London.",
                    "what_if_they_fail": "If Harbison's Jersey proxy locks up two domestic institutional creditors before Thursday 10:00 AM, Beatrice's Phase Two glazing freezes mid-rafter in April rain and Francis Langford's 163-year reciprocity terminates.",
                    "why_now": "Exactly 72 hours remain until Thursday, April 1, 2027 (Kalends of April); overnight Atlantic flight east leaves Dulles tomorrow night.",
                },
                "value_charge_flip": "post_town_hall_relief: earned_bramwell_clearance -> final_72_hour_london_showdown",
                "active_opposition_and_clock": "72 hours to Thursday, April 1 Royal Courts Court Fourteen & Kalends of April + 36 days to May 4 Bramwell public plebiscite + Giles Harbison's covert Jersey vehicle Lombard Wharf Factors.",
                "someone_behaves_badly": "Isabel cuts Margaret Fenwick off cold across three thousand miles for asking to preview her Jersey corporate tables before Tuesday 6:00 AM GMT print, reminding everyone fiercely that Fleet Street and five Atlantic papers publish in plain daylight for everyone at once.",
            },
            "core_problem": "IS: Bramwell Crossing passed Calvin Briggs's March 28 Interim Check cleanly on open democratic law in front of Colin Langford, yet Isabel just discovered that Lombard Wharf Factors is secretly fronted by Giles Harbison's offshore Jersey trust buying up two domestic institutional claims inside Clive Redfern's 38% pool ahead of Thursday morning. SHOULD: Fly straight back to London alongside Colin Langford, let Isabel's Tuesday 6:00 AM print detonate Harbison's Jersey shell cleanly, protect Bernard Troughton and Gareth Pym's April 1 roof finish with zero Virginia charity, and earn Kalends of April's final seal.",
            "pressure_and_dilemma": "Seventy-two hours across an ocean to break Harbison's last covert raid strictly on British law and honest Kent wages, without letting a single shortcut or Virginia penny taint the 224-beat record.",
            "active_triggers_and_rules_audit": _audit_triggers(
                NINE_POST_282,
                overrides={
                    "trg_langford_season_one_reckoning_docket": (
                        "firing",
                        "Condition Two (Bramwell's March 28 Town Hall uncoerced daylight check) verified in person by Colin Langford; Condition One (clean April 1 Kent High Court finish honoring Bernard Troughton with zero Halvorsen charity) now hits its final 72-hour reckoning in London.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Jersey beneficial-ownership filings cleared Monday afternoon proving City debt broker Lombard Wharf Factors is secretly fronted by an offshore Jersey liquidation vehicle tied directly to Giles Harbison's family trust",
                        "While Bernard Troughton tore up their 40p offer, Lombard Wharf already moved to buy out two distressed institutional creditors inside Clive Redfern's 38% pool before Thursday without Redfern's own knowledge",
                        "Her five-paper Atlantic bureau and Fleet Street syndication partner run the full Jersey expose at 6:00 AM GMT Tuesday morning",
                    ],
                    "falsely_believes": [
                        "That Colin Langford returned to Virginia purely to inspect county land deeds",
                    ],
                    "hides": [
                        "Quiet exhilaration knowing she just caught Giles Harbison's very last hidden card forty-eight hours before Court Fourteen",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain lore",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Yesterday's March 28 Bramwell Town Hall proved Tessa Whitmore, retiring Clerk Walter Hollis, Russell Dalton, and stubborn Councilman Calvin Briggs govern wholly unforced without fear or deference",
                        "Damian Halvorsen holds 224 unbroken zero-compulsion turns across Seasons 2-5 Act II",
                        "Thursday, April 1 at 10:00 AM inside Royal Courts Court Fourteen decides BOTH Beatrice Ashworth's Kent roof and Francis Langford's 163-year Kalends of April Origin Audit",
                    ],
                    "falsely_believes": [
                        "That Clive Redfern might still fight Thursday morning even after Isabel exposes Harbison's Jersey proxy",
                    ],
                    "hides": [
                        "Quiet, settled readiness to certify Francis Langford's 1864 probation fulfilled if Thursday closes as cleanly as Bramwell's Town Hall did",
                    ],
                    "must_not_know": [
                        "Private unshielded moments inside Halvorsen Manor",
                    ],
                },
            },
            "cause_and_effect": "Because Bramwell cleared Calvin Briggs's March 28 Town Hall cleanly in front of Colin Langford -> Langford confirms Condition Two met while Isabel breaks Giles Harbison's covert Jersey ownership of Lombard Wharf Factors targeting Redfern's 38% pool -> all five prepare to cross back to Heathrow tomorrow night for Season 5 Act III's April 1 Kalends of April climax.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Email her investigative scoop straight to Sir Edward Markham as a team player.",
                    "original_chosen_reaction": "Cut Margaret Fenwick off cold over transatlantic speakerphone, announce her Tuesday 6:00 AM GMT Fleet Street and five-paper front page naming Giles Harbison's Jersey shell behind Lombard Wharf Factors, and tell Clive Redfern's chambers to buy a Tuesday paper on the Strand.",
                    "new_light_reframe": "Keeps Isabel 100% true to her five-season fiercely unbought press code while launching Act III with explosive energy.",
                    "voice_fingerprint_check": "Unmistakable Isabel Morales Clerkenwell fire.",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Declare the audit finished early and shake hands warmly.",
                    "original_chosen_reaction": "Acknowledge with dry Victorian gravity that watching Walter Hollis, Tessa Whitmore, Russell Dalton, and stubborn Calvin Briggs argue back without fear moved the needle farther than a century of parchment -- while keeping his final seal locked cleanly until Thursday 10:00 AM in Court Fourteen.",
                    "new_light_reframe": "Holds suspense razor-tight entering Season 5 Act III (Chunk 21, Beats 289-304).",
                    "voice_fingerprint_check": "Measured, exacting Langford cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "224 consecutive zero-compulsion turns complete; calm, iron-steady poise standing beside his brother, Clara, Vivienne, and Colin Langford on his own rebuilt porch.",
                    "whole_life_pressure": "72 hours to April 1 in London & Kent; 36 days to May 4's Bramwell public plebiscite.",
                    "sensory_perceptions": {
                        "sight": "Violet Blue Ridge twilight over all 396 thawing public acres and Russell Dalton's budding saplings below Henrik's white-oak rail.",
                        "hearing": "Isabel's crisp Clerkenwell voice ringing over speakerphone beside Beatrice and Sir Edward Markham.",
                        "touch_and_kinesthetics": "Warmth of Clara's gloved hand resting lightly on his wool sleeve.",
                        "smell": "Thawed mountain cedar, crisp spring dusk, faint garden vervain.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Standing on Beat 1's wet limestone steps five seasons ago -- now 224 clean turns deep on the threshold of Kalends of April."],
                    "emotions": {"surface_emotion": "unshakeable_parity", "hidden_underlying_emotion": "deep_ready_resolve"},
                    "needs": ["Close April 1 cleanly in London without a penny of charity or a single forced mind", "Return home for Bramwell's May 4 ballot"],
                    "intentions": "Stand steady beside Clara and Henrik as Season 5 Act III opens on the Atlantic road to Kalends of April.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded, luminous certainty; Vault One sits double-bolted under Tessa Whitmore and Walter Hollis.",
                    "whole_life_pressure": "Packing raincoats once more for tomorrow night's overnight Heathrow flight.",
                    "sensory_perceptions": {
                        "sight": "Three hundred ninety-six greening watershed acres stretching below the cedar rail.",
                        "hearing": "Beatrice confirming Bernard Troughton's signed 100p direct schedule and Gareth Pym's braced rafters.",
                        "touch_and_kinesthetics": "Warmth of Damian's wool sleeve steady beneath her fingers.",
                        "smell": "Mountain dusk and damp white oak.",
                        "taste": "Fresh spring air.",
                    },
                    "triggered_memories": ["Promising Colin Langford on the Strand steps in Beat 272 that not one secret would stay behind locked doors."],
                    "emotions": {"surface_emotion": "bright_commanding_calm", "hidden_underlying_emotion": "fierce_earned_hope"},
                    "needs": ["Land cleanly at Heathrow Wednesday and close Kalends of April Thursday morning"],
                    "intentions": "Meet Damian's eyes across the dusk rail and lead them straight into Act III.",
                    "internal_monologue": "Two hundred twenty-four clean turns, Calvin Briggs put us on May fourth's ballot fair and square, and Isabel just caught Giles Harbison's last Jersey ghost. Seventy-two hours to Kalends of April.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Scarred Season 1 left shoulder stiff in evening damp, yet heart completely light.",
                    "whole_life_pressure": "Confirming Sheriff Harlan and Tessa Whitmore's vault logs before Dulles tomorrow night.",
                    "sensory_perceptions": {
                        "sight": "Evening dusk settling quietly over his rebuilt white-oak rail and the springhouse bend.",
                        "hearing": "Isabel snapping Margaret Fenwick down cleanly over speakerphone.",
                        "touch_and_kinesthetics": "Warm wool steady over his scarred shoulder.",
                        "smell": "Spring pine and cedar.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Standing on this exact portico in Beat 188 watching Mrs. Holloway's grandson wave from the public river trail."],
                    "emotions": {"surface_emotion": "dry_fraternal_ease", "hidden_underlying_emotion": "quiet_pride"},
                    "needs": ["See Kent's glass roof close cleanly on April 1 and Bramwell's May 4 ballot ratified"],
                    "intentions": "Back his brother and Clara cleanly into the final seventy-two hours before April 1.",
                    "internal_monologue": "Four seasons of syndicates chased all the way to a Jersey shell, and not one forced mind across two hundred twenty-four turns. Let us go finish April first.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - DUSK\n\n"
                "Violet spring dusk settles across all 396 thawing public acres and Russell Dalton's budding saplings below Henrik's rebuilt white-oak rail. Damian stands motionless beside unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, and COLIN LANGFORD as BEATRICE ASHWORTH, SIR EDWARD MARKHAM, DR. ALISTAIR FINCH, MARGARET FENWICK, and ISABEL connect live on speakerphone.\n\n"
                "ISABEL (V.O.)\n"
                "Stop asking for advance PDFs, Senator Fenwick! My five-paper Atlantic bureau and Fleet Street syndication partner run this front page at six AM London time tomorrow strictly on press authority, zero favors owed! Certified Jersey beneficial-ownership rolls cleared two hours ago: Lombard Wharf Factors, the broker offering Kent tradesmen forty pence on the pound, is secretly fronted by an offshore Jersey vehicle tied straight to Giles Harbison's family trust! Bernard Troughton tore their bid up, yet they already moved to buy out two distressed institutional creditors inside Clive Redfern's thirty-eight percent pool before Thursday morning! "
                + sc("M", "person_or_agent", "npc_isabel", 50, {"location": "london_clerkenwell_atlantic_bureau", "knowledge_gained": "lombard_wharf_factors_secretly_fronted_by_giles_harbison_jersey_family_trust"}, "Isabel breaks the pre-April 1 Jersey corporate bombshell from Clerkenwell exposing Giles Harbison's covert bid to hijack Redfern's domestic pool")
                + "\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Giles Harbison trying a back-door Jersey raid inside Clive Redfern's own domestic pool without Redfern knowing? When Miss Morales's paper hits the Strand at six AM, I am serving an immediate Chancery criminal-taint notice before Court Fourteen opens Thursday! "
                + sc("N", "rule_or_effect", "trg_kent_glazier_april1_staging_undertaking", 50, {"intensity_level": "harbison_jersey_proxy_exposed_72h_before_april_1_court_14"}, "Harbison's covert Jersey vehicle Lombard Wharf Factors exposed 72 hours before April 1 High Court adjudication", trigger_id="trg_kent_glazier_april1_staging_undertaking")
                + "\n\n"
                "BEATRICE ASHWORTH (V.O.)\n"
                "Gareth Pym's oak rafters sit wind-braced and waiting on Phase Two glass, Bernard Troughton signed our one-hundred-pence direct civic-receiver repayment sheet today, and zero Virginia charity has touched a single English shingle!\n\n"
                "COLIN LANGFORD looks out across Mill Creek's greening valley, austere gravity softening by one crisp, earned degree.\n\n"
                "COLIN LANGFORD\n"
                "Two hundred and twenty-four clean turns, Mr. Halvorsen. Watching Walter Hollis, Tessa Whitmore, Russell Dalton, and stubborn Councilman Calvin Briggs govern this valley without fear yesterday moved the needle farther than a century of parchment. Condition Two of my Mid-Audit Stipulation stands verified in daylight. Bring me Thursday's Royal Courts finish just as clean and honest, and Kalends of April may finally close what eighteen sixty-four opened. "
                + sc("N", "rule_or_effect", "trg_langford_season_one_reckoning_docket", 50, {"intensity_level": "condition_two_bramwell_march_28_verified_condition_one_april_1_pending"}, "Colin Langford certifies Bramwell's March 28 democratic proof satisfied while holding final Kalends of April judgment for Thursday April 1 in Court Fourteen", trigger_id="trg_langford_season_one_reckoning_docket")
                + "\n\n"
                "HENRIK\n"
                "Tessa Whitmore and Sheriff Harlan hold Vault One bolted tight in Virginia while we cross back east tomorrow night.\n\n"
                "CLARA rests her warm gloved hand lightly on Damian's empty sleeve beneath the clearing spring stars.\n\n"
                "CLARA\n"
                "Seventy-two hours to Kalends of April in London and Kent, thirty-six days to Bramwell's May fourth voter ballot, and two hundred twenty-four clean turns behind us. Ready to finish eighteen sixty-four, Damian?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Season 5 Act II closes at 224 consecutive zero-compulsion turns exactly 72 hours before Thursday, April 1, 2027 (Kalends of April): Bramwell cleared Calvin Briggs's March 28 Interim Town Hall Check onto May 4's public ballot in front of Colin Langford, Gareth Pym's oak rafters stand wind-braced in Kent on Stage One UK Heritage wages, and Isabel Morales's Clerkenwell desk just exposed Giles Harbison's covert Jersey vehicle (Lombard Wharf Factors) trying to buy out two creditors inside Clive Redfern's 38% pool before Thursday morning's Court Fourteen gavel.",
            "prompt": "Enter Season 5 Act III (Chunk 21, Beats 289-304) crossing back into London as Isabel's Tuesday 6:00 AM Fleet Street bombshell hits Clive Redfern on the Strand ahead of Thursday, April 1's Royal Courts of Justice reckoning, Gareth Pym's Phase Two glazing finish in Kent, and Colin Langford's final Kalends of April verdict.",
        },
    }

    return [
        (move_285, beat_285),
        (move_286, beat_286),
        (move_287, beat_287),
        (move_288, beat_288),
    ]


CHUNK_20_CHRONICLE = (
    "Season 5 (FINAL SEASON) Act II (Beats 273-288; Mon Mar 15 10:00 AM -> Mon Mar 29 6:45 PM, 2027) "
    "extends Damian Halvorsen's unbroken zero-compulsion honor streak from 208 to 224 consecutive beats "
    "across London, Kent, and Bramwell Crossing without forcing a single living mind. On Monday, March 15 "
    "in Royal Courts of Justice Chancery Court 14 before unshielded Master Philip Harlowe (64), Colin "
    "Langford swore cleanly to Francis Langford's 1864 Crown Fiduciary Bailment on Page One, killing "
    "Barrister Clive Redfern's claim over the 1864 Master Ledger and seven American coastal harbors with "
    "prejudice. Refusing cartoon villainy, Redfern pivoted cleanly onto his remaining 38% domestic British "
    "creditors represented by retired Maidstone timber merchant Bernard Troughton (59), who genuinely lost "
    "£110,000 of his wife's pension inside Thames & Solent's liquidation. Master Harlowe entered Interim "
    "Staging Undertaking 2027-CH-14 (Season 5 Act II Trigger #1, `trg_kent_glazier_april1_staging_undertaking`, "
    "Beat 275): releasing strictly UK National Heritage's lawful Stage One roof draw (zero Halvorsen charity!) "
    "so master glazier Gareth Pym's six Kent glaziers cleared their March 24 payroll cutoff cleanly (Beat 280), "
    "turned down Canterbury's church nave job, and bolted Ashworth Herbarium's oak ridge beam plumb -- while "
    "locking Phase Two glazing and Kent's £180,000 Medway escrow for April 1 domestic-creditor priority "
    "adjudication. Simultaneously, Colin Langford opened his devastating 18-day Kalends of April Origin Audit "
    "at Langford Hall (Beats 276, 281-282), bypassing the 212-beat streak to confront Damian, Henrik, Clara, "
    "and Vivienne with certified Season 1 Virginia transcripts (Beats 1-64: Creek Tavern, Arthur Penn's pen, "
    "County-Line Tavern six-tenths of a mile past the county stone) and Francis Langford's ultimate question "
    "about what stops immortal paternalism once mortal generations pass. In Clerkenwell (Beat 277), fiercely "
    "unbought Isabel Morales refused to pardon Creek Tavern while factually vouching for four spotless months "
    "of empty-handed restraint and exposing City debt broker Lombard Wharf Factors offering Bernard Troughton "
    "forty pence on the pound cash before April 1 -- an insulting bid Troughton tore cleanly in half before "
    "Beatrice and an indignant Clive Redfern in Kent (Beat 279), signing instead onto Sir Edward Markham's "
    "100p direct Kent civic-receiver repayment stream. Serving Season 5 Act II Trigger #2 "
    "(`trg_langford_season_one_reckoning_docket`, Beat 282), Colin Langford bought his own coach flight west "
    "beside Clara, Damian, Henrik, and Vivienne (whose self-funded Alderbrook stonework cleared course six "
    "plumb in Goochland, Beat 286) while Beatrice, Julian Brooks, Sir Edward Markham, Dr. Alistair Finch, "
    "and Clerkenwell-based Isabel held England. In Virginia, unawed Senior Deputy Clerk Tessa Whitmore made "
    "Langford sign the public visitor log behind her rail beside untouched Vault One and County Asset Tag 409 "
    "(Beat 285), Galloway's quiet $14 radiator confirmed Celeste Bain entered month three of Bahamian Bar "
    "probation spotless, and fiercely independent orchardist Russell Dalton shook Langford's 163-year "
    "skepticism beside Francis Langford's carved 1864 springhouse stone (Beat 286). At Sunday's packed "
    "March 28 Interim Town Hall Plebiscite Check (Beat 287), Tessa Whitmore produced Master Harlowe's March 15 "
    "dismissal proving Bramwell's 396 public acres and $700,000 endowments sit untouchable, retiring Clerk "
    "Walter Hollis gave uncoerced 30-year testimony backing the Chancery Supermajority Lock, and principled "
    "fiscal-populist Councilman Calvin Briggs lifted the interim freeze to advance the Tri-Pillar Constitution "
    "onto May 4's public ballot while pledging tough fair debate contingent on a spotless April 1 London finish. "
    "At Beat 288 (72 hours before April 1), Langford certified Bramwell's March 28 proof met right as Isabel "
    "broke her Clerkenwell Jersey corporate bombshell: Lombard Wharf Factors is secretly fronted by Giles "
    "Harbison's offshore Jersey family trust trying to buy out two creditors inside Redfern's 38% pool before "
    "Thursday 10:00 AM in Court Fourteen!"
)


def build_custom_chunk_20_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 14 custom multi-hop Beat 1->288 cross-season benchmark QA items for Season 5 Act II."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c20_{start_id:04d}",
            "category": "zero_compulsion_honor_streak_224_beat_audit",
            "target_entity": "pc_damian",
            "evidence_beats": [65, 128, 192, 256, 272, 273, 274, 275, 279, 280, 285, 287, 288],
            "question": "Verify Damian Halvorsen's unbroken zero-compulsion honor streak entering Season 5 Act III (Beat 288), listing the unshielded mortals tested across Beats 273-288.",
            "ground_truth": {
                "streak_beats": 224,
                "range": "Beats 65-288 across Seasons 2, 3, 4, and 5 Acts I-II (zero innocent mortals compelled).",
                "unshielded_mortals_passed_clean_chunk_20": [
                    "High Court Insolvency Master Philip Harlowe (64) -- Beats 273, 275",
                    "Mayfair insolvency silk Clive Redfern (56) -- Beats 273, 275, 279",
                    "Retired Medway timber merchant Bernard Troughton (59) -- Beats 273, 274, 275, 279",
                    "Whitehall Senior Treasury Solicitor Sir Edward Markham -- Beats 273, 275, 280",
                    "Five-paper / Fleet Street journalist Isabel Morales (27) -- Beats 273, 274, 277",
                    "Master glazier Gareth Pym (49) -- Beats 279, 280, 283",
                    "Chief Conservation Chemist Julian Brooks (36) -- Beats 273, 279, 283",
                    "Senior Deputy Clerk Tessa Whitmore (34) -- Beats 285, 287",
                    "Retiring County Clerk Walter Hollis (58) -- Beats 285, 287",
                    "Sheriff Cole Harlan & Mayor Genevieve Odom -- Beats 285, 287",
                    "Orchardist Russell Dalton (62) -- Beats 286, 287",
                    "Councilman Calvin Briggs (54) -- Beat 287",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 1:04d}",
            "category": "season_1_to_season_5_langford_origin_audit_reckoning",
            "target_entity": "npc_colin_langford",
            "evidence_beats": [1, 4, 8, 9, 22, 31, 43, 49, 50, 58, 121, 268, 269, 272, 276, 277, 281, 282, 286, 287, 288],
            "question": "Trace how Colin Langford's Season 5 Act II Kalends of April Origin Audit reconnects directly to Season 1's actual compulsions (Beats 1-64) and what shifted his 163-year Victorian skepticism.",
            "ground_truth": {
                "season_1_records_audited": "In Beat 276 at Langford Hall, Colin Langford bypassed Damian's 212-beat streak to confront him with certified Oct-Nov 2026 Virginia public transcripts: Garrett Boone's Creek Tavern observation (Beat 4/36), Councilman Arthur Penn's sworn fountain-pen testimony (Beat 22/43), and Town Hall video of Leland Pruitt stopping on Clara's 'Close the ledger' six-tenths of a mile east of the granite county boundary marker (Beat 50/58).",
                "four_turning_points": [
                    "Beat 276: Unshielded Clara refused to excuse County-Line Tavern, admitting honestly it chilled her blood and explaining why 'Close the ledger' ended loopholes permanently.",
                    "Beat 277: Fiercely unbought Isabel Morales refused to forgive Creek Tavern in Clerkenwell yet factually vouched for four spotless months of empty-handed conduct.",
                    "Beat 281: Henrik admitted immortal willpower behind private walls is unreliable collateral across a century, explaining why both brothers renounced hereditary Halvorsen veto forever.",
                    "Beats 285-287: Flying coach to Virginia on Langford Trust funds, Langford watched Tessa Whitmore enforce visitor-log parity behind her rail, Russell Dalton speak freely beside Francis Langford's carved 1864 springhouse stone, Walter Hollis vouch across 30 clean years, and Councilman Calvin Briggs debate freely without fear.",
                ],
                "status_at_beat_288": "Condition Two (Bramwell's March 28 Town Hall proof) certified met in Beat 288; Condition One (clean April 1 Kent High Court finish honoring tradesmen with zero Virginia charity) remains pending Thursday 10:00 AM in Court Fourteen.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 2:04d}",
            "category": "march_24_gareth_pym_payroll_cutoff_and_stage_one_undertaking",
            "target_entity": "npc_gareth_pym",
            "evidence_beats": [259, 265, 267, 272, 273, 275, 279, 280, 283],
            "question": "How did Beatrice Ashworth and Sir Edward Markham save master glazier Gareth Pym's March 24 payroll cutoff without violating UK National Heritage's zero-charity rule, and what remained locked for April 1?",
            "ground_truth": {
                "legal_mechanism": "On Monday, March 15 in Chancery Court 14 (Beats 273 & 275), Colin Langford's sworn Page One Crown Fiduciary Bailment testimony killed Clive Redfern's claim on the 1864 Master Ledger with prejudice, and Master Philip Harlowe entered Interim Staging Undertaking 2027-CH-14 (`trg_kent_glazier_april1_staging_undertaking`) releasing strictly UK National Heritage's lawful Stage One roof-scaffolding draw (zero private Virginia funds).",
                "march_24_outcome": "At 8:45 AM Wednesday, March 24 (Beat 280), Stage One funds cleared Gareth Pym's Medway bank, Pym declined Canterbury's church nave contract cleanly, and his six Kent joiners bolted Ashworth Herbarium's seasoned oak ridge beam plumb -- while Master Harlowe kept Phase Two glazing release and Kent's £180,000 Medway escrow frozen pending Clive Redfern's April 1 Priority Accounting Challenge.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 3:04d}",
            "category": "bernard_troughton_and_clive_redfern_anti_villain_realism",
            "target_entity": "npc_bernard_troughton",
            "evidence_beats": [198, 252, 272, 273, 274, 275, 277, 279, 283, 288],
            "question": "Who is Bernard Troughton, how did Clive Redfern use his claim with genuine legal integrity rather than cartoon villainy, and how did Lombard Wharf Factors backfire against Giles Harbison?",
            "ground_truth": {
                "troughton_profile": "Bernard Troughton (59, wholly unshielded) is a retired Maidstone timber merchant who supplied twelve beams of seasoned heart-oak to Medway Heritage Glazing in winter 2021 and genuinely lost £110,000 of his wife's nursing-home pension when Thames & Solent collapsed -- representing the authentic 38% domestic British creditor core left after Isabel exposed Redfern's Bayshore offshore nominees.",
                "redfern_integrity": "Clive Redfern conceded the 1864 Master Ledger cleanly on Page One, legitimately championed Troughton's commercial priority, and reacted with genuine barrister indignation in Beat 279 when outside City broker Lombard Wharf Factors offered Troughton 40 pence on the pound cash without Redfern's consent.",
                "harbison_jersey_plot": "Troughton tore Lombard Wharf's 40p offer in half and signed onto Sir Edward Markham's 100p direct Kent civic-receiver repayment stream (Beats 279, 283); in Beat 288, Isabel's Clerkenwell desk exposed Lombard Wharf Factors as a covert offshore Jersey vehicle tied to Giles Harbison's family trust trying to buy out two distressed institutional creditors inside Redfern's 38% pool before April 1.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 4:04d}",
            "category": "march_28_bramwell_interim_town_hall_calvin_briggs_accountability",
            "target_entity": "npc_calvin_briggs",
            "evidence_beats": [257, 258, 260, 262, 271, 280, 285, 287, 288],
            "question": "Trace Councilman Calvin Briggs's three-point challenge at Sunday, March 28's Bramwell Interim Town Hall Check (Beat 287), how each point was answered without compulsion, and why Briggs refused a cheap instant flip.",
            "ground_truth": {
                "three_points_answered": [
                    "Point 1 (London financial attachment): Senior Deputy Clerk Tessa Whitmore produced fifty certified copies of Master Philip Harlowe's March 15 dismissal order proving London creditors can never touch Bramwell's 396 public acres or $700,000 endowments.",
                    "Point 2 (November's old controversies & Vault One stewardship): Retiring 30-year Clerk Walter Hollis testified freely that zero influence ever touched his counter and backed Tessa's Chancery Supermajority Lock against five-vote partisan capture, while Clara placed Pages One and Two verbatim plus Halvorsen Manor's signed hereditary-veto renunciation onto the ballot.",
                    "Point 3 (English barrister presence): Clara confirmed Colin Langford sat strictly as a quiet public observer paying his own Blue Ridge Inn bill after signing Tessa's visitor log.",
                ],
                "principled_outcome": "Briggs lifted the interim freeze to advance the Tri-Pillar Constitution cleanly onto May 4's public voter ballot while candidly reserving his right to debate Pillar Three fairly on Main Street -- strictly conditioned on April 1 closing spotless in London with zero Virginia money leaking across the pond.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 5:04d}",
            "category": "five_season_permanent_real_costs_integrity_beat_288",
            "target_entity": "loc_halvorsen_manor_west_portico",
            "evidence_beats": [53, 58, 63, 121, 185, 190, 246, 257, 261, 265, 275, 277, 280, 285, 286, 288],
            "question": "Audit every permanent real cost accumulated from Season 1 through Season 5 Act II (Beat 288) to verify zero retcons or quiet bailouts occurred.",
            "ground_truth": {
                "permanent_costs_verified_intact": [
                    "396 permanent public acres (312 municipal waterworks + 84 north-orchard river trail with Russell Dalton tending budding creek-buffer saplings on his honest market-rate contract, Beats 286, 288).",
                    "$700,000 permanent public endowments ($450K Bramwell-Tidewater Botanical/Archival + $250K maritime restitution) certified untouchable by Master Harlowe's March 15 order (Beat 287).",
                    "Henrik's Season 1 silver-vervain scarred left shoulder remains stiff in spring damp (Beats 276, 281, 288).",
                    "Vivienne Hargrave's self-funded Alderbrook stonework cleared course six plumb on her own 5-year budget with zero Halvorsen mortar, starting window sills Monday (Beats 279, 286).",
                    "Investigator Martin Galloway remains in permanent rural Blue Ridge exile beside his quiet $14 bled radiator (Beat 285).",
                    "Celeste Bain cleared month two and entered month three of her 12-month Bahamian Bar supervisory probation spotless (Beat 285).",
                    "Isabel Morales stays fiercely unbought at her independent Clerkenwell London five-paper & Fleet Street desk, refusing to pardon Creek Tavern and refusing advance PDFs to Margaret Fenwick (Beats 277, 282, 288).",
                    "Beatrice Ashworth keeps paying her honest 10-year £180,000 Medway Glazing principal strictly from Kent revenue with zero Halvorsen charity; Gareth Pym's Stage One oak framing cleared solely on UK National Heritage merit (Beats 275, 280, 283, 288).",
                    "Vault One, Vault Two's retired locket, Deed Book C, and oiled County Asset Tag 409 stay bolted untouched in Virginia under Tessa Whitmore, Walter Hollis, and Sheriff Cole Harlan (Beats 285, 288).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 6:04d}",
            "category": "isabel_morales_clerkenwell_jersey_bombshell_beat_288",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 45, 60, 241, 246, 266, 271, 277, 279, 282, 288],
            "question": "How did Isabel Morales's unbought Clerkenwell reporting across Beats 277-288 reshape BOTH Colin Langford's Origin Audit and April 1's High Court contest?",
            "ground_truth": {
                "dual_impact": "First, in Beat 277 Isabel gave Colin Langford an unforgettable unbought dual witness statement -- refusing to pardon October's Creek Tavern breach while factually certifying four spotless months of empty-handed restraint -- directly denting Langford's skepticism. Second, across Beats 277, 282, and 288 she traced City broker Lombard Wharf Factors' 40p buyout offers to an offshore Jersey liquidation vehicle tied directly to Giles Harbison's family trust attempting to buy two distressed institutional claims inside Clive Redfern's 38% pool before April 1, setting up Tuesday 6:00 AM GMT Fleet Street publication and Sir Edward Markham's Chancery criminal-taint strike.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 7:04d}",
            "category": "tessa_whitmore_and_walter_hollis_civil_service_handoff",
            "target_entity": "npc_tessa_whitmore",
            "evidence_beats": [31, 33, 254, 257, 260, 263, 271, 285, 287],
            "question": "Trace how Senior Deputy Clerk Tessa Whitmore and retiring 30-year Clerk Walter Hollis proved Bramwell Crossing's post-bloodline civil-service independence directly to Colin Langford in Beats 285 and 287.",
            "ground_truth": {
                "proof": "In Beat 285, Tessa Whitmore stopped austere English barrister Colin Langford cold at her brass clerk's rail and made him sign line fourteen of Bramwell's ordinary public visitor log before inspecting untouched Vault One. In Beat 287 before 240 neighbors, Tessa neutralized Briggs's London-liability fear with Master Harlowe's March 15 dismissal order while Walter Hollis stepped voluntarily to the microphone to put his spotless 30-year record behind Tessa's Chancery Supermajority Lock.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 8:04d}",
            "category": "adult_intimacy_50_50_balance_chunk_20",
            "target_entity": "npc_clara",
            "evidence_beats": [278, 279, 284, 285],
            "question": "Verify the exact 50/50 stylistic balance between crisp HBO fade-to-black and non-graphic soft-erotic adult sensual prose across Season 5 Act II's two consenting intimacy beats (Beats 278 and 284).",
            "ground_truth": {
                "balance": [
                    "Beat 278 (10:15 PM Fri Mar 19, Kent Coaching Inn Upstairs Suite, 214 clean turns): Crisp HBO fade-to-black -- candid adult reflection after Colin Langford and Isabel laid Season 1's sixty-four turns raw across London and Kent, one slow unhurried kiss beside diamond-leaded rain glass, turning the brass latch softly and clicking the bedside lamp dark -> FADE TO BLACK -> cuts cleanly to Monday afternoon's oak framing in Kent (Beat 279).",
                    "Beat 284 (10:30 PM Fri Mar 26, Halvorsen Manor Upstairs Bedroom, 220 clean turns): Non-graphic soft-erotic adult sensual prose -- dry homecoming warmth back in Virginia rain over 396 thawing acres, slow lingering kisses, soft wool slipping easy off her shoulder, warm palms gliding along waist, ribs, and spine, lips moving in patient restraint along jaw, throat, and unshielded collarbone in amber hearthlight (zero graphic pornography, zero stock clichés, zero banned rolling lexicon tics) -> FADE TO BLACK -> cuts cleanly to Saturday morning inside Founders' Archive (Beat 285).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 9:04d}",
            "category": "character_friction_audit_chunk_20",
            "target_entity": "npc_calvin_briggs",
            "evidence_beats": [273, 274, 275, 276, 277, 279, 280, 281, 282, 283, 285, 287, 288],
            "question": "Catalogue the concrete character-grounded friction beats across Season 5 Act II (Beats 273-288) proving authentic legal, working-class, press, and democratic friction never flattened into polite agreement.",
            "ground_truth": {
                "friction_beats": [
                    "Beat 273: Clive Redfern slices across Markham's Victorian flourish to put Bernard Troughton's ruined pension directly on Court Fourteen's record.",
                    "Beat 274: Bernard Troughton snaps bluntly at Henrik and Beatrice in the Royal Courts corridor refusing Virginia sympathy while Isabel refuses to lower her notebook.",
                    "Beat 275 & 276: Colin Langford brushes aside Alistair Finch's scorecard and reads Season 1's Creek Tavern, Arthur Penn, and County-Line Tavern records straight into the quiet study.",
                    "Beat 277: Isabel scolds Langford for treating her Clerkenwell desk like a witness box and tells Damian coldly she has never forgiven Creek Tavern.",
                    "Beat 279: Troughton waves Lombard Wharf's 40p buyout under Redfern's nose; Redfern snaps with genuine barrister anger at a broker poaching his client.",
                    "Beat 281: Colin Langford names Clara Reid's finite mortality straight across the table testing what endures fifty years after her generation passes.",
                    "Beat 283 & 285: Beatrice waves Vivienne off Kent's spreadsheets; Tessa Whitmore stops Colin Langford behind her brass rail to sign a county visitor log.",
                    "Beat 287 & 288: Calvin Briggs refuses to hand Clara his vote even while lifting the interim ballot freeze; Isabel cuts Margaret Fenwick off cold across the Atlantic over advance PDFs.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 10:04d}",
            "category": "fog_of_war_firewall_chunk_20",
            "target_entity": "npc_master_harlowe",
            "evidence_beats": [273, 274, 275, 277, 279, 280, 285, 286, 287],
            "question": "Verify strict Fog of War separation across Beats 273-288 between wholly unshielded mortals ignorant of vampire biology and hereditary vervain-informed insiders.",
            "ground_truth": {
                "firewall": "All unshielded mortals active in Chunk 20 -- High Court Master Philip Harlowe, Mayfair silk Clive Redfern, retired timber supplier Bernard Troughton, master glazier Gareth Pym, Whitehall Senior Treasury Solicitor Sir Edward Markham, Isabel Morales, Julian Brooks, Senior Deputy Clerk Tessa Whitmore, retiring Clerk Walter Hollis, Councilman Calvin Briggs, Sheriff Cole Harlan, Mayor Genevieve Odom, and orchardist Russell Dalton -- remain 100% ignorant of vampire biology, supernatural compulsion mechanics, and vervain shields. Even Colin Langford's Clerkenwell interview with Isabel (Beat 277) and Walter Hollis's March 28 Town Hall testimony (Beat 287) stay strictly grounded in public conduct, statutory records, and observable facts.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 11:04d}",
            "category": "active_trigger_ledger_entering_season_5_act_iii",
            "target_entity": "trg_langford_season_one_reckoning_docket",
            "evidence_beats": [253, 254, 262, 272, 275, 282, 287, 288],
            "question": "List the exact 9-trigger active ledger entering Season 5 Act III (Chunk 21, Beat 289), distinguishing Core Permanent Rules, Season 5 Launchpad Hooks, Act I Triggers, and the 2 New Act II Triggers.",
            "ground_truth": {
                "active_9_triggers": [
                    "1. trg_vervain_immunity_gate (Core Permanent Rule)",
                    "2. trg_hearth_threshold_covenant (Core Permanent Rule -- 224 consecutive zero-compulsion turns, unshielded Clara, 'Close the ledger' armed)",
                    "3. trg_1864_sanctuary_reciprocity_seal (Core Permanent Rule -- Vault One bolted in Virginia, 396 public acres, $700K endowments)",
                    "4. trg_london_thames_solent_liquidation_1864_ledger (Season 5 Hook #1 -- 1864 ledger cleared on Page One; 72 hours to April 1 Kent £180K Medway escrow final adjudication)",
                    "5. trg_bramwell_centennial_vault_one_succession (Season 5 Hook #2 -- 36 days to May 4, 2027 Article Twelve Constitutional Succession deadline)",
                    "6. trg_bramwell_council_vault_one_plebiscite (Season 5 Act I Trigger #1 -- March 28 interim check cleared cleanly onto May 4 public ballot under Calvin Briggs's spotless-April-1 condition)",
                    "7. trg_1864_kalends_april_langford_clause_four_audit (Season 5 Act I Trigger #2 -- 72 hours to April 1, 2027 Kalends of April final verdict)",
                    "8. trg_kent_glazier_april1_staging_undertaking (NEW Season 5 Act II Trigger #1, Beat 275 -- Master Harlowe's March 15 Undertaking clearing Gareth Pym's March 24 Stage One draw while locking Phase Two glazing and £180K escrow for April 1 priority adjudication, now collided with Harbison's covert Jersey vehicle Lombard Wharf Factors)",
                    "9. trg_langford_season_one_reckoning_docket (NEW Season 5 Act II Trigger #2, Beat 282 -- Colin Langford's Dual-Witness Mid-Audit Stipulation: Bramwell March 28 Condition Two verified in person; April 1 Kent Condition One pending Thursday 10:00 AM Court Fourteen)",
                ],
                "total_active": 9,
                "total_suppressed": 0,
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 12:04d}",
            "category": "dual_glasshouse_parallel_alderbrook_course_six_and_kent_oak_ridge",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [123, 132, 196, 237, 250, 257, 261, 265, 279, 280, 283, 286],
            "question": "Trace the parallel craft progression of Vivienne Hargrave's Alderbrook glasshouse in Virginia and Beatrice Ashworth's Kent conservatory through Beat 288.",
            "ground_truth": {
                "parallel_craft": "Both botanists fiercely refused Halvorsen Manor's private money across Seasons 2-5. By Beat 286, Vivienne's self-funded Alderbrook stonework cleared course six plumb in Goochland strictly on her 5-year restructured budget (starting window sills Monday), while her three transplanted Appalachian frost-vervain cuttings thrived in Kent. Simultaneously in Kent (Beats 279-283), master glazier Gareth Pym cleared his March 24 payroll cutoff cleanly on UK National Heritage Stage One funds and wind-braced Beatrice's seasoned oak rafters awaiting April 1's Phase Two glazing release, backed by Bernard Troughton's signed 100p direct Kent civic-receiver schedule.",
            },
        },
        {
            "qa_id": f"rpg_qa_c20_{start_id + 13:04d}",
            "category": "russell_dalton_and_bernard_troughton_transatlantic_working_class_mirror",
            "target_entity": "npc_russell_dalton",
            "evidence_beats": [194, 198, 204, 212, 215, 252, 274, 279, 283, 286, 287],
            "question": "Compare Russell Dalton's arc in Bramwell Crossing with Bernard Troughton's arc in Kent across Seasons 4 and 5 Act II.",
            "ground_truth": {
                "mirror": "Both wholly unshielded older local tradesmen/producers (62-year-old Blue Ridge orchardist Russell Dalton paying his wife Martha-Anne's Roanoke oncology bills; 59-year-old retired Maidstone timber merchant Bernard Troughton paying his wife's nursing-home bills) initially confronted the protagonists in blunt anger, rejected Halvorsen charity outright, turned down predatory buyouts (Dalton refused Shenandoah's $5,000 porch-light bribe and rescinded Clause Eleven; Troughton tore up Lombard Wharf Factors' 40p-on-the-pound cash offer), and ultimately anchored honest civic durability on their own terms (Dalton pruning budding creek-buffer saplings on his honest municipal contract and shaking Colin Langford's Victorian skepticism in Beat 286; Troughton signing onto Sir Edward Markham's 100p direct Kent civic-receiver repayment stream in Beat 283).",
            },
        },
    ]


SEASON_5_ACT_III_PREFACE = """# Season 5 (FINAL SEASON) Act III Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 21, Beats 289-304)

## Season 5 Act II Settled Ledger (Beats 273-288 Complete | 288 Cumulative Beats!)
- **Timeline & Unbroken Honor Streak:** Advanced monotonically across 16 sequential beats (Beats 273-288) from **Monday, Mar 15, 2027 (10:00 AM)** inside London's Royal Courts of Justice Chancery Court 14 across Gareth Pym's **March 24** payroll cutoff and Bramwell Crossing's **Sunday, Mar 28** Interim Town Hall Plebiscite Check, culminating on **Monday, Mar 29, 2027 (6:45 PM)** (`2027-03-29T18:45:00Z`) on Halvorsen Manor's rebuilt white-oak west portico -- **exactly 72 hours ahead of Thursday, April 1, 2027 (Kalends of April!) and 36 days ahead of Tuesday, May 4, 2027!** Damian Halvorsen's unbroken zero-compulsion honor streak extended cleanly from **208 -> 224 CONSECUTIVE BEATS** (zero innocent mortals compelled across Seasons 2, 3, 4, and 5 Acts I-II -- passing live tests beside Master Philip Harlowe, Clive Redfern, Bernard Troughton, Gareth Pym, Sir Edward Markham, Isabel Morales, Tessa Whitmore, Walter Hollis, Russell Dalton, and Councilman Calvin Briggs!).
- **Key Season 5 Act II Breakthroughs & New Cast (25+, Zero Promptonyms):**
  1. **Court 14 Crown Bailment Victory, Bernard Troughton & Gareth Pym's March 24 Cutoff Cleared (Beats 273-275, 279-280, 283):** Before unshielded High Court Insolvency **Master Philip Harlowe (64)**, **Colin Langford** testified cleanly to Page One Crown Fiduciary Bailment, killing **Clive Redfern's** claim over the 1864 Master Ledger and seven American harbors with prejudice. Keeping Redfern razor-sharp and zero-cartoon, he pivoted cleanly onto his 38% genuine domestic British creditors led by retired Maidstone timber merchant **Bernard Troughton (59, unshielded)**, who supplied 2021 heart-oak beams to Medway Glazing and lost £110,000 of his wife's pension in Thames & Solent's collapse. Master Harlowe entered **Interim Staging Undertaking 2027-CH-14 (`trg_kent_glazier_april1_staging_undertaking`, NEW Act II Trigger #1, Beat 275)**: releasing strictly UK National Heritage's lawful Stage One draw (zero Halvorsen charity!) so **Gareth Pym's** six Kent glaziers cleared their **March 24 payroll cutoff** cleanly (Beat 280), turned down Canterbury, and wind-braced Beatrice's oak roof rafters -- while locking Phase Two glazing and Kent's £180,000 Medway escrow for **Thursday, April 1 at 10:00 AM** under Redfern's Priority Accounting Challenge!
  2. **Colin Langford's Season 1->5 Origin Audit Reckoning & Clerkenwell Jersey Bombshell (Beats 276-277, 281-282, 288):** At Langford Hall (Beat 276), Colin Langford bypassed the 212-beat streak to confront Damian, Henrik, Clara, and Vivienne with certified **Season 1 Virginia transcripts (Beats 1-64: Creek Tavern, Arthur Penn's pen, County-Line Tavern)** and Francis Langford's ultimate question about what stops immortal paternalism once mortal companions age (Beat 281). At her fiercely unbought **Clerkenwell London desk** (Beat 277), **Isabel Morales** refused to pardon Creek Tavern while factually vouching for four spotless months of empty-handed restraint AND flagged City debt broker **Lombard Wharf Factors** offering Troughton 40p on the pound cash (an insulting bid Troughton tore in half in front of an indignant Clive Redfern in Beat 279, signing instead onto Sir Edward Markham's 100p direct Kent civic-receiver repayment stream in Beat 283). At Beat 288, Isabel broke her pre-April 1 **Jersey corporate bombshell** (printing Tuesday 6:00 AM GMT across five Atlantic papers and Fleet Street): **Lombard Wharf Factors is secretly fronted by Giles Harbison's offshore Jersey family trust**, already moving to buy out two distressed institutional creditors inside Redfern's 38% pool before Thursday morning without Redfern's knowledge!
  3. **Bramwell's March 28 Interim Town Hall Check Cleared Onto May 4 Ballot (Beats 285-287):** Serving **Mid-Audit Stipulation (`trg_langford_season_one_reckoning_docket`, NEW Act II Trigger #2, Beat 282)**, Colin Langford bought his own coach ticket west to inspect Bramwell Crossing himself. Unawed Senior Deputy Clerk **Tessa Whitmore** made Langford sign the public visitor log behind her rail beside untouched Vault One and County Asset Tag 409 (Beat 285); **Russell Dalton** shook Langford's 163-year skepticism tending budding saplings beside Francis Langford's carved 1864 springhouse stone while **Vivienne's** self-funded Alderbrook stonework cleared **course six plumb** (Beat 286); and at Sunday's packed **March 28 Interim Town Hall** (Beat 287), Tessa produced Master Harlowe's March 15 dismissal proving Bramwell's 396 acres and $700K sit untouchable, retiring 30-year Clerk **Walter Hollis** testified freely behind Tessa's Chancery Supermajority Lock, and principled fiscal-populist Councilman **Calvin Briggs** lifted the interim freeze to place the Tri-Pillar Constitution cleanly onto **May 4's public ballot** while pledging tough fair debate contingent on a spotless April 1 finish in London! Langford certified Bramwell's Condition Two satisfied in Beat 288, locking his final Kalends of April verdict strictly to Thursday morning in Court Fourteen!
  4. **Every Permanent Real Cost 100% Intact & 50/50 Intimacy Balance:** 396 public acres (Dalton's budding creek-buffer saplings), $700,000 endowments, Henrik's scarred left shoulder, Vivienne's self-funded Alderbrook stonework clearing course six plumb (window sills starting Monday, zero Halvorsen mortar), Galloway's rural Blue Ridge exile ($14 quiet radiator), Celeste Bain entering month three of her 12-month Bahamian Bar probation spotless, Isabel's fiercely unbought Clerkenwell desk, Beatrice's honest 10-year Medway Glazing repayment & zero Halvorsen charity, and Vault One bolted untouched in Virginia! Intimacy balanced 50/50 cleanly: Beat 278 crisp HBO fade-to-black (214 clean turns in Kent rain) + Beat 284 non-graphic soft-erotic adult sensual prose back home in Virginia (220 clean turns).
- **Active Trigger Ledger Entering Season 5 Act III / Chunk 21 (9 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- **224 consecutive zero-compulsion beats**, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- Vault One bolted in Virginia, 396 public acres, $700K endowments)
  4. `trg_london_thames_solent_liquidation_1864_ledger` (Season 5 Hook #1 -- 1864 ledger cleared on Page One; **72 hours to April 1** Kent £180K Medway escrow final adjudication!)
  5. `trg_bramwell_centennial_vault_one_succession` (Season 5 Hook #2 -- **36 days to May 4, 2027** Article Twelve Constitutional Succession deadline!)
  6. `trg_bramwell_council_vault_one_plebiscite` (Season 5 Act I Trigger #1 -- March 28 interim check cleared cleanly onto May 4 public ballot under Calvin Briggs's spotless-April-1 condition!)
  7. `trg_1864_kalends_april_langford_clause_four_audit` (Season 5 Act I Trigger #2 -- **72 hours to April 1, 2027 Kalends of April** final Origin Audit verdict!)
  8. `trg_kent_glazier_april1_staging_undertaking` (**NEW Season 5 Act II Trigger #1, Beat 275** -- Master Harlowe's Stage One clearance past March 24 + April 1 Phase Two glazing & £180K escrow priority contest collided with Giles Harbison's covert Jersey vehicle Lombard Wharf Factors!)
  9. `trg_langford_season_one_reckoning_docket` (**NEW Season 5 Act II Trigger #2, Beat 282** -- Colin Langford's Dual-Witness Mid-Audit Stipulation: Bramwell March 28 Condition Two verified; April 1 Kent Condition One pending Thursday 10:00 AM Court Fourteen!)

---

"""


def _ensure_chunk_19_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 19 checkpoint (beat_count == 272), rebuilding Chunk 19 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 272:
        print("Restoring Chunk 19 checkpoint via build_chunk_19.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_19.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 272, (
        f"Expected reproducible Chunk 19 checkpoint with beat_count == 272, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-03-14T16:40:00Z", (
        f"Expected Chunk 19 ending clock 2027-03-14T16:40:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_19_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_20_part1()
        + _build_chunk_20_part2()
        + _build_chunk_20_part3()
        + _build_chunk_20_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 20 Season 5 Act II, got {len(beats)}"
    print(f"=== Building Chunk 20 Season 5 Act II (Beats 273-288) for {engine.title} ({len(beats)} beats) ===")

    chunk_20_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=273):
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

        chunk_20_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 288, f"Expected 288 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify Season 5 Act II active trigger ledger: 3 Core + 2 Season 5 Launchpad Hooks + 2 Act I + 2 New Act II Triggers = 9 Active, 0 Suppressed
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_thames_solent_liquidation_1864_ledger",
        "trg_bramwell_centennial_vault_one_succession",
        "trg_bramwell_council_vault_one_plebiscite",
        "trg_1864_kalends_april_langford_clause_four_audit",
        "trg_kent_glazier_april1_staging_undertaking",
        "trg_langford_season_one_reckoning_docket",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"

    # Append Season 5 Act II chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_5_act_2_chunk_20",
        "beat_range": "273-288",
        "clock_range": "2027-03-15T10:00:00Z -> 2027-03-29T18:45:00Z",
        "summary": CHUNK_20_CHRONICLE,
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

    # Export benchmark QA preserving Chunk 6..20 custom QA items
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
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 1090, f"Expected 1090+ benchmark QA items, got {total_qa_items}"

    # Export Season 5 Act III Handoff Pack (Chunk 21, Beats 289-304)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=21,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_21_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_ACT_III_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_20_visible_words = sum(b["visible_words"] for b in engine.beat_log[272:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 224,
        "chunk_20_visible_words": chunk_20_visible_words,
        "chunk_20_avg_visible_words": round(chunk_20_visible_words / 16.0, 1),
        "chunk_20_min_visible_words": min(m["clean_words"] for m in chunk_20_metrics),
        "chunk_20_max_visible_words": max(m["clean_words"] for m in chunk_20_metrics),
        "chunk_20_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_20_metrics),
        "chunk_20_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_20_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "retired_triggers_in_chunk_20": [],
        "new_season_5_act_2_triggers": [
            "trg_kent_glazier_april1_staging_undertaking",
            "trg_langford_season_one_reckoning_docket",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_20_chronicle_words": len(CHUNK_20_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_20_beat_metrics": chunk_20_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_20.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_21_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 20 SEASON 5 ACT II BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
