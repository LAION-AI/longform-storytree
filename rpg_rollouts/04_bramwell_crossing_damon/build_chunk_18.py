"""Build Chunk 18 -- Season 4 Finale: The Dual-Chamber Seal & The Winter Homecoming (Beats 241-256)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 17 Season 4 Act III checkpoint
(`beat_count == 240` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 17 if needed), advances 16 sequential beats
(Beats 241-256) monotonically from Tuesday, Feb 2, 2027 (8:10 AM) through the
10:00 AM-4:00 PM Hearing Room One Crown Compliance Bench & Westminster Unanimous
Ratification Tribunal climax into early February winter homecoming on Thursday,
Feb 4, 2027 (10:45 PM) mirroring Beats 1, 64, 128, and 192, validates every beat
with zero errors, zero warnings, 350-500 visible screenplay words, and >=0.80
dialogue ratio, folds world/mind/narrative state deterministically, extends the
unbroken zero-compulsion honor streak from 176 to 192 consecutive beats across
Seasons 2, 3, and 4, preserves all permanent real costs intact (396 public acres,
$700,000 public endowments, Henrik's scarred left shoulder, Vivienne's self-funded
Alderbrook stone courses, Galloway's rural Blue Ridge exile with his $14 brass
bleed valve, Celeste Bain's 12-month Bahamian Bar probation, Isabel's fiercely
unbought 5-paper Atlantic bureau, and Beatrice Ashworth's honest April 1 Kent roof
build carrying her lawful 10-year Medway Glazing principal with zero Halvorsen
charity), cleanly retires ALL SIX Season 4 conditional triggers to `expired`
on-screen, plants 2 crisp Season 5 (FINAL SEASON) hooks entering Chunk 19
(`trg_london_thames_solent_liquidation_1864_ledger` and
`trg_bramwell_centennial_vault_one_succession`), appends a Season 4 Finale
chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (256 cumulative beats)
  - beats.jsonl (256 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 256 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-18 cross-season QA items)
  - chunk_19_handoff.md (Season 5 Final Season Launchpad handoff for Beats 257-272)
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
            "Whitehall diplomats, Beatrice Ashworth, rotating coastal custodians, and Vivienne Hargrave maintain hereditary vervain discipline while Clara stands wholly unshielded and federal/legal/county mortals remain unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian maintains unbroken zero compulsion across every unshielded mortal (Trevor Langley, Senior Judge Halstead, AUSA Kenneth Delgado, Sir Edward Markham, Isabel Morales, Clerk Walter Hollis, Sheriff Cole Harlan, Russell Dalton, Mayor Odom) with Clara's 'Close the ledger' live.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One, 312 municipal waterworks acres, 84 north-orchard public river-trail easement acres, and $700,000 in public endowments stand permanently recorded under Virginia law.",
        ),
        "trg_london_privy_admiralty_archivist": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_margaret_fenwick", "npc_vivienne_hargrave"],
            "firing",
            "45-day Crown-Admiralty Transatlantic Archive inspection led by Dr. Alistair Finch culminating inside Hearing Room One on Tuesday, Feb 2, 2027.",
        ),
        "trg_bramwell_vervain_botanical_patent_syndicate": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_isabel", "npc_deputy_harlan", "npc_investigator_galloway"],
            "firing",
            "Surviving Thames & Solent London senior partner Giles Harbison's hidden £180,000 Kent municipal registry lien and Charleston tabloid smear confronting open-court US-UK MLAT subordination.",
        ),
        "trg_crown_springhouse_treaty_compliance_bench": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh", "npc_alistair_finch"],
            "firing",
            "21-day Crown-Admiralty Springhouse Boundary and Rotating Council Compliance Bench convening Tuesday, Feb 2, 2027 at 10:00 AM.",
        ),
        "trg_1864_kew_eighth_house_reversion_claim": (
            ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_beatrice_ashworth", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney"],
            "firing",
            "1864 Kew Gardens Clause Nine Eighth-House Reversion & Co-Custodianship Petition conditioned on clean Chamber Two transatlantic parity and lawful disposal of Kent's £180,000 Thames & Solent hook.",
        ),
        "trg_charleston_coastal_veto_walkout_ultimatum": (
            ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_margaret_fenwick", "npc_eleanor_marsh", "npc_owen_gallagher", "npc_beatrice_ashworth"],
            "firing",
            "Charleston Article Eleven Coastal Sovereignty Ultimatum held by Charleston and Savannah (4-2 after St. Michaels flipped 7-0 Aye), requiring hard harbor severance iron and open-court disposal of Kent's £180,000 lien.",
        ),
        "trg_whitehall_feb2_unanimous_ratification_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_alistair_finch", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_beatrice_ashworth"],
            "firing",
            "Westminster 10:00 AM-4:00 PM Unanimous Transatlantic Ratification Tribunal before Senior Judge Halstead and Dr. Alistair Finch requiring zero coastal walkouts and zero private Virginia money touching Kent's £420,000 roof match.",
        ),
        "trg_london_thames_solent_liquidation_1864_ledger": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch", "npc_isabel"],
            "active_latent",
            "57-day Season 5 countdown to April 1, 2027: UK Serious Fraud receivership liquidation of Thames & Solent unsealing the locked 1864 London Maritime Clearing Master Ledger while Giles Harbison's Mayfair creditors contest Kent's £180,000 suspense escrow ahead of Beatrice's April 1 roof build.",
        ),
        "trg_bramwell_centennial_vault_one_succession": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_clerk_hollis", "npc_vivienne_hargrave", "npc_margaret_fenwick", "npc_eleanor_marsh"],
            "active_latent",
            "90-day Season 5 constitutional clock to May 4, 2027 triggered by Clerk Walter Hollis's retirement filing and Article Twelve of the 1864 Sanctuary Charter: codifying permanent civic succession for Vault One and Halvorsen Manor that outlives mortal custodians and immortal bloodlines alike.",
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
    "trg_london_privy_admiralty_archivist",
    "trg_bramwell_vervain_botanical_patent_syndicate",
    "trg_crown_springhouse_treaty_compliance_bench",
    "trg_1864_kew_eighth_house_reversion_claim",
    "trg_charleston_coastal_veto_walkout_ultimatum",
    "trg_whitehall_feb2_unanimous_ratification_seal",
]

EIGHT_AFTER_SYNDICATE = [t for t in NINE_START if t != "trg_bramwell_vervain_botanical_patent_syndicate"]

SEVEN_AFTER_CHARLESTON = [t for t in EIGHT_AFTER_SYNDICATE if t != "trg_charleston_coastal_veto_walkout_ultimatum"]

THREE_CORE = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
]

FOUR_WITH_S5_HOOK_1 = THREE_CORE + [
    "trg_london_thames_solent_liquidation_1864_ledger",
]

FIVE_FINAL_SEASON_5 = FOUR_WITH_S5_HOOK_1 + [
    "trg_bramwell_centennial_vault_one_succession",
]


def _build_chunk_18_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 241-244 (The Kent Land Roll, Two Sides of the Channel, Courthouse Square at Nine-Twenty-Five, Five Minutes to Ten)."""

    # =========================================================================
    # BEAT 241: The Kent Land Roll (Tuesday, Feb 2, 2027 | 8:10 AM)
    # =========================================================================
    move_241 = (
        "Twenty-five minutes after Graham Pinckney's dawn ultimatum on our snowy portico, "
        "with one hour and fifty minutes remaining until Senior Judge Arthur Halstead opens "
        "Hearing Room One, I step calmly into Founders' Archive Reading Room beside unshielded "
        "Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth with open hands and zero "
        "compulsion across one hundred and seventy-seven consecutive beats. Stopping beside "
        "Clerk Walter Hollis's oak counter as Isabel Morales spreads certified three-AM London "
        "Kent land-registry sheets right beside Dr. Alistair Finch's dispatch folder, I ask "
        "Investigator Martin Galloway dryly which London escrow wire bought Kent's roof debt."
    )
    beat_241: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 241,
            "scene_title": "The Kent Land Roll",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-02-02T08:10:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from 2027-02-02T07:45:00Z to 2027-02-02T08:10:00Z (1h 50m to 10:00 AM Hearing Room One gavel).",
            "why_cut_here": "Uncovers the exact origin of Thames & Solent's £180,000 Kent registry charge, exposes genuine ally friction between Eleanor Marsh and Beatrice Ashworth, and reveals Galloway's criminal-escrow link to AUSA Kenneth Delgado's Richmond indictment.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice, Clara, and Galloway want lawful criminal-proceeds proof stripping Giles Harbison's £180,000 Kent hook before 10:00 AM without Halvorsen charity; Eleanor demands why Kent hid a 2021 charge.",
                    "what_if_they_fail": "Graham Pinckney and Savannah lock Article Eleven at 10:00 AM, shattering Westminster's unanimity rule and snapping Clause Nine Kew reversion shut.",
                    "why_now": "Only 110 minutes remain before Hearing Room One convenes at 10:00 AM sharp.",
                },
                "value_charge_flip": "panic: high -> focused_counterattack",
                "active_opposition_and_clock": "Surviving Thames & Solent London senior partner Giles Harbison's hidden £180,000 Kent municipal land-registry charge vs. 1h 50m clock to 10:00 AM Bench.",
                "someone_behaves_badly": "Eleanor Marsh snaps sharply at Beatrice Ashworth for never disclosing her 2021 Medway Glazing roof note to the council, and Beatrice fires straight back defending her herbarium's honest quarterly payments.",
            },
            "core_problem": "IS: Giles Harbison bought a distressed 2021 Kent glazing note behind Beatrice's back to jam UK National Heritage's £420,000 April 1 roof match. SHOULD: Kent's Eighth Seat must enter Chamber Two free of London arbitrageur strings without a single penny of private Virginia bailout.",
            "pressure_and_dilemma": "Halvorsen Manor cannot write a check without violating Westminster's zero-private-charity rule and insulting Beatrice's pride, yet leaving Thames & Solent's registry charge intact hands Graham Pinckney an open-and-shut reason to keep Article Eleven locked.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Her late predecessor borrowed £180,000 from Medway Heritage Glazing during 2021 winter storms, paid current every quarter until Thames & Solent senior partner Giles Harbison quietly bought the distressed contractor charge off a liquidator three weeks ago",
                        "Galloway's escrow trace links that £180,000 purchase wire straight to the same indicted Thames & Solent Washington-London wire pool named in Simon Pritchard's Richmond federal felony file",
                    ],
                    "falsely_believes": [
                        "That Richmond's federal indictment alone can persuade HM Land Registry to lift the priority restriction before 10:00 AM",
                    ],
                    "hides": [
                        "Stinging embarrassment at having her predecessor's 2021 glazing loan aired in front of Baltimore and Virginia",
                    ],
                    "must_not_know": [
                        "That Giles Harbison's Mayfair solicitors already served a formal English property-law caveat on Kent's Land Registry at 1:15 PM GMT",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Certified 3:00 AM GMT HM Land Registry filings prove Giles Harbison (61), Thames & Solent's surviving Mayfair senior partner, acquired Medway Heritage Glazing's £180,000 Kent note three weeks ago and filed a priority restriction",
                        "Her five-paper syndicate stands 100% independent of both Bramwell and Whitehall",
                    ],
                    "falsely_believes": [
                        "None; verified public British land-registry documents",
                    ],
                    "hides": [
                        "Sharp professional pride watching five papers outrun Whitehall's own diplomatic desk",
                    ],
                    "must_not_know": [
                        "Supernatural vampire biology or hereditary vervain compulsion immunity",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Isabel's certified Kent registry extract is authentic and proves Giles Harbison engineered a deliberate trap against Beatrice's £420,000 April 1 roof grant",
                        "Westminster's Senior Treasury Solicitor Sir Edward Markham must be brought live on the line at once to check HM Land Registry subordination powers",
                    ],
                    "falsely_believes": [
                        "That Harbison has not yet retained a solicitor physically inside Virginia",
                    ],
                    "hides": [
                        "Deep Oxford anger at Mayfair speculators dragging Westminster's Heritage Committee into a commercial shakedown",
                    ],
                    "must_not_know": [
                        "That Harbison's solicitor Trevor Langley is already driving toward Bramwell Courthouse Square",
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "The £180,000 clearing code on Isabel's Kent assignment matches Thames & Solent's indicted escrow pool tied to Roanoke invoice R-4418",
                        "AUSA Kenneth Delgado in Richmond can invoke the US-UK Mutual Legal Assistance Treaty if criminal proceeds were used to coerce USPTO Section 102 witness Beatrice Ashworth",
                    ],
                    "falsely_believes": [
                        "None; pure criminal financial procedure",
                    ],
                    "hides": [
                        "Quiet rural-exile satisfaction watching his bled $14 radiator office connect Virginia freight bills straight into Mayfair",
                    ],
                    "must_not_know": [
                        "That Simon Pritchard's Washington counsel is about to open emergency proffer talks in twenty minutes",
                    ],
                },
            },
            "cause_and_effect": "Beat 240 exposed Thames & Solent's hidden £180,000 Kent registry lien and Pinckney's 10:00 AM deadline -> Because of that, Beatrice, Isabel, Galloway, and Finch dissect the certified Kent land roll in Founders' Archive -> Galloway matches the £180,000 wire straight to Pritchard's indicted federal escrow, launching a transatlantic US-UK MLAT sprint.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Apologizing tearfully for hiding a debt and begging Bramwell to rescue Kent.",
                    "original_chosen_reaction": "Cutting Eleanor Marsh's scolding dead with crisp Kent pride, explaining the 2021 Medway Glazing note was paid current every quarter, and demanding lawful criminal-proceeds subordination without a single penny of Halvorsen charity.",
                    "new_light_reframe": "Reframes Beatrice's £180,000 note from embarrassing secret into proof of Thames & Solent's predatory witness-intimidation ambush.",
                    "voice_fingerprint_check": "Brisk Kent botanist precision ('Medway Heritage Glazing', 'paid current every quarter', 'Mayfair vulture').",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Warmly reassuring Beatrice that everything will work out fine.",
                    "original_chosen_reaction": "Snapping sharp institutional frustration over an undisclosed 2021 property charge landing 110 minutes before Graham Pinckney's gavel, then pivoting instantly to practical coalition survival once Beatrice answers straight.",
                    "new_light_reframe": "Maintains authentic Season 4 ally friction rather than polite-ethics harmony.",
                    "voice_fingerprint_check": "Clipped Baltimore appellate briskness ('undisclosed commercial note', 'one hundred ten minutes').",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Promising a miraculous instant court override.",
                    "original_chosen_reaction": "Tracing the exact routing code back to Roanoke invoice R-4418's indicted escrow pool and calling for an immediate US-UK MLAT link with AUSA Delgado and Whitehall from his quiet Blue Ridge office.",
                    "new_light_reframe": "Grounds the Finale breakthrough in concrete federal witness-intimidation law rather than magic.",
                    "voice_fingerprint_check": "Dry Virginia investigator cadence ('Roanoke invoice R-four-four-one-eight', 'witness intimidation under federal title eighteen').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet steadiness across 177 unbroken zero-compulsion turns; zero impulse to shortcut honest transatlantic law.",
                    "whole_life_pressure": "One hour and fifty minutes until Senior Judge Halstead convenes Hearing Room One.",
                    "sensory_perceptions": {
                        "sight": "Red grease-pencil circles on Isabel's certified Kent land-registry sheets beside County Asset Tag 409.",
                        "hearing": "Crisp rustle of legal paper and Eleanor Marsh's clipped Baltimore voice.",
                        "touch_and_kinesthetics": "Warm wool sleeves, hands open and unhurried beside Clara's shoulder.",
                        "smell": "Fresh newsprint, cedar shelving, and faint winter vervain.",
                        "taste": "Black coffee from the portico.",
                    },
                    "triggered_memories": ["Standing in this same reading room two months ago when Julian Brooks traced Horace Whitaker's side-notes to Charleston and Annapolis."],
                    "emotions": {
                        "surface_emotion": "Dry, composed poise",
                        "hidden_underlying_emotion": "Quiet admiration watching Isabel, Galloway, and Beatrice tear apart Mayfair's trap in daylight",
                    },
                    "needs": ["Keep every hand clean and let federal law and Kent's pride dismantle Giles Harbison's hook"],
                    "intentions": "Ask Galloway which exact London escrow code funded the £180,000 Kent note purchase.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Hereditary dried Kent vervain discipline inside her plain silver tin; fierce Linnean refusal to look like a charity case.",
                    "whole_life_pressure": "April 1 UK National Heritage roof grant deadline now pinched by Giles Harbison's priority restriction.",
                    "sensory_perceptions": {
                        "sight": "Her late predecessor's 2021 Medway Glazing signature magnified beneath Isabel's press copy.",
                        "hearing": "Eleanor Marsh's sharp Baltimore question cutting across the oak table.",
                        "touch_and_kinesthetics": "Fingers pressed flat against heavy tweed over her wrist tin.",
                        "smell": "Old cedar and fresh printer's ink.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Paying Medway Heritage Glazing's quarterly storm-repair installment every January since 2021 without missing a single day."],
                    "emotions": {
                        "surface_emotion": "Flinty Kent indignation",
                        "hidden_underlying_emotion": "White-hot fury at Giles Harbison turning honest tradesman debt into blackmail",
                    },
                    "needs": ["Defend Ashworth Herbarium's honor plainly and sever Harbison's lien lawfully before 10:00 AM"],
                    "intentions": "Answer Eleanor Marsh straight without flinching and back Galloway's US-UK MLAT sprint.",
                    "internal_monologue": "Paid on the dot every quarter for six winters, and Eleanor asks why I hid it! I hid nothing; a Mayfair vulture bought our glazier's paper out of liquidation three weeks ago!",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Old Chesapeake Registry vigilance flaring sharp when a surprise financial lien drops minutes before a bench vote.",
                    "whole_life_pressure": "Keeping Annapolis, Cape May, and St. Michaels calm while Savannah and Charleston watch every line.",
                    "sensory_perceptions": {
                        "sight": "The £180,000 figure circled bold in red grease pencil.",
                        "hearing": "Beatrice's brisk Kent rebuttal.",
                        "touch_and_kinesthetics": "Cool oak edge beneath her knuckles.",
                        "smell": "Newsprint and cold wool.",
                        "taste": "Bitter morning tea.",
                    },
                    "triggered_memories": ["Missing St. Michaels's defaulted 1998 seawall bonds for eight years until Hugh Albury sprung them in Nassau."],
                    "emotions": {
                        "surface_emotion": "Crisp institutional sharpness",
                        "hidden_underlying_emotion": "Immediate respect once Beatrice lays the honest 2021 glazing record flat",
                    },
                    "needs": ["Ensure no second hidden lien blindsides the rotating council at 10:00 AM"],
                    "intentions": "Demand full transparency on the 2021 note, then back Galloway's criminal-escrow lever immediately.",
                    "internal_monologue": "After St. Michaels, I will never let another silent mortgage blindside this council. Good, she did not blink and she paid every quarter on time. Now let Martin link that wire to Pritchard's indictment.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn Virginia prosecutorial focus locking onto matching escrow suffixes.",
                    "whole_life_pressure": "Ninety-five minutes to coordinate Richmond DOJ and Whitehall Treasury counsel before Judge Halstead bangs ten o'clock.",
                    "sensory_perceptions": {
                        "sight": "The exact same clearing suffix from Roanoke freight invoice R-4418 stamped on Isabel's Kent land-registry assignment.",
                        "hearing": "Clerk Hollis quietly locking Vault Two's steel bolt behind them.",
                        "touch_and_kinesthetics": "Cold steel thermos resting beside his yellow legal pad.",
                        "smell": "Old paper and coffee.",
                        "taste": "Vervain tea.",
                    },
                    "triggered_memories": ["Matching clearing suffix DC-7741 on Halvorsen Manor's library table two months ago."],
                    "emotions": {
                        "surface_emotion": "Dry Blue Ridge steadiness",
                        "hidden_underlying_emotion": "Quiet grim satisfaction catching Giles Harbison's fingerprints on federal witness coercion",
                    },
                    "needs": ["Get AUSA Kenneth Delgado and Whitehall's Treasury Solicitor onto one live line within forty minutes"],
                    "intentions": "Lay the matching escrow routing code on the table and march Finch and Beatrice straight to his secure field-office landline.",
                    "internal_monologue": "Same exact Thames and Solent escrow routing code off Roanoke invoice R-four-four-one-eight. Giles Harbison bought a Kent glazier's loan using indicted brine-conspiracy funds to squeeze a federal Section One-Zero-Two witness.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought journalistic pride refusing to let diplomats soften a verified public land roll.",
                    "whole_life_pressure": "Preparing her midday five-paper Hearing Room One live update.",
                    "sensory_perceptions": {
                        "sight": "Five-paper front pages stacked crisp beside Walter Hollis's lamp.",
                        "hearing": "Alistair Finch adjusting his coat collar over the London registry sheet.",
                        "touch_and_kinesthetics": "Blue grease pencil turning neatly between her fingers.",
                        "smell": "Fresh ink and cold February air.",
                        "taste": "Diner espresso.",
                    },
                    "triggered_memories": ["Breaking Dominion Clearinghouse's $40M bond lien in this exact town three months ago."],
                    "emotions": {
                        "surface_emotion": "Razor-bright independence",
                        "hidden_underlying_emotion": "Genuine professional relish watching Mayfair's trap unravel on certified public records",
                    },
                    "needs": ["Keep her five-paper press boundary spotless while covering Hearing Room One live"],
                    "intentions": "Hand over the public Kent land-roll citation cleanly and remind Finch she prints every verified court ruling without diplomatic edits.",
                    "internal_monologue": "Certified public UK land roll, clear as morning frost. Five Atlantic papers beat Whitehall's own cable desk by four hours, and I will be sitting on the front press bench at ten sharp.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Strict Whitehall treaty duty colliding with cold disgust at Mayfair financial gamesmanship.",
                    "whole_life_pressure": "Afternoon London business hours (1:10 PM GMT) narrowing rapidly for Whitehall Treasury Solicitor sign-off.",
                    "sensory_perceptions": {
                        "sight": "Giles Harbison's Mayfair corporate seal printed across Kent's registry assignment.",
                        "hearing": "Galloway citing US-UK Mutual Legal Assistance Treaty witness-intimidation provisions.",
                        "touch_and_kinesthetics": "Silver fountain pen resting steady in his palm.",
                        "smell": "Chamomile-vervain and cedar wood.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Briefing Whitehall's Permanent Secretary on Friday's parliamentary query."],
                    "emotions": {
                        "surface_emotion": "Measured Oxford gravity",
                        "hidden_underlying_emotion": "Sharp resolve to strip Mayfair's bad-faith interference off his parliamentary bench",
                    },
                    "needs": ["Reach Whitehall's Senior Treasury Solicitor Sir Edward Markham immediately at 1:50 PM GMT"],
                    "intentions": "Ride straight to Galloway's field office with Beatrice, Clara, and Damian to link Richmond DOJ and Whitehall live.",
                    "internal_monologue": "One-ten in the afternoon in London; Sir Edward Markham is still at his desk. If Washington certifies criminal-proceeds interference against a Section One-Zero-Two witness, Westminster will not let Giles Harbison hijack my tribunal.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded steadiness across 177 turns; sharp archival instinct matching financial timelines.",
                    "whole_life_pressure": "Keeping Vault One, Vault Two, and County Asset Tag 409 spotless for 10:00 AM court while clearing Kent's lien.",
                    "sensory_perceptions": {
                        "sight": "Damian's empty hands resting calm beside the cedar desk rail.",
                        "hearing": "Henrik confirming Sheriff Harlan already has Courthouse Square logged.",
                        "touch_and_kinesthetics": "Warm wool sleeve brushing Damian's cuff.",
                        "smell": "Cedar wood and fresh newsprint.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Rolling County Asset Tag 409 into Hearing Room One beside Walter Hollis in December snow."],
                    "emotions": {
                        "surface_emotion": "Calm archival command",
                        "hidden_underlying_emotion": "Fierce determination to keep Beatrice's dignity intact and win Pinckney honestly",
                    },
                    "needs": ["Coordinate Galloway's MLAT call and meet Graham Pinckney on Courthouse Square before 10:00 AM"],
                    "intentions": "Leave Clerk Hollis and Vivienne preparing the courtroom exhibits while she, Damian, Beatrice, Finch, and Galloway hit the secure line.",
                    "internal_monologue": "Same indicted escrow pool, three weeks ago, zero Halvorsen charity needed. Let Walter and Vivienne stage Vault One's certified copies while we link Richmond and London at Martin's desk.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn Lowcountry pride demanding verifiable open-court proof rather than phone assurances.",
                    "whole_life_pressure": "Meeting newly arrived Savannah custodian Lydia Brennan over black coffee across Courthouse Square.",
                    "sensory_perceptions": {
                        "sight": "Fresh snow shoveled clean off Bramwell Courthouse steps.",
                        "hearing": "Lydia Brennan reading Chamber One's harbor firewall line by line.",
                        "touch_and_kinesthetics": "Silver cane handle cool against his leather glove.",
                        "smell": "Diner coffee and cold mountain air.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Signing Section Seven Receivership in Charleston to throw Bayshore off Wharf Fourteen."],
                    "emotions": {
                        "surface_emotion": "Guarded Lowcountry skepticism",
                        "hidden_underlying_emotion": "Respect for Lydia Brennan's practical severance-clause proposal",
                    },
                    "needs": ["Agree with Savannah on concrete constitutional iron before confronting Bramwell at 9:25 AM"],
                    "intentions": "Refine Savannah's Automatic Reciprocity Severance demand before walking to Courthouse Square.",
                    "internal_monologue": "Lydia is sharp as ever. An automatic severance clause if Parliament ever reaches past Chamber Two, plus hard court proof Thames and Solent's Kent lien is dead. Bring me both by ten, Miss Reid, and Charleston listens.",
                    "offscreen_activity": "Across Courthouse Square, Graham Pinckney meets newly arrived Savannah custodian Lydia Brennan over coffee and drafts Savannah's Automatic Reciprocity Severance demand ahead of 9:25 AM.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "ISABEL spreads certified three-AM London Kent land-registry printouts beside County Asset Tag 409 before Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, MARGARET FENWICK, ELEANOR MARSH, DR. ALISTAIR FINCH, and INVESTIGATOR GALLOWAY.\n\n"
                "ELEANOR MARSH\n"
                "Hold on one minute, Dr. Ashworth. One hundred ten minutes before Charleston challenges Kent's Eighth Seat, we learn off a newspaper front page that Ashworth Herbarium carries a hundred-eighty-thousand-pound commercial charge? Why did you never disclose a private lien to this council?\n\n"
                "BEATRICE ASHWORTH\n"
                "Lower your Baltimore eyebrow, Eleanor! In winter twenty-twenty-one my late predecessor borrowed one hundred eighty thousand pounds from Medway Heritage Glazing for emergency storm shoring, paid current to the penny every single quarter for six years! Three weeks ago Thames and Solent's surviving Mayfair partner, Giles Harbison, quietly bought our glazier's paper out of liquidation and slapped a backdated priority restriction onto Kent's land roll behind my back! "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 50, {"knowledge_gained": "giles_harbison_bought_2021_medway_glazing_note_to_block_april_grant", "emotional": "white_hot_fury -> flinty_kent_defiance"}, "Beatrice explains the honest 2021 Medway Glazing note and Giles Harbison's covert buyout")
                + "\n\n"
                "ISABEL\n"
                "And before Dr. Finch asks me to soften a single line for London, those are certified public HM Land Registry rolls. My five-paper bureau prints Harbison's priority filing right beside Hearing Room One's gavel at noon, zero favors owed.\n\n"
                "INVESTIGATOR GALLOWAY taps a red-circled routing suffix cleanly beside Roanoke freight invoice R-4418.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Here is the answer to Damian's question, folks. Look at the London clearing suffix that paid Medway's liquidator three weeks ago: exact match to Thames and Solent's indicted escrow pool off Roanoke brine invoice R-four-four-one-eight. Giles Harbison used indicted criminal-conspiracy funds to trap a federal USPTO Section One-Zero-Two witness! "
                + sc("W", "object", "obj_kent_registry_lien_extract", 75, {"ownership_possession": "npc_investigator_galloway", "spatial_location": "founders_archive_reading_room", "functional_or_digital_state": "matched_to_indicted_thames_and_solent_roanoke_escrow"}, "Galloway matches Giles Harbison's £180,000 Kent registry purchase directly to Thames & Solent's indicted escrow pool")
                + "\n\n"
                "ALISTAIR FINCH\n"
                "One-ten in the afternoon in London; Whitehall's Senior Treasury Solicitor Sir Edward Markham is at his desk right now. If Assistant U.S. Attorney Delgado certifies criminal-proceeds witness interference under our bilateral treaty, Investigator, HM Land Registry can inspect statutory subordination immediately.\n\n"
                "VIVIENNE HARGRAVE\n"
                "And zero private Virginia money touches Kent's roof, Beatrice. Walter Hollis and I will stage Vault One's certified copies and USPTO Accession One-Zero-Two for ten o'clock while you, Clara, Damian, and Dr. Finch hit Martin's secure line right now.\n\n"
                "CLARA\n"
                "Forty minutes to link Richmond DOJ and Whitehall, then we meet Graham Pinckney face to face on Courthouse Square at nine-twenty-five. Let us move."
            )
        },
        "player_handoff": {
            "active_dilemma": "Galloway matched Giles Harbison's £180,000 Kent lien purchase directly to Thames & Solent's indicted Roanoke brine escrow, leaving 110 minutes to link Richmond DOJ and Whitehall's Treasury Solicitor before Hearing Room One opens.",
            "prompt": "Drive straight to Martin Galloway's quiet Blue Ridge field office at 8:50 AM beside unshielded Clara, Henrik, Beatrice Ashworth, and Dr. Alistair Finch to join AUSA Kenneth Delgado and Whitehall's Sir Edward Markham live on the secure line.",
        },
    }

    # =========================================================================
    # BEAT 242: Two Sides of the Channel (Tuesday, Feb 2, 2027 | 8:50 AM)
    # =========================================================================
    move_242 = (
        "Forty minutes later at eight-fifty crisp Tuesday morning inside Investigator Martin "
        "Galloway's rural Blue Ridge field office where his bled fourteen-dollar cast-iron "
        "radiator hums completely silent, I lean quietly against the frosted doorjamb beside "
        "Henrik with empty hands and zero compulsion across one hundred and seventy-eight "
        "consecutive beats. Listening calmly as Galloway bridges unshielded Assistant U.S. "
        "Attorney Kenneth Delgado in Richmond directly onto Dr. Alistair Finch's live Whitehall "
        "line with Senior Treasury Solicitor Sir Edward Markham, I watch Beatrice Ashworth hold "
        "her ground without blinking when London lays down the hard price of English property law."
    )
    beat_242: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 242,
            "scene_title": "Two Sides of the Channel",
            "location_id": "loc_galloway_field_office",
            "in_world_timestamp": "2027-02-02T08:50:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 8:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40m from 2027-02-02T08:10:00Z to 2027-02-02T08:50:00Z (1h 10m to 10:00 AM Bench; 1:50 PM GMT in London).",
            "why_cut_here": "Delivers realistic British property-law friction (no magical debt wipeout!) paired with a razor-sharp US-UK MLAT statutory subordination breakthrough powered by Simon Pritchard's sudden morning proffer.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch, Galloway, and Beatrice want HM Land Registry statutory subordination freezing Harbison's £180,000 hook before 10:00 AM; Sir Edward Markham refuses executive shortcuts under English property law.",
                    "what_if_they_fail": "Thames & Solent's Mayfair priority restriction blocks UK National Heritage's £420,000 April 1 roof match and hands Pinckney his walkout.",
                    "why_now": "1:50 PM GMT in London; HM Land Registry emergency suspense clerks close administrative intake in under two hours, and Hearing Room One opens in 70 minutes.",
                },
                "value_charge_flip": "legal_path: blocked -> narrowed_and_earned_with_real_cost",
                "active_opposition_and_clock": "Giles Harbison's 1:15 PM GMT Mayfair property caveat at HM Land Registry vs. 70-minute countdown to 10:00 AM Bench.",
                "someone_behaves_badly": "Sir Edward Markham bluntly refuses to bend English property statute for diplomatic convenience, and Beatrice grimaces sharply at carrying the full £180,000 original glazing principal for ten years before owning it with fierce pride.",
            },
            "core_problem": "IS: Harbison's Mayfair solicitors already warned HM Land Registry against executive interference, AND Ashworth Herbarium's original 2021 Medway Glazing debt is real. SHOULD: Strip Harbison's criminal leverage completely through lawful US-UK MLAT subordination while leaving Kent's honest debt and April 1 roof merit 100% clean.",
            "pressure_and_dilemma": "Even winning MLAT subordination does NOT erase Beatrice's £180,000 Medway Glazing principal; Kent must pay every honest pound to a court-appointed civic receiver over ten years strictly from its own budget, with zero Halvorsen money.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_edward_markham": {
                    "knows": [
                        "Giles Harbison's Mayfair solicitors lodged a formal English property-law warning at HM Land Registry at 1:15 PM GMT claiming Finch cannot touch a registered charge",
                        "If Richmond DOJ transmits a certified US-UK MLAT Criminal-Proceeds Witness-Interference Restraint backed by Pritchard's sworn proffer, High Court and HM Land Registry CAN lawfully freeze Harbison's assignment into a statutory suspense account while preserving the honest underlying £180,000 principal for a Kent civic receiver",
                    ],
                    "falsely_believes": [
                        "This is strictly a cross-border white-collar heritage-fraud and property-law matter",
                    ],
                    "hides": [
                        "Dry Whitehall distaste for Mayfair speculators trying to intimidate a British herbarium director",
                    ],
                    "must_not_know": [
                        "Supernatural vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Even after MLAT subordination strips Thames & Solent of all foreclosure and veto power, Ashworth Herbarium still carries the full original £180,000 Medway Glazing principal over ten lawful years on its own revenue",
                        "UK National Heritage's Grants Panel clears her £420,000 April 1 roof match cleanly once the lien enters statutory suspense",
                    ],
                    "falsely_believes": [
                        "That Giles Harbison is fighting strictly from London rather than dispatching a solicitor physically to Bramwell Courthouse",
                    ],
                    "hides": [
                        "Deep private relief that her rafters can hold April rain without taking one penny of dirty or charitable money",
                    ],
                    "must_not_know": [
                        "That Harbison's solicitor Trevor Langley is twenty minutes away from Bramwell Courthouse corridor",
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "AUSA Kenneth Delgado just confirmed Simon Pritchard's Washington counsel opened emergency proffer talks twenty minutes ago naming Giles Harbison as the author of both Monday's Charleston tabloid smear and the £180,000 Kent lien purchase",
                        "Delgado's certified US-UK MLAT Criminal-Proceeds Filing hits Judge Halstead's chambers and Whitehall by 9:48 AM",
                    ],
                    "falsely_believes": [
                        "None; concrete federal cooperation procedure",
                    ],
                    "hides": [
                        "Quiet triumph seeing Simon Pritchard fold strictly under daylight evidence",
                    ],
                    "must_not_know": [
                        "That Trevor Langley plans to serve an English comity caveat in the courthouse hallway at 9:55 AM",
                    ],
                },
            },
            "cause_and_effect": "Beat 241 linked Harbison's £180,000 Kent purchase directly to Pritchard's indicted Roanoke escrow -> Because of that, Galloway and Finch connect AUSA Delgado and Whitehall's Sir Edward Markham live -> Pritchard's morning proffer unlocks a lawful US-UK MLAT statutory suspense order that strips Harbison's hook while preserving Kent's honest ten-year repayment.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_edward_markham",
                    "obvious_cliche_reaction": "Instantly cancelling the £180,000 debt with a wave of British government power.",
                    "original_chosen_reaction": "Drawing a hard statutory line under English property law: Whitehall cannot erase a real 2021 glazier's debt, only freeze Harbison's criminal assignment into High Court suspense if Washington certifies MLAT witness interference.",
                    "new_light_reframe": "Preserves real permanent economic cost on Kent while cleanly severing Thames & Solent's blackmail hook.",
                    "voice_fingerprint_check": "Dry, precise Whitehall Treasury Solicitor syntax ('statutory suspense account', 'executive stroke', 'HM Land Registry').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Complaining about still having to pay the £180,000 principal.",
                    "original_chosen_reaction": "Accepting ten honest years of Kent herbarium payments without flinching, insisting Ashworth Herbarium always pays its tradesmen and only refuses Mayfair padlocks.",
                    "new_light_reframe": "Proves Beatrice's dignity matches Vivienne Hargrave's five-year Alderbrook repayment spine.",
                    "voice_fingerprint_check": "Crisp Linnean resolve ('honest tradesmen', 'not a penny of Virginia charity', 'April rain').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unshaken 178-beat restraint watching lawful transatlantic institutions outmaneuver Mayfair.",
                    "whole_life_pressure": "Thirty-five minutes until meeting Graham Pinckney and Savannah on Courthouse Square.",
                    "sensory_perceptions": {
                        "sight": "Galloway's silent bled radiator beneath frosted blinds and Clara's calm notes.",
                        "hearing": "Sir Edward Markham's clipped London tone beside AUSA Delgado's Richmond baritone over speakerphone.",
                        "touch_and_kinesthetics": "Cool doorjamb against his shoulder, empty hands resting open.",
                        "smell": "Vervain tea and old steel filing cabinets.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Listening to Galloway's radiator clank across every crisis from Thanksgiving to New Year's Eve before his fourteen-dollar bleed valve quieted it."],
                    "emotions": {
                        "surface_emotion": "Quiet amused poise",
                        "hidden_underlying_emotion": "Genuine respect for Beatrice accepting ten honest years of Kent payments without flinching",
                    },
                    "needs": ["Get to Courthouse Square by 9:25 AM with clean institutional footing"],
                    "intentions": "Stand witness silently while Richmond and Whitehall lock the US-UK MLAT transfer.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical federal-state investigator satisfaction checking off every chain-of-custody box.",
                    "whole_life_pressure": "Getting Delgado's MLAT filing physically verified before Judge Halstead bangs ten o'clock.",
                    "sensory_perceptions": {
                        "sight": "Silent fourteen-dollar brass bleed valve on his warm radiator.",
                        "hearing": "AUSA Delgado confirming Simon Pritchard's morning proffer.",
                        "touch_and_kinesthetics": "Ballpoint pen tapping brisk notes onto yellow legal paper.",
                        "smell": "Steel cabinets and steeped leaf.",
                        "taste": "Warm vervain tea.",
                    },
                    "triggered_memories": ["Handcuffing Simon Pritchard over Earl Grey at the Blue Ridge Inn four mornings ago."],
                    "emotions": {
                        "surface_emotion": "Gruff rural competence",
                        "hidden_underlying_emotion": "Deep pride that clean county work just cracked a London credit house",
                    },
                    "needs": ["Transmit Delgado's MLAT certification straight into both Judge Halstead's chambers and Whitehall by 9:48 AM"],
                    "intentions": "Lock down the exact timestamp with Delgado and Markham before heading downtown.",
                    "internal_monologue": "Four nights without bail in Richmond and Simon Pritchard's lawyer ran straight to the proffer table. Now Giles Harbison gets a federal witness-interference tag stamped right onto his Mayfair cuff.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Steely Kent self-reliance backed by dried herbarium leaf.",
                    "whole_life_pressure": "Balancing ten years of £180,000 glazing payments against UK National Heritage's April 1 roof schedule.",
                    "sensory_perceptions": {
                        "sight": "Sir Edward Markham's legal citation scribbled across Clara's pad.",
                        "hearing": "Markham confirming UK National Heritage clears her £420,000 roof match once the lien hits statutory suspense.",
                        "touch_and_kinesthetics": "Shoulders squared upright in heavy wool.",
                        "smell": "Old office dust and clean radiator heat.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing in Alderbrook's morning frost watching Vivienne refuse every Halvorsen dollar."],
                    "emotions": {
                        "surface_emotion": "Unsentimental Kent steel",
                        "hidden_underlying_emotion": "Fierce quiet relief that her 1840s rafters survive on pure open-commons merit",
                    },
                    "needs": ["Confirm zero Halvorsen charity touches Kent's suspense schedule and carry the truth to Pinckney"],
                    "intentions": "Accept the ten-year lawful Kent principal on the record and march straight to Courthouse Square.",
                    "internal_monologue": "Ten honest years paying Medway's real principal into Kent civic escrow, zero favor from Virginia, and Giles Harbison stripped of his padlock. That is a bill Ashworth Herbarium can look straight in the eye.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Whitehall diplomatic discipline ensuring parliamentary compliance stays bulletproof.",
                    "whole_life_pressure": "Keeping Sir Edward Markham live on London video at 10:00 AM Virginia time (3:00 PM GMT).",
                    "sensory_perceptions": {
                        "sight": "His silver pocket watch ticking past 8:55 AM.",
                        "hearing": "Markham promising to appear live before Judge Halstead.",
                        "touch_and_kinesthetics": "Gloved hand resting calm on his leather portfolio.",
                        "smell": "Chamomile-vervain and warm iron.",
                        "taste": "Clean tea.",
                    },
                    "triggered_memories": ["Watching Senior Judge Halstead's spotless Dual-Bench video transcript from Nassau."],
                    "emotions": {
                        "surface_emotion": "Collected diplomatic precision",
                        "hidden_underlying_emotion": "Quiet admiration for Galloway's relentless mountain paperwork",
                    },
                    "needs": ["Confirm London's live video docket before 10:00 AM"],
                    "intentions": "Lock Sir Edward Markham onto Judge Halstead's 11:00 AM live court link and step outside toward Courthouse Square.",
                    "internal_monologue": "Markham live from Whitehall, Delgado live from Richmond, and zero private charity touching Beatrice's roof match. Westminster's parliamentary query is about to recoil straight onto Giles Harbison.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Calm unshielded clarity tracking both legal clocks.",
                    "whole_life_pressure": "Thirty minutes left before Graham Pinckney and Savannah test them on Courthouse Square.",
                    "sensory_perceptions": {
                        "sight": "Henrik resting his hand easily against his scarred shoulder beside Damian.",
                        "hearing": "Galloway clicking the landline speaker off once Delgado confirms 9:48 AM delivery.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked neatly beside her archive folio.",
                        "smell": "Warm iron and cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on snowy Courthouse steps before Judge Halstead's December seventh bench."],
                    "emotions": {
                        "surface_emotion": "Focused calm",
                        "hidden_underlying_emotion": "Warm gratitude watching Henrik and Damian stand empty-handed while clean law does the heavy lifting",
                    },
                    "needs": ["Meet Graham Pinckney and newly arrived Savannah custodian Lydia Brennan honestly at 9:25 AM"],
                    "intentions": "Confirm Courthouse Square staging and walk straight into Pinckney's hardest questions.",
                    "internal_monologue": "Ten-year lawful Kent escrow, zero Virginia bailout, and MLAT subordination landing at nine-forty-eight. Now let us go face Graham Pinckney and Lydia Brennan in broad daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_trevor_langley",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Mayfair-D.C. appellate polish executing Giles Harbison's emergency property-comity play.",
                    "whole_life_pressure": "Reaching Bramwell Courthouse corridor before 9:55 AM so Dr. Finch receives formal English caveat service prior to 10:00 AM gavel.",
                    "sensory_perceptions": {
                        "sight": "Snow-banked Blue Ridge highway rolling past his rented black sedan.",
                        "hearing": "Encrypted London phone humming on the passenger seat.",
                        "touch_and_kinesthetics": "Heavy calfskin briefcase locked shut beside his knee.",
                        "smell": "Leather upholstery and cold winter air.",
                        "taste": "Mint pastille.",
                    },
                    "triggered_memories": ["Giles Harbison's midnight London instruction to block Tuesday's ratification by citing English property comity."],
                    "emotions": {
                        "surface_emotion": "Cool corporate confidence",
                        "hidden_underlying_emotion": "Mild irritation at driving up icy Virginia mountain roads for a distressed Mayfair client",
                    },
                    "needs": ["Serve Thames & Solent's Emergency London Chancery Comity Caveat on Dr. Finch before 10:00 AM"],
                    "intentions": "Park behind Courthouse Square at 9:50 AM and intercept Finch in the marble corridor.",
                    "internal_monologue": "English land-registry comity buys Giles sixty days of parliamentary fog before Virginia's judge can bang a single ratification seal. Five miles to Bramwell.",
                    "offscreen_activity": "Driving west along snow-salted Route 6, Mayfair-D.C. solicitor Trevor Langley approaches Bramwell Courthouse carrying Giles Harbison's Emergency London Chancery Comity Caveat.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. GALLOWAY'S BLUE RIDGE FIELD OFFICE - MORNING\n\n"
                "Galloway's bled fourteen-dollar radiator hums silent beside frosted blinds. INVESTIGATOR GALLOWAY leans over his dual-line speakerphone beside DR. ALISTAIR FINCH, BEATRICE ASHWORTH, unshielded CLARA, HENRIK, and Damian as SIR EDWARD MARKHAM speaks crisp from London and AUSA KENNETH DELGADO joins from Richmond.\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Slow down, Alistair; it is one-fifty PM in Whitehall, and Giles Harbison's Mayfair solicitors already lodged a formal property-law warning at HM Land Registry thirty-five minutes ago. Westminster cannot erase a registered Kent glazing charge by executive stroke, no matter how unsavory its new buyer looks.\n\n"
                "AUSA KENNETH DELGADO (V.O.)\n"
                "Nobody is asking Whitehall for an executive shortcut, Sir Edward. Twenty minutes ago, after Richmond denied bail, Simon Pritchard's Washington counsel opened emergency felony proffer talks. Pritchard just named Giles Harbison as the partner who funded Monday's Charleston tabloid smear AND wired one hundred eighty thousand pounds straight out of our indicted Roanoke brine escrow to corner USPTO Section One-Zero-Two witness Dr. Beatrice Ashworth! "
                + sc("M", "person_or_agent", "npc_investigator_galloway", 50, {"knowledge_gained": "pritchard_proffer_names_giles_harbison_on_kent_lien_and_charleston_smear"}, "AUSA Delgado reports Simon Pritchard's morning proffer implicating Giles Harbison")
                + "\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Criminal-proceeds witness intimidation backed by a sworn federal proffer? That changes English property law completely, Counselor. Transmit your certified US-UK Mutual Legal Assistance Treaty Restraint by nine-forty-eight Virginia time, and I will appear live before Judge Halstead to enter an HM Land Registry Statutory Fraud-Suspense Order freezing Thames and Solent's assignment into High Court escrow!\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Understand one hard reality, Dr. Ashworth: statutory suspense does NOT wipe away your herbarium's honest twenty-twenty-one Medway Glazing principal. You will still pay every pound over ten lawful years to a Kent civic receiver strictly off herbarium revenue, zero private Virginia money permitted. In return, Giles Harbison loses every foreclosure and veto hook today, and UK National Heritage clears your four-hundred-twenty-thousand-pound April roof match cleanly.\n\n"
                "BEATRICE ASHWORTH squares her tweed shoulders, dry-eyed and iron-proud.\n\n"
                "BEATRICE ASHWORTH\n"
                "Good, Sir Edward! Ashworth Herbarium pays its honest tradesmen to the last shilling; we simply refuse to let London arsonists hold the padlock! Enter my ten-year civic repayment stipulation straight onto your docket, zero Halvorsen charity!\n\n"
                "HENRIK\n"
                "And notice my wallet stayed bolted shut on the other side of the room, Doctor. Honest law beat Mayfair clean.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Nine-forty-eight sharp straight into Judge Halstead's chambers, Kenneth. Now grab your coats, folks; thirty-five minutes until Graham Pinckney tests us on Courthouse Square."
            )
        },
        "player_handoff": {
            "active_dilemma": "Simon Pritchard's morning proffer unlocked a lawful US-UK MLAT statutory suspense order stripping Giles Harbison's Kent hook while keeping Beatrice's honest ten-year repayment intact, yet Graham Pinckney and newly arrived Savannah custodian Lydia Brennan wait outside Courthouse Square at 9:25 AM.",
            "prompt": "Step onto salted Courthouse Square at 9:25 AM beside unshielded Clara, Henrik, Beatrice Ashworth, Vivienne Hargrave, Owen Gallagher, and Margaret Fenwick to meet Charleston and Savannah face to face before 10:00 AM.",
        },
    }

    # =========================================================================
    # BEAT 243: Courthouse Square at Nine-Twenty-Five (Tuesday, Feb 2, 2027 | 9:25 AM)
    # =========================================================================
    move_243 = (
        "Thirty-five minutes later at nine-twenty-five bright Tuesday morning on salted "
        "Bramwell Courthouse Square, thirty-five minutes before Hearing Room One opens, "
        "I walk calmly up the brick apron beside unshielded Clara, Henrik, Beatrice Ashworth, "
        "Vivienne Hargrave, Owen Gallagher, and Rotating Chair Margaret Fenwick with both "
        "hands open and zero compulsion across one hundred and seventy-nine consecutive beats. "
        "Halting cleanly three paces from Charleston's Graham Pinckney and newly arrived "
        "Savannah custodian Lydia Brennan while Isabel Morales holds her public press line "
        "by the iron fence, I drop my eyes off unshielded bystanders and wait without a trace "
        "of smooth charm for Charleston and Savannah to state their final price."
    )
    beat_243: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 243,
            "scene_title": "Courthouse Square at Nine-Twenty-Five",
            "location_id": "loc_courthouse_square",
            "in_world_timestamp": "2027-02-02T09:25:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 9:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from 2027-02-02T08:50:00Z to 2027-02-02T09:25:00Z (35m before 10:00 AM Hearing Room One gavel).",
            "why_cut_here": "Brings Savannah's Lydia Brennan and Charleston's Graham Pinckney face-to-face with Beatrice and Owen Gallagher, introducing Savannah's concrete Automatic Reciprocity Severance Clause as the final constitutional bridge.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Graham Pinckney and Lydia Brennan demand hard statutory iron barring future Westminster reach into Chamber One harbors; Clara, Beatrice, and Owen want Charleston and Savannah inside Hearing Room One ready to vote Aye.",
                    "what_if_they_fail": "Charleston and Savannah refuse ratification under Article Eleven, triggering Westminster's 4:00 PM walkout guillotine.",
                    "why_now": "Only 35 minutes remain to draft and initial Savannah's severance rider before Judge Halstead opens the Tribunal.",
                },
                "value_charge_flip": "coastal_holdouts: locked_suspicion -> conditional_blueprint_agreed",
                "active_opposition_and_clock": "Charleston & Savannah Article Eleven walkout clock (35 minutes to 10:00 AM) plus Monday's London-funded Charleston tabloid smear.",
                "someone_behaves_badly": "Graham Pinckney slaps Monday's Charleston tabloid sharply against his silver cane and challenges Beatrice directly on whether Parliament will use next month's heritage query to reach American harbors.",
            },
            "core_problem": "IS: Even if Harbison's £180,000 lien enters statutory suspense, Charleston and Savannah still fear future Westminster parliamentary intrusion past Chamber Two. SHOULD: Build an ironclad self-executing Automatic Reciprocity Severance Clause into the Dual-Chamber Amendment so neither continent can ever coerce the other.",
            "pressure_and_dilemma": "Beatrice must accept an automatic severance tripwire that cuts off Crown botanical linkage if Westminster ever meddles with American wharves, while Pinckney must risk his Battery trustees' fury by entering court open to voting Aye.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Owen Gallagher's St. Michaels trustees flipped 7-0 Aye on Chamber One's harbor firewall",
                        "Lydia Brennan flew up overnight from Savannah to back Charleston ONLY if they extract a real constitutional severance clause rather than grandstanding",
                    ],
                    "falsely_believes": [
                        "That Beatrice Ashworth might balk at an automatic Crown severance tripwire",
                    ],
                    "hides": [
                        "Grudging relief hearing that Richmond DOJ and Whitehall are already moving to strip Thames & Solent's £180,000 lien in open court",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Bramwell Crossing kept every single promise across December and January without forcing one mind",
                        "Savannah's trustees require an explicit Section 4.3 Automatic Reciprocity Severance Clause barring future Parliamentary intrusion into Chamber One PLUS open-court proof Harbison's £180,000 Kent hook is dead",
                    ],
                    "falsely_believes": [
                        "None; clear-headed institutional statecraft",
                    ],
                    "hides": [
                        "Quiet pleasure watching Graham Pinckney realize she just handed him a dignified bridge to Aye",
                    ],
                    "must_not_know": [
                        "That Trevor Langley is pulling up behind the courthouse carrying a Mayfair comity caveat",
                    ],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "His seven St. Michaels trustees voted 7-0 Aye overnight because Chamber One gives American towns absolute, non-delegable harbor protection",
                        "Standing face-to-face with Graham Pinckney is the sole honest way to settle his own post-Nassau debt to the coast",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Quiet pride standing upright beside Clara and Vivienne instead of hiding behind Bay Street drivers",
                    ],
                    "must_not_know": [
                        "That Giles Harbison sent solicitor Trevor Langley to intercept Dr. Finch inside the corridor",
                    ],
                },
            },
            "cause_and_effect": "Beat 242 locked in Richmond DOJ and Whitehall's 9:48 AM MLAT statutory suspense plan -> Because of that, Bramwell and Kent meet Pinckney and newly arrived Lydia Brennan on Courthouse Square -> Lydia unveils Savannah's Automatic Reciprocity Severance Clause, Beatrice accepts it cleanly on the spot, and all seven American houses agree to test the proof inside Hearing Room One.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lydia_brennan",
                    "obvious_cliche_reaction": "Giving a sentimental speech about transatlantic unity.",
                    "original_chosen_reaction": "Cutting straight through Pinckney's tabloid wave with crisp Savannah pragmatism: put an Automatic Reciprocity Severance Clause (Section 4.3) in black ink plus open-court proof Harbison's lien is subordinated, or Savannah walks out beside Charleston.",
                    "new_light_reframe": "Turns Savannah from passive follower of Charleston into the structural architect of the final constitutional check.",
                    "voice_fingerprint_check": "Unsentimental Savannah precision ('load-bearing masonry', 'self-executing severance clause', 'no speeches').",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Instantly shaking hands and withdrawing Article Eleven on the sidewalk.",
                    "original_chosen_reaction": "Waving Monday's London-funded Charleston tabloid sharply beside his silver cane, pressing Beatrice directly on Parliament, and refusing to drop Article Eleven until Judge Halstead and Sir Edward Markham put the proof under oath inside.",
                    "new_light_reframe": "Preserves real courtroom suspense going into the 10:00 AM gavel.",
                    "voice_fingerprint_check": "Tart Lowcountry patrician bite ('Charleston Battery trustees', 'not on a frosty brick sidewalk').",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Staying quietly in the background.",
                    "original_chosen_reaction": "Stepping squarely in front of Graham Pinckney to own St. Michaels's 7-0 flip directly, reminding Pinckney nobody knows offshore harbor scars better than St. Michaels.",
                    "new_light_reframe": "Pays off Owen Gallagher's entire Season 3-4 redemption arc cleanly.",
                    "voice_fingerprint_check": "Plainspoken Maryland candor ('seawall', 'seven to zero', 'look me in the face').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unruffled 179-beat restraint letting mortal trustees hammer out real institutional checks.",
                    "whole_life_pressure": "Thirty-five minutes to 10:00 AM gavel.",
                    "sensory_perceptions": {
                        "sight": "Rock salt crunching across courthouse bricks and Isabel's lens watching from the public rail.",
                        "hearing": "Graham Pinckney's silver cane striking cold granite.",
                        "touch_and_kinesthetics": "Cold morning wind on his face, hands steady and open.",
                        "smell": "Frost, coffee steam, and faint bitter vervain from the coastal custodians.",
                        "taste": "Crisp mountain air.",
                    },
                    "triggered_memories": ["Standing on Charleston's foggy Battery seawall facing Pinckney's same cane six weeks ago."],
                    "emotions": {
                        "surface_emotion": "Still, watchful poise",
                        "hidden_underlying_emotion": "Dry appreciation for Lydia Brennan building real constitutional steel instead of pretty words",
                    },
                    "needs": ["Keep zero interference while Clara inks Section 4.3 before ten o'clock"],
                    "intentions": "Stand quietly beside Clara and Henrik as Charleston and Savannah hammer out their final terms.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Hereditary vervain discipline and fierce Lowcountry guardianship of Charleston's wharves.",
                    "whole_life_pressure": "Three Charleston Battery trustees texting him every ten minutes over Monday's tabloid smear.",
                    "sensory_perceptions": {
                        "sight": "Monday's garish Charleston tabloid gripped beside Isabel's Tuesday 6:00 AM front page.",
                        "hearing": "Owen Gallagher stepping forward firmly on the salted brick.",
                        "touch_and_kinesthetics": "Cold silver cane knob pressed into his gloved palm.",
                        "smell": "Cold stone and road salt.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Victor Delacroix trying to mortgage Wharf Fourteen behind Charleston's back."],
                    "emotions": {
                        "surface_emotion": "Razor Lowcountry skepticism",
                        "hidden_underlying_emotion": "Testing whether Beatrice and Clara actually mean every word of their firewall",
                    },
                    "needs": ["Secure hard statutory proof he can lay before Charleston's Battery Board without flinching"],
                    "intentions": "Challenge Beatrice over Parliament, back Lydia's severance clause, and reserve Charleston's final vote for open court.",
                    "internal_monologue": "Let us see if Dr. Ashworth flinches when Savannah puts a real severance tripwire on British meddling. If she signs it and Halstead buries Harbison's lien at ten, Charleston walks home clean.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed Savannah trustee pragmatism focused strictly on load-bearing law.",
                    "whole_life_pressure": "Overnight flight fatigue from Savannah and a 4:00 PM parliamentary deadline.",
                    "sensory_perceptions": {
                        "sight": "Her neatly typed Section 4.3 rider clipped inside her slim black notebook.",
                        "hearing": "Beatrice answering without half a second of colonial condescension.",
                        "touch_and_kinesthetics": "Brisk winter chill cutting through her wool coat.",
                        "smell": "Crisp snow and newsprint.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Watching Damian wire $1.8M zero-lien escrow in Hearing Room One back in December."],
                    "emotions": {
                        "surface_emotion": "Crisp southern steel",
                        "hidden_underlying_emotion": "Quiet satisfaction seeing Beatrice meet Savannah eye-for-eye",
                    },
                    "needs": ["Lock Section 4.3 into the Dual-Chamber parchment before 10:00 AM"],
                    "intentions": "State Savannah's two exact conditions plainly and give Clara twenty minutes to fold them into the amendment.",
                    "internal_monologue": "Put Section Four-Point-Three right under Chamber One's harbor firewall, watch Judge Halstead freeze Harbison's Kent lien inside, and Savannah signs Aye before lunch.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Unflinching Linnean integrity paired with genuine respect for American municipal autonomy.",
                    "whole_life_pressure": "Twenty-five minutes until Hearing Room One tests both continents.",
                    "sensory_perceptions": {
                        "sight": "Lydia Brennan's crisp typed severance clause.",
                        "hearing": "Pinckney's sharp Lowcountry challenge.",
                        "touch_and_kinesthetics": "Gloved fingers turning the printed paragraph neatly.",
                        "smell": "Frost and cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Refusing Simon Pritchard's £1.2M cheque over white linen two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Direct English candor",
                        "hidden_underlying_emotion": "Genuine respect for Lydia Brennan's clean institutional thinking",
                    },
                    "needs": ["Show Charleston and Savannah plainly that Kent wants botanical peers, never colonial authority"],
                    "intentions": "Endorse Savannah's Automatic Reciprocity Severance Clause on the spot.",
                    "internal_monologue": "A self-executing severance clause if Parliament ever reaches past Chamber Two? Brilliant. I want scientific peers across the Atlantic, not Whitehall bureaucrats poking Charleston's wharves.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp archivist drafting focus converting friction into clean law.",
                    "whole_life_pressure": "Thirty minutes to transcribe Section 4.3 onto the final vellum amendment before 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's posture easing one subtle inch as Beatrice endorses Lydia's rider.",
                        "hearing": "Isabel's camera shutter clicking softly from the public fence.",
                        "touch_and_kinesthetics": "Fountain pen cold inside her wool coat pocket.",
                        "smell": "Cold granite and winter sun.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Writing Vivienne's blunt Nathaniel Hargrave wording straight into the December seventh margin."],
                    "emotions": {
                        "surface_emotion": "Bright, crisp command",
                        "hidden_underlying_emotion": "Quiet surge of conviction seeing all seven American houses finally talking law instead of fear",
                    },
                    "needs": ["Fold Section 4.3 verbatim into the Dual-Chamber Amendment inside Clerk Hollis's annex before 9:55 AM"],
                    "intentions": "Accept Lydia's clause cleanly, confirm Sir Edward Markham's live appearance at ten, and head up the steps.",
                    "internal_monologue": "Lydia just gave Charleston the exact steel bridge Graham needed without costing Beatrice a single ounce of Chamber Two parity. Twenty minutes to ink Section Four-Point-Three cleanly.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_judge_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Dry Virginia judicial readiness reviewing incoming federal and Whitehall filings.",
                    "whole_life_pressure": "Testing encrypted video circuits to Cape May, Wilmington, Richmond DOJ, and Whitehall before 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Four green video indicator bars glowing beside his brass gavel.",
                        "hearing": "Clerk Walter Hollis rolling County Asset Tag 409 into position.",
                        "touch_and_kinesthetics": "Heavy wool robes resting across his chair back.",
                        "smell": "Old mahogany and coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Overruling Nigel Pemberton's objection to County Asset Tag 409 live into Nassau."],
                    "emotions": {
                        "surface_emotion": "Dry judicial steadiness",
                        "hidden_underlying_emotion": "Watchful curiosity awaiting AUSA Delgado's promised 9:48 AM MLAT filing",
                    },
                    "needs": ["Verify every remote bench link clears before 9:55 AM"],
                    "intentions": "Open Hearing Room One on the stroke of ten without a single technical delay.",
                    "internal_monologue": "Cape May green, Wilmington green, Richmond DOJ green, and Whitehall Treasury Solicitor testing green right now. Let the parties bring clean law.",
                    "offscreen_activity": "Inside Bramwell Courthouse chambers, Senior Circuit Judge Arthur Halstead verifies live encrypted video links to Cape May, Wilmington, Richmond DOJ, and Whitehall ahead of 10:00 AM.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. COURTHOUSE SQUARE - MORNING\n\n"
                "Rock salt crunches beneath bright snow. GRAHAM PINCKNEY taps Monday's Charleston tabloid sharply against his silver cane beside newly arrived Savannah custodian LYDIA BRENNAN opposite Damian, unshielded CLARA, HENRIK, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, OWEN GALLAGHER, and MARGARET FENWICK while ISABEL watches from the public press rail.\n\n"
                "GRAHAM PINCKNEY\n"
                "Skip the warm mountain greetings, Margaret. Even if Richmond freezes Thames and Solent's hundred-eighty-thousand-pound Kent lien inside that room, answer me straight, Dr. Ashworth: what stops Westminster from using its Parliamentary Heritage Query next month to reach straight past Chamber Two onto Charleston Wharf Fourteen?\n\n"
                "OWEN GALLAGHER steps squarely forward, meeting Pinckney eye to eye.\n\n"
                "OWEN GALLAGHER\n"
                "Nobody on this coast carries a sharper offshore scar than St. Michaels, Graham. My seven trustees read Chamber One line by line last night and voted seven to zero Aye because no foreign hand can touch a single American dock. Still, Lydia brought something worth reading before ten o'clock.\n\n"
                "LYDIA BRENNAN opens her slim black notebook cleanly, wholly unsentimental.\n\n"
                "LYDIA BRENNAN\n"
                "Savannah does not sign speeches, Clara. Put two load-bearing beams on that bench before Judge Halstead bangs ten o'clock. First: live judicial proof that Thames and Solent's hundred-eighty-thousand-pound Kent lien holds zero veto or foreclosure string. Second: Section Four-Point-Three, an Automatic Reciprocity Severance Clause, self-executing by operation of law if Parliament or Whitehall ever asserts jurisdiction over Chamber One's seven American harbors. Put that iron in writing, and Savannah votes Aye. "
                + sc("M", "person_or_agent", "npc_lydia_brennan", 50, {"emotional": "guarded_savannah_holdout -> pragmatic_constitutional_architect"}, "Lydia Brennan proposes Section 4.3 Automatic Reciprocity Severance Clause as Savannah's condition for unanimous Aye")
                + "\n\n"
                "BEATRICE ASHWORTH reads Lydia's typed paragraph in three crisp seconds and nods once without flinching.\n\n"
                "BEATRICE ASHWORTH\n"
                "Add Section Four-Point-Three verbatim, Miss Reid, and I will counter-initial it myself. Kent wants scientific peers over our Open-Prior-Art Commons, Mr. Pinckney, never Whitehall bureaucrats meddling with American wharves. And for the record, Ashworth Herbarium keeps paying its honest twenty-twenty-one glazing principal over ten years strictly out of Kent revenue, zero Halvorsen money.\n\n"
                "CLARA\n"
                "Done, Lydia. Twenty minutes inside Clerk Hollis's annex to ink Section Four-Point-Three cleanly onto vellum, and Whitehall's Senior Treasury Solicitor joins Judge Halstead live inside.\n\n"
                "GRAHAM PINCKNEY\n"
                "Not a bad piece of Georgia steel, Lydia. Still, Article Eleven stays live until Sir Edward Markham and Judge Halstead prove Harbison's lien is dead under oath. Walk inside at ten sharp; Charleston will judge the bench, not the sidewalk."
            )
        },
        "player_handoff": {
            "active_dilemma": "Lydia Brennan's Automatic Reciprocity Severance Clause bridged Savannah and Kent cleanly while Graham Pinckney reserves Charleston's final vote for open court at 10:00 AM.",
            "prompt": "Step into the marble corridor outside Hearing Room One at 9:55 AM beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, and Dr. Alistair Finch as Clerk Walter Hollis wheels County Asset Tag 409 toward the oak doors.",
        },
    }

    # =========================================================================
    # BEAT 244: Five Minutes to Ten (Tuesday, Feb 2, 2027 | 9:55 AM)
    # =========================================================================
    move_244 = (
        "Thirty minutes later at nine-fifty-five Tuesday morning inside the crowded marble "
        "corridor outside Bramwell Courthouse Hearing Room One, five minutes before ten "
        "o'clock sharp, I stand motionless beside Henrik and unshielded Clara as Clerk Walter "
        "Hollis wheels County Asset Tag four-oh-nine past Sheriff Cole Harlan's Channel One "
        "checkpoint with Section Four-Point-Three freshly inked onto our Dual-Chamber vellum. "
        "Holding one hundred and eighty straight zero-compulsion turns as a sharp-suited "
        "unshielded London solicitor intercepts Dr. Alistair Finch three feet from my sleeve "
        "waving an English property-comity caveat, I drop my gaze cleanly to the marble floor "
        "and let Investigator Martin Galloway step straight into the corridor holding Richmond's "
        "freshly stamped nine-forty-eight federal filing."
    )
    beat_244: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 244,
            "scene_title": "Five Minutes to Ten",
            "location_id": "loc_courthouse_corridor",
            "in_world_timestamp": "2027-02-02T09:55:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 9:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from 2027-02-02T09:25:00Z to 2027-02-02T09:55:00Z (5 minutes before 10:00 AM Hearing Room One opening).",
            "why_cut_here": "Hits a razor-sharp 5-minute corridor ambush as Giles Harbison's Mayfair solicitor Trevor Langley tries to derail 10:00 AM ratification via English Chancery comity, right as Galloway arrives with Delgado's 9:48 AM MLAT packet and the oak doors swing open.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Mayfair solicitor Trevor Langley wants to force an immediate comity adjournment from Dr. Alistair Finch ahead of 10:00 AM; Clara, Beatrice, and Galloway want every filing tested live under Judge Halstead's gavel.",
                    "what_if_they_fail": "If Finch adjourns the bench past 4:00 PM under English comity, Westminster's unanimity guillotine snaps shut and Clause Nine triggers automatically.",
                    "why_now": "Five minutes until the 10:00 AM gavel falls.",
                },
                "value_charge_flip": "momentum: rising -> ambushed_then_counter_armed",
                "active_opposition_and_clock": "Trevor Langley's Emergency London Chancery Comity Caveat vs. 5-minute countdown to 10:00 AM Tribunal.",
                "someone_behaves_badly": "Trevor Langley rudely steps across Beatrice Ashworth's sleeve to serve an English comity caveat in front of Graham Pinckney specifically to spook Charleston's trustee before the doors open.",
            },
            "core_problem": "IS: Giles Harbison flew a Mayfair-D.C. solicitor straight into Bramwell's courthouse corridor to rattle Charleston and force a comity delay five minutes before ten o'clock. SHOULD: Meet Langley strictly inside Hearing Room One under Judge Halstead's and Sir Edward Markham's live authority with zero compulsion.",
            "pressure_and_dilemma": "Unshielded Trevor Langley stands three feet from Damian's sleeve where four seconds of eye contact would send him straight back down Route 6, yet Damian honors 180 straight clean beats so Galloway's 9:48 AM MLAT filing crushes Langley in full daylight.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_trevor_langley": {
                    "knows": [
                        "Giles Harbison instructed him to serve Thames & Solent's Emergency London Chancery Comity Caveat right in front of Graham Pinckney five minutes before ten o'clock",
                        "He assumes Simon Pritchard is still stonewalling Richmond prosecutors and that Whitehall has not yet received any US-UK MLAT criminal filing",
                    ],
                    "falsely_believes": [
                        "That English property-law comity forces Dr. Alistair Finch to adjourn Tuesday's ratification indefinitely",
                    ],
                    "hides": [
                        "Smug satisfaction watching Graham Pinckney freeze half a second at sight of a fresh London Chancery ribbon",
                    ],
                    "must_not_know": [
                        "That Simon Pritchard already opened felony proffer talks forty minutes ago naming Giles Harbison, and Sir Edward Markham is waiting live on Judge Halstead's video bench",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "A live Mayfair solicitor just showed up in Bramwell Courthouse waving a London Chancery lien over Kent's Eighth Seat five minutes before ten",
                        "Investigator Galloway simultaneously stepped out of the clerk's door holding a crimson-stamped US-UK MLAT federal packet",
                    ],
                    "falsely_believes": [
                        "That Judge Halstead may struggle to reach past an English Chancery filing inside Virginia",
                    ],
                    "hides": [
                        "Sharp alertness realizing the next ninety minutes inside Hearing Room One will settle every doubt he has carried since Nassau",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Section 4.3 Automatic Reciprocity Severance is cleanly inked onto the Dual-Chamber Amendment vellum and counter-initialed by Beatrice and Vivienne",
                        "Galloway holds AUSA Kenneth Delgado's 9:48 AM US-UK MLAT Criminal-Proceeds Witness-Interference Filing ready for Judge Halstead's bench",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Quiet fierce pride watching Damian drop his eyes smoothly off unshielded Trevor Langley across 180 straight clean turns",
                    ],
                    "must_not_know": [
                        "What exact contempt referral Judge Halstead is about to enter against Giles Harbison",
                    ],
                },
            },
            "cause_and_effect": "Beat 243 finalized Section 4.3 on Courthouse Square -> Because of that, Clara inks the amendment cleanly in the annex just as Giles Harbison's solicitor Trevor Langley ambushes Dr. Finch in the marble corridor -> Galloway counters with Delgado's 9:48 AM MLAT packet right as Judge Halstead's oak doors swing wide at 10:00 AM sharp.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_trevor_langley",
                    "obvious_cliche_reaction": "Shouting villain threats in the hallway.",
                    "original_chosen_reaction": "Delivering sleek, razor-polite London appellate theatre loud enough for Graham Pinckney to hear every syllable of his £180,000 English property caveat.",
                    "new_light_reframe": "Makes Langley a credible, dangerous institutional adversary rather than a cartoon heavy.",
                    "voice_fingerprint_check": "Silk-smooth Mayfair-D.C. bar register ('Emergency London Chancery Comity Caveat', 'prior encumbrance', 'statutory adjournment').",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Panicking over a London Chancery ribbon.",
                    "original_chosen_reaction": "Accepting service with glacial Oxford courtesy, noting Langley is welcome to address Senior Circuit Judge Halstead AND Whitehall's Senior Treasury Solicitor live inside at ten sharp.",
                    "new_light_reframe": "Instantly flips Langley's ambush from corridor panic into a live courtroom trap waiting behind the oak doors.",
                    "voice_fingerprint_check": "Ice-calm Oxford precision ('service acknowledged', 'step inside out of the draught').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "One hundred and eighty consecutive zero-compulsion turns; dropping his eyes off unshielded Trevor Langley is pure chosen habit now.",
                    "whole_life_pressure": "Five minutes until the Season 4 Finale tribunal gavel falls.",
                    "sensory_perceptions": {
                        "sight": "Trevor Langley's manicured thumb tapping a blue-ribboned Chancery caveat three feet away while County Asset Tag 409 rolls past.",
                        "hearing": "Sheriff Cole Harlan logging Langley's arrival cleanly onto Channel One.",
                        "touch_and_kinesthetics": "Warm wool cuff brushing Clara's sleeve, hands wholly open.",
                        "smell": "Polished courthouse marble and winter coat wool.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": ["Standing in this exact marble corridor in December snow when Victor Delacroix served his midnight voir dire notice."],
                    "emotions": {
                        "surface_emotion": "Dry, motionless composure",
                        "hidden_underlying_emotion": "Quiet amusement knowing Sir Edward Markham is waiting live behind those oak doors",
                    },
                    "needs": ["Enter Hearing Room One cleanly with zero trace of coercion"],
                    "intentions": "Keep eyes lowered off unshielded Langley and escort Clara and Henrik into row one.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_trevor_langley",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned appellate showmanship aimed squarely at Charleston's silver-haired trustee standing five paces down the hall.",
                    "whole_life_pressure": "Client Giles Harbison expecting an adjournment cable in Mayfair before 4:00 PM GMT.",
                    "sensory_perceptions": {
                        "sight": "Graham Pinckney turning sharply toward his blue Chancery ribbon.",
                        "hearing": "Finch calmly mentioning Whitehall's Senior Treasury Solicitor.",
                        "touch_and_kinesthetics": "Heavy calfskin briefcase balanced crisp at his side.",
                        "smell": "Floor wax and faint cologne.",
                        "taste": "Mint pastille.",
                    },
                    "triggered_memories": ["Winning three transatlantic stays on pure procedural comity in London High Court."],
                    "emotions": {
                        "surface_emotion": "Immaculate legal poise",
                        "hidden_underlying_emotion": "First tiny flicker of unease seeing Galloway emerge holding a fresh DOJ ribbon",
                    },
                    "needs": ["Force an immediate comity continuance before ratification reaches a floor vote"],
                    "intentions": "Serve Finch cleanly and take the counsel rail inside Hearing Room One.",
                    "internal_monologue": "Pinckney heard every word about Kent's hundred-eighty-thousand-pound charge. Wait, why is Whitehall's Senior Treasury Solicitor dialing into a Virginia mountain courtroom at three in the afternoon London time?",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unflappable Virginia procedural grit.",
                    "whole_life_pressure": "Getting AUSA Delgado's 9:48 AM MLAT stamp straight onto Judge Halstead's clerk blotter.",
                    "sensory_perceptions": {
                        "sight": "Crimson federal stamp wet on Delgado's US-UK MLAT Restraint packet.",
                        "hearing": "Courtroom bailiff unbolting the heavy double oak doors.",
                        "touch_and_kinesthetics": "Thick legal folder solid in his left hand.",
                        "smell": "Fresh laser toner and floor polish.",
                        "taste": "Vervain tea.",
                    },
                    "triggered_memories": ["Striding down this exact aisle at 10:05 AM in December with Grant Whitaker's unsealed handwriting warrant."],
                    "emotions": {
                        "surface_emotion": "Gruff quiet steadiness",
                        "hidden_underlying_emotion": "Cold satisfaction watching Mayfair's shiny lawyer walk straight into a live federal buzzsaw",
                    },
                    "needs": ["Hand Delgado's 9:48 AM MLAT packet to Clerk Hollis and take his seat beside Sheriff Harlan"],
                    "intentions": "Log the federal packet in plain view of Langley and Pinckney and walk inside.",
                    "internal_monologue": "Nine-forty-eight sharp off Richmond DOJ's seal, complete with Simon Pritchard's morning proffer signature. Step right inside, Mr. Langley; Judge Halstead loves surprises.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous calm holding 180 straight clean beats and finalized vellum.",
                    "whole_life_pressure": "Five minutes to show two continents what uncoerced law builds.",
                    "sensory_perceptions": {
                        "sight": "Section 4.3 crisp in black iron-gall style ink beside Beatrice's and Vivienne's counter-initials.",
                        "hearing": "The double oak doors of Hearing Room One swinging wide.",
                        "touch_and_kinesthetics": "Leather archival portfolio steady beneath her arm.",
                        "smell": "Vellum, polish, and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Walking into Hearing Room One on November fourth carrying Evelyn Reid's cornerstone page."],
                    "emotions": {
                        "surface_emotion": "Steady archival steel",
                        "hidden_underlying_emotion": "Deep quiet pride seeing every ally in position on their own two feet",
                    },
                    "needs": ["Lay the finalized Dual-Chamber Amendment and USPTO Accession 2027-US-KEW-102 onto the bench"],
                    "intentions": "Step cleanly through the double oak doors right beside Beatrice, Vivienne, and Damian.",
                    "internal_monologue": "Section Four-Point-Three inked, Asset Tag four-oh-nine inside, Martin's nine-forty-eight MLAT seal in hand, and zero shortcuts taken. Let Hearing Room One open.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE CORRIDOR - MORNING\n\n"
                "CLERK WALTER HOLLIS wheels County Asset Tag 409 past SHERIFF COLE HARLAN's Channel One post as unshielded CLARA holds the freshly inked Dual-Chamber vellum beside Damian, HENRIK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, and DR. ALISTAIR FINCH. Sharp-suited solicitor TREVOR LANGLEY, fifty-four, steps cleanly across Beatrice's sleeve holding a blue-ribboned London caveat loud enough for GRAHAM PINCKNEY and LYDIA BRENNAN to hear.\n\n"
                "TREVOR LANGLEY\n"
                "Good morning, Dr. Finch; Trevor Langley, representing Thames and Solent Maritime Credit's London senior partner, Mr. Giles Harbison. Formally serving our Emergency London Chancery Comity Caveat. Because Thames and Solent holds a prior registered one-hundred-eighty-thousand-pound commercial charge over Ashworth Herbarium inside Kent's Land Registry, English property comity bars any parliamentary ratification today until Chancery clears title! "
                + sc("M", "person_or_agent", "npc_trevor_langley", 50, {"location": "courthouse_corridor", "emotional": "smooth_mayfair_confidence"}, "Mayfair solicitor Trevor Langley serves Thames & Solent's Emergency London Chancery Comity Caveat five minutes before 10:00 AM")
                + "\n\n"
                "GRAHAM PINCKNEY pauses cold by the oak pillar, eyeing Langley's blue ribbon.\n\n"
                "GRAHAM PINCKNEY\n"
                "Well now. Right on cue for ten o'clock. Let us see how Virginia and Whitehall answer English Chancery inside that room, Miss Reid.\n\n"
                "ALISTAIR FINCH accepts Langley's blue ribbon with glacial Oxford courtesy without shifting an inch.\n\n"
                "ALISTAIR FINCH\n"
                "Service acknowledged, Mr. Langley. Do step inside out of the draught; Senior Circuit Judge Halstead is waiting, and Whitehall's Senior Treasury Solicitor Sir Edward Markham happens to be live on his courtroom screen from London right now.\n\n"
                "The annex door swings briskly open. INVESTIGATOR GALLOWAY strides up beside Damian's motionless empty hands, holding a thick crimson-stamped federal packet high.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Nine-forty-eight AM sharp straight off Richmond DOJ's seal, Mr. Langley: Assistant U.S. Attorney Kenneth Delgado's US-UK Mutual Legal Assistance Treaty Witness-Interference Restraint, complete with Simon Pritchard's sworn morning proffer naming your client Giles Harbison. Better keep your briefcase unlocked.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Channel One logged clean at nine-fifty-seven, Judge Halstead's bailiff is opening the rail, and Isabel Morales already holds the front press bench.\n\n"
                "The tall double oak doors swing wide onto bright winter windows. CLARA lifts her inked vellum calmly beside Beatrice and Vivienne.\n\n"
                "CLARA\n"
                "Section Four-Point-Three is inked and counter-initialed, Vault One sits bolted behind Walter Hollis, and one hundred eighty clean turns stand behind us. Come on, everyone; ten o'clock is here."
            )
        },
        "player_handoff": {
            "active_dilemma": "Mayfair solicitor Trevor Langley ambushed the corridor with Giles Harbison's Emergency London Chancery Comity Caveat five minutes before ten, countered immediately by Martin Galloway's 9:48 AM US-UK MLAT packet as Hearing Room One's oak doors swing wide.",
            "prompt": "Take your seat motionless beside Henrik in Hearing Room One at 10:05 AM sharp as Senior Circuit Judge Arthur Halstead and Dr. Alistair Finch call the Crown Compliance Bench and Westminster Transatlantic Tribunal to order.",
        },
    }

    return [
        (move_241, beat_241),
        (move_242, beat_242),
        (move_243, beat_243),
        (move_244, beat_244),
    ]


def _build_chunk_18_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 245-248 (Hearing Room One Opens, Subordinated in Daylight, Chamber One and Chamber Two, The Eighth Seat and the Sealed Wax)."""

    # =========================================================================
    # BEAT 245: Hearing Room One Opens (Tuesday, Feb 2, 2027 | 10:05 AM)
    # =========================================================================
    move_245 = (
        "Ten minutes later at ten-oh-five Tuesday morning inside packed Bramwell Courthouse "
        "Hearing Room One, I sit rock-still in the front oak gallery beside Henrik with both "
        "hands resting flat on my knees and zero compulsion across one hundred and eighty-one "
        "consecutive beats while Isabel Morales fills the front press rail behind Clerk Walter "
        "Hollis's glowing County Asset Tag four-oh-nine. Watching Senior Circuit Judge Arthur "
        "Halstead and Dr. Alistair Finch open the Dual-Commission Tribunal beside live video "
        "screens linking Cape May, Wilmington, Richmond DOJ, and Whitehall, I hold completely "
        "steady as unshielded Trevor Langley presses his Mayfair Comity Caveat straight toward "
        "Graham Pinckney's seat before Martin Galloway and AUSA Kenneth Delgado answer under oath."
    )
    beat_245: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 245,
            "scene_title": "Hearing Room One Opens",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-02-02T10:05:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 10:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 minutes",
            "calendar_check": "Advances monotonically +10m from 2027-02-02T09:55:00Z to 2027-02-02T10:05:00Z (Opening gavel of Westminster's 10:00 AM-4:00 PM Tribunal).",
            "why_cut_here": "Detonates AUSA Kenneth Delgado's certified criminal-escrow trace and Simon Pritchard's sworn morning proffer directly on Trevor Langley's Mayfair Comity Caveat in front of Charleston, Savannah, and Whitehall.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Trevor Langley wants Judge Halstead and Finch to stay Tuesday's tribunal on English property comity; Galloway and AUSA Delgado want Langley's caveat exposed as indicted criminal witness intimidation.",
                    "what_if_they_fail": "Charleston and Savannah refuse to drop Article Eleven while Thames & Solent's £180,000 Kent lien remains live.",
                    "why_now": "Hearing Room One is live on the record with all eight houses and Whitehall watching.",
                },
                "value_charge_flip": "mayfair_leverage: dangerous -> shattered_by_proffer",
                "active_opposition_and_clock": "Trevor Langley's Mayfair Comity Caveat pressing Westminster's 10:00 AM-4:00 PM Tribunal clock.",
                "someone_behaves_badly": "Trevor Langley smoothly insinuates in open court that Beatrice Ashworth concealed a defaulted commercial debt from her American counterparts until a small-town newspaper exposed it at dawn.",
            },
            "core_problem": "IS: Langley frames Thames & Solent's £180,000 Kent charge as an ordinary senior commercial lien clouding Kent's fitness to hold Chamber Two's Eighth Seat. SHOULD: Prove under sworn federal and county evidence that Giles Harbison funded that buyout out of indicted brine-conspiracy proceeds to intimidate a federal witness.",
            "pressure_and_dilemma": "Even one sloppy evidentiary step lets Langley keep English property comity alive past lunch; every link from Roanoke brine drums to Mayfair's £180,000 purchase must stand bulletproof on daylight records.",
            "active_triggers_and_rules_audit": _audit_triggers(NINE_START),
            "who_knows_what": {
                "npc_judge_halstead": {
                    "knows": [
                        "Vault One, County Asset Tag 409, USPTO Accession 2027-US-KEW-102, and all seven American coastal representatives are verified live in Hearing Room One",
                        "AUSA Kenneth Delgado just entered certified Richmond federal grand jury traces and Simon Pritchard's sworn morning proffer linking Giles Harbison directly to both Monday's Charleston tabloid smear and the £180,000 Kent lien purchase",
                    ],
                    "falsely_believes": [
                        "This is strictly a landmark transatlantic heritage, patent, and white-collar criminal-interference sitting",
                    ],
                    "hides": [
                        "Crisp Virginia judicial relish watching a sleek Mayfair litigator lose his footing under hard banking timestamps",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_trevor_langley": {
                    "knows": [
                        "Simon Pritchard broke at Richmond's proffer table this morning and named Giles Harbison directly as author of both the Charleston smear and the £180,000 Kent lien buyout",
                        "Whitehall's Senior Treasury Solicitor Sir Edward Markham is already live on screen preparing to answer Judge Halstead",
                    ],
                    "falsely_believes": [
                        "That English property law still gives him procedural room to delay statutory subordination past 4:00 PM",
                    ],
                    "hides": [
                        "Ice-cold shock realizing Giles Harbison sent him into a Virginia courtroom completely blind about Pritchard's proffer",
                    ],
                    "must_not_know": [
                        "Supernatural biology or hereditary vervain lore",
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Simon Pritchard's sworn federal proffer just proved Giles Harbison personally funded Monday's Charleston 'British Crown Encroachment' tabloid smear specifically to manipulate Charleston's Battery trustees",
                    ],
                    "falsely_believes": [
                        "None; waiting solely to see Sir Edward Markham legally bury Harbison's £180,000 lien on screen",
                    ],
                    "hides": [
                        "Fierce Lowcountry fury realizing Mayfair bankers tried playing Charleston's trustees for fools with a fake newspaper column",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
            },
            "cause_and_effect": "Beat 244 brought Langley's caveat and Galloway's 9:48 AM MLAT packet to the oak doors -> Because of that, Judge Halstead hears Langley's comity motion first and calls Galloway and live AUSA Delgado -> Pritchard's sworn morning proffer exposes Giles Harbison's criminal witness intimidation and Charleston tabloid funding live in front of Pinckney and Whitehall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_judge_halstead",
                    "obvious_cliche_reaction": "Lecturing Langley loudly about morality.",
                    "original_chosen_reaction": "Letting Langley finish his sleek English comity speech uninterrupted, then dryly asking Richmond's Assistant U.S. Attorney on screen to read line nine of Simon Pritchard's morning proffer aloud.",
                    "new_light_reframe": "Lethal courtroom restraint that lets certified evidence humiliate Langley without a raised voice.",
                    "voice_fingerprint_check": "Dry, spare Virginia federal circuit judge cadence ('proceed concisely', 'line nine on the record').",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Cheering loudly from the gallery.",
                    "original_chosen_reaction": "Snapping one razor-cold Lowcountry line straight across the rail when Pritchard's proffer names Monday's Charleston tabloid smear, proving Mayfair just lost Charleston permanently.",
                    "new_light_reframe": "Makes Pinckney's upcoming flip arise from offended Charleston pride rather than sudden sentimentality.",
                    "voice_fingerprint_check": "Acid Battery patrician sting ('paid ink trying to herd Charleston trustees like livestock').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unbroken 181-beat calm sitting motionless beside Henrik while clean daylight evidence dismantles Mayfair.",
                    "whole_life_pressure": "Watching every unshielded mortal in the room stay 100% free of supernatural touch.",
                    "sensory_perceptions": {
                        "sight": "Four crisp video panels glowing beside Judge Halstead's brass lamp: Cape May, Wilmington, Richmond DOJ, and Whitehall.",
                        "hearing": "AUSA Kenneth Delgado reading Simon Pritchard's sworn morning proffer aloud.",
                        "touch_and_kinesthetics": "Polished oak gallery rail cool under his steady wrists.",
                        "smell": "Old wood varnish and winter coats.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching Hannah Greer fold in this exact courtroom when Martin Galloway unsealed Grant Whitaker's warrant in December."],
                    "emotions": {
                        "surface_emotion": "Still, attentive composure",
                        "hidden_underlying_emotion": "Dry relish seeing Graham Pinckney's face harden the instant Pritchard's proffer names Monday's Charleston tabloid",
                    },
                    "needs": ["Hold spotless courtroom silence while Sir Edward Markham takes the floor next"],
                    "intentions": "Watch Langley absorb Delgado's proffer without moving a muscle.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_judge_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Unflinching federal judicial command keeping both continents on strict statutory rails.",
                    "whole_life_pressure": "Keeping the 10:00 AM-4:00 PM Dual-Commission docket moving briskly without procedural error.",
                    "sensory_perceptions": {
                        "sight": "Trevor Langley's knuckles stiffening beside his blue Chancery ribbon.",
                        "hearing": "Isabel Morales's ballpoint scratching brisk notes across the front press bench.",
                        "touch_and_kinesthetics": "Brass gavel warm beneath his dry fingertips.",
                        "smell": "Mahogany and legal ink.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Presiding over Bramwell's December seventh three-judge appellate sitting."],
                    "emotions": {
                        "surface_emotion": "Dry judicial authority",
                        "hidden_underlying_emotion": "Cold professional contempt for a Mayfair partner using criminal proceeds to game his courtroom",
                    },
                    "needs": ["Place Delgado's certified US-UK MLAT filing on the record and turn straight to Sir Edward Markham"],
                    "intentions": "Call AUSA Delgado and Investigator Galloway immediately after Langley finishes.",
                    "internal_monologue": "That was sleek, Mr. Langley, right up until your client's own indicted partner signed a morning proffer in Richmond. Let Sir Edward Markham hear every word.",
                },
                {
                    "character_id": "npc_trevor_langley",
                    "entity_type": "human",
                    "unconscious_effects": "Crisis damage-control instincts snapping upright as his client's cover collapses live on camera.",
                    "whole_life_pressure": "Protecting his own Washington and London bar licenses if Harbison committed criminal witness intimidation.",
                    "sensory_perceptions": {
                        "sight": "Simon Pritchard's signed proffer header glowing sharp on the bench screen.",
                        "hearing": "Graham Pinckney's cold Lowcountry barb from row two.",
                        "touch_and_kinesthetics": "Dry paper sticking faintly to his palm.",
                        "smell": "Floor polish and stale winter air.",
                        "taste": "Bitter mint.",
                    },
                    "triggered_memories": ["Diane Kellerman filing Mandatory Rule 1.16 withdrawal four days ago in this very county."],
                    "emotions": {
                        "surface_emotion": "Frozen appellate polish",
                        "hidden_underlying_emotion": "Fierce anger at Giles Harbison for sending him into federal crossfire blind",
                    },
                    "needs": ["Avoid criminal complicity while keeping his dignity through Sir Edward Markham's ruling"],
                    "intentions": "Reserve comment on criminal allegations while waiting for Whitehall's property-law ruling.",
                    "internal_monologue": "Pritchard flipped before nine o'clock and Giles never breathed a word to my chambers? I am not risking my bar ticket to defend witness-intimidation funds in front of Sir Edward Markham.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Steely Linnean calm bolstered by dried Kent vervain.",
                    "whole_life_pressure": "Waiting for Sir Edward Markham to enter HM Land Registry's Statutory Suspense Order.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave sitting steady right beside her at counsel table.",
                        "hearing": "AUSA Delgado clearing her 2021 Medway Glazing record cleanly on the public transcript.",
                        "touch_and_kinesthetics": "Gloved fingers resting flat beside 1864 Kew Sheet K-1864-VIII.",
                        "smell": "Old rag linen and cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching her predecessor sign Medway Glazing's honest winter-storm shoring note in 2021."],
                    "emotions": {
                        "surface_emotion": "Composed Kent dignity",
                        "hidden_underlying_emotion": "Sharp vindication watching Langley's insinuation crumble in ninety seconds",
                    },
                    "needs": ["Watch HM Land Registry strip Harbison's hook cleanly so Chamber Two can go to a vote"],
                    "intentions": "Hold steady beside Clara and Vivienne while Whitehall answers next.",
                    "internal_monologue": "Insinuate Ashworth Herbarium hid a defaulted debt in front of seven American houses, Mr. Langley? Listen to Simon Pritchard's own ink bury your client.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Winter sunlight fills packed Hearing Room One. SENIOR CIRCUIT JUDGE ARTHUR HALSTEAD and DR. ALISTAIR FINCH sit side by side above CLERK WALTER HOLLIS and County Asset Tag 409 while Cape May, Wilmington, AUSA KENNETH DELGADO, and SIR EDWARD MARKHAM glow live on twin screens before unshielded CLARA, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY, LYDIA BRENNAN, OWEN GALLAGHER, ISABEL, HENRIK, and Damian.\n\n"
                "TREVOR LANGLEY\n"
                "Your Honor, Dr. Finch, Thames and Solent's Emergency London Chancery Comity Caveat rests on plain English property law. Ashworth Herbarium carries a registered one-hundred-eighty-thousand-pound Kent commercial charge that Dr. Ashworth omitted from council files until this morning's newspaper. Until London Chancery clears senior title, this tribunal must adjourn ratification.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Concise, Mr. Langley. Before I recognize Whitehall on screen, Investigator Martin Galloway and Assistant U.S. Attorney Delgado entered a certified nine-forty-eight AM federal filing. Mr. Delgado, read line nine aloud.\n\n"
                "AUSA KENNETH DELGADO (V.O.)\n"
                "Thank you, Your Honor. First, certified banking records confirm Ashworth Herbarium paid its twenty-twenty-one Medway Heritage Glazing storm-repair note current every quarter; zero default ever existed. Second, forty minutes ago indicted partner Simon Pritchard entered a sworn federal felony proffer naming Thames and Solent London partner Giles Harbison as sole author of two unlawful acts: wiring eighty thousand dollars through a cutout to plant Monday's 'British Crown Encroachment' tabloid smear in Charleston, AND using one hundred eighty thousand pounds straight out of our indicted Roanoke brine-sabotage escrow to buy Medway Glazing's note off a liquidator specifically to intimidate USPTO Section One-Zero-Two witness Dr. Beatrice Ashworth!\n\n"
                "INVESTIGATOR GALLOWAY lifts his crimson-stamped trace cleanly onto Clerk Hollis's bench rail.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Matching wire routing suffix verified line for line against Roanoke freight invoice R-four-four-one-eight, Your Honor, paired with our certified US-UK Mutual Legal Assistance Treaty Witness-Interference Restraint.\n\n"
                "GRAHAM PINCKNEY\n"
                "So Giles Harbison used crooked Virginia brine money to buy a fake Charleston headline trying to herd my Battery trustees like livestock? Keep talking, Mr. Langley; South Carolina is listening very closely now. "
                + sc("M", "person_or_agent", "npc_graham_pinckney", 50, {"knowledge_gained": "pritchard_proffer_proves_harbison_funded_charleston_tabloid_smear", "emotional": "guarded_skepticism -> cold_lowcountry_anger_at_mayfair"}, "Graham Pinckney hears Pritchard's sworn proffer proving Giles Harbison funded Monday's Charleston smear")
                + "\n\n"
                "TREVOR LANGLEY blinks once, smooth Mayfair poise stiffening cold.\n\n"
                "TREVOR LANGLEY\n"
                "My chambers represent strictly the recorded Kent property assignment, Your Honor; I had zero notice of Mr. Pritchard's morning proffer and reserve all rights regarding criminal allegations.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Noted cleanly, Counselor. Sir Edward Markham, live from Whitehall: HM Land Registry now holds Richmond's certified treaty restraint. Your answer for this bench."
            )
        },
        "player_handoff": {
            "active_dilemma": "AUSA Delgado and Martin Galloway just blew Trevor Langley's Mayfair Comity Caveat wide open with Simon Pritchard's sworn morning proffer, turning Graham Pinckney's anger squarely onto Giles Harbison as Whitehall's Sir Edward Markham prepares to rule live.",
            "prompt": "Hold completely still beside Henrik in row one at 11:15 AM as Whitehall's Senior Treasury Solicitor Sir Edward Markham and Senior Circuit Judge Arthur Halstead deliver their joint ruling on Thames & Solent's £180,000 Kent lien.",
        },
    }

    # =========================================================================
    # BEAT 246: Subordinated in Daylight (Tuesday, Feb 2, 2027 | 11:15 AM)
    # [EXPLICITLY EXPIRES: trg_bramwell_vervain_botanical_patent_syndicate]
    # =========================================================================
    move_246 = (
        "Seventy minutes later at eleven-fifteen Tuesday morning inside hushed Hearing Room One, "
        "after Sir Edward Markham verifies every serial stamp of Richmond's US-UK Mutual Legal "
        "Assistance Treaty filing live beside UK National Heritage's London Grants clerk, I sit "
        "motionless beside Henrik in row one with open hands and zero compulsion across one "
        "hundred and eighty-two consecutive beats. Watching Trevor Langley pack his calfskin case "
        "under Senior Judge Arthur Halstead's gaze as London and Virginia strip Thames and "
        "Solent's last hook off Kent without erasing a penny of Beatrice Ashworth's honest "
        "ten-year glazing obligation, I track Graham Pinckney and Lydia Brennan closely across the aisle."
    )
    beat_246: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 246,
            "scene_title": "Subordinated in Daylight",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-02-02T11:15:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "70 minutes",
            "calendar_check": "Advances monotonically +70m from 2027-02-02T10:05:00Z to 2027-02-02T11:15:00Z (4:15 PM GMT in Whitehall).",
            "why_cut_here": "Executes HM Land Registry's Emergency Statutory Fraud-Suspense Order and UK National Heritage's £420,000 clearance, dismisses Langley's caveat with prejudice, preserves Beatrice's honest ten-year repayment cleanly, and EXPLICITLY EXPIRES `trg_bramwell_vervain_botanical_patent_syndicate`.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice, Clara, and Judge Halstead want Thames & Solent's Kent hook legally dead before lunch; Langley tries to salvage a clean professional exit without bar sanctions.",
                    "what_if_they_fail": "Any surviving Mayfair foreclosure power keeps Charleston and Savannah locked in Article Eleven.",
                    "why_now": "4:15 PM GMT in London; HM Land Registry statutory filing closes on Sir Edward Markham's live signature right now.",
                },
                "value_charge_flip": "thames_and_solent_syndicate: active_threat -> permanently_extinguished",
                "active_opposition_and_clock": "Closing the entire Season 4 botanical-patent syndicate clock cleanly ahead of the 12:10 PM Dual-Chamber floor vote.",
                "someone_behaves_badly": "Trevor Langley cuts ties with Giles Harbison with clinical courtroom coldness right in open court, mirroring Diane Kellerman's Rule 1.16 self-preservation.",
            },
            "core_problem": "IS: Thames & Solent's surviving Mayfair partner tried to survive Aldridge's and Pritchard's arrests through a hidden Kent registry lien and Charleston smear. SHOULD: Permanently extinguish the entire Season 4 syndicate under daylight US-UK criminal-proceeds law without a penny of private Halvorsen charity touching Kent.",
            "pressure_and_dilemma": "Even in victory, Beatrice Ashworth openly locks herself into ten lawful years of £180,000 civic-escrow repayment strictly from Kent's own revenue, proving real costs remain permanent.",
            "active_triggers_and_rules_audit": _audit_triggers(
                NINE_START,
                overrides={
                    "trg_bramwell_vervain_botanical_patent_syndicate": (
                        "expired_explicitly",
                        "Permanently extinguished on-screen as HM Land Registry subordinates Thames & Solent's £180,000 Kent assignment into High Court criminal-proceeds suspense, UK Serious Fraud Office opens London liquidation, and Judge Halstead dismisses Langley's caveat with prejudice.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_edward_markham": {
                    "knows": [
                        "HM Land Registry logged Emergency Statutory Fraud-Suspense Order 2027-KENT-44 at 4:12 PM GMT freezing Thames & Solent's £180,000 assignment into High Court criminal-proceeds escrow pending UK Serious Fraud Office liquidation of Thames & Solent",
                        "Ashworth Herbarium's original £180,000 Medway Glazing principal remains honestly payable over ten lawful years solely to the Kent civic receiver from Kent herbarium revenue, stripping Harbison of 100% foreclosure or veto power",
                        "UK National Heritage confirmed live clearance of Beatrice's £420,000 April 1 roof match strictly contingent on Chamber Two ratification today",
                    ],
                    "falsely_believes": [
                        "That UK Serious Fraud receivership will wind down Thames & Solent's Mayfair vaults smoothly without uncovering older 1864 secrets",
                    ],
                    "hides": [
                        "Quiet professional satisfaction closing the transatlantic enforcement loop cleanly before 4:30 PM GMT",
                    ],
                    "must_not_know": [
                        "Supernatural vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Thames & Solent holds zero string over Ashworth Herbarium or Kent's Eighth Seat forever",
                        "Her £420,000 April 1 UK National Heritage roof match is cleared on pure public open-commons merit with zero Halvorsen charity, while she honestly retires her £180,000 Medway Glazing principal over ten lawful years",
                    ],
                    "falsely_believes": [
                        "That Giles Harbison's London creditors cannot touch her April 1 scaffolding once SFO liquidation starts",
                    ],
                    "hides": [
                        "Deep, quiet breath of Linnean relief knowing 180 winters of Kent glass can stand dry in April",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's liquidation vault holds an unindexed 1864 London Maritime Clearing Master Ledger",
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Condition One of Savannah's Courthouse Square terms (open-court proof Thames & Solent holds zero hook over Kent) just cleared 100%",
                        "Only Condition Two (formal adoption of Section 4.3 Automatic Reciprocity Severance alongside Finch's Sovereign Non-Interference Attestation) stands between now and unanimous Aye",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Crisp Georgia satisfaction tapping her fountain pen ready on her notebook",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
            },
            "cause_and_effect": "Beat 245 proved Giles Harbison used indicted brine-conspiracy proceeds to buy Medway Glazing's note and smear Charleston -> Because of that, Sir Edward Markham enters HM Land Registry's Statutory Fraud-Suspense Order and UK National Heritage clears Kent's £420,000 roof match -> Judge Halstead dismisses Langley's caveat with prejudice and permanently expires `trg_bramwell_vervain_botanical_patent_syndicate`, clearing the floor for the Dual-Chamber vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_trevor_langley",
                    "obvious_cliche_reaction": "Storming out yelling empty threats.",
                    "original_chosen_reaction": "Formally withdrawing appearance for Giles Harbison on ethical conflict grounds with cool London composure and walking straight out past Isabel's press bench.",
                    "new_light_reframe": "Reinforces realistic white-collar lawyering rather than melodrama.",
                    "voice_fingerprint_check": "Crisp bar self-preservation ('withdraw appearance forthwith', 'professional conflict').",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Hugging Beatrice tearfully at counsel table.",
                    "original_chosen_reaction": "Giving Beatrice one dry, flinty nod across the oak table welcoming her to the club of honest multi-year stonework notes with zero rich patrons.",
                    "new_light_reframe": "Honors both botanists' shared self-funded dignity and real economic stakes.",
                    "voice_fingerprint_check": "Dry Tidewater equality ('five honest years on Alderbrook, ten honest years in Kent, zero patrons').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet 182-beat satisfaction watching a fourth consecutive corporate syndicate dissolve under clean daylight law.",
                    "whole_life_pressure": "Keeping complete stillness as the Dual-Chamber vote moves onto the floor next.",
                    "sensory_perceptions": {
                        "sight": "Trevor Langley clicking his brass briefcase shut and walking cleanly down the center aisle.",
                        "hearing": "Judge Halstead's gavel cracking sharply once across Hearing Room One.",
                        "touch_and_kinesthetics": "Warm quiet beside Henrik's steady shoulder.",
                        "smell": "Polished oak and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching Nigel Pemberton surrender his 1864 rider cleanly into Justice Rolle's cancellation tray."],
                    "emotions": {
                        "surface_emotion": "Calm, grounded poise",
                        "hidden_underlying_emotion": "Deep respect watching Vivienne and Beatrice nod like two stonemasons who owe nobody a cent",
                    },
                    "needs": ["Let Clara, Vivienne, Finch, Lydia, and Pinckney close the Dual-Chamber vote cleanly"],
                    "intentions": "Watch Langley exit without a single glance of mockery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Kent relief held inside crisp Linnean discipline.",
                    "whole_life_pressure": "Ten lawful years retiring Medway Glazing's principal while managing April 1 scaffolding.",
                    "sensory_perceptions": {
                        "sight": "HM Land Registry Order 2027-KENT-44 stamped live on screen.",
                        "hearing": "Vivienne's dry Tidewater welcome to the multi-year self-funded club.",
                        "touch_and_kinesthetics": "Steel nib steady in her fingers ready for Chamber Two.",
                        "smell": "Old cedar and ink.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing under leaking Victorian rafters in Kent rain last November refusing to close her herbarium."],
                    "emotions": {
                        "surface_emotion": "Crisp Linnean dignity",
                        "hidden_underlying_emotion": "Warm unspoken kinship with Vivienne Hargrave",
                    },
                    "needs": ["Clear Chamber One and Chamber Two unanimous before 4:00 PM so UK National Heritage wires the April 1 match"],
                    "intentions": "Counter-sign her ten-year Kent civic repayment undertaking cleanly on the record.",
                    "internal_monologue": "Order Twenty-Twenty-Seven-Kent-Forty-Four entered at four-twelve London time. Harbison is stripped bare, ten honest years belong strictly to Kent, and April rain will hit solid glass.",
                },
                {
                    "character_id": "npc_judge_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Virginia judicial finality closing the criminal-interference obstruction.",
                    "whole_life_pressure": "Moving directly to the Dual-Chamber constitutional roll call while all seven coastal links stay green.",
                    "sensory_perceptions": {
                        "sight": "Clerk Walter Hollis stamping the federal dismissal order wet onto the docket.",
                        "hearing": "The courtroom oak doors clicking shut behind Trevor Langley.",
                        "touch_and_kinesthetics": "Heavy wooden gavel smooth in his palm.",
                        "smell": "Ink and oak.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Dismissing Dominion Clearinghouse's federal preemption petition with prejudice two months ago."],
                    "emotions": {
                        "surface_emotion": "Commanding judicial calm",
                        "hidden_underlying_emotion": "Quiet satisfaction clearing the floor for an honest constitutional vote",
                    },
                    "needs": ["Enter the civil-contempt referral against Giles Harbison and call the Dual-Chamber Amendment to the floor"],
                    "intentions": "Dismiss Langley's caveat with prejudice and invite Rotating Chair Margaret Fenwick to open the Dual-Chamber reading.",
                    "internal_monologue": "Shenandoah dead, Piedmont dead, and Thames and Solent's Mayfair hook frozen into High Court escrow. Now let seven American houses and Kent decide their own charter.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded focus rising cleanly to the final constitutional vote.",
                    "whole_life_pressure": "Winning Graham Pinckney's and Lydia Brennan's honest Aye votes inside the next hour.",
                    "sensory_perceptions": {
                        "sight": "Lydia Brennan uncapping her black pen across the aisle.",
                        "hearing": "Sir Edward Markham confirming UK National Heritage's written roof clearance.",
                        "touch_and_kinesthetics": "Warm vellum smooth beneath her palms.",
                        "smell": "Ink and oak.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Drafting the Dual-Chamber bridge beside the snowy 1864 springhouse stone three afternoons ago."],
                    "emotions": {
                        "surface_emotion": "Focused archival poise",
                        "hidden_underlying_emotion": "Quiet electric conviction as the whole winter converges onto one fair vote",
                    },
                    "needs": ["Read the finalized Dual-Chamber Amendment with Section 4.3 cleanly into the record"],
                    "intentions": "Step up beside Vivienne and Margaret Fenwick as Judge Halstead calls the Dual-Chamber roll.",
                    "internal_monologue": "Thames and Solent is finished on both sides of the ocean, zero Virginia pennies touched Kent's roof, and Lydia already uncapped her pen. Now comes Charleston.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - LATE MORNING\n\n"
                "On the Whitehall screen, SIR EDWARD MARKHAM lifts a crimson-ribboned HM Land Registry order as SENIOR JUDGE HALSTEAD, DR. ALISTAIR FINCH, unshielded CLARA, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, GRAHAM PINCKNEY, LYDIA BRENNAN, HENRIK, and Damian listen in dead silence.\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Entered at four-twelve PM London time under US-UK Mutual Legal Assistance Treaty certification: HM Land Registry Emergency Statutory Fraud-Suspense Order Twenty-Twenty-Seven-Kent-Forty-Four. Thames and Solent's one-hundred-eighty-thousand-pound assignment is frozen forthwith into High Court criminal-proceeds escrow pending UK Serious Fraud Office liquidation of Thames and Solent's Mayfair partnership. Giles Harbison retains ZERO foreclosure, restriction, or voting hook over Kent.\n\n"
                "SIR EDWARD MARKHAM (V.O.)\n"
                "Ashworth Herbarium's original twenty-twenty-one Medway Glazing principal remains honestly payable over ten lawful years solely to the court-appointed Kent civic receiver off herbarium revenue, zero private American charity involved. Consequently, UK National Heritage's London Grants Panel transmits live written clearance of Dr. Ashworth's four-hundred-twenty-thousand-pound April roof match strictly on public open-commons merit upon Chamber Two ratification today. "
                + sc("W", "object", "obj_kent_registry_lien_extract", 100, {"functional_or_digital_state": "subordinated_hm_land_registry_order_2027_kent_44_harbison_stripped"}, "HM Land Registry subordinates Thames & Solent's £180,000 assignment into High Court criminal-proceeds suspense")
                + "\n\n"
                "TREVOR LANGLEY rises crisp beside his closed leather case, wholly clinical.\n\n"
                "TREVOR LANGLEY\n"
                "Under mandatory Bar conflict rules following Mr. Pritchard's proffer and Whitehall's High Court suspense order, I withdraw appearance for Mr. Giles Harbison and Thames and Solent forthwith. Good morning, Your Honor.\n\n"
                "Langley exits smoothly through the oak doors. SENIOR JUDGE HALSTEAD strikes his gavel once.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Thames and Solent's Mayfair Comity Caveat is DISMISSED WITH PREJUDICE, with federal civil-contempt referral entered against Giles Harbison. That closes Piedmont Bio-Ventures, Shenandoah Bio-Botanicals, and Thames and Solent's entire Virginia botanical-patent syndicate permanently. "
                + sc("N", "rule_or_effect", "trg_bramwell_vervain_botanical_patent_syndicate", 100, {"activation_status": "expired", "intensity_level": "extinguished_by_doj_indictments_section_102_and_hm_land_registry_suspense"}, "Thames & Solent, Piedmont Bio-Ventures, and Shenandoah Bio-Botanicals permanently extinguished on both sides of the Atlantic", trigger_id="trg_bramwell_vervain_botanical_patent_syndicate")
                + "\n\n"
                "VIVIENNE HARGRAVE glances sideways at Beatrice with a dry, flinty half-smile.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Five honest years retiring my father's lawful Alderbrook principal, ten honest years retiring Medway Glazing in Kent, and zero rich patrons owning either roof. Welcome to the club, Beatrice; good stone holds straighter when nobody holds a private lien over your rafters.\n\n"
                "BEATRICE ASHWORTH\n"
                "Good stone and honest ledgers outlast every Mayfair vulture, Vivienne, and Sir Edward just proved English law still has real teeth when daylight reaches London. Now, Mr. Pinckney and Miss Brennan, Kent stands before this bench clean as morning snow, without a single London string anywhere on our roll.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Chairwoman Fenwick, bring the finalized Dual-Chamber Transatlantic Charter Amendment to the floor."
            )
        },
        "player_handoff": {
            "active_dilemma": "HM Land Registry Order 2027-KENT-44 stripped Giles Harbison of 100% of his Kent hook while preserving Beatrice's honest ten-year repayment and retiring `trg_bramwell_vervain_botanical_patent_syndicate` forever; now Charleston and Savannah hold the floor on the Dual-Chamber vote.",
            "prompt": "Remain motionless beside Henrik at 12:10 PM as unshielded Clara, Vivienne Hargrave, and Dr. Alistair Finch place the finalized Dual-Chamber Amendment with Section 4.3 before Lydia Brennan and Graham Pinckney.",
        },
    }

    # =========================================================================
    # BEAT 247: Chamber One and Chamber Two (Tuesday, Feb 2, 2027 | 12:10 PM)
    # [EXPLICITLY EXPIRES: trg_charleston_coastal_veto_walkout_ultimatum]
    # =========================================================================
    move_247 = (
        "Fifty-five minutes later at twelve-ten Tuesday noon inside sunlit Hearing Room One "
        "with three hours and fifty minutes remaining before Westminster's four-o'clock "
        "guillotine, I sit motionless beside Henrik in row one with open hands and zero "
        "compulsion across one hundred and eighty-three consecutive beats. Watching unshielded "
        "Clara and Vivienne Hargrave lay the finalized Dual-Chamber Transatlantic Charter "
        "Amendment complete with Section Four-Point-Three beside Dr. Alistair Finch's signed "
        "Sovereign Non-Interference Attestation, I hold steady without a hint of triumph as "
        "Savannah's Lydia Brennan and Charleston's Graham Pinckney take the floor to decide "
        "whether Article Eleven ends today."
    )
    beat_247: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 247,
            "scene_title": "Chamber One and Chamber Two",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-02-02T12:10:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 12:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from 2027-02-02T11:15:00Z to 2027-02-02T12:10:00Z (3h 50m ahead of Westminster's 4:00 PM guillotine).",
            "why_cut_here": "Delivers the earned, unsentimental 7-0 unanimous American ratification of the Dual-Chamber Amendment with Section 4.3 Automatic Reciprocity Severance, cleanly EXPIRING `trg_charleston_coastal_veto_walkout_ultimatum` without fake fairy-tale harmony.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Margaret Fenwick, and Beatrice need Savannah's and Charleston's uncoerced Aye votes to achieve 7-0 American unanimity; Pinckney demands absolute statutory certainty over American harbors.",
                    "what_if_they_fail": "Even one coastal abstention or walkout triggers Westminster's 4:00 PM failure clause and snaps Kew Clause Nine shut.",
                    "why_now": "Both American holdouts sit physically in Hearing Room One with Harbison's lien freshly dead and Finch's Non-Interference Attestation ink-wet.",
                },
                "value_charge_flip": "american_council_unity: 4_to_2_deadlocked -> 7_to_0_unanimous_earned",
                "active_opposition_and_clock": "Charleston's Article Eleven Ultimatum colliding with Westminster's 4:00 PM unanimity requirement.",
                "someone_behaves_badly": "Even while withdrawing Article Eleven, Graham Pinckney refuses to let Eleanor Marsh or Halvorsen Manor mistake Charleston's Aye vote for warm southern affection, warning sharply that South Carolina keeps its own keys forever.",
            },
            "core_problem": "IS: Graham Pinckney's Article Eleven ultimatum stands as the last American barrier to transatlantic ratification. SHOULD: Earn Charleston's and Savannah's honest, unsentimental Aye strictly through real constitutional checks (Chamber One harbor autonomy, Section 4.3 Automatic Reciprocity Severance, Finch's Non-Interference Attestation, and 183 clean turns).",
            "pressure_and_dilemma": "Pinckney must trust written institutional firewalls over reflex isolationism, while Whitehall must formally sign away any future claim of jurisdiction over American municipal docks or Virginia's Vault One.",
            "active_triggers_and_rules_audit": _audit_triggers(
                EIGHT_AFTER_SYNDICATE,
                overrides={
                    "trg_charleston_coastal_veto_walkout_ultimatum": (
                        "expired_explicitly",
                        "Retired cleanly as Lydia Brennan and Graham Pinckney accept Chamber One's harbor firewall, Section 4.3 Automatic Reciprocity Severance, and Finch's Sovereign Non-Interference Attestation, carrying the American vote 7-0 unanimous Aye.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Chamber One gives the seven American houses sole, non-delegable jurisdiction over American wharves, local municipal bonds, county vaults, and coastal charters",
                        "Section 4.3 automatically severs Crown botanical linkage by operation of law if Parliament or Whitehall ever asserts jurisdiction over Chamber One",
                        "Dr. Alistair Finch just countersigned Whitehall's Sovereign Non-Interference Attestation under parliamentary mandate, and Harbison's Kent lien is dead in High Court suspense",
                    ],
                    "falsely_believes": [
                        "None; casting an honest, thoroughly audited Charleston Aye",
                    ],
                    "hides": [
                        "Grudging, deep respect for Clara Reid, Beatrice Ashworth, and two Virginia brothers who kept their hands clean across four months",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Countersigning Whitehall's Sovereign Non-Interference Attestation honors 1864 treaty reciprocity strictly within Whitehall's constitutional bounds",
                        "All seven American houses just achieved 7-0 zero-walkout unanimity, leaving only Beatrice Ashworth's Chamber Two signature and the joint judicial-diplomatic wax seal",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Warm Oxford admiration watching messy democratic federalism outclass every predatory syndicate on both sides of the water",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's liquidation vault in London is about to unseal an unindexed 1864 London Maritime Clearing Master Ledger tomorrow morning",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "All seven American houses (Annapolis, Baltimore, Cape May, Wilmington, St. Michaels, Savannah, Charleston, plus Bramwell's custodial endorsement) just passed the Dual-Chamber Amendment 7-0 unanimous Aye",
                        "Article Eleven is formally withdrawn and expired on the permanent court record",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Bright, steady emotion catching Damian's quiet gaze across the oak rail",
                    ],
                    "must_not_know": [
                        "What Clerk Walter Hollis is about to lay beside Vault One tomorrow afternoon",
                    ],
                },
            },
            "cause_and_effect": "Beat 246 buried Thames & Solent's Kent lien permanently in daylight -> Because of that, Clara, Vivienne, and Dr. Finch present the finalized Dual-Chamber Amendment with Section 4.3 and Whitehall's Non-Interference Attestation -> Lydia Brennan and Graham Pinckney cast Savannah's and Charleston's Aye votes, retiring `trg_charleston_coastal_veto_walkout_ultimatum` cleanly at 7-0 unanimous!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Delivering a misty-eyed speech praising Bramwell Crossing as his dearest friends.",
                    "original_chosen_reaction": "Standing crisp beside his silver cane, telling Clara not to ask Charleston to sing hymns, ticking off four concrete institutional reasons he is signing Aye (Chamber One steel, Section 4.3 severance, Beatrice refusing £1.2M dirty money, and zero forced minds from October to February), and warning Eleanor Marsh South Carolina keeps its own keys.",
                    "new_light_reframe": "Makes Charleston's vote feel 100% earned, tart, and authentically human.",
                    "voice_fingerprint_check": "Unmistakable Charleston patrician steel ('do not ask Charleston to sing hymns', 'Article Eleven stands withdrawn').",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Apologizing profusely to Pinckney.",
                    "original_chosen_reaction": "Inclining her silver head with one dry Baltimore half-smile acknowledging Charleston's keys stay squarely in Charleston.",
                    "new_light_reframe": "Shows genuine institutional growth from unilateral chief registrar to equal colleague.",
                    "voice_fingerprint_check": "Spare Baltimore dignity ('one equal signature out of seven').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded stillness across 183 unbroken zero-compulsion turns as earned consent beats coercion in front of two nations.",
                    "whole_life_pressure": "Waiting cleanly for Beatrice Ashworth's Chamber Two signature and the final joint seal.",
                    "sensory_perceptions": {
                        "sight": "Graham Pinckney lifting his silver fountain pen and drawing bold black ink across Charleston's line.",
                        "hearing": "Cape May and Wilmington calling Aye crisp over the twin courtroom speakers.",
                        "touch_and_kinesthetics": "Henrik's scarred shoulder easing half an inch beside his arm.",
                        "smell": "Oak, vellum, and fresh ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Charleston's foggy Battery seawall in December when Pinckney refused to look him in the eye."],
                    "emotions": {
                        "surface_emotion": "Still, wry poise",
                        "hidden_underlying_emotion": "Deep quiet pride hearing Pinckney credit four months of unforced minds in open court",
                    },
                    "needs": ["Keep spotless stillness through Beatrice's final signature and Judge Halstead's closing gavel"],
                    "intentions": "Watch the 7-0 American vote lock cleanly onto vellum.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Proud Lowcountry realism recognizing when a constitutional structure genuinely protects Charleston.",
                    "whole_life_pressure": "Carrying a clean, bulletproof parchment back to his Battery Board tonight.",
                    "sensory_perceptions": {
                        "sight": "Dr. Alistair Finch's wet Whitehall signature beneath Section 4.3.",
                        "hearing": "Lydia Brennan clicking her black pen shut right beside him.",
                        "touch_and_kinesthetics": "Smooth heavy vellum cool beneath his silver nib.",
                        "smell": "Ink and old courthouse wood.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Expelling Victor Delacroix on Wharf Fourteen to protect Charleston's local keys."],
                    "emotions": {
                        "surface_emotion": "Tart Lowcountry command",
                        "hidden_underlying_emotion": "Genuine relief that Charleston stood on principle AND won real harbor protection",
                    },
                    "needs": ["Place Charleston's signature cleanly beside Savannah's without conceding a millimeter of local dignity"],
                    "intentions": "Withdraw Article Eleven formally and cast Charleston's unanimous seventh American Aye.",
                    "internal_monologue": "Chamber One locks out foreign harbor votes, Section Four-Point-Three severs Whitehall if Parliament ever blinks sideways, Harbison is frozen in High Court escrow, and not one Halvorsen forced a soul. Charleston signs Aye.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran Maryland legislative mastery savoring a genuine zero-arm-twisting unanimous roll call.",
                    "whole_life_pressure": "Bringing the inaugural six-month rotating chair's biggest treaty test cleanly across the finish line.",
                    "sensory_perceptions": {
                        "sight": "Seven crisp American house signatures filling Chamber One's column.",
                        "hearing": "Isabel's five-paper photographer capturing the signing from the press rail.",
                        "touch_and_kinesthetics": "Warm ivory gavel solid in her hand.",
                        "smell": "Oak and ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Twenty years in Annapolis learning that forced 4-3 bills fracture before spring while earned unanimous bills last a century."],
                    "emotions": {
                        "surface_emotion": "Crisp senatorial poise",
                        "hidden_underlying_emotion": "Deep quiet pride in Clara Reid's constitutional craftsmanship",
                    },
                    "needs": ["Record the 7-0 American roll call formally and invite Dr. Beatrice Ashworth to take Chamber Two's Eighth Seat"],
                    "intentions": "Call the roll cleanly and pass the parchment to Beatrice Ashworth.",
                    "internal_monologue": "Seven to zero unanimous Aye, zero walkouts, and not one arm twisted in a hallway. That is how rotating self-governance earns its keep.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded warmth seeing real craft bridge two continents.",
                    "whole_life_pressure": "Finishing the final Chamber Two sealing before 4:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's bold Charleston ink drying beside Savannah, St. Michaels, Annapolis, Baltimore, Cape May, and Wilmington.",
                        "hearing": "Owen Gallagher exhaling quietly beside Vivienne.",
                        "touch_and_kinesthetics": "Fountain pen steady in her fingers.",
                        "smell": "Fresh ink and cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Beat One's October rain wondering if Bramwell Crossing would ever outgrow private lockboxes."],
                    "emotions": {
                        "surface_emotion": "Radiant composed poise",
                        "hidden_underlying_emotion": "Quiet awe watching seven stubborn houses choose equal law freely",
                    },
                    "needs": ["Pass the finalized vellum straight to Beatrice Ashworth for Chamber Two's Eighth Seat"],
                    "intentions": "Record Bramwell's custodial countersignature cleanly beside the seven coastal seals.",
                    "internal_monologue": "Seven to zero unanimous Aye. Article Eleven is gone, Charleston kept its pride intact, and every single signature on this vellum was freely given.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - NOON\n\n"
                "Unshielded CLARA and VIVIENNE HARGRAVE flatten the finalized Dual-Chamber Transatlantic Charter Amendment onto the oak rail as DR. ALISTAIR FINCH signs Whitehall's Sovereign Non-Interference Attestation beneath Section Four-Point-Three before MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY, LYDIA BRENNAN, OWEN GALLAGHER, BEATRICE ASHWORTH, HENRIK, and Damian.\n\n"
                "CLARA\n"
                "Final text for the roll, Chairwoman Fenwick. Chamber One vests exclusive, non-delegable jurisdiction over all American wharves, local municipal bonds, county vaults, and coastal charters solely in the seven American houses. Chamber Two seats Ashworth Herbarium of Kent as equal Eighth Permanent Transatlantic Seat over our shared USPTO and Kew Botanical Commons. Section Four-Point-Three renders Crown botanical linkage automatically severed by operation of law should Parliament or Whitehall ever claim reach over Chamber One.\n\n"
                "ALISTAIR FINCH\n"
                "Countersigned under Whitehall diplomatic seal: the Crown asserts zero jurisdiction over Chamber One harbors, municipal debt, or Virginia's Vault One. Equal scientific stewardship, never colonial supervision.\n\n"
                "MARGARET FENWICK\n"
                "Annapolis, Baltimore, Cape May, Wilmington, and St. Michaels stand recorded Aye on live circuit. Savannah?\n\n"
                "LYDIA BRENNAN dips her black pen cleanly and signs crisp across Savannah's line.\n\n"
                "LYDIA BRENNAN\n"
                "Thames and Solent's Kent lien is dead in High Court suspense, Section Four-Point-Three holds real harbor iron, and zero minds were forced across two states. Savannah votes Aye, and we carry this text home to our trustees proud.\n\n"
                "ELEANOR MARSH\n"
                "Six to zero on the American roll, Graham, with Baltimore signing strictly as one equal house beside you. Every single safeguard South Carolina asked for sits ink-wet on that table.\n\n"
                "All eyes shift to GRAHAM PINCKNEY. He rises slow beside his silver cane, studying Clara, Beatrice, and motionless empty-handed Damian with tart Lowcountry precision.\n\n"
                "GRAHAM PINCKNEY\n"
                "Do not ask Charleston to sing hymns, Miss Reid, and keep your Baltimore smile tucked away, Eleanor; South Carolina keeps its own harbor keys forever. Still, your firewall holds steel, Miss Brennan's severance clause has sharp teeth, Dr. Ashworth turned down one point two million pounds rather than sell her rafters to crooks, and not one Halvorsen reached for a parlor trick from October rain to February snow. Charleston hereby withdraws Article Eleven and casts its Aye! "
                + sc("N", "rule_or_effect", "trg_charleston_coastal_veto_walkout_ultimatum", 100, {"activation_status": "expired", "intensity_level": "withdrawn_unanimous_7_0_dual_chamber_firewall_ratified"}, "Graham Pinckney withdraws Charleston's Article Eleven Ultimatum and joins Savannah for a 7-0 unanimous American Dual-Chamber Aye vote", trigger_id="trg_charleston_coastal_veto_walkout_ultimatum")
                + " "
                + sc("W", "object", "obj_dual_chamber_transatlantic_amendment", 100, {"functional_or_digital_state": "ratified_7_0_unanimous_american_chamber_one_with_section_4_3_severance"}, "All seven American houses ratify Chamber One and Section 4.3 unanimously 7-0")
                + "\n\n"
                "MARGARET FENWICK\n"
                "Seven to zero unanimous Aye! Article Eleven is formally retired, and Bramwell Crossing's custodial countersignature is logged. Dr. Beatrice Ashworth, Chamber Two's Eighth Permanent Transatlantic Seat stands open before you."
            )
        },
        "player_handoff": {
            "active_dilemma": "Savannah and Charleston voted Aye cleanly behind Section 4.3's harbor iron, expiring `trg_charleston_coastal_veto_walkout_ultimatum` at 7-0 unanimous; now Beatrice Ashworth steps forward to claim Chamber Two's Eighth Seat and close Westminster's Tribunal.",
            "prompt": "Sit steady beside Henrik at 1:30 PM as Clerk Walter Hollis illuminates Vault One beneath County Asset Tag 409, Beatrice Ashworth takes Chamber Two's Eighth Seat withdrawing Clause Nine Kew reversion forever, and Judge Halstead and Dr. Alistair Finch seal the Season 4 verdict.",
        },
    }

    # =========================================================================
    # BEAT 248: The Eighth Seat and the Sealed Wax (Tuesday, Feb 2, 2027 | 1:30 PM)
    # [EXPLICITLY EXPIRES: trg_1864_kew_eighth_house_reversion_claim,
    #  trg_crown_springhouse_treaty_compliance_bench,
    #  trg_whitehall_feb2_unanimous_ratification_seal,
    #  trg_london_privy_admiralty_archivist -> ALL 6 SEASON 4 TRIGGERS RETIRED!]
    # =========================================================================
    move_248 = (
        "Eighty minutes later at one-thirty bright Tuesday afternoon inside packed Hearing Room "
        "One, two full hours and thirty minutes ahead of Westminster's four-o'clock final "
        "guillotine, I stand quietly beside Henrik behind the oak gallery rail with both hands "
        "open and zero compulsion across one hundred and eighty-four consecutive beats. Watching "
        "Clerk Walter Hollis verify Vault One's untouched eighteen sixty-four Sanctuary Charter "
        "and mahogany Fourth Seal box beside County Asset Tag four-oh-nine, USPTO Accession "
        "Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two, and eighteen sixty-four Kew Herbarium Sheet "
        "K-eighteen-sixty-four-Eight, I hold completely still as Beatrice Ashworth signs Chamber "
        "Two beside Vivienne Hargrave and Senior Judge Arthur Halstead and Dr. Alistair Finch "
        "bring down Season Four's final wax seal."
    )
    beat_248: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 248,
            "scene_title": "The Eighth Seat and the Sealed Wax",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-02-02T13:30:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "80 minutes",
            "calendar_check": "Advances monotonically +80m from 2027-02-02T12:10:00Z to 2027-02-02T13:30:00Z (2h 30m ahead of Westminster's 4:00 PM cutoff).",
            "why_cut_here": "Delivers the full Season 4 climax: Beatrice Ashworth signs Chamber Two as equal Eighth Seat withdrawing Clause Nine forever, Judge Halstead and Dr. Alistair Finch jointly wax-seal the 2027 Transatlantic Dual-Chamber Ratification Decree, and ALL FOUR remaining Season 4 triggers expire cleanly on-screen leaving ONLY the 3 Core permanent rules active!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Ashworth, Clara, Vivienne, and the seven American houses want full judicial-diplomatic ratification closing all six Season 4 clocks cleanly ahead of 4:00 PM; Finch and Halstead verify every statutory invariant first.",
                    "what_if_they_fail": "Any missing certification reopens Westminster's Parliamentary Heritage inquiry.",
                    "why_now": "1:30 PM Tuesday, Feb 2: every receipt, wax mark, and signature converges under one roof.",
                },
                "value_charge_flip": "season_4_transatlantic_crisis: live_tribunal -> permanently_ratified_in_daylight",
                "active_opposition_and_clock": "Final verification against Westminster's 4:00 PM Tribunal deadline.",
                "someone_behaves_badly": "None (earned climactic resolution following sustained friction in Beats 241-247).",
            },
            "core_problem": "IS: Four Season 4 treaty and parliamentary clocks remain open until Beatrice formally withdraws Clause Nine Kew reversion and both benches certify compliance. SHOULD: Ratify the 7+1 Dual-Chamber settlement cleanly on open-commons merit with Vault One untouched in Virginia and zero private charity touching Kent.",
            "pressure_and_dilemma": "Every house accepts permanent mutual constraints: 396 public acres, $700,000 public endowments, Vivienne's self-funded Alderbrook budget, Beatrice's 10-year Medway Glazing repayment, and zero compulsion forever.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_AFTER_CHARLESTON,
                overrides={
                    "trg_1864_kew_eighth_house_reversion_claim": (
                        "expired_explicitly",
                        "Formally withdrawn and permanently extinguished by Dr. Beatrice Ashworth upon seating Ashworth Herbarium of Kent as equal Eighth Permanent Transatlantic Seat in Chamber Two.",
                    ),
                    "trg_crown_springhouse_treaty_compliance_bench": (
                        "expired_explicitly",
                        "21-day Crown-Admiralty Springhouse Boundary and Rotating Council Compliance Bench certified passed with distinction by Dr. Alistair Finch and Senior Judge Arthur Halstead.",
                    ),
                    "trg_whitehall_feb2_unanimous_ratification_seal": (
                        "expired_explicitly",
                        "Westminster Feb 2 Unanimous Transatlantic Ratification Tribunal fulfilled 2h 30m ahead of 4:00 PM cutoff with 7+1 zero-walkout unanimity, USPTO Accession 2027-US-KEW-102, and verified zero private charity touching Kent's £420,000 roof match.",
                    ),
                    "trg_london_privy_admiralty_archivist": (
                        "expired_explicitly",
                        "45-day London Crown-Admiralty Transatlantic Archive Audit formally closed spotless with Vault One preserved untouched in Virginia and Halvorsen Manor's 84-acre river-trail easement certified perpetual.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Ashworth Herbarium of Kent now holds an equal permanent Eighth Seat in Chamber Two over the Transatlantic Botanical & Archival Commons",
                        "Clause Nine Kew reversion is withdrawn permanently, and UK National Heritage's £420,000 April 1 roof match releases cleanly strictly on open-commons merit",
                    ],
                    "falsely_believes": [
                        "That Kent's April 1 scaffolding is now completely clear of Mayfair legal interference",
                    ],
                    "hides": [
                        "Deep, rare quiet pride honoring six generations of Kent botanical craft without bending an inch",
                    ],
                    "must_not_know": [
                        "That Giles Harbison's Mayfair creditors are about to file a High Court liquidation contest in London tomorrow morning",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Every parliamentary requirement stands satisfied 2 hours and 30 minutes before Westminster's 4:00 PM guillotine",
                        "Vault One remains permanently bolted in Virginia snow, 396 permanent public acres and $700,000 public endowments stand certified perpetual, and all four remaining Season 4 Crown/Parliamentary triggers expire permanently",
                    ],
                    "falsely_believes": [
                        "That his Virginia diplomatic mission finishes wholly clean ahead of tomorrow afternoon's Dulles-to-Heathrow flight",
                    ],
                    "hides": [
                        "Genuine Oxford warmth admiring how two centuries of distrust just turned into living transatlantic craft",
                    ],
                    "must_not_know": [
                        "What Philippa Grant will notice beneath the 1864 springhouse Broad Arrow during tomorrow morning's final snow hike",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Every Season 4 clock just closed cleanly across 184 consecutive zero-compulsion turns with Vault One untouched and both brothers standing free in daylight",
                    ],
                    "falsely_believes": [
                        "That after four relentless winter months, Bramwell Crossing finally earns an unhurried spring",
                    ],
                    "hides": [
                        "Quiet older-brother pride watching Damian stand calm and unarmored beside Clara as history seals in daylight",
                    ],
                    "must_not_know": [
                        "That Clerk Walter Hollis is carrying his stamped county retirement notice into Vault One tomorrow afternoon",
                    ],
                },
            },
            "cause_and_effect": "Beat 247 achieved a 7-0 unanimous American vote retiring Charleston's Article Eleven -> Because of that, Beatrice Ashworth takes Chamber Two's equal Eighth Seat withdrawing Clause Nine Kew reversion forever -> Senior Judge Halstead and Dr. Alistair Finch jointly wax-seal the 2027 Transatlantic Ratification Decree, cleanly retiring ALL remaining Season 4 triggers two and a half hours before 4:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Giving a tearful victory speech thanking Bramwell Crossing.",
                    "original_chosen_reaction": "Signing Chamber Two in crisp black ink beside Vivienne Hargrave, withdrawing Clause Nine Kew reversion in two dry sentences, and reminding Julian Brooks to keep Kent's humidity telemetry synced to Virginia.",
                    "new_light_reframe": "Keeps Beatrice sharply grounded in real scientific craft rather than melodrama.",
                    "voice_fingerprint_check": "Dry Linnean precision ('Clause Nine withdrawn permanently', 'sync Kent humidity logs').",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "obvious_cliche_reaction": "Gushing praise over the Halvorsens.",
                    "original_chosen_reaction": "Pressing Whitehall's brass seal cleanly into crimson wax beside Judge Halstead's federal stamp, ticking off every statutory invariant (396 public acres, $700K endowments, zero private Virginia money touching Kent, Vault One untouched in Virginia), and closing his leather portfolio with understated Oxford grace.",
                    "new_light_reframe": "Delivers prestige-HBO institutional weight to the Season 4 climax.",
                    "voice_fingerprint_check": "Impeccable Whitehall formality ('certified passed with distinction', 'parliamentary tribunal stands fulfilled').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled peace across 184 unbroken zero-compulsion turns as every Season 4 storm resolves in clean daylight.",
                    "whole_life_pressure": "Watching Clara, Henrik, Vivienne, and Beatrice stand wholly sovereign in open court.",
                    "sensory_perceptions": {
                        "sight": "Crimson Whitehall wax setting glossy beside Senior Judge Halstead's raised federal court seal under County Asset Tag 409's quiet glow.",
                        "hearing": "The final heavy crack of Judge Halstead's wooden gavel echoing through sunlit oak rafters.",
                        "touch_and_kinesthetics": "Hands open and warm beside Henrik's steady wool sleeve.",
                        "smell": "Warm sealing wax, cedar, and winter air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Beat One's wet limestone steps in October rain thinking clever isolation was the only way to survive."],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded poise",
                        "hidden_underlying_emotion": "Profound stillness watching real stewardship outlast every shortcut",
                    },
                    "needs": ["Step outside into crisp February sunlight beside Clara and Henrik"],
                    "intentions": "Stand witness silently as the final gavel closes Season Four's tribunal.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean poise settling deep as six generations of Kent botanical heritage lock cleanly into equal transatlantic parity.",
                    "whole_life_pressure": "Booking April 1 scaffolding back in Kent the second UK National Heritage wires her matching grant.",
                    "sensory_perceptions": {
                        "sight": "Her bold Kent signature drying beside Vivienne Hargrave's silver-ink flourish and Clara's neat archivist script.",
                        "hearing": "Julian Brooks confirming Kew Gardens logged the live ratification mirror cleanly.",
                        "touch_and_kinesthetics": "Heavy glass inkwell cool beside her gloved knuckles.",
                        "smell": "Warm crimson wax and old rag paper.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Reading Dr. Edmund Ashworth's 1864 shipping note in Kent rain before boarding her flight to Dulles."],
                    "emotions": {
                        "surface_emotion": "Crisp scholarly composure",
                        "hidden_underlying_emotion": "Quiet luminous pride bringing Edmund Ashworth's 1864 rootstock full circle",
                    },
                    "needs": ["Collect her ribboned copy of the 2027 Decree and transmit it straight to UK National Heritage"],
                    "intentions": "Sign Chamber Two, withdraw Clause Nine permanently, and nod once to Vivienne and Clara.",
                    "internal_monologue": "Chamber Two signed, Clause Nine withdrawn forever, ten honest years for Medway Glazing, and four hundred twenty thousand pounds clearing strictly on clean science. Edmund Ashworth would approve.",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Deep Oxford satisfaction closing one of the finest treaty adjudications of his Whitehall career.",
                    "whole_life_pressure": "Sending Westminster's Permanent Secretary the signed ratification return before 7:00 PM GMT.",
                    "sensory_perceptions": {
                        "sight": "All eight seals glowing sharp along the bottom border of the 2027 vellum decree.",
                        "hearing": "Clerk Walter Hollis stamping Vault One's permanent county accession index.",
                        "touch_and_kinesthetics": "Heavy brass Crown-Admiralty seal warm from crimson wax.",
                        "smell": "Beeswax, rosin, and polished mahogany.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Unsealing the 1864 Kew Botanical Codicil under two storm lanterns beside Halvorsen Manor's springhouse two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Understated Whitehall warmth",
                        "hidden_underlying_emotion": "Genuine admiration for every stubborn American and English steward in this room",
                    },
                    "needs": ["Enter the closing diplomatic certification across all three Crown and Parliamentary triggers"],
                    "intentions": "Seal the decree beside Judge Halstead and close the 45-day audit spotless.",
                    "internal_monologue": "Two hours thirty minutes ahead of four o'clock. Not one coastal walkout, not one dirty penny touching Kent, Vault One bolted safe in Virginia, and zero forced minds. Westminster will read every page.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant, unhurried unshielded stillness witnessing 184 turns of clean faith pay off.",
                    "whole_life_pressure": "Walking Vault One's newly ratified 2027 Decree safely back across the square beside Walter Hollis and Sheriff Harlan.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady eyes meeting hers across the sunlit gallery rail.",
                        "hearing": "Judge Halstead's gavel closing the docket cleanly.",
                        "touch_and_kinesthetics": "Warm parchment ribbon crisp between her fingers.",
                        "smell": "Sealing wax and cold winter sun.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": ["Locking the permanently ratified December seventh Sanctuary Accord into Vault One beside Henrik and Vivienne."],
                    "emotions": {
                        "surface_emotion": "Quiet luminous poise",
                        "hidden_underlying_emotion": "Deep gratitude that every ally walked out of this courtroom wholly their own",
                    },
                    "needs": ["Escort Vault One safely back to Founders' Archive after greeting the coastal houses on the steps"],
                    "intentions": "Accept the certified county copy from Clerk Hollis and smile quietly across the aisle at Damian.",
                    "internal_monologue": "All six Season Four storms closed cleanly before two o'clock, Vault One never left Virginia snow, and nobody had to surrender their dignity to win. Let us step outside into the sun.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - EARLY AFTERNOON\n\n"
                "CLERK WALTER HOLLIS verifies Vault One's untouched 1864 Sanctuary Charter and mahogany Fourth Seal box beside County Asset Tag 409, USPTO Accession 2027-US-KEW-102, and 1864 Kew Sheet K-1864-VIII. BEATRICE ASHWORTH dips her steel nib cleanly beside VIVIENNE HARGRAVE and unshielded CLARA before SENIOR JUDGE HALSTEAD, DR. ALISTAIR FINCH, PHILIPPA GRANT, MARGARET FENWICK, HENRIK, and Damian.\n\n"
                "BEATRICE ASHWORTH\n"
                "Ashworth Herbarium of Kent hereby accepts equal Eighth Permanent Transatlantic Seat in Chamber Two over our shared Botanical and Archival Commons, paying equal dues strictly on our own ledger. Clause Nine of the eighteen sixty-four Kew Botanical Codicil is permanently withdrawn and extinguished forever. Do keep Kent's humidity telemetry synced to Virginia, Julian. "
                + sc("N", "rule_or_effect", "trg_1864_kew_eighth_house_reversion_claim", 100, {"activation_status": "expired", "intensity_level": "withdrawn_permanently_upon_chamber_two_eighth_seat_ratification"}, "Dr. Beatrice Ashworth signs Chamber Two as equal Eighth Permanent Transatlantic Seat and permanently withdraws 1864 Kew Clause Nine reversion", trigger_id="trg_1864_kew_eighth_house_reversion_claim")
                + "\n\n"
                "JULIAN BROOKS\n"
                "Live Kew Gardens and USDA Beltsville mirrors both certified green, Beatrice; eight houses synced across an ocean, and every spectral standard from Vault Two and Alderbrook matches line for line.\n\n"
                "PHILIPPA GRANT\n"
                "Crown hydrological log entered verbatim alongside County Asset Tag four-oh-nine, Dr. Finch: all three hundred ninety-six permanent public acres stand verified open and unencumbered on Virginia land rolls.\n\n"
                "DR. ALISTAIR FINCH presses Whitehall's heavy brass seal into warm crimson wax straight beside SENIOR JUDGE HALSTEAD's raised federal court stamp.\n\n"
                "ALISTAIR FINCH\n"
                "One-thirty PM, two hours thirty minutes ahead of Westminster's four-o'clock cutoff. Every parliamentary mandate stands fulfilled spotless: seven American houses plus Ashworth Herbarium ratified unanimously with zero coastal walkouts, USPTO Accession Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two permanent worldwide, zero private American funds touching Kent's four-hundred-twenty-thousand-pound roof match, three hundred ninety-six permanent public acres and seven hundred thousand public dollars intact, and Vault One preserved untouched inside Virginia. The twenty-one-day Springhouse Compliance Bench, Westminster's Tribunal Protocol, and London's forty-five-day Crown-Admiralty Archive Audit are all CERTIFIED PASSED WITH DISTINCTION AND CLOSED FOREVER! "
                + sc("N", "rule_or_effect", "trg_crown_springhouse_treaty_compliance_bench", 100, {"activation_status": "expired", "intensity_level": "certified_passed_with_distinction_feb_2"}, "Dr. Alistair Finch certifies the 21-day Crown-Admiralty Springhouse Compliance Bench passed with distinction", trigger_id="trg_crown_springhouse_treaty_compliance_bench")
                + " "
                + sc("N", "rule_or_effect", "trg_whitehall_feb2_unanimous_ratification_seal", 100, {"activation_status": "expired", "intensity_level": "fulfilled_unanimous_7_plus_1_2h30m_ahead_of_4pm_cutoff"}, "Westminster Feb 2 Unanimous Transatlantic Ratification Tribunal satisfied cleanly 2h 30m ahead of 4:00 PM guillotine", trigger_id="trg_whitehall_feb2_unanimous_ratification_seal")
                + " "
                + sc("N", "rule_or_effect", "trg_london_privy_admiralty_archivist", 100, {"activation_status": "expired", "intensity_level": "45_day_crown_archive_audit_closed_spotless_vault_one_untouched"}, "45-day London Crown-Admiralty Transatlantic Archive Audit formally closed spotless with Vault One untouched in Virginia", trigger_id="trg_london_privy_admiralty_archivist")
                + " "
                + sc("W", "object", "obj_2027_transatlantic_ratification_decree", 100, {"ownership_possession": "npc_clara", "spatial_location": "courthouse_hearing_room", "physical_condition": "wax_sealed_dual_chamber_decree_signed_by_all_8_houses"}, "Senior Judge Halstead and Dr. Alistair Finch jointly wax-seal the 2027 Transatlantic Dual-Chamber Ratification Decree")
                + "\n\n"
                "SENIOR JUDGE HALSTEAD strikes his wooden gavel once, crisp and absolute.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "So ordered and recorded onto Virginia federal and county rolls! Clerk Hollis, return Vault One and our sealed decree safely across the square under Sheriff Harlan's escort. This tribunal stands permanently adjourned!\n\n"
                "HENRIK leans one quiet inch toward Damian in row one, dry warmth lighting his cadence.\n\n"
                "HENRIK\n"
                "One hundred eighty-four straight turns without forcing one living mind, brother, and not one Season Four storm left standing. Let us go meet the winter sun."
            )
        },
        "player_handoff": {
            "active_dilemma": "ALL SIX Season 4 triggers have expired cleanly on-screen two and a half hours ahead of Westminster's 4:00 PM guillotine, leaving Vault One untouched in Virginia and all eight transatlantic houses bound by free will.",
            "prompt": "Step out onto Bramwell Courthouse's sunlit snowy steps at 3:15 PM beside unshielded Clara, Henrik, Beatrice Ashworth, Vivienne Hargrave, and the departing coastal custodians as Isabel Morales arrives with her five-paper Afternoon Special Edition.",
        },
    }

    return [
        (move_245, beat_245),
        (move_246, beat_246),
        (move_247, beat_247),
        (move_248, beat_248),
    ]


def _build_chunk_18_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 249-252 (Steps Without Strings, Two Botanists and a Quiet Radiator, Snow Beyond the Brass Latch, Morning Cedar and the Springhouse Stone)."""

    # =========================================================================
    # BEAT 249: Steps Without Strings (Tuesday, Feb 2, 2027 | 3:15 PM)
    # =========================================================================
    move_249 = (
        "One hour and forty-five minutes later at three-fifteen crisp Tuesday afternoon on "
        "Bramwell Courthouse's sunlit granite steps, forty-five minutes ahead of Westminster's "
        "now-dead four-o'clock guillotine, I stand quietly beside Henrik and unshielded Clara "
        "with both hands open and zero compulsion across one hundred and eighty-five consecutive "
        "beats. Watching Graham Pinckney pause beside his waiting car to offer Beatrice Ashworth "
        "one crisp, wholly earned handshake alongside Lydia Brennan, Owen Gallagher, Margaret "
        "Fenwick, and Eleanor Marsh, I turn evenly as Isabel Morales climbs the brick walk "
        "holding fresh stacks of her five-paper Afternoon Special Edition."
    )
    beat_249: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 249,
            "scene_title": "Steps Without Strings",
            "location_id": "loc_courthouse_steps",
            "in_world_timestamp": "2027-02-02T15:15:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 3:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from 2027-02-02T13:30:00Z to 2027-02-02T15:15:00Z (45 minutes before the retired 4:00 PM cutoff).",
            "why_cut_here": "Pays off Graham Pinckney's refused Beat 235 handshake with stiff earned respect, preserves Margaret Fenwick and Eleanor Marsh's tart equal banter, and locks Isabel Morales's unbought five-paper scrutiny toward London's upcoming Serious Fraud liquidation.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Departing coastal trustees want clean local boundaries respected going home; Isabel Morales wants every house on notice that her five-paper bureau is following Thames & Solent straight into London.",
                    "what_if_they_fail": "Complacency after victory risks blinding the newly expanded eight-house council to London's liquidation fallout.",
                    "why_now": "Tuesday 3:15 PM on Courthouse steps as coastal delegations depart and Isabel's Afternoon Extra hits Main Street.",
                },
                "value_charge_flip": "post_verdict_tension: high_suspense -> tart_earned_respect",
                "active_opposition_and_clock": "All 6 Season 4 clocks retired cleanly; Isabel's fiercely independent press scrutiny and Thames & Solent's London liquidation loom quietly ahead.",
                "someone_behaves_badly": "Eleanor Marsh still needles Margaret Fenwick dryly over Annapolis audit dues, and Isabel cuts off Margaret's polite praise cold to remind all eight houses she audits Chamber Two's ledgers next.",
            },
            "core_problem": "IS: Season 4's courtroom war is won, yet proud institutions never turn into sentimental clubs overnight. SHOULD: Let every ally leave Courthouse Square on their own dignified terms with zero fake harmony and Isabel's five-paper spotlight wide awake.",
            "pressure_and_dilemma": "Even in victory, Isabel makes clear she owes Halvorsen Manor zero favors and intends to follow Thames & Solent's Mayfair receivership straight across the Atlantic.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE),
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Charleston kept 100% local autonomy under Chamber One and Section 4.3, and Beatrice Ashworth proved her spine by refusing £1.2M of dirty money",
                        "Extending one brief, crisp handshake on Courthouse steps closes Article Eleven with Lowcountry honor intact",
                    ],
                    "falsely_believes": [
                        "That his Charleston Battery Board can settle quietly into ordinary harbor governance through spring",
                    ],
                    "hides": [
                        "Dry quiet satisfaction knowing he walked into Bramwell suspicious and walked out holding cleaner harbor steel than he arrived with",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Afternoon Special Edition just hit five Atlantic states naming Giles Harbison's frozen Mayfair assignment and unanimous 7+1 ratification",
                        "Her London stringer is already booked into High Court insolvency intake tomorrow morning to cover UK Serious Fraud liquidation of Thames & Solent",
                    ],
                    "falsely_believes": [
                        "That Thames & Solent's liquidation is strictly a modern white-collar receivership story",
                    ],
                    "hides": [
                        "Electric investigative appetite knowing Mayfair vaults rarely open cleanly",
                    ],
                    "must_not_know": [
                        "Supernatural vampire biology or hereditary vervain lore",
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Rotating equal governance passed its first real transatlantic crucible 7-0 plus Kent without central coercion",
                        "Isabel Morales's five-paper bureau will keep auditing every penny of Chamber Two's public accounting",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Genuine fondness for sparring with Eleanor Marsh now that Baltimore sits on equal footing",
                    ],
                    "must_not_know": [
                        "That Clerk Walter Hollis is bringing his retirement notice into Vault One tomorrow afternoon",
                    ],
                },
            },
            "cause_and_effect": "Beat 248 sealed the 2027 Transatlantic Decree and retired all six Season 4 triggers -> Because of that, departing coastal leaders trade unsentimental farewells on Courthouse steps -> Pinckney finally shakes Beatrice's hand on earned ink, while Isabel puts all eight houses on notice that her bureau follows Thames & Solent into London liquidation next.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Embracing Beatrice and inviting Halvorsen Manor to dinner in Charleston.",
                    "original_chosen_reaction": "Extending one crisp, stiff Lowcountry handshake to Beatrice Ashworth while telling her to mend her Victorian rafters cleanly by April and keep off Charleston's wharf rolls, plus one silent nod toward Damian's empty hands.",
                    "new_light_reframe": "Pays off Beat 235's refused springhouse handshake with pure HBO restraint.",
                    "voice_fingerprint_check": "Tart Lowcountry brevity ('save handshakes for ink', 'stay off Charleston's dock ledgers').",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Thanking Clara and Damian warmly for a great win.",
                    "original_chosen_reaction": "Slapping her Afternoon Special Edition cleanly onto the granite rail, announcing her London bureau correspondent starts covering Thames & Solent's High Court liquidation tomorrow, and reminding Damian she audits Chamber Two penny by penny.",
                    "new_light_reframe": "Preserves Isabel's fiercely unbought voice across all four seasons while naturally seeding Season 5's London liquidation wire.",
                    "voice_fingerprint_check": "Unforgiving bureau-chief cadence ('five mastheads', 'High Court insolvency roll', 'zero favors').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded 185-beat calm soaking in crisp February sun and tart, real human farewells.",
                    "whole_life_pressure": "Escorting Vault One and the sealed 2027 Decree across to Founders' Archive by 5:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun flashing off Graham Pinckney's silver cane as he shakes Beatrice Ashworth's gloved hand once.",
                        "hearing": "Fresh newsprint snapping crisply in Isabel Morales's fingers.",
                        "touch_and_kinesthetics": "Warm sunlight cutting mountain frost across his wool coat.",
                        "smell": "Cold granite, pine snow, and fresh printer's ink.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Standing on these exact courthouse steps in November dusk when Isabel laid down her permanent independent boundary."],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried ease",
                        "hidden_underlying_emotion": "Genuine amusement watching Pinckney deliver a stiff handshake that means ten times more than flattery",
                    },
                    "needs": ["Walk back to Founders' Archive beside Clara and Henrik to close the afternoon cleanly"],
                    "intentions": "Accept Pinckney's silent nod cleanly and let Isabel claim her front-page ground.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Old-school Charleston honor paying a debt of respect strictly on signed ink.",
                    "whole_life_pressure": "Making his late afternoon flight south from Charlottesville back to Charleston.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth meeting his handshake with crisp English steadiness.",
                        "hearing": "Owen Gallagher confirming St. Michaels's Maryland bond audit is clean.",
                        "touch_and_kinesthetics": "Brief firm leather-gloved clasp before lifting his cane.",
                        "smell": "Cold granite and winter air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Refusing Beatrice's premature handshake beside the snowy springhouse stone three days ago."],
                    "emotions": {
                        "surface_emotion": "Stiff Lowcountry courtesy",
                        "hidden_underlying_emotion": "Honest satisfaction carrying Section 4.3 home to his Battery Board",
                    },
                    "needs": ["Depart cleanly with Lydia Brennan and Owen Gallagher before evening highway frost"],
                    "intentions": "Shake Beatrice's hand once as promised on signed ink, nod silently to Damian, and head to the car.",
                    "internal_monologue": "Said I save handshakes for ink, and the ink is spotless. Fix that Victorian glass roof cleanly by April, Dr. Ashworth.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless five-paper investigative focus already turning toward tomorrow's London receivership.",
                    "whole_life_pressure": "Filing her evening Atlantic syndicate column while coordinating her London stringer on Thames & Solent.",
                    "sensory_perceptions": {
                        "sight": "Fresh Afternoon Special Edition headlines stacked crisp under her arm.",
                        "hearing": "Margaret Fenwick offering a warm diplomatic compliment she waves off instantly.",
                        "touch_and_kinesthetics": "Cool ink smudging slightly onto her thumb.",
                        "smell": "Fresh newsprint and winter wind.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Telling Damian on these very steps in November that she keeps a live notebook on Halvorsen Manor's gate forever."],
                    "emotions": {
                        "surface_emotion": "Fierce unbought sharpness",
                        "hidden_underlying_emotion": "Quiet pride seeing independent five-paper reporting beat two syndicates clean",
                    },
                    "needs": ["Keep every council member clear that press scrutiny never retires after a victory"],
                    "intentions": "Deliver one copy to Clara, announce her London liquidation desk opens tomorrow morning, and head back to the pressroom.",
                    "internal_monologue": "Thames and Solent enters UK Serious Fraud liquidation tomorrow morning in Mayfair, and my London stringer already pulled docket numbers. Never let a victory make a newsroom sleepy.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded warmth watching real people part with honest dignity.",
                    "whole_life_pressure": "Locking the 2027 Decree into Vault One by 5:30 PM before Martin Galloway and Vivienne head home.",
                    "sensory_perceptions": {
                        "sight": "Isabel pressing one crisp Afternoon Extra directly into her gloved palm.",
                        "hearing": "Eleanor Marsh dryly teasing Margaret Fenwick about Annapolis budget lines.",
                        "touch_and_kinesthetics": "Warm afternoon light across her coat collar.",
                        "smell": "Newsprint and cold stone.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Standing beside Damian on these same steps three months ago holding her first ribboned stewardship decree."],
                    "emotions": {
                        "surface_emotion": "Quiet, bright poise",
                        "hidden_underlying_emotion": "Warm gratitude watching every ally remain fiercely themselves",
                    },
                    "needs": ["Escort the sealed 2027 Decree back to Founders' Archive beside Walter Hollis, Vivienne, and Beatrice"],
                    "intentions": "Thank Lydia and Owen warmly, accept Isabel's unbought copy cleanly, and walk back toward the Archive.",
                    "internal_monologue": "Graham shook Beatrice's hand on signed ink, Eleanor and Margaret are already bickering over dues like equals, and Isabel is chasing London's vaults at dawn. Nothing hollow in sight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BRAMWELL COURTHOUSE FRONT STEPS - AFTERNOON\n\n"
                "Bright winter sun clears the salted granite steps forty-five minutes before the retired four-o'clock cutoff. GRAHAM PINCKNEY halts beside LYDIA BRENNAN and OWEN GALLAGHER opposite BEATRICE ASHWORTH, MARGARET FENWICK, ELEANOR MARSH, unshielded CLARA, HENRIK, and Damian, extending one crisp gloved hand straight to Beatrice.\n\n"
                "GRAHAM PINCKNEY\n"
                "Told you Saturday I save handshakes for signed ink, Dr. Ashworth. Fix that eighteen-forties Kent roof cleanly by April, pay your glaziers on schedule, and keep your botanical committee well clear of Charleston's wharf rolls. One nod only, Mr. Halvorsen: four straight months without a forced mind earns South Carolina's word. Good afternoon.\n\n"
                "BEATRICE ASHWORTH clasps his hand once, crisp and dry-eyed.\n\n"
                "BEATRICE ASHWORTH\n"
                "Honored cleanly, Mr. Pinckney. Safe journey south to Savannah as well, Miss Brennan; Section Four-Point-Three stays brass on our wall.\n\n"
                "OWEN GALLAGHER\n"
                "St. Michaels's seawall trust clears its final Maryland bond transfer Friday morning, Clara. Thank you for never letting one panic in Nassau define my town forever.\n\n"
                "Pinckney, Brennan, and Gallagher descend smoothly toward their waiting sedans. ELEANOR MARSH glances dryly sideways at MARGARET FENWICK.\n\n"
                "ELEANOR MARSH\n"
                "Seven to zero plus Kent, Margaret. Do try not to let Annapolis overspend its rotating audit stationery before July, or Baltimore will ask pointed questions at quorum.\n\n"
                "MARGARET FENWICK\n"
                "Save the budget sermons for your train back north, Eleanor; equal governance suits your posture far better than permanent chairmanship ever did.\n\n"
                "Brisk boots climb the granite walk. ISABEL sets a fresh bundle of her five-paper Afternoon Special Edition onto the balustrade, pressing one crisp copy into Clara's hand without smiling toward Damian.\n\n"
                "ISABEL\n"
                "Read it clean across five states: 'Transatlantic Commons Ratified Unanimously; Thames and Solent Escrow Frozen.' Before Senator Fenwick hands out compliments, save your breath. My five-paper bureau audits Chamber Two's public accounting penny by penny starting next week, AND my London correspondent hits High Court insolvency intake at dawn covering UK Serious Fraud liquidation of Thames and Solent's Mayfair vaults. Zero favors owed, Damian; daylight never clocks out. "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"emotional": "fierce_unbought_triumph -> relentless_transatlantic_press_watch"}, "Isabel publishes her five-paper Afternoon Special Edition and assigns her London bureau desk to cover Thames & Solent's High Court liquidation")
                + "\n\n"
                "CLARA\n"
                "We would not trust your masthead if it ever did, Isabel. Come on, Beatrice, Henrik; Walter Hollis and Martin Galloway are waiting inside the Archive to lock Vault One home before dusk."
            )
        },
        "player_handoff": {
            "active_dilemma": "Coastal delegations departed on honest terms and Isabel's five-paper bureau turned its spotlight straight onto Thames & Solent's upcoming London liquidation; now Vault One, Martin Galloway, Vivienne Hargrave, and Beatrice Ashworth gather at dusk inside Founders' Archive.",
            "prompt": "Step into Founders' Archive Reading Room at 5:30 PM dusk beside unshielded Clara and Henrik as Clerk Walter Hollis double-bolts Vault One, Martin Galloway closes his Season 4 file, and Vivienne and Beatrice exchange an equal farewell.",
        },
    }

    # =========================================================================
    # BEAT 250: Two Botanists and a Quiet Radiator (Tuesday, Feb 2, 2027 | 5:30 PM)
    # =========================================================================
    move_250 = (
        "Two hours and fifteen minutes later at five-thirty violet Tuesday dusk inside Founders' "
        "Archive Reading Room, I stand quietly beside Henrik with empty hands and zero compulsion "
        "across one hundred and eighty-six consecutive beats while Clerk Walter Hollis and Sheriff "
        "Cole Harlan double-bolt Vault One over our untouched eighteen sixty-four Sanctuary Charter, "
        "mahogany Fourth Seal box, and wax-sealed Twenty-Twenty-Seven Dual-Chamber Decree, then "
        "slide County Asset Tag four-oh-nine oiled clean back into its cedar bay. Listening calmly "
        "as Investigator Martin Galloway closes his Season Four exhibit log beside Dr. Vivienne "
        "Hargrave and Dr. Beatrice Ashworth, I watch both stubborn botanists claim their own roads "
        "east and home without owing Halvorsen Manor a single dollar."
    )
    beat_250: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 250,
            "scene_title": "Two Botanists and a Quiet Radiator",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-02-02T17:30:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from 2027-02-02T15:15:00Z to 2027-02-02T17:30:00Z (Dusk lockup of Vault One and Vault Two).",
            "why_cut_here": "Locks every Season 1-4 permanent cost cleanly into the canon ledger (Vault One/Two, Asset Tag 409, Galloway's Blue Ridge exile and Celeste Bain's Nassau probation check, Vivienne's fifth self-funded stone course, Beatrice's live winter cuttings and April 1 Kent roof invitation).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne and Beatrice want to seal their scientific partnership cleanly as unbought equals before heading to Goochland and Kent; Galloway wants his final federal exhibit receipt signed so he can go home to his quiet radiator.",
                    "what_if_they_fail": "Loose archival custody or unrecorded receipts invite future challenges.",
                    "why_now": "5:30 PM dusk as Vivienne drives back east to Goochland and Beatrice prepares for tomorrow's Dulles-to-Heathrow flight.",
                },
                "value_charge_flip": "winter_strain: acute -> settled_equal_craft",
                "active_opposition_and_clock": "All Season 4 clocks retired; permanent real costs (Vivienne's 5-year budget, Beatrice's 10-year Medway Glazing principal & April 1 Kent roof build, Galloway's rural exile, Celeste Bain's 12-month probation) stand openly honored.",
                "someone_behaves_badly": "Clerk Walter Hollis hovers briefly over his locked steel door with an uncharacteristic quiet hesitation, tucking a folded county envelope back inside his coat pocket before Clara can ask what it is (foreshadowing Beat 254!).",
            },
            "core_problem": "IS: Four relentless months of syndicates just closed, yet every ally still carries real work, real mortgages, and mortal time forward into spring. SHOULD: Honor every person's sovereign craft without erasing a single earned cost.",
            "pressure_and_dilemma": "None of these people were rescued by wealth or magic; each walks away owning their own stones, budgets, and careers.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "AUSA Kenneth Delgado set federal felony trial dates for Dr. Marcus Aldridge and Simon Pritchard (with Pritchard's morning proffer implicating Giles Harbison in London)",
                        "Bahamian judicial liaison confirmed Counselor Celeste Bain cleared month one of her twelve-month Bahamian Bar supervisory probation clean in Nassau",
                        "He remains permanently exiled to his rural Blue Ridge office where his $14 brass bleed valve keeps his cast-iron radiator quiet",
                    ],
                    "falsely_believes": [
                        "That Bramwell Crossing can enjoy a quiet February without another international crisis knocking before spring",
                    ],
                    "hides": [
                        "Rare, unsentimental warmth realizing this small mountain county has the cleanest record books in Virginia",
                    ],
                    "must_not_know": [
                        "That Thames & Solent's London liquidation vault holds an unindexed 1864 Master Ledger",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Alderbrook Hall's four self-funded lime-and-stone courses sit free of USDA plastic, and her masonry crew lays course five Friday strictly on her five-year restructured budget with zero Halvorsen debt",
                        "USPTO Accession 2027-US-KEW-102 renders Verbena sanguinea hyemalis unpatentable worldwide forever",
                    ],
                    "falsely_believes": [
                        "That her spring belongs strictly to Goochland mortar and cold-frames before visiting Kent on April 1",
                    ],
                    "hides": [
                        "Deep quiet joy having found a genuine scientific peer in Beatrice Ashworth",
                    ],
                    "must_not_know": [
                        "That Giles Harbison's Mayfair creditors will contest Kent's £180,000 suspense escrow ahead of April 1",
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "Vault One holds the untouched 1864 Sanctuary Charter, mahogany Fourth Seal box, and wax-sealed 2027 Dual-Chamber Decree; Vault Two holds Clara's retired brass locket, Deed Book C, Thomas Hargrave's letter, and Vivienne's dormant seed vial",
                        "His thirty-year county pension hits mandatory filing next winter, and his stamped county retirement notice sits folded inside his coat pocket waiting until tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "That holding his retirement notice until tomorrow lets Clara enjoy one uninterrupted evening of victory first",
                    ],
                    "hides": [
                        "Quiet small-town wistfulness knowing he will not be behind the clerk's brass grille forever to guard Vault One alongside Clara",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
            },
            "cause_and_effect": "Beat 249 closed Courthouse Square farewells cleanly -> Because of that, Vault One, Vault Two, and County Asset Tag 409 lock home inside Founders' Archive at dusk -> Galloway confirms Aldridge/Pritchard trial dates and Celeste Bain's clean probation month, while Vivienne and Beatrice part as equals toward Goochland's fifth stone course and Kent's April 1 roof.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Giving a warm emotional toast to the Halvorsens.",
                    "original_chosen_reaction": "Telling Beatrice to pack those three damp sphagnum cuttings carefully through Heathrow customs, confirming course five goes up Friday on her own budget with zero Halvorsen mortar, and accepting Beatrice's April 1 Kent invitation strictly if the glass holds English rain.",
                    "new_light_reframe": "Echoes Beat 123's snow-roof invitation to Halvorsen Manor, now carried across the Atlantic.",
                    "voice_fingerprint_check": "Crisp Tidewater botanist grit ('course five Friday', 'sphagnum moss', 'holds April rain').",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Blurting out his retirement news right in the middle of the celebration.",
                    "original_chosen_reaction": "Checking Vault One's brass dial twice, sliding his folded county envelope quietly back inside his wool breast pocket so Clara gets one peaceful night, and asking calmly for twenty minutes tomorrow afternoon.",
                    "new_light_reframe": "Plants an organic, deeply human Beat 254 trigger without breaking the dusk mood.",
                    "voice_fingerprint_check": "Gentle old-school Virginia clerk rhythm ('oiled clean into cedar bay', 'twenty quiet minutes tomorrow afternoon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored 186-beat stillness noticing the subtle way Clerk Walter Hollis tucks a folded envelope back into his coat.",
                    "whole_life_pressure": "Looking forward to one quiet firelit evening at home with Clara after four months of storms.",
                    "sensory_perceptions": {
                        "sight": "County Asset Tag 409 gleaming oiled clean inside its cedar bay beside Vault One's double-bolted steel door.",
                        "hearing": "Walter Hollis's brass key clicking twice home.",
                        "touch_and_kinesthetics": "Warm quiet beside Clara's shoulder, hands loose and easy.",
                        "smell": "Old rag paper, damp sphagnum moss from Beatrice's specimen box, and cedar.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing in this same room in November when Vivienne first warned Clara about the Hargrave foundry locket."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded warmth",
                        "hidden_underlying_emotion": "Quiet alertness at Walter Hollis's uncharacteristic pause over the folded county envelope",
                    },
                    "needs": ["Walk Clara and Henrik home into the February snow for one genuine evening of quiet"],
                    "intentions": "Bid Vivienne, Galloway, Harlan, and Hollis a warm, unforced goodnight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental mountain-circuit pride closing a clean four-month case file.",
                    "whole_life_pressure": "Writing his final DOJ witness summary tonight beside his quiet radiator.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Cole Harlan signing the final custody receipt beneath Clara's brass lamp.",
                        "hearing": "Wind brushing softly across the archive's leaded dusk panes.",
                        "touch_and_kinesthetics": "Heavy state briefcase buckled light for once.",
                        "smell": "Old cedar and coffee.",
                        "taste": "Warm vervain tea.",
                    },
                    "triggered_memories": ["Receiving his punitive rural Blue Ridge exile slip in this very room three months ago."],
                    "emotions": {
                        "surface_emotion": "Gruff quiet contentment",
                        "hidden_underlying_emotion": "Genuine respect for this stubborn mountain town",
                    },
                    "needs": ["Hand off his final custody carbon and drive home before black ice sets"],
                    "intentions": "Update Clara on Pritchard's/Aldridge's trial dates and Celeste Bain's clean Nassau probation report, then head out.",
                    "internal_monologue": "Aldridge and Pritchard indicted, Harbison frozen in London, Bain keeping her Nassau probation clean, and my fourteen-dollar radiator humming silent. Not a bad winter in exile.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, unbought Alderbrook pride glowing quietly now that federal plastic is gone forever.",
                    "whole_life_pressure": "Driving sixty miles east tonight so she greets her lime-stone crew at dawn.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's leather specimen box cradling three damp sphagnum Alderbrook cuttings.",
                        "hearing": "Henrik offering one quiet nod without daring to mention timber or checkbooks.",
                        "touch_and_kinesthetics": "Warm leather driving gloves tucked crisp under her arm.",
                        "smell": "Damp sphagnum moss and lime dust faint on her coat cuff.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Arriving at Halvorsen Manor's west portico on Thanksgiving night smelling of kerosene smoke."],
                    "emotions": {
                        "surface_emotion": "Dry Tidewater steadiness",
                        "hidden_underlying_emotion": "Deep quiet pride looking forward to April 1 in Kent and course five in Goochland",
                    },
                    "needs": ["Reach Alderbrook Hall before midnight freeze"],
                    "intentions": "Accept Beatrice's April 1 Kent roof invitation cleanly and say an equal goodnight to Clara, Henrik, and Damian.",
                    "internal_monologue": "Course five goes up Friday strictly on my own stone and budget, USPTO Accession One-Zero-Two protects winter vervain worldwide forever, and Kent waits in April. Time to drive home.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Linnean satisfaction tempered by practical Kent roof timetables.",
                    "whole_life_pressure": "Catching tomorrow afternoon's Dulles-to-Heathrow flight beside Dr. Finch and Philippa Grant.",
                    "sensory_perceptions": {
                        "sight": "Her ribboned copy of the 2027 Transatlantic Decree tucked neatly beside her 1864 Kew folio.",
                        "hearing": "Vivienne promising to inspect her Victorian roof joints in April.",
                        "touch_and_kinesthetics": "Silver specimen tin cool at her wrist.",
                        "smell": "Cedar wood and damp moss.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Standing suspiciously inside this exact room two weeks ago inspecting Clara's Vault Two humidity logs."],
                    "emotions": {
                        "surface_emotion": "Brisk Kent warmth",
                        "hidden_underlying_emotion": "Deep gratitude for finding genuine transatlantic equals",
                    },
                    "needs": ["Pack cleanly at the Blue Ridge Inn before tomorrow morning's farewell stop at Halvorsen Manor"],
                    "intentions": "Invite Vivienne, Clara, Henrik, and Damian east to Kent on April 1 to inspect her newly glazed 1840s roof.",
                    "internal_monologue": "Three live winter cuttings in sphagnum moss, UK National Heritage wiring four hundred twenty thousand pounds cleanly on merit, and ten honest years on Medway Glazing. Let us see them all under dry Kent glass on April first.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded calm mixed with sharp archival intuition catching Walter Hollis's quiet pocket gesture.",
                    "whole_life_pressure": "Balancing grateful rest tonight with curiosity about whatever Walter Hollis wants to show her tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis patting a folded white county envelope inside his wool coat before turning his key.",
                        "hearing": "Sheriff Cole Harlan confirming all 396 public acres are clear under dusk patrol.",
                        "touch_and_kinesthetics": "Brass Archive keyring warm in her gloved hand.",
                        "smell": "Cedar, ink, and winter dusk.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": ["Walter Hollis proudly protecting his thirty-year county pension behind the clerk's marble counter back in November."],
                    "emotions": {
                        "surface_emotion": "Warm, steady poise",
                        "hidden_underlying_emotion": "Fond curiosity over Walter's quiet pause and deep longing for one peaceful evening beside Damian",
                    },
                    "needs": ["Give Walter his promised twenty minutes tomorrow afternoon and head home for the night"],
                    "intentions": "Lock up cleanly beside Walter and Cole, wish Vivienne safe roads east, and walk home with Damian and Henrik.",
                    "internal_monologue": "Walter tucked a stamped county paper straight back into his breast pocket so he would not spoil tonight. Whatever it is, he earned twenty quiet minutes tomorrow afternoon. Right now, I am taking Damian home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - DUSK\n\n"
                "Violet dusk settles beyond arched glass. CLERK WALTER HOLLIS double-bolts Vault One over the untouched 1864 Charter, Fourth Seal box, and wax-sealed 2027 Decree beside SHERIFF COLE HARLAN and oiled County Asset Tag 409 before unshielded CLARA, HENRIK, Damian, INVESTIGATOR GALLOWAY, VIVIENNE HARGRAVE, and BEATRICE ASHWORTH.\n\n"
                "CLERK HOLLIS\n"
                "Vault One double-bolted, Vault Two holding your retired brass locket, Deed Book C, Thomas Hargrave's letter, and dormant winter seed vial, and Asset Tag four-oh-nine oiled clean back into cedar storage. Everything balanced to the penny, Clara.\n\n"
                "Walter pats a folded county envelope inside his coat pocket once, pausing half a beat.\n\n"
                "CLERK HOLLIS\n"
                "Nothing for tonight, Clara; enjoy one quiet evening first. Just save me twenty quiet minutes right here by Vault One tomorrow afternoon at four-twenty, with Henrik and Damian too if they spare the walk.\n\n"
                "INVESTIGATOR GALLOWAY snaps his state briefcase shut beside Harlan's patrol clipboard.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Final custody receipt signed clean, Sheriff. AUSA Delgado locked Richmond federal trial dates for Marcus Aldridge and Simon Pritchard, Nassau liaison confirmed Counselor Celeste Bain cleared month one of her twelve-month Bahamian Bar probation clean without a slip, and my fourteen-dollar Blue Ridge radiator is humming quiet. Good night, folks; keep your roads clean.\n\n"
                "SHERIFF COLE HARLAN\n"
                "All three hundred ninety-six public acres patrol-checked clear at dusk, Clara. Safe drive back to Goochland, Dr. Hargrave.\n\n"
                "Galloway and Harlan exit beside Clerk Hollis. VIVIENNE HARGRAVE pulls on warm driving gloves across from BEATRICE ASHWORTH's leather specimen box.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Keep those three sphagnum-wrapped cuttings upright through Heathrow customs, Beatrice. My masonry crew lays course five of Alderbrook's lime stone Friday strictly on my own five-year budget, zero Halvorsen mortar, and USPTO Accession One-Zero-Two keeps every syndicate off winter vervain forever.\n\n"
                "BEATRICE ASHWORTH\n"
                "And UK National Heritage wires my four-hundred-twenty-thousand-pound matching grant cleanly on Chamber Two merit while Ashworth Herbarium pays its honest ten-year Medway Glazing principal from Kent revenue. April first, Vivienne, Clara, Henrik, Damian: if my newly glazed eighteen-forties rafters hold English spring rain without leaking a drop, I expect all four of you in Kent for decent tea. "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 25, {"emotional": "crisp_scholarly_composure -> warm_equal_transatlantic_kinship"}, "Beatrice invites Vivienne, Clara, Henrik, and Damian to Kent on April 1 to inspect her newly glazed 1840s roof")
                + "\n\n"
                "CLARA\n"
                "Count on it, Beatrice. Safe roads east tonight, Vivienne, and we will see you on our springhouse trail before your afternoon flight tomorrow, Beatrice. Come on, Damian; let us go home."
            )
        },
        "player_handoff": {
            "active_dilemma": "Vault One stands double-bolted in Virginia snow, Vivienne and Beatrice parted as fiercely equal peers toward course five and April 1 in Kent, and Walter Hollis tucked an unspoken county envelope into his coat until tomorrow afternoon.",
            "prompt": "Step upstairs into Halvorsen Manor's firelit bedroom at 10:15 PM Tuesday night beside unshielded Clara for one quiet, unhurried evening after 187 unbroken zero-compulsion turns.",
        },
    }

    # =========================================================================
    # BEAT 251: Snow Beyond the Brass Latch (Tuesday, Feb 2, 2027 | 10:15 PM)
    # [CRISP HBO FADE-TO-BLACK -- 1 of 2 Adult Intimacy Beats for exact 50/50 balance!]
    # =========================================================================
    move_251 = (
        "Four hours and forty-five minutes later at ten-fifteen quiet Tuesday night upstairs in "
        "Halvorsen Manor's firelit bedroom after a fourteen-hour reckoning from dawn portico to "
        "Hearing Room One, I drape my dark wool jacket cleanly across the carved oak chair behind "
        "one hundred and eighty-seven consecutive zero-compulsion beats while fresh snow hushes "
        "all three hundred ninety-six permanent public acres below and Henrik sleeps easy "
        "downstairs after banking the library oak grate. Crossing slowly to unshielded Clara "
        "beside the frosted windowpane, I rest my warm palm lightly over hers on the dark wood "
        "sill and ask with dry amusement whether watching Graham Pinckney finally shake Beatrice "
        "Ashworth's hand on Courthouse steps felt better than every clever gamble we left behind."
    )
    beat_251: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 251,
            "scene_title": "Snow Beyond the Brass Latch",
            "location_id": "loc_halvorsen_manor_bedroom",
            "in_world_timestamp": "2027-02-02T22:15:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 -- 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from 2027-02-02T17:30:00Z to 2027-02-02T22:15:00Z (Night following Tuesday's Hearing Room One climax).",
            "why_cut_here": "Delivers the first of two Chunk 18 adult intimacy beats as a crisp HBO fade-to-black (balancing Beat 255's non-graphic soft-erotic prose 50/50), honoring 187 unbroken zero-compulsion turns and cutting cleanly to Wednesday morning's springhouse trail.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want one wholly unguarded, quiet night inside their own chosen home after breaking a fourth syndicate in daylight.",
                    "what_if_they_fail": "Letting tomorrow's lingering questions about London and Walter Hollis crowd out earned presence.",
                    "why_now": "10:15 PM Tuesday night right after all six Season 4 clocks retired cleanly.",
                },
                "value_charge_flip": "tribunal_exhaustion: high -> deeply_grounded_chosen_quiet",
                "active_opposition_and_clock": "Quiet respite between Tuesday's ratification and Wednesday morning's farewell walk with Finch and Grant.",
                "someone_behaves_badly": "None (deliberate intimate contrast breath).",
            },
            "core_problem": "IS: Four relentless months of syndicates tested whether unforced craft and chosen belonging could survive real institutional storms. SHOULD: Rest wholly inside that earned warmth tonight without rushing past it.",
            "pressure_and_dilemma": "Even in peace, both Clara and Damian noticed Isabel's London insolvency wire and Clerk Walter Hollis's folded county envelope waiting past sunrise.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "All six Season 4 triggers retired cleanly in Hearing Room One across 187 unbroken zero-compulsion turns",
                        "Clerk Walter Hollis tucked a folded county envelope into his coat pocket and asked for twenty quiet minutes beside Vault One tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "That tomorrow morning's farewell walk with Dr. Finch and Philippa Grant will simply be a pleasant goodbye in the snow",
                    ],
                    "hides": [
                        "Quiet awe watching how effortlessly Damian wears honest peace compared to the armored stranger on Beat One's wet steps",
                    ],
                    "must_not_know": [
                        "That Philippa Grant is about to notice a hidden Roman numeral renewal mark beneath the 1864 springhouse Broad Arrow tomorrow morning",
                    ],
                },
            },
            "cause_and_effect": "Beat 250 locked Vault One home and closed Season 4's courtroom files -> Because of that, Damian and unshielded Clara share crisp, deeply earned HBO fade-to-black stillness across 187 clean turns -> Cuts straight into Wednesday morning's snowy springhouse trail.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Giving a long sentimental monologue declaring all trouble over forever.",
                    "original_chosen_reaction": "Teasing Damian warmly about Pinckney's stiff Lowcountry handshake and Beatrice's April 1 Kent roof challenge, quietly noting Walter Hollis's folded pocket envelope for tomorrow afternoon, kissing him unhurriedly by the frosted pane, turning the brass latch, and clicking the bedside lamp dark.",
                    "new_light_reframe": "Keeps their love sharp, wry, adult, and unmistakably prestige-HBO.",
                    "voice_fingerprint_check": "Clara's unmistakable wry archivist warmth ('saved handshakes for signed ink', 'leave Walter's envelope until four-twenty').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored 187-beat quiet where chosen presence replaces a century of restless control.",
                    "whole_life_pressure": "Morning farewell walk with Dr. Finch, Philippa Grant, and Mayor Odom at 9:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Soft February snow drifting past dark panes above oak hearth coals.",
                        "hearing": "The clean metallic click of the brass bedroom latch and bedside lamp switch.",
                        "touch_and_kinesthetics": "Clara's warm fingers curling easily beneath his palm on the frosted oak sill.",
                        "smell": "Woodsmoke, cedar linen, and cold winter glass.",
                        "taste": "Warm lips and quiet air.",
                    },
                    "triggered_memories": ["Standing by this same bedroom hearth the night before November's federal storm, realizing neither of them was keeping score anymore."],
                    "emotions": {
                        "surface_emotion": "Wry, grounded fondness",
                        "hidden_underlying_emotion": "Deep, quiet stillness holding the exact home he never thought he would deserve",
                    },
                    "needs": ["Set aside every docket until sunrise and rest beside unshielded Clara"],
                    "intentions": "Meet Clara's kiss without haste and follow her into the quiet dark.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded trust resting comfortably across 187 unbroken clean turns.",
                    "whole_life_pressure": "Seeing Finch and Beatrice off toward Dulles tomorrow and meeting Walter Hollis at 4:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Amber coals softening the dark oak wainscoting beside Damian's calm face.",
                        "hearing": "Snow hushed against tall eaves above the quiet manor.",
                        "touch_and_kinesthetics": "Warm wool collar under her palm, then the steady heat of Damian's mouth.",
                        "smell": "Oak fire and faint winter air.",
                        "taste": "Warmth and clean quiet.",
                    },
                    "triggered_memories": ["Graham Pinckney finally extending his gloved hand to Beatrice on the sunlit Courthouse steps."],
                    "emotions": {
                        "surface_emotion": "Dry, radiant warmth",
                        "hidden_underlying_emotion": "Profound chosen peace beside the man who built an open home instead of a fortress",
                    },
                    "needs": ["Shut the world cleanly outside the brass latch until morning"],
                    "intentions": "Share wry reflection on Tuesday's victory, kiss Damian unhurriedly, and click the bedside lamp dark.",
                    "internal_monologue": "One hundred and eighty-seven turns without a single forced mind, Pinckney shaking Beatrice's hand in daylight, and quiet snow outside our own panes. Whatever Walter Hollis holds in his coat pocket waits until four-twenty tomorrow.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Soft February snow settles bright beyond frosted panes while oak coals warm the grate. Unshielded CLARA curls her warm fingers beneath Damian's palm on the wooden sill, dry amusement touching her smile.\n\n"
                "CLARA\n"
                "Better than every clever gamble you left behind by a thousand miles, Mr. Halvorsen. Did you see Graham Pinckney's posture on those steps? Offered Beatrice one crisp Charleston handshake, told her to keep off South Carolina's wharf rolls, and gave your empty hands a nod that would have frozen granite in December.\n\n"
                "She turns cleanly from the frosted glass, resting one warm hand lightly against Damian's dark wool collar.\n\n"
                "CLARA\n"
                "One hundred and eighty-seven consecutive turns without forcing a single living mind. Think about that courtroom today: Richmond prosecutors, Whitehall's Treasury Solicitor, seven American harbors, and two stubborn botanists who both refused every Halvorsen dollar so they could build their own roofs on honest stone. Watching real craft hold the floor without a single shortcut never stops astonishing me.\n\n"
                "Her smile eases half a degree into thoughtful warmth beneath amber hearthlight.\n\n"
                "CLARA\n"
                "Though do not think I missed Walter Hollis patting that folded county envelope inside his breast pocket before he locked Vault One, or Isabel booking her London correspondent straight into High Court insolvency at dawn. Even after four months of snowstorms, honest work never really stops knocking at the gate. Tomorrow morning we walk Dr. Finch and Philippa Grant down our springhouse trail, see Russell Dalton standing free on his own fenceline beside Mayor Odom, and hear whatever Walter held back so we could catch our breath tonight.\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, lingering kiss wholly free of haste or armor. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "deep_175_beat_sensual_devotion -> quiet_187_beat_chosen_stillness"}, "Damian shares crisp HBO fade-to-black stillness with unshielded Clara across 187 unbroken zero-compulsion turns")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "radiant_175_beat_chosen_belonging -> serene_187_beat_chosen_home"}, "Unshielded Clara turns the brass latch on Season 4's courtroom storms for crisp quiet beside Damian")
                + " Drawing back half an inch, she reaches past his dark linen cuff, turns the brass latch softly, and clicks the bedside lamp dark.\n\n"
                "CLARA\n"
                "Until sunrise, though, London, Charleston, and every county envelope stay outside this oak door. Leave tomorrow in the snow, Damian, and come to bed.\n\n"
                "Amber coals glow low across dark walnut floorboards as the room falls quiet.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After a quiet, deeply earned night behind the brass latch, Wednesday morning brings crisp February snow along the 84-acre public springhouse trail where Russell Dalton, Mayor Odom, Dr. Alistair Finch, and Philippa Grant gather before London's flight.",
            "prompt": "Walk out along Halvorsen Manor's snow-packed 84-acre Public River-Trail Heritage Easement at 9:15 AM Wednesday beside unshielded Clara and Henrik as Henrik sets two newly mortised white-oak rail posts and Russell Dalton meets Mayor Odom by the creek fence.",
        },
    }

    # =========================================================================
    # BEAT 252: Morning Cedar and the Springhouse Stone (Wednesday, Feb 3, 2027 | 9:15 AM)
    # =========================================================================
    move_252 = (
        "Eleven hours across the fade-to-black to nine-fifteen bright Wednesday morning along "
        "Halvorsen Manor's snow-packed eighty-four-acre north-orchard Public River-Trail "
        "Heritage Easement overlooking all three hundred twelve orange-staked municipal "
        "waterworks acres, I brace a freshly mortised white-oak trail post steady so Henrik "
        "does not strain his snow-stiff scarred left shoulder across one hundred and eighty-eight "
        "consecutive zero-compulsion beats. Stepping back cleanly beside unshielded Clara as "
        "sixty-two-year-old Russell Dalton strolls up his lower fenceline in rubber orchard boots "
        "beside Mayor Genevieve Odom right as Dr. Alistair Finch and Philippa Grant hike up for "
        "one final snow check before Dulles, I watch Grant freeze dead beside the carved eighteen "
        "sixty-four springhouse lintel."
    )
    beat_252: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 252,
            "scene_title": "Morning Cedar and the Springhouse Stone",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-02-03T09:15:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 -- 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours",
            "calendar_check": "Advances monotonically +11h across fade-to-black from 2027-02-02T22:15:00Z to 2027-02-03T09:15:00Z (Wednesday morning after Tuesday's ratification).",
            "why_cut_here": "Delivers Russell Dalton's dignified, uncoerced Season 4 payoff signing Mayor Odom's municipal creek-buffer contract on his own timetable (zero Halvorsen charity!) right before Philippa Grant spots the buried Roman numeral renewal inscription beneath the 1864 springhouse Broad Arrow.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Russell Dalton wants to sign Mayor Odom's creek-buffer stewardship strictly as an equal working neighbor; Philippa Grant wants to verify an unexpected carved numeral freshly revealed by thawing creek ice under the 1864 Broad Arrow.",
                    "what_if_they_fail": "Ignoring an 1864 English-side centennial renewal mark leaves Bramwell blind going into April 1.",
                    "why_now": "9:15 AM Wednesday morning: bright sun melted the lower ice shelf off the 1864 springhouse lintel hours before Finch and Grant fly back to London.",
                },
                "value_charge_flip": "peaceful_homecoming: serene -> quietly_provoked_by_1864_stone",
                "active_opposition_and_clock": "Freshly revealed 1864 Roman numeral stone inscription hinting straight at April 1, 2027 across the Atlantic.",
                "someone_behaves_badly": "Russell Dalton still teasingly checks Henrik's mortise plumb line and reminds Mayor Odom flatly that he signs municipal buffer contracts only because the town pays honest market rates, not charity.",
            },
            "core_problem": "IS: Bramwell's 396 public acres are finally at peace, with Russell Dalton standing free on his own land, when melting February sun uncovers a second 1864 carving beneath the Broad Arrow lintel. SHOULD: Follow honest daylight straight back to the library with Finch, Grant, Beatrice, and Isabel before London's flight leaves.",
            "pressure_and_dilemma": "Even after every Season 4 syndicate fell, 1864's original English-side architecture still carries one final spring reckoning.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE),
            "who_knows_what": {
                "npc_russell_dalton": {
                    "knows": [
                        "Martha-Anne's Roanoke oncology recovery is holding strong",
                        "Mayor Odom's Bramwell Watershed Board creek-buffer stewardship contract pays honest market wages out of public conservation funds with zero Halvorsen charity or private lien",
                        "His family orchard and 99-year water rights stay 100% his",
                    ],
                    "falsely_believes": [
                        "That the British surveyors kneeling by the springhouse stone are just admiring nineteenth-century stonework before catching their plane",
                    ],
                    "hides": [
                        "Quiet working-man satisfaction shaking Henrik's and Clara's hands as a neighbor who stood upright through the storm",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik or 1864 transatlantic charter secrets",
                    ],
                },
                "npc_philippa_grant": {
                    "knows": [
                        "Bright February thaw just cleared half an inch of creek ice from the lower lip of the 1864 springhouse lintel, revealing a crisp secondary chisel mark beneath the Crown-Admiralty Broad Arrow: 'MDCCCLXIV - LXIII / KAL. APR.'",
                        "Sixteen decades plus three years (163 years from 1864) points directly to April 1, 2027 ('Kalends of April') -- the exact date of Beatrice Ashworth's UK National Heritage Kent roof milestone",
                    ],
                    "falsely_believes": [
                        "That this is strictly an architectural-treaty renewal benchmark requiring calm archival verification in London",
                    ],
                    "hides": [
                        "Sharp surveyor thrill realizing January ice hid that lower chisel line during her Beat 201 inspection",
                    ],
                    "must_not_know": [
                        "That Isabel Morales's London stringer is simultaneously calling from Thames & Solent's High Court liquidation intake",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His two newly mortised white-oak trail posts stand plumb along the 84-acre river trail despite his stiff Season 1 scarred left shoulder",
                        "Russell Dalton signed Mayor Odom's public stewardship contract freely on his own timetable",
                    ],
                    "falsely_believes": [
                        "That the 1864 springhouse stone held no secrets left beyond the Broad Arrow",
                    ],
                    "hides": [
                        "Sudden quiet stillness hearing Philippa Grant read 'Kalends of April' aloud off stone he walked past for a hundred sixty-three years",
                    ],
                    "must_not_know": [
                        "What Isabel Morales's London wire is bringing up the driveway two hours from now",
                    ],
                },
            },
            "cause_and_effect": "Beat 251 closed Tuesday night peacefully -> Because of that, Wednesday morning opens in bright snow on the 84-acre trail where Russell Dalton signs Mayor Odom's honest municipal creek-buffer contract -> Melting sun reveals a buried 1864 Roman numeral renewal inscription ('Kalends of April') under the Broad Arrow, calling everyone straight to Halvorsen Manor's library before Finch's Heathrow flight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_russell_dalton",
                    "obvious_cliche_reaction": "Thanking Damian profusely for saving his orchard.",
                    "original_chosen_reaction": "Eyeing Henrik's freshly set white-oak rail post with an orchardist's blunt plumb check, reporting Martha-Anne's recovery plainly, and signing Mayor Odom's municipal creek-buffer contract strictly on market-rate wages with zero hilltop charity.",
                    "new_light_reframe": "Pays off Russell Dalton's entire Season 4 dignity arc with authentic Blue Ridge warmth.",
                    "voice_fingerprint_check": "Plainspoken Virginia orchardist rhythm ('not a hair off plumb', 'market-rate creek work', 'Martha-Anne sends her regards').",
                },
                {
                    "character_id": "npc_philippa_grant",
                    "obvious_cliche_reaction": "Gasping dramatically about an ancient prophecy.",
                    "original_chosen_reaction": "Brushing meltwater cleanly off the lower limestone edge with her surveyor's whisk broom and reading the exact Latin-numeral engineering stamp aloud ('MDCCCLXIV - LXIII, Kal. Apr.') with crisp Whitehall sobriety.",
                    "new_light_reframe": "Keeps the Season 5 seed grounded in concrete historical treaty law rather than melodrama.",
                    "voice_fingerprint_check": "Methodical British surveyor cadence ('meltwater cleared half an inch of ice', 'Kalends of April').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded 188-beat steadiness working white oak beside his brother in crisp mountain snow.",
                    "whole_life_pressure": "Seeing Alistair Finch, Philippa Grant, and Beatrice Ashworth off toward Dulles by early afternoon.",
                    "sensory_perceptions": {
                        "sight": "Fresh pale oak shavings scattered across white snow beside orange municipal waterworks stakes.",
                        "hearing": "Henrik's wooden mallet tapping a peg flush and Russell Dalton's gruff chuckle.",
                        "touch_and_kinesthetics": "Cool split oak grain firm beneath his palms, hands completely unarmored.",
                        "smell": "Fresh-cut white oak, snowmelt, and cold creek water.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Bracing the exact same white-oak portico joists beside Henrik back in November after Season One closed."],
                    "emotions": {
                        "surface_emotion": "Easy, grounded calm",
                        "hidden_underlying_emotion": "Sharp sudden focus as Philippa Grant brushes creek ice off an unseen 1864 line",
                    },
                    "needs": ["Hear Grant's exact reading in the library alongside Beatrice and Isabel before Finch flies east"],
                    "intentions": "Set his mallet cleanly down, greet Dalton warmly without charity, and listen to Grant's find.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Blue Ridge independence savoring a morning with zero hospital terror and zero corporate leases.",
                    "whole_life_pressure": "Getting back to prune his lower Winesap apple rows before afternoon thaw softens the mud.",
                    "sensory_perceptions": {
                        "sight": "Henrik's white-oak rail standing dead straight against snowy pine slopes.",
                        "hearing": "Mill Creek running bright and clean past his freed wire fence.",
                        "touch_and_kinesthetics": "Heavy rubber orchard boots planted solid in snow, Mayor Odom's ballpoint pen firm in his calloused hand.",
                        "smell": "Wet apple bark and fresh oak.",
                        "taste": "Cold morning coffee.",
                    },
                    "triggered_memories": ["Watching Damian stand empty-handed by his kitchen refrigerator magnets three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Gruff neighborly pride",
                        "hidden_underlying_emotion": "Quiet relief that Martha-Anne's recovery and his creek bottom both stand whole",
                    },
                    "needs": ["Sign Mayor Odom's public creek-buffer contract cleanly and get back to pruning"],
                    "intentions": "Compliment Henrik's carpentry plainly, sign the municipal contract on his own terms, and head down his lane.",
                    "internal_monologue": "Martha-Anne ate a full breakfast this morning, Roanoke's ninety-nine-year hook is dead in court, and the town pays fair market wages to buffer my creek bank. Good morning for honest work.",
                },
                {
                    "character_id": "npc_philippa_grant",
                    "entity_type": "human",
                    "unconscious_effects": "Razor surveyor attention catching a half-inch meltwater line she could not see under January freeze.",
                    "whole_life_pressure": "Three hours before departing Bramwell Crossing for Dulles airport.",
                    "sensory_perceptions": {
                        "sight": "Crisp chiseled Roman letters glistening dark beneath melted limestone ice.",
                        "hearing": "Dr. Alistair Finch stepping sharply closer over crunchy snow.",
                        "touch_and_kinesthetics": "Cold limestone lip beneath her brass whisk brush.",
                        "smell": "Wet stone and winter pine.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Chipping thick creek ice off this exact lintel on January eleventh while Marcus Aldridge walked up the path behind them."],
                    "emotions": {
                        "surface_emotion": "Crisp surveyor concentration",
                        "hidden_underlying_emotion": "Sober astonishment realizing April 1, 2027 was cut into Virginia limestone in 1864",
                    },
                    "needs": ["Rub a clean chalk impression of the newly exposed line and cross-check it against Finch's Kew ledger in the library"],
                    "intentions": "Show Alistair, Clara, Henrik, and Damian the exact inscription immediately.",
                    "internal_monologue": "January ice buried the bottom lip by half an inch! M-D-C-C-C-L-X-I-V dash L-X-I-I-I, Kalends of April. One hundred sixty-three years from eighteen sixty-four lands squarely on April first, twenty-twenty-seven.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear archival radar snapping instantly onto Latin calendar dates.",
                    "whole_life_pressure": "Two hours until Isabel arrives and Finch leaves for Dulles.",
                    "sensory_perceptions": {
                        "sight": "Russell Dalton shaking Mayor Odom's hand warmly downhill right as Grant kneels by the springhouse.",
                        "hearing": "Philippa Grant reading 'Kalends of April' aloud over the creek.",
                        "touch_and_kinesthetics": "Warm wool gloves brushing snow off her leather notebook.",
                        "smell": "White oak shavings and wet limestone.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Beatrice Ashworth inviting all four of them to Kent on April 1 just last evening."],
                    "emotions": {
                        "surface_emotion": "Warm, alert poise",
                        "hidden_underlying_emotion": "Sudden sharp archivist awe seeing April 1 chime across both sides of the Atlantic",
                    },
                    "needs": ["Gather Finch, Grant, Beatrice, and Isabel around Halvorsen Manor's library table at 11:40 AM"],
                    "intentions": "Wave Dalton warmly downhill and invite Finch and Grant straight up to the library.",
                    "internal_monologue": "Kalends of April, one hundred sixty-three years from eighteen sixty-four, lands on the exact morning Beatrice Ashworth opens Kent's newly glazed rafters. Coincidence does not exist in eighteen sixty-four stone.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - MORNING\n\n"
                "Bright February sun gilds snow across all 396 public acres. HENRIK drives a white-oak trail peg flush beside Damian, flexing his stiff scarred shoulder lightly as RUSSELL DALTON climbs his lower fenceline in rubber boots beside MAYOR ODOM, signing a crisp municipal folder right as DR. ALISTAIR FINCH and PHILIPPA GRANT hike up beside unshielded CLARA.\n\n"
                "RUSSELL DALTON\n"
                "Not a hair off plumb on that oak post, Henrik. Morning, Clara, Damian. First, Martha-Anne's Roanoke doctor cleared her full spring recovery schedule yesterday afternoon. Second, Genevieve and I just signed Bramwell's public creek-buffer stewardship contract strictly at honest market rate, zero hilltop charity, zero Roanoke strings. My orchard stays mine, and your watershed stays clean. "
                + sc("M", "person_or_agent", "npc_russell_dalton", 50, {"emotional": "quiet_working_pride -> grounded_neighborly_dignity", "social_relational": "signed_public_watershed_stewardship_contract_zero_charity"}, "Russell Dalton freely signs Mayor Odom's market-rate municipal creek-buffer stewardship contract on his own timetable")
                + "\n\n"
                "MAYOR ODOM\n"
                "Best signature on my town desk all winter, Russell. Give Martha-Anne our love, and enjoy pruning those Winesap rows.\n\n"
                "Dalton tips his wool cap warmly and walks back down his snowy lane beside Mayor Odom. Five yards upstream, PHILIPPA GRANT kneels by the thawed limestone springhouse lintel, brushing meltwater cleanly off its lower lip.\n\n"
                "PHILIPPA GRANT\n"
                "Alistair, Clara, come look right here before our Heathrow car arrives. January freeze buried the bottom half-inch of this Broad Arrow lintel when I surveyed it three weeks ago. Today's thaw uncovered a secondary chisel mark cut in the exact same eighteen sixty-four hand: Roman numerals M-D-C-C-C-L-X-I-V, dash, L-X-I-I-I, Kalends of April.\n\n"
                "ALISTAIR FINCH kneels sharply beside her, Oxford composure tightening with sudden focus.\n\n"
                "ALISTAIR FINCH\n"
                "Eighteen sixty-four plus one hundred sixty-three years, Kalends of April: April first, twenty-twenty-seven. The exact morning Dr. Beatrice Ashworth's UK National Heritage Kent roof milestone falls due, Miss Reid.\n\n"
                "HENRIK\n"
                "Sixteen decades walking past that springhouse culvert, and February thaw waited until the day after ratification to show us the bottom line.\n\n"
                "CLARA lifts her buzzing phone from her wool pocket, eyes suddenly razor-bright.\n\n"
                "CLARA\n"
                "Wait. That is Isabel Morales texting from the Chronicle pressroom: her London stringer just called out of Thames and Solent's High Court liquidation intake with something stamped eighteen sixty-four. Eleven-forty sharp inside Halvorsen Manor's library, Alistair; call Beatrice before your airport car even starts its engine."
            )
        },
        "player_handoff": {
            "active_dilemma": "Russell Dalton closed his Season 4 arc with unbought neighborly dignity right as February thaw uncovered an 1864 'Kalends of April' (April 1, 2027) chisel mark beneath the springhouse Broad Arrow and Isabel Morales wired urgent news from London's Thames & Solent liquidation.",
            "prompt": "Step into Halvorsen Manor's sunlit library at 11:40 AM Wednesday beside unshielded Clara, Henrik, Dr. Alistair Finch, Philippa Grant, and Beatrice Ashworth as Isabel Morales lays her London High Court insolvency wire onto the oak table.",
        },
    }

    return [
        (move_249, beat_249),
        (move_250, beat_250),
        (move_251, beat_251),
        (move_252, beat_252),
    ]


def _build_chunk_18_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 253-256 (The Unindexed 1864 Ledger, What Outlives the Bloodline, Warmth Before the Ocean, Snow Bourbon and a Hundred Ninety-Two Turns)."""

    # =========================================================================
    # BEAT 253: The Unindexed 1864 Ledger (Wednesday, Feb 3, 2027 | 11:40 AM)
    # [PLANTS SEASON 5 HOOK #1: trg_london_thames_solent_liquidation_1864_ledger]
    # =========================================================================
    move_253 = (
        "Two hours and twenty-five minutes later at eleven-forty bright Wednesday morning inside "
        "Halvorsen Manor's sunlit library, ninety minutes before Dr. Alistair Finch, Philippa "
        "Grant, and Beatrice Ashworth depart for Dulles airport, I set plain hot black tea along "
        "the oak table beside Philippa Grant's crisp chalk rubbing of the springhouse stone with "
        "open hands and zero compulsion across one hundred and eighty-nine consecutive beats. "
        "Turning calmly beside unshielded Clara and Henrik as Isabel Morales strides in from the "
        "snow slapping her London bureau correspondent's High Court insolvency wire squarely beside "
        "the chalk rubbing, I ask Isabel dryly what Thames and Solent's Mayfair vaults just hid "
        "for a hundred and sixty-three years."
    )
    beat_253: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 253,
            "scene_title": "The Unindexed 1864 Ledger",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-02-03T11:40:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 -- 11:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from 2027-02-03T09:15:00Z to 2027-02-03T11:40:00Z (90m before Dulles departure; 4:40 PM GMT in London).",
            "why_cut_here": "Plants Season 5 (FINAL SEASON) Hook #1 cleanly by fusing Philippa Grant's 'Kalends of April' springhouse rubbing with Isabel Morales's London High Court wire exposing Thames & Solent's unsealed 1864 London Maritime Clearing Master Ledger and Giles Harbison's Mayfair creditors' April 1 contest over Kent's £180,000 suspense escrow.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel, Beatrice, Finch, and Clara want to uncover who sits behind Thames & Solent's unsealed 1864 London Master Ledger and protect Beatrice's April 1 Kent scaffolding before Harbison's Mayfair creditors freeze Kent's escrow.",
                    "what_if_they_fail": "Mayfair liquidation creditors tie up Kent's £180,000 statutory suspense escrow past April 1, jeopardizing Beatrice's £420,000 UK National Heritage roof match and leaving the original 1864 London mastermind hidden forever.",
                    "why_now": "UK Serious Fraud receivers unsealed Thames & Solent's Mayfair vaults this morning, 57 days before April 1, 2027 ('Kalends of April').",
                },
                "value_charge_flip": "transatlantic_victory: complete -> final_english_horizon_opened",
                "active_opposition_and_clock": "57-day countdown to April 1, 2027 High Court liquidation contest in London & Kent (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Beatrice Ashworth slaps her gloved palm sharply onto Isabel's London fax in raw Kent frustration over Mayfair creditors trying to freeze her spring scaffolding twice in one week, before immediately squaring her jaw to fight them on English soil.",
            },
            "core_problem": "IS: UK Serious Fraud liquidation of Thames & Solent just unsealed a locked 1864 London Maritime Clearing Master Ledger linking Dominion, Bayshore, Thames & Solent, and an original 1864 English co-drafter of Clause Four, while Mayfair creditors filed an emergency April 1 High Court contest targeting Kent's £180,000 suspense escrow. SHOULD: Cross to Kent and London before April 1 to protect Beatrice's honest roof build and finish the 163-year transatlantic ledger in daylight.",
            "pressure_and_dilemma": "Halvorsen Manor cannot buy off London creditors without voiding UK National Heritage's zero-private-charity covenant; Bramwell and Kent must defeat Mayfair's April 1 High Court contest strictly through open 1864 truth and English law.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her London bureau stringer just pulled Thames & Solent's emergency High Court insolvency schedule at 4:00 PM GMT: UK Serious Fraud auditors unsealed a locked 1864 London Maritime Clearing Master Ledger tying Richmond's Dominion Clearinghouse, Nassau's Bayshore Maritime, Mayfair's Thames & Solent, AND an unnamed 1864 London founding estate together",
                        "Giles Harbison's Mayfair creditors simultaneously filed an April 1 High Court commercial contest seeking to claw back Kent's £180,000 statutory suspense escrow before Beatrice's spring scaffolding closes",
                    ],
                    "falsely_believes": [
                        "That the 1864 Master Ledger is purely a vast 163-year transatlantic financial-dynasty conspiracy",
                    ],
                    "hides": [
                        "Fierce Pulitzer-grade electricity realizing four seasons of Virginia, Charleston, Nassau, and London money all lead back to one 1864 ledger room in England",
                    ],
                    "must_not_know": [
                        "Supernatural vampire biology or hereditary vervain compulsion immunity",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Philippa Grant's 'MDCCCLXIV - LXIII, Kal. Apr.' springhouse rubbing matches the exact April 1, 2027 London High Court contest date AND Whitehall's unindexed 1864 Master Ledger entry",
                        "An original 1864 English founding house that co-drafted Clause Four's 'No Forced Mind' language appears inside Thames & Solent's unsealed vault index",
                    ],
                    "falsely_believes": [
                        "None; sober realization that Season 5 takes the whole company across the Atlantic to Kent and London",
                    ],
                    "hides": [
                        "Deep Oxford gravity knowing England's own 1864 house must finally face the exact daylight Virginia just survived",
                    ],
                    "must_not_know": [
                        "What Clerk Walter Hollis is carrying into Founders' Archive at 4:20 PM this afternoon",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Harbison's Mayfair creditors just contested her £180,000 statutory suspense escrow ahead of April 1 in London High Court",
                        "She still refuses a single private Virginia penny and intends to greet Vivienne, Clara, Henrik, and Damian in Kent well before April 1 to finish this on English soil",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Steely relief knowing she will not stand alone in High Court when April arrives",
                    ],
                    "must_not_know": [
                        "What Article Twelve succession notice Walter Hollis is preparing back in Bramwell",
                    ],
                },
            },
            "cause_and_effect": "Beat 252 uncovered the 'Kalends of April' (April 1, 2027) chisel mark beneath the 1864 springhouse Broad Arrow -> Because of that, Finch, Grant, Beatrice, and Isabel converge in Halvorsen Manor's library -> Isabel's London High Court wire reveals Thames & Solent's unsealed 1864 Master Ledger and Mayfair creditors' April 1 contest over Kent's £180,000 escrow, planting Season 5 Hook #1 (`trg_london_thames_solent_liquidation_1864_ledger`).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Despairing that her Kent roof is doomed after all.",
                    "original_chosen_reaction": "Slapping her gloved hand down crisp on Isabel's London fax in plain English irritation, refusing any Virginia bailout yet again, and telling Damian and Clara to book March tickets to Kent before English rain hits her rafters.",
                    "new_light_reframe": "Turns April 1 from a quiet tea visit into Season 5's authentic, earned transatlantic stage.",
                    "voice_fingerprint_check": "Brisk Kent grit ('Mayfair creditors trying the same door twice', 'bring decent raincoats to Kent').",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Promising to join their team on the flight to London.",
                    "original_chosen_reaction": "Tapping her five-paper press pass cleanly and confirming her Atlantic bureau already cleared a March London investigative desk strictly on its own budget, zero favors owed.",
                    "new_light_reframe": "Maintains Isabel's fiercely autonomous five-season arc right across the Atlantic.",
                    "voice_fingerprint_check": "Sharp bureau-chief independence ('five mastheads', 'book your own flight', 'four syndicates in one 1864 ledger').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 189-beat focus watching four seasons of antagonists (Caldwell, Dominion, Bayshore, Thames & Solent) finally converge onto one 1864 English source.",
                    "whole_life_pressure": "Ninety minutes before seeing Finch, Grant, and Beatrice off toward Dulles, and five hours before Walter Hollis's 4:20 PM meeting at Vault One.",
                    "sensory_perceptions": {
                        "sight": "Philippa Grant's crisp white-on-black chalk rubbing lying right beside Isabel's London High Court insolvency printouts.",
                        "hearing": "Oak logs popping softly in the sunlit library hearth.",
                        "touch_and_kinesthetics": "Warm china saucer cool against his fingertips, hands wholly open.",
                        "smell": "Black tea, oak smoke, and fresh fax ink.",
                        "taste": "Brisk black tea.",
                    },
                    "triggered_memories": ["Grant Whitaker's parting warning in federal handcuffs that Richmond was only ever the Virginia broker."],
                    "emotions": {
                        "surface_emotion": "Dry, steady poise",
                        "hidden_underlying_emotion": "Quiet resolve to cross the Atlantic in March and close the 1864 ledger at its root cleanly",
                    },
                    "needs": ["Keep Beatrice's dignity intact and meet Clerk Walter Hollis at 4:20 PM once Dulles cars depart"],
                    "intentions": "Listen steadily as Finch and Isabel lay out the April 1 London High Court clock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair_finch",
                    "entity_type": "human",
                    "unconscious_effects": "Scholarly Whitehall alarm tempered by quiet faith in open daylight.",
                    "whole_life_pressure": "Catching his afternoon Dulles-to-Heathrow flight so he enters London High Court inspection by Friday.",
                    "sensory_perceptions": {
                        "sight": "Thames & Solent's unsealed vault inventory header referencing an 1864 English co-drafter of Clause Four.",
                        "hearing": "Beatrice's brisk refusal to yield an inch of Kent.",
                        "touch_and_kinesthetics": "Leather briefcase straps pulled taut across his knee.",
                        "smell": "Chamomile-vervain and cedar wood.",
                        "taste": "Clean tea.",
                    },
                    "triggered_memories": ["Reading Clause Four's 'No Forced Mind' phrasing in Whitehall's sealed Kew box."],
                    "emotions": {
                        "surface_emotion": "Grave Oxford steadiness",
                        "hidden_underlying_emotion": "Quiet appreciation knowing Bramwell's stewards will stand beside Kent when April arrives",
                    },
                    "needs": ["Fly straight to London with Grant and Beatrice and secure official Whitehall inspection of the unsealed 1864 Master Ledger"],
                    "intentions": "Confirm the 57-day April 1 clock clearly and promise immediate Whitehall archival liaison.",
                    "internal_monologue": "Dominion, Bayshore, Thames and Solent, and an original eighteen sixty-four English signatory all inside one unindexed Mayfair ledger! Fifty-seven days to April first; London just joined the story.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Kent resilience refusing to let Mayfair liquidation stall her spring roof.",
                    "whole_life_pressure": "Flying home today with Vivienne's three live sphagnum cuttings while preparing Kent's April 1 High Court defense.",
                    "sensory_perceptions": {
                        "sight": "Her leather specimen box resting safely on the oak table beside Isabel's wire.",
                        "hearing": "Clara promising Bramwell Crossing will cross to Kent in March on equal Chamber Two footing.",
                        "touch_and_kinesthetics": "Gloved palm flat over the High Court docket stamp.",
                        "smell": "Damp moss and black tea.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Standing under leaking Victorian rafters last autumn swearing Kent would not bow to dirty money."],
                    "emotions": {
                        "surface_emotion": "Flinty English grit",
                        "hidden_underlying_emotion": "Warm unspoken comfort knowing Clara, Vivienne, Henrik, and Damian will cross the water beside her",
                    },
                    "needs": ["Get her live cuttings safely into Kent cold-frames tomorrow morning and prepare for April 1 High Court"],
                    "intentions": "Reject Virginia charity one more time and invite them cleanly to Kent in March as Chamber Two equals.",
                    "internal_monologue": "Fifty-seven days until April first. Let Harbison's Mayfair creditors contest our civic escrow; Ashworth Herbarium and Chamber Two will meet them inside the Royal Courts of Justice.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous unshielded clarity connecting four seasons into one coherent final horizon.",
                    "whole_life_pressure": "Seeing London's trio off to Dulles, then meeting Clerk Walter Hollis beside Vault One at 4:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Four historic banking names circled in Isabel's blue grease pencil across one 1864 ledger map.",
                        "hearing": "Henrik confirming quietly he will cross to England beside them without hesitation.",
                        "touch_and_kinesthetics": "Warm wool cuff brushing Damian's empty wrist.",
                        "smell": "Tea, oak fire, and cold snow.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Beat 128 snow realizing Grant Whitaker's Virginia desk was only chapter one."],
                    "emotions": {
                        "surface_emotion": "Calm archival command",
                        "hidden_underlying_emotion": "Quiet electric resolve realizing the 1864 story finishes where it began: in Kent and London",
                    },
                    "needs": ["Commit Chamber Two cleanly to April 1 in Kent and keep 4:20 PM open for Walter Hollis"],
                    "intentions": "Confirm March crossing plans with Beatrice and Finch, thank Isabel cleanly on her own terms, and see their airport car off.",
                    "internal_monologue": "Dominion in Richmond, Bayshore in Nassau, Thames and Solent in Mayfair, and the original eighteen sixty-four English house waiting behind April first. We finish this in Kent, strictly in daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - LATE MORNING\n\n"
                "Winter sun brightens PHILIPPA GRANT's chalk rubbing (`MDCCCLXIV - LXIII / KAL. APR.`) beside plain black tea. ISABEL slaps her London correspondent's High Court insolvency wire onto the oak table before Damian, unshielded CLARA, HENRIK, DR. ALISTAIR FINCH, PHILIPPA GRANT, and BEATRICE ASHWORTH.\n\n"
                "ISABEL\n"
                "Four full seasons stitched inside one Mayfair safe, Damian. Three hours ago UK Serious Fraud receivers opened Thames and Solent's London liquidation vaults and unsealed a locked eighteen sixty-four London Maritime Clearing Master Ledger linking Richmond's Dominion Clearinghouse, Nassau's Bayshore Maritime, Mayfair's Thames and Solent, AND an unrecorded eighteen sixty-four English founding estate that co-drafted Clause Four! And here is the immediate kick: Giles Harbison's Mayfair creditors just filed an emergency April first High Court contest trying to freeze Kent's one-hundred-eighty-thousand-pound suspense escrow before Beatrice's roof scaffolding closes!\n\n"
                "BEATRICE ASHWORTH slaps her gloved hand sharp onto the London docket, eyes flashing flinty Kent steel.\n\n"
                "BEATRICE ASHWORTH\n"
                "Twice in one week Mayfair vultures try locking my rafters, and nobody in this room dare reach for a checkbook! That April first date matches Philippa's springhouse rubbing to the day! "
                + sc("N", "rule_or_effect", "trg_london_thames_solent_liquidation_1864_ledger", 100, {"name": "London High Court April 1 Liquidation Contest & Unsealed 1864 Master Ledger (57 Days)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch", "npc_isabel"], "cooldown_or_timer_hours": 1368, "condition": "Triggered Feb 3 when UK Serious Fraud liquidation of Thames & Solent unseals the locked 1864 London Maritime Clearing Master Ledger linking Dominion, Bayshore, Thames & Solent, and an original 1864 English co-drafter of Clause Four while Giles Harbison's Mayfair creditors file an April 1 High Court contest targeting Kent's £180,000 suspense escrow ahead of Beatrice Ashworth's April 1 roof build.", "exceptions": ["Cannot touch Bramwell's 396 permanent public acres, $700,000 endowments, USPTO Accession 2027-US-KEW-102, or Chamber One's American harbors", "Must be resolved strictly under British High Court and open archival law with zero Halvorsen private charity touching Kent's £420,000 UK National Heritage match"], "hard_invariants": ["Zero Halvorsen compulsion permitted on any British court officer, creditor, archivist, or journalist under permanent Clause Four and trg_hearth_threshold_covenant discipline", "Beatrice Ashworth's honest 10-year Medway Glazing civic principal and self-reliant Kent standing stay intact"], "intensity_driver": "season_5_hook_1_april_1_kent_roof_and_1864_london_master_ledger"}, "Season 5 Hook #1 planted: Thames & Solent's High Court liquidation unseals the 1864 London Master Ledger while Mayfair creditors contest Kent's £180,000 suspense escrow ahead of April 1", trigger_id="trg_london_thames_solent_liquidation_1864_ledger")
                + "\n\n"
                "ALISTAIR FINCH\n"
                "Fifty-seven days to Kalends of April. Miss Grant and I board Heathrow in three hours to invoke Whitehall inspection over that eighteen sixty-four Master Ledger before Mayfair creditors seal a single page or touch Kent's civic escrow.\n\n"
                "PHILIPPA GRANT\n"
                "And notice why that bottom springhouse line matched April first to the day, Clara: whoever carved Kalends of April into Mill Creek limestone in eighteen sixty-four expected both sides of the ocean to open the same book at once.\n\n"
                "ISABEL\n"
                "And save any travel invitations, Clara; my five-paper Atlantic bureau just approved a March London investigative desk strictly on its own budget. Zero favors owed, and I intend to read every line of that eighteen sixty-four ledger straight into print.\n\n"
                "HENRIK\n"
                "Four syndicates traced straight back to one eighteen sixty-four room in England. Tell Vivienne to pack decent raincoats for March, Clara; Damian and I are crossing to Kent beside you.\n\n"
                "CLARA\n"
                "Agreed cleanly, Beatrice: Chamber Two meets Mayfair's creditors in London High Court before April first, zero charity and zero shortcuts. Safe flight east, all three of you; right now Damian, Henrik, and I still owe Clerk Walter Hollis twenty quiet minutes beside Vault One at four-twenty."
            )
        },
        "player_handoff": {
            "active_dilemma": "Season 5 Hook #1 (`trg_london_thames_solent_liquidation_1864_ledger`) just opened a 57-day countdown to April 1 in Kent and London as Finch, Grant, and Beatrice depart for Heathrow; now Clerk Walter Hollis awaits Clara, Damian, and Henrik beside Vault One at 4:20 PM.",
            "prompt": "Walk into quiet Founders' Archive Reading Room at 4:20 PM Wednesday beside unshielded Clara and Henrik as Clerk Walter Hollis finally opens the folded county envelope he kept tucked in his coat pocket last evening.",
        },
    }

    # =========================================================================
    # BEAT 254: What Outlives the Bloodline (Wednesday, Feb 3, 2027 | 4:20 PM)
    # [PLANTS SEASON 5 HOOK #2: trg_bramwell_centennial_vault_one_succession]
    # =========================================================================
    move_254 = (
        "Four hours and forty minutes later at four-twenty quiet Wednesday dusk inside Founders' "
        "Archive Reading Room after waving Dr. Alistair Finch, Philippa Grant, and Beatrice "
        "Ashworth down our snowy drive toward Dulles, I stand beside Henrik and unshielded Clara "
        "near Vault One's steel threshold with open hands and zero compulsion across one hundred "
        "and ninety consecutive beats. Watching Sheriff Cole Harlan pull up an oak chair beside "
        "Rotating Chair Margaret Fenwick, Eleanor Marsh, and Vivienne Hargrave live on speaker "
        "as Clerk Walter Hollis lays his folded white county envelope squarely beside the eighteen "
        "sixty-four Sanctuary Charter, I listen in deep stillness to the hardest mortal truth "
        "Bramwell Crossing has ever put on this table."
    )
    beat_254: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 254,
            "scene_title": "What Outlives the Bloodline",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-02-03T16:20:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 -- 4:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 40 minutes",
            "calendar_check": "Advances monotonically +4h 40m from 2027-02-03T11:40:00Z to 2027-02-03T16:20:00Z (Wednesday late afternoon beside Vault One).",
            "why_cut_here": "Plants Season 5 (FINAL SEASON) Hook #2 (`trg_bramwell_centennial_vault_one_succession`) straight out of Walter Hollis's 30-year pension retirement filing and Article Twelve of the 1864 Sanctuary Charter, posing the ultimate Final Season constitutional and emotional question of what permanent civic legacy outlives mortal custodians and immortal bloodlines alike.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Retiring Clerk Walter Hollis wants Bramwell Crossing, Clara, Vivienne, and both Halvorsens to face Article Twelve's 90-day Centennial Vault One Succession Mandate honestly before mortal hands pass on; Damon, Henrik, and Clara must decide what permanent civic institution outlives bloodlines.",
                    "what_if_they_fail": "If Vault One remains dependent solely on mortal Reid-Hargrave bloodlines or immortal private guardianship, future decades invite another Caldwell, Whitaker, Albury, or Harbison the instant living witnesses retire or pass.",
                    "why_now": "Ratifying the 2027 Dual-Chamber Decree triggered Article Twelve's 90-day Constitutional Succession window (expiring May 4, 2027) on the exact week Walter Hollis files his 30-year county retirement notice.",
                },
                "value_charge_flip": "institutional_permanence: assumed_safe -> mortal_succession_test_live",
                "active_opposition_and_clock": "90-day Article Twelve Vault One Centennial Constitutional Succession clock expiring May 4, 2027 (`trg_bramwell_centennial_vault_one_succession`).",
                "someone_behaves_badly": "Eleanor Marsh sharply warns on speaker that opening Vault One's bloodline custody to ordinary elected county boards risks local political capture in ten years, sparking immediate, deeply human tension with Clara and Henrik over mortal trust.",
            },
            "core_problem": "IS: Clerk Walter Hollis retires next winter, mortal archivists like Clara age and cannot stand watch for 160 years, and two immortals swore never to rule this town from behind locked iron. SHOULD: Codify an uncorruptible permanent civic succession constitution under Article Twelve within 90 days (by May 4, 2027) that outlives both mortal bloodlines and immortal solitude.",
            "pressure_and_dilemma": "Horn A: Keep sanctuary locked solely to hereditary bloodlines (Reid/Hargrave/Halvorsen), leaving the town vulnerable the day a line ends or fractures. Horn B: Hand Vault One and Halvorsen Manor's sanctuary charter to an open, self-governing civic trust, surrendering immortal proprietary control forever while risking human bureaucratic drift.",
            "active_triggers_and_rules_audit": _audit_triggers(FOUR_WITH_S5_HOOK_1),
            "who_knows_what": {
                "npc_clerk_hollis": {
                    "knows": [
                        "His thirty-year Virginia county pension reaches mandatory retirement filing next winter, leaving him eleven months behind the clerk's brass grille",
                        "Recording the 2027 Dual-Chamber Decree inside Vault One formally triggered Article Twelve of the 1864 Sanctuary Charter: a 90-day Centennial Constitutional Succession Mandate (closing May 4, 2027) requiring Bramwell Crossing, Clara Reid, Vivienne Hargrave, and Halvorsen Manor to choose and codify Vault One's permanent post-bloodline succession charter",
                    ],
                    "falsely_believes": [
                        "That his small-town duty was merely keeping County Asset Tag 409 oiled and balanced until wiser hands write the next century",
                    ],
                    "hides": [
                        "Gentle, deep mortal affection for Clara, Henrik, and Damian knowing he will soon pass his brass keyring to a younger clerk",
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Walter Hollis's retirement filing and Article Twelve's 90-day clock force the deepest question of the entire saga: what survives cleanly in Bramwell Crossing long after mortal custodians grow old and retire",
                        "Between April 1's Kent/London High Court reckoning and May 4's Bramwell Constitutional Succession vote, the coming spring decides what outlives every bloodline",
                    ],
                    "falsely_believes": [
                        "None; seeing the whole final horizon with crystal-clear eyes",
                    ],
                    "hides": [
                        "A quiet, poignant ache thinking of ordinary mortal decades alongside an immortal man who chose her without armor",
                    ],
                    "must_not_know": [
                        "How Damian and Henrik will answer Article Twelve when May 4 arrives",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "For 163 years he believed keeping Halvorsen Manor's name tied to stone was how two brothers survived; now Article Twelve asks whether an open town institution can outlive their name completely",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Deep solemn peace realizing handing Vault One cleanly to future generations of ordinary Bramwell citizens may be the truest craft they ever build",
                    ],
                    "must_not_know": [
                        "What final secrets the unsealed 1864 London Master Ledger holds about Clause Four's origin",
                    ],
                },
            },
            "cause_and_effect": "Beat 253 planted Season 5's April 1 London/Kent High Court hook -> Because of that, Walter Hollis finally opens his tucked-away 30-year retirement filing beside Vault One -> Recording the 2027 Decree activates Article Twelve's 90-day Constitutional Succession clock (May 4, 2027), planting Season 5 Hook #2 (`trg_bramwell_centennial_vault_one_succession`) and defining the Final Season's core thesis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Giving a teary retirement speech.",
                    "original_chosen_reaction": "Laying his stamped 30-year Virginia retirement notice briskly beside Vault One's 1864 Charter, smiling dryly that his wife already booked a wooden cabin on Smith Mountain Lake for next winter, and pointing one steady finger straight at Article Twelve's 90-day succession clause.",
                    "new_light_reframe": "Grounds the Final Season's cosmic mortality theme in the ordinary, lovable dignity of a 58-year-old small-town county clerk.",
                    "voice_fingerprint_check": "Warm old-school Virginia clerk cadence ('eleven months left on thirty years', 'Smith Mountain Lake', 'Article Twelve').",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Warmly agreeing that ordinary town boards should run everything.",
                    "original_chosen_reaction": "Cutting in crisp over speakerphone warning that handing Vault One from Reid-Hargrave bloodlines to an ordinary municipal trust risks political capture inside ten years if one crooked councilman wins an election.",
                    "new_light_reframe": "Creates real, non-trivial constitutional stakes for Season 5's May 4 vote.",
                    "voice_fingerprint_check": "Tough Baltimore institutional realism ('one crooked county election', 'bloodline standing existed for a reason').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, still mortal-facing clarity across 190 unbroken clean turns as Walter Hollis's quiet envelope brings time itself onto the table.",
                    "whole_life_pressure": "Facing both a 57-day April 1 crossing to England and a 90-day May 4 choice about what outlives the Halvorsen bloodline.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis's neat stamped retirement paper lying right beside Evelyn Reid's 1864 iron-gall signature under brass lamplight.",
                        "hearing": "Eleanor Marsh and Vivienne Hargrave debating bloodline vs. civic trust crisp over speakerphone.",
                        "touch_and_kinesthetics": "Warm quiet beside Clara's still hand on the oak table.",
                        "smell": "Old rag parchment, cedar drawers, and winter dusk.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Beat 31's Law Library promising Clara that Walter Hollis's thirty-year county pension would stay spotless."],
                    "emotions": {
                        "surface_emotion": "Still, attentive gravity",
                        "hidden_underlying_emotion": "Poignant, unarmored devotion recognizing how precious ordinary mortal years beside Clara truly are",
                    },
                    "needs": ["Honor Walter Hollis cleanly and weigh Article Twelve honestly beside Clara and Henrik"],
                    "intentions": "Listen quietly to Walter, Eleanor, Vivienne, and Clara as the 90-day constitutional clock starts ticking.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet thirty-year small-town stewardship making sure his replacement inherits a clean lock.",
                    "whole_life_pressure": "Training a deputy county clerk before retiring next winter to Smith Mountain Lake with his wife.",
                    "sensory_perceptions": {
                        "sight": "Clara's sudden tender pause looking down at his retirement stamp.",
                        "hearing": "Sheriff Cole Harlan offering him a warm salute from the oak chair.",
                        "touch_and_kinesthetics": "Wire spectacles resting dry between his thumb and forefinger.",
                        "smell": "Cedar wood and ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Rolling County Asset Tag 409 down snowy Courthouse aisles twice this winter to keep Bramwell Crossing honest."],
                    "emotions": {
                        "surface_emotion": "Warm, matter-of-fact Virginia pride",
                        "hidden_underlying_emotion": "Deep fondness leaving his favorite archivist ready to build something permanent",
                    },
                    "needs": ["Place Article Twelve's 90-day succession clock cleanly on the record so nobody gets caught unprepared"],
                    "intentions": "File his retirement notice calmly and read Article Twelve's exact May 4 statutory deadline.",
                    "internal_monologue": "Thirty spotless years behind the marble counter, pension clean to the cent, and my wife waiting on the lake. Before I hang up these keys, let Bramwell write a charter that outlasts every one of us.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "One hundred sixty-three years of perspective shifting cleanly from defensive survival to lasting civic stewardship.",
                    "whole_life_pressure": "Preparing both Halvorsen Manor's spring repairs and their March voyage to Kent and London.",
                    "sensory_perceptions": {
                        "sight": "Article Twelve's faded 1864 ink gleaming beside the fresh crimson wax of 2027.",
                        "hearing": "Vivienne Hargrave speaking crisp and unsentimental from Alderbrook over speaker.",
                        "touch_and_kinesthetics": "Scarred left shoulder relaxed beneath dark wool.",
                        "smell": "Old linen paper and cold air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Halvorsen Manor's west portico watching Mrs. Holloway's grandson wave from the open river trail."],
                    "emotions": {
                        "surface_emotion": "Calm fraternal steadiness",
                        "hidden_underlying_emotion": "Quiet awe realizing building something that outlives the Halvorsen name is the ultimate freedom",
                    },
                    "needs": ["Back Clara and Vivienne honestly through both April 1 in England and May 4 in Bramwell"],
                    "intentions": "Congratulate Walter warmly and voice quiet readiness for Article Twelve's 90-day test.",
                    "internal_monologue": "Walter kept his pension spotless and kept Vault One safe when Richmond and London both knocked. If a town can hold its own stone without leaning on our surname forever, that is a legacy worth two centuries.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded honesty confronting mortal time and civic permanence head-on.",
                    "whole_life_pressure": "Holding Vault One through March's London crossing and drafting Bramwell's final civic succession constitution by May 4.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady dark eyes holding hers quietly across Walter Hollis's stamped retirement sheet.",
                        "hearing": "Margaret Fenwick logging May 4 onto the Rotating Council's official calendar.",
                        "touch_and_kinesthetics": "Warm oak smooth beneath her fingertips.",
                        "smell": "Parchment and cedar.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Realizing in Beat 17 that a town worth staying in is built out of dull Tuesdays and ordinary honest clerks like Walter."],
                    "emotions": {
                        "surface_emotion": "Warm, resolute clarity",
                        "hidden_underlying_emotion": "Deep quiet tenderness for Walter and fierce conviction to build a civic charter that endures after her own lifetime",
                    },
                    "needs": ["Honor Walter's thirty years and accept Article Twelve's 90-day constitutional test openly"],
                    "intentions": "Congratulate Walter warmly, answer Eleanor Marsh's warning straight, and lock the May 4 clock onto the Archive calendar.",
                    "internal_monologue": "Eleven months until Walter retires to Smith Mountain Lake, fifty-seven days to April first in Kent, and ninety days to May fourth to decide what outlives every bloodline in this room. That is the real work of spring.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - DUSK\n\n"
                "Warm brass lamplight illuminates Vault One's open steel threshold. CLERK WALTER HOLLIS sets a stamped white Virginia County Retirement Notice beside the 1864 Sanctuary Charter and wax-sealed 2027 Decree before Damian, unshielded CLARA, HENRIK, and SHERIFF COLE HARLAN while MARGARET FENWICK, ELEANOR MARSH, and VIVIENNE HARGRAVE join live on speaker.\n\n"
                "CLERK HOLLIS\n"
                "Eleven months left on thirty spotless years, Clara; my wife already booked a little cedar porch on Smith Mountain Lake for next winter, and thanks to every honest soul here my pension clears without a scratch. That is why I asked for twenty quiet minutes: filing Tuesday's Dual-Chamber Decree triggered Article Twelve of Evelyn Reid's eighteen sixty-four Charter.\n\n"
                "Walter taps three crisp nineteenth-century lines at the bottom of the vellum.\n\n"
                "CLERK HOLLIS\n"
                "Ninety days, expiring May fourth, twenty-twenty-seven: Bramwell Crossing, Reid, Hargrave, and Halvorsen must codify a permanent Centennial Constitutional Succession Charter for Vault One and Halvorsen Manor's sanctuary trust. I am retiring next winter, Clara; ordinary human clerks grow old and hang up their keys. Who guards this stone fifty years from now?\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Hold on before anyone gets misty about open committees, Clara! Hereditary Reid and Hargrave standing kept political opportunists out of Vault One for a hundred sixty-three years. Hand custody strictly to an elected county board, and one bad November election sells Bramwell back to Richmond inside a decade!\n\n"
                "VIVIENNE HARGRAVE (V.O.)\n"
                "Nor can two mortal family trees carry an entire town's watershed forever, Eleanor; I have zero children waiting behind my glasshouse, and bloodlines end. Ninety days gives us honest room to build a civic succession structure neither bloodline vanity nor crooked elections can break.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Entered cleanly onto the Rotating Council docket for May fourth, twenty-twenty-seven, Clara. Between Kent's April first High Court contest and Bramwell's May fourth succession vote, spring decides what truly outlives all of us. "
                + sc("N", "rule_or_effect", "trg_bramwell_centennial_vault_one_succession", 100, {"name": "Bramwell Centennial Charter & Vault One Constitutional Succession Mandate (90 Days)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_clerk_hollis", "npc_vivienne_hargrave", "npc_margaret_fenwick", "npc_eleanor_marsh"], "cooldown_or_timer_hours": 2160, "condition": "Triggered Feb 3 by recording the 2027 Dual-Chamber Decree alongside Clerk Walter Hollis's 30-year county retirement filing under Article Twelve of the 1864 Sanctuary Charter: within 90 days (by May 4, 2027), Bramwell Crossing, Clara Reid, Vivienne Hargrave, and Halvorsen Manor must codify a permanent post-bloodline civic succession constitution for Vault One and sanctuary stewardship that survives mortal retirement without falling to political capture or private buyers.", "exceptions": ["Cannot alter Bramwell's permanent 396 public acres, $700,000 public endowments, USPTO Accession 2027-US-KEW-102, or Chamber One/Chamber Two transatlantic ratification"], "hard_invariants": ["Zero Halvorsen compulsion permitted on any town voter, clerk, trustee, or successor under permanent Clause Four and trg_hearth_threshold_covenant discipline", "Damian, Henrik, Clara, and Vivienne must answer honestly what permanent civic legacy outlives immortal solitude and mortal bloodlines"], "intensity_driver": "season_5_hook_2_may_4_vault_one_centennial_succession"}, "Season 5 Hook #2 planted: Walter Hollis's retirement filing and Article Twelve trigger a 90-day Vault One Constitutional Succession Mandate expiring May 4, 2027", trigger_id="trg_bramwell_centennial_vault_one_succession")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Congratulations on thirty clean years, Walter. You earned that lake porch twice over.\n\n"
                "HENRIK rests one warm hand lightly on Walter's wool sleeve, calm and wholly unburdened.\n\n"
                "HENRIK\n"
                "Every stone we laid this winter was meant to outlast our surname, Walter. Ninety days to build a vault Bramwell Crossing owns cleanly forever sounds like the finest work we have left.\n\n"
                "CLARA\n"
                "Thank you for keeping Vault One spotless for thirty years, Walter. Fifty-seven days to Kent and London's eighteen sixty-four ledger, ninety days to May fourth right here at home. We will earn both of them cleanly."
            )
        },
        "player_handoff": {
            "active_dilemma": "Both Season 5 Final Season hooks now stand live and grounded: Kent's April 1 High Court roof contest & unsealed 1864 London Master Ledger (57 days) plus Bramwell's Article Twelve Vault One Centennial Constitutional Succession Mandate triggered by Walter Hollis's retirement (90 days).",
            "prompt": "Step into Halvorsen Manor's firelit library at 10:10 PM Wednesday night beside unshielded Clara for an unhurried, deeply earned evening before our Thursday night winter curtain.",
        },
    }

    # =========================================================================
    # BEAT 255: Warmth Before the Ocean (Wednesday, Feb 3, 2027 | 10:10 PM)
    # [NON-GRAPHIC SOFT-EROTIC ADULT SENSUAL PROSE -- 2 of 2 Intimacy Beats for exact 50/50 balance!]
    # =========================================================================
    move_255 = (
        "Five hours and fifty minutes later at ten-ten quiet Wednesday night inside Halvorsen "
        "Manor's firelit library while oak logs glow deep amber and February snow hushes all "
        "three hundred ninety-six permanent public acres beyond the dark leaded glass, I set "
        "Walter Hollis's Article Twelve notes neatly beside our March travel atlas behind one "
        "hundred and ninety-one consecutive zero-compulsion beats while Henrik sleeps upstairs "
        "in peace. Crossing unhurriedly to unshielded Clara beside the warm stone hearth, I slide "
        "both gentle hands along her waist and tell her softly that watching Walter Hollis fold "
        "thirty ordinary mortal years onto an oak desk today made every breath I have beside her "
        "feel infinitely sharper than a century of running ever did."
    )
    beat_255: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 255,
            "scene_title": "Warmth Before the Ocean",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2027-02-03T22:10:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 -- 10:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 50 minutes",
            "calendar_check": "Advances monotonically +5h 50m from 2027-02-03T16:20:00Z to 2027-02-03T22:10:00Z (Wednesday night preceding Thursday's Beat 256 curtain).",
            "why_cut_here": "Delivers the second Chunk 18 adult intimacy beat in non-graphic soft-erotic sensual prose (exact 50/50 balance with Beat 251's crisp HBO fade-to-black), grounding mortal time and immortal devotion across 191 unbroken zero-compulsion turns before Beat 256's Thursday 10:45 PM curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want unhurried, unarmored physical closeness confronting mortal time honestly ahead of Kent, London, and May 4.",
                    "what_if_they_fail": "Letting mortal fragility or future storms turn them back toward polite armor.",
                    "why_now": "10:10 PM Wednesday night right after Walter Hollis's retirement filing and London's 1864 ledger opened the Final Season horizon.",
                },
                "value_charge_flip": "mortal_poignancy: sober -> deeply_anchored_sensual_devotion",
                "active_opposition_and_clock": "57-day April 1 Kent/London clock and 90-day May 4 Vault One Succession clock held quietly outside the library hearth tonight.",
                "someone_behaves_badly": "None (deliberate earned sensual intimacy balancing Chunk 18 50/50).",
            },
            "core_problem": "IS: Walter Hollis's retirement and Article Twelve laid the quiet reality of mortal time squarely between an unshielded twenty-five-year-old archivist and an immortal man. SHOULD: Meet that truth with complete tenderness, chosen desire, and zero hollow armor.",
            "pressure_and_dilemma": "Loving a mortal woman honestly means refusing both compulsion and detachment, savoring every real firelit hour while building a town charter that endures beyond them.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_FINAL_SEASON_5),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian has kept 191 straight turns completely free of compulsion across three full seasons",
                        "March takes them across the Atlantic to Kent and London High Court before April 1, and May 4 asks them to build a permanent civic legacy for Vault One",
                        "Her unshielded pulse rests completely free and chosen under his hands tonight",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Fierce, luminous tenderness knowing she helped turn a century-old cynic into a man who cherishes ordinary mortal years",
                    ],
                    "must_not_know": [
                        "What names sit inside Thames & Solent's unsealed 1864 London Master Ledger",
                    ],
                },
            },
            "cause_and_effect": "Beat 254 stirred mortal time and civic succession through Walter Hollis's retirement notice -> Because of that, Damian and unshielded Clara meet beside the library fire in unhurried, non-graphic sensual devotion across 191 clean turns -> Grounds their bond deeply ahead of Beat 256's Thursday 10:45 PM Season 4 Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Fretting melodramatically about aging or immortality.",
                    "original_chosen_reaction": "Meeting mortal time with dry, radiant poise, pulling Damian gently into unhurried sensual closeness by the hearth while reminding him that real craft and chosen warmth are what make finite years outlast stone.",
                    "new_light_reframe": "Elevates intimacy from mere romance into the emotional core of Season 5's legacy theme.",
                    "voice_fingerprint_check": "Warm, articulate, unhurried Clara cadence ('ordinary mortal years', 'Smith Mountain Lake', 'zero brass lockets').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored 191-beat devotion held in patient sensual restraint where every touch honors Clara's complete freedom.",
                    "whole_life_pressure": "Tomorrow evening marks Thursday 10:45 PM at the Founders' Archive steps before March preparations begin.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming dark bookshelves and soft wool slipping gently off Clara's shoulder.",
                        "hearing": "Soft crackle of oak logs and Clara's calm breath near his cheek.",
                        "touch_and_kinesthetics": "Warmth of her waist, ribs, and unshielded throat under patient palms and lips.",
                        "smell": "Woodsmoke, cedar, and warm skin.",
                        "taste": "Soft warmth along her mouth and jaw.",
                    },
                    "triggered_memories": ["The very first night Clara set her grandmother's brass locket onto this same mahogany library desk at 8:13 PM."],
                    "emotions": {
                        "surface_emotion": "Patient, tender stillness",
                        "hidden_underlying_emotion": "Overwhelming gratitude for every unforced breath inside this house",
                    },
                    "needs": ["Hold unshielded Clara wholly close through the quiet snow without rushing a single second"],
                    "intentions": "Meet her kiss unhurriedly and stay right beside her until sunrise.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded desire and calm certainty across 191 unbroken zero-compulsion turns.",
                    "whole_life_pressure": "Balancing tomorrow's ordinary archive shift against fifty-seven days to Kent and ninety days to May 4.",
                    "sensory_perceptions": {
                        "sight": "Golden firelight softening Damian's dark eyes as every trace of old armor stays absent.",
                        "hearing": "Quiet winter wind moving past dark leaded panes.",
                        "touch_and_kinesthetics": "His steady palms gliding warm along her waist and spine while his lips trace unhurriedly along her jaw, throat, and collarbone.",
                        "smell": "Oak fire, dark linen, and winter night.",
                        "taste": "Warm lips and quiet heat.",
                    },
                    "triggered_memories": ["Walter Hollis smiling softly about a cedar porch on Smith Mountain Lake after thirty honest years."],
                    "emotions": {
                        "surface_emotion": "Radiant sensual warmth",
                        "hidden_underlying_emotion": "Deep, grounded peace knowing every year they build together stands on open honest ground",
                    },
                    "needs": ["Draw Damian completely close in firelight with zero armor, zero clocks, and zero haste"],
                    "intentions": "Guide his hands and lips into unhurried closeness beside the hearth.",
                    "internal_monologue": "One hundred and ninety-one clean turns, thirty years of Walter Hollis's honest keys, and an ocean waiting in March. Right here in warm firelight, skin against skin, there is nowhere else on earth I want to be.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Oak logs glow warm inside the stone hearth while snow hushes dark leaded panes across all 396 public acres. Unshielded CLARA leans effortlessly into Damian's steady palms, sliding both hands gently up to unfasten his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "One hundred and ninety-one straight turns without forcing one living mind, Mr. Halvorsen. Seeing Walter Hollis smile about a cedar porch on Smith Mountain Lake after thirty spotless years taught me something none of those nineteenth-century parchments ever wrote down: ordinary finite years do not shrink when you share them cleanly; they deepen. Look at this quiet house tonight. Come here.\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his lips in a slow, lingering kiss full of quiet heat and unhurried certainty. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_library", "emotional": "quiet_187_beat_chosen_stillness -> deep_191_beat_sensual_devotion"}, "Damian meets unshielded Clara in patient, non-graphic sensual closeness across 191 unbroken zero-compulsion turns")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_library", "emotional": "serene_187_beat_chosen_home -> radiant_191_beat_chosen_belonging"}, "Unshielded Clara embraces unhurried, deeply anchored sensual warmth beside Damian ahead of Season 5")
                + "\n\n"
                "CLARA\n"
                "Unhurried, love. Keep your hands warm right along my waist and ribs while this soft wool slips easy off my shoulder. March takes us across the Atlantic to Kent and London High Court, and May fourth asks us to write a charter that outlives both our surnames. Tonight I want only your mouth moving slow along my jaw and throat while the fire settles low.\n\n"
                "Amber hearthlight glides softly across warm skin as Damian's lips trace in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide slowly down his spine.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while winter snow seals Mill Creek quiet outside our shutters. Zero brass lockets resting cold between us, zero hollow midnight games, zero debts left hiding behind locked iron. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn people who built a home worth outlasting stone. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as golden firelight softens the curve of her shoulder and he draws her gently across the velvet cushions.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "With 191 unbroken zero-compulsion beats behind them and both Season 5 Final Season clocks ticking quietly toward spring, Thursday night arrives to echo Beat 1, Beat 64, Beat 128, and Beat 192 on the snowy Founders' Archive steps.",
            "prompt": "Lean quietly against the snow-draped limestone pillar outside Founders' Archive at 10:45 PM Thursday night holding two crystal tumblers of neat bourbon as unshielded Clara tests the Vault brass padlock once to close Season 4 across 192 unbroken clean turns.",
        },
    }

    # =========================================================================
    # BEAT 256: Snow, Bourbon, and a Hundred Ninety-Two Turns (Thursday, Feb 4, 2027 | 10:45 PM)
    # [SEASON 4 PRESTIGE-HBO CURTAIN -- EXACT THURSDAY 10:45 PM MIRROR OF BEATS 1, 64, 128, 192!]
    # =========================================================================
    move_256 = (
        "Twenty-four hours and thirty-five minutes across the fade-to-black to ten-forty-five "
        "Thursday night, February fourth, returning fourteen full weeks after Beat One to the "
        "exact day of the week and exact minute we first met in October rain, I lean quietly "
        "against the snow-dusted limestone pillar outside Founders' Archive beneath the warm "
        "brass carriage lamp holding two crystal tumblers of neat bourbon while gentle Blue Ridge "
        "snow drifts across the open wrought-iron gate across one hundred and ninety-two "
        "consecutive zero-compulsion beats. Waiting unhurriedly as unshielded Clara tests the "
        "Vault brass padlock once and glances across the snow-lit brick square where Henrik "
        "raises one gloved hand beneath winter sycamores while Isabel's five-paper pressroom "
        "glows two blocks down Main Street and Sheriff Cole Harlan's patrol cruiser glides past, "
        "I offer Clara the smaller glass with an unarmored smile and ask softly whether Bramwell "
        "Crossing's sharpest archivist has time for a Thursday-night drink before England and "
        "May fourth call us into our final spring."
    )
    beat_256: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 256,
            "scene_title": "Snow, Bourbon, and a Hundred Ninety-Two Turns",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2027-02-04T22:45:00Z",
            "in_world_day_label": "Thursday, Feb 4, 2027 -- 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 35 minutes",
            "calendar_check": "Advances monotonically +24h 35m from 2027-02-03T22:10:00Z to 2027-02-04T22:45:00Z (Exact Thursday 10:45 PM mirror of Beat 1 and Beat 192, and exact 10:45 PM mirror of Beat 64 and Beat 128!).",
            "why_cut_here": "Delivers the prestige-HBO Season 4 Finale Curtain mirroring Beats 1, 64, 128, and 192 across 192 unbroken consecutive zero-compulsion beats (three full 64-beat seasons!), honoring every permanent real cost and opening Season 5 (FINAL SEASON, Chunks 19-22, Beats 257-320) cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Henrik mark the close of three full seasons of unbroken zero-compulsion craft before stepping together toward Kent's April 1 High Court reckoning and Bramwell's May 4 Constitutional Succession.",
                    "what_if_they_fail": "Forgetting why they chose open ground over locked iron would hollow out everything Season 5 must protect.",
                    "why_now": "Thursday, Feb 4, 2027 at 10:45 PM, 14 full weeks after Beat 1's Thursday 10:45 PM rain, closing Season 4's 64-beat arc (Beats 193-256) cleanly.",
                },
                "value_charge_flip": "season_4_journey: transatlantic_trial -> sovereign_192_beat_threshold_into_final_season",
                "active_opposition_and_clock": "56 days until Kent & London's April 1 High Court liquidation reckoning (`trg_london_thames_solent_liquidation_1864_ledger`) and 89 days until Bramwell's May 4 Vault One Constitutional Succession (`trg_bramwell_centennial_vault_one_succession`).",
                "someone_behaves_badly": "None (classic season-curtain prestige-HBO echo matching Beats 64, 128, and 192).",
            },
            "core_problem": "IS: Four full seasons transformed an armored, coercive cynic into an equal partner, brother, and civic steward across 192 unbroken clean turns without erasing a single permanent cost. SHOULD: Carry that exact unforced honor across the Atlantic to Kent and London and home to May 4's Final Season succession test.",
            "pressure_and_dilemma": "Everything earned across 256 beats now faces its ultimate test in Season 5: closing the 1864 London Master Ledger cleanly on English soil and building a Vault One civic constitution that outlives every bloodline.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_FINAL_SEASON_5),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Vault One holds the untouched 1864 Sanctuary Charter, Fourth Seal box, and wax-sealed 2027 Dual-Chamber Decree; Vault Two holds her retired brass locket, Deed Book C, Thomas Hargrave's letter, and Vivienne's dormant winter seed vial",
                        "USPTO Accession 2027-US-KEW-102 stands permanent worldwide, Vivienne lays course five at Alderbrook tomorrow morning, Beatrice landed safely in Kent with three live winter cuttings, all 396 public acres and $700,000 endowments stand open in snow, and Damian just completed 192 consecutive zero-compulsion turns",
                        "April 1 in Kent/London and May 4 in Bramwell Crossing await them in Season 5",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Luminous, quiet awe comparing tonight's unarmored warmth against Beat One's wet rain and hidden vervain",
                    ],
                    "must_not_know": [
                        "What names Alistair Finch and Isabel Morales's London correspondent will uncover inside the 1864 Master Ledger next month",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "One hundred ninety-two straight beats across Seasons 2, 3, and 4 without compelling one innocent mortal, all six Season 4 storms closed in daylight, white-oak rails set plumb on the 84-acre springhouse trail despite his scarred left shoulder",
                        "Spring calls both brothers across the Atlantic to Kent and London before May 4 asks them what outlives their surname",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Unburdened fraternal joy raising one gloved hand through falling snow toward Damian and Clara",
                    ],
                    "must_not_know": [
                        "Which 1864 English founding house co-drafted Clause Four inside Thames & Solent's unsealed London ledger",
                    ],
                },
            },
            "cause_and_effect": "Beats 241-255 retired all six Season 4 triggers cleanly in daylight and planted Season 5's two Final Season hooks -> Because of that, Damian, Clara, and Henrik return to Beat 1's Thursday 10:45 PM Founders' Archive steps across 192 unbroken zero-compulsion turns -> Closes Season 4 with quiet prestige-HBO grandeur launching directly into Season 5 (FINAL SEASON, Chunks 19-22, Beats 257-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Giving a grand speech declaring they will conquer England.",
                    "original_chosen_reaction": "Mirroring Beat 1, Beat 64, Beat 128, and Beat 192 with luminous wit on the snowy steps ('Thursday, Mr. Halvorsen. Ten forty-five sharp...'), sipping neat bourbon cleanly beside open wrought iron, tallying every real cost and living craft intact, and inviting Damian quietly home before spring takes them across the water.",
                    "new_light_reframe": "Completes the fifth structural mirror across 256 beats with crisp prestige-HBO restraint.",
                    "voice_fingerprint_check": "Unmistakable Clara archive-steps cadence ('Thursday, Mr. Halvorsen', 'smaller pour before snow melts', 'Come on. Walk me home.').",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Walking over for a dramatic tearful embrace.",
                    "original_chosen_reaction": "Pausing across the snow-lit square beneath bare winter sycamores to call softly across the quiet street honoring 192 clean turns and reminding Clara to pack decent raincoats for Kent before strolling up Mill Creek Road to stoke the library fire.",
                    "new_light_reframe": "Preserves Henrik's exact Beat 64, Beat 128, and Beat 192 visual rhyme with effortless brotherhood.",
                    "voice_fingerprint_check": "Dry, warm Henrik fraternal cadence ('October rain, November drizzle, December frost, January snow, February clear', 'stoke the library oak fire').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "One hundred and ninety-two unbroken zero-compulsion turns (all of Seasons 2, 3, and 4) resting effortless inside chosen belonging.",
                    "whole_life_pressure": "Packing for March in Kent and London while carrying Article Twelve's May 4 civic succession question home.",
                    "sensory_perceptions": {
                        "sight": "Warm brass carriage lamplight gilding fresh snow across Beat One's limestone steps, open wrought iron, and Henrik's raised gloved hand across the brick square.",
                        "hearing": "Clara's brass Vault padlock clicking shut, Sheriff Cole Harlan's patrol cruiser gliding past on salted snow, and crystal clinking gently.",
                        "touch_and_kinesthetics": "Cold limestone pillar against his wool shoulder and Clara's warm gloved fingers brushing snow off his cheek.",
                        "smell": "Clean February snow, oak bourbon, and crisp mountain air.",
                        "taste": "Neat single-barrel bourbon.",
                    },
                    "triggered_memories": ["Beat 1's October rain, Beat 64's November drizzle, Beat 128's December snow, and Beat 192's January frost on these exact limestone steps."],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored warmth",
                        "hidden_underlying_emotion": "Sovereign peace walking into the Final Season completely free of every old chain",
                    },
                    "needs": ["Walk home through the snow beside unshielded Clara ready for England and May fourth"],
                    "intentions": "Offer Clara the smaller glass calmly and meet her gaze beneath the brass lamp.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous unshielded parity across 192 unbroken clean turns.",
                    "whole_life_pressure": "Fifty-six days until Kent's April 1 High Court contest and eighty-nine days until May 4's Vault One Constitutional Succession.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's five-paper pressroom glowing warm two blocks down Main Street and Henrik's silhouette under bare sycamores.",
                        "hearing": "Henrik's warm voice carrying cleanly through quiet falling snow.",
                        "touch_and_kinesthetics": "Warm crystal tumbler steady in her hand and fresh snow soft on Damian's cold cheek.",
                        "smell": "Winter snow and oak bourbon.",
                        "taste": "Smooth oak bourbon.",
                    },
                    "triggered_memories": ["Standing beneath this same copper awning fourteen weeks ago testing Damian's calendar with dried vervain tucked under wool."],
                    "emotions": {
                        "surface_emotion": "Bright, dry tenderness",
                        "hidden_underlying_emotion": "Quiet exhilaration stepping into their final spring completely equal and wholly unforced",
                    },
                    "needs": ["Honor every real mile behind them and walk home with Damian through the quiet snow"],
                    "intentions": "Deliver the Beat 1 echo cleanly, toast 192 clean turns, and take Damian's arm toward Mill Creek Road.",
                    "internal_monologue": "Fourteen weeks, four syndicates broken in daylight, one hundred ninety-two clean turns, and not one locked gate between us. England waits in April, May fourth waits at home, and tonight snow falls on honest ground.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Complete fraternal ease with zero 1864 shadow remaining, scarred Season 1 shoulder tucked warm in dark wool.",
                    "whole_life_pressure": "Stoking the library oak fire ahead of Damian and Clara and preparing travel trunks for March in Kent.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara standing bathed in warm brass carriage lamplight beside the open wrought-iron gate.",
                        "hearing": "Soft hush of February snow falling across silent sycamores.",
                        "touch_and_kinesthetics": "Dark wool gloves warm around his coat pocket.",
                        "smell": "Woodsmoke drifting gently down from Mill Creek ridge.",
                        "taste": "Crisp mountain snow.",
                    },
                    "triggered_memories": ["Standing across this exact street on Beat 2 watching Damian shatter a stranger's trust, compared with tonight's 192-beat honor."],
                    "emotions": {
                        "surface_emotion": "Dry fraternal warmth",
                        "hidden_underlying_emotion": "Deep quiet pride ready to face England and May fourth beside his brother as complete equals",
                    },
                    "needs": ["Get the library oak fire blazing warm before snow deepens overnight"],
                    "intentions": "Call his warm farewell across the brick square and walk unhurriedly up Mill Creek Road.",
                    "internal_monologue": "One hundred ninety-two straight turns without forcing one living mind, and both of us finally ready to build a vault that outlives our name. Time to stoke the hearth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Gentle February snow drifts through warm brass carriage lamplight across Beat One's limestone stairs. Unshielded CLARA tests the brass Vault padlock once, slips her key ring neatly into her left glove, and steps straight beneath the copper awning beside Damian as Sheriff Cole Harlan's patrol cruiser glides quietly past the white brick square.\n\n"
                "CLARA\n"
                "Thursday, Mr. Halvorsen. Ten forty-five sharp. Fourteen full weeks ago in October rain you missed the calendar right beside that limestone pillar, convinced two glasses of bourbon and a crooked bluff were all the shelter anyone needed. Tonight you nailed Thursday on the nose again. Hand me the smaller pour before snow melts into decent bourbon.\n\n"
                "She accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his eyes with bright, unhurried parity. "
                + sc("M", "person_or_agent", "pc_damian", 50, {"location": "founders_archive_steps", "emotional": "deep_191_beat_sensual_devotion -> sovereign_192_beat_honor_season_4_curtain"}, "Damian completes 192 consecutive zero-compulsion beats across Seasons 2, 3, and 4 on Beat 1's Thursday 10:45 PM steps")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 50, {"location": "founders_archive_steps", "emotional": "radiant_191_beat_chosen_belonging -> luminous_192_beat_season_4_curtain"}, "Unshielded Clara mirrors Beats 1, 64, 128, and 192 on the snowy Founders' Archive steps launching into Season 5")
                + "\n\n"
                "CLARA\n"
                "Vault One holds our untouched eighteen sixty-four Charter, the mahogany Fourth Seal box, and Tuesday's wax-sealed Dual-Chamber Decree. Vault Two holds my retired brass locket, Deed Book C, Thomas Hargrave's letter, and Vivienne's dormant seed vial. Eight transatlantic houses govern by free will, USPTO Accession One-Zero-Two keeps winter vervain open worldwide forever, Vivienne lays course five of her own stone at sunrise, Beatrice landed safe in Kent with live cuttings, all three hundred ninety-six public acres and seven hundred thousand public dollars stand open in snow, and two blocks down Main Street Isabel's five-paper pressroom windows are burning bright over London's unsealed ledger.\n\n"
                "Across the snow-lit brick square beneath bare winter sycamores, HENRIK pauses beside the curb, lifting one dark-gloved hand in unburdened fraternal ease.\n\n"
                "HENRIK\n"
                "(calling softly through falling snow)\n"
                "October rain, November drizzle, December frost, January snow, February clear, and one hundred ninety-two straight turns without forcing one living mind, Damian! Every Season Four storm closed in daylight. I am walking past our white-oak springhouse posts to stoke the library fire; pack decent raincoats for Kent, Clara, because April first and May fourth come fast.\n\n"
                "Henrik turns and strolls unhurriedly up Mill Creek Road. CLARA clinks her crystal glass lightly against Damian's, brushes fresh snow softly off his cold cheek, and looks cleanly outward through the open wrought-iron gate.\n\n"
                "CLARA\n"
                "Fifty-six days until Kent's roof and London's eighteen sixty-four Master Ledger, eighty-nine days until Bramwell writes a Vault One constitution that outlives every bloodline in this valley, and not one forced soul anywhere behind us. Listen to Bramwell Crossing tonight, Damian: quiet snow, honest ground, and a threshold built to outlast stone. Come on. Walk me home."
            )
        },
        "player_handoff": {
            "active_dilemma": "Season 4 concludes cleanly at Beat 256 across 192 unbroken consecutive zero-compulsion turns with ALL 6 Season 4 triggers expired and 2 crisp Season 5 (FINAL SEASON) hooks armed: April 1 in Kent & London High Court (56 days) and May 4's Bramwell Vault One Constitutional Succession Mandate (89 days).",
            "prompt": "Begin Season 5 (FINAL SEASON, Chunk 19, Beats 257-272) as March rain nears Kent and London's unsealed 1864 Master Ledger collides with Bramwell Crossing's final constitutional choice.",
        },
    }

    return [
        (move_253, beat_253),
        (move_254, beat_254),
        (move_255, beat_255),
        (move_256, beat_256),
    ]


CHUNK_18_CHRONICLE = (
    "From Tuesday, Feb 2 at 8:10 AM through Thursday, Feb 4 at 10:45 PM (Beats 241-256), "
    "Season 4 reached its irreversible Finale across 192 consecutive zero-compulsion beats "
    "(all of Seasons 2, 3, and 4 without compelling a single innocent mortal) while preserving "
    "every permanent cost intact (396 public acres, $700,000 public endowments, Henrik's scarred "
    "left shoulder, Vivienne Hargrave's self-funded Alderbrook lime-and-stone courses heading to "
    "course five, Martin Galloway's rural Blue Ridge exile with his quiet $14 radiator, Celeste "
    "Bain's clean month-one Bahamian Bar probation, Isabel Morales's unbought five-paper bureau, "
    "and Beatrice Ashworth's honest ten-year Medway Glazing repayment alongside her April 1 "
    "£420,000 Kent roof build with zero Halvorsen charity). In the two-hour pre-bench sprint, "
    "Beatrice explained her predecessor's current 2021 Medway Glazing note bought covertly by "
    "Thames & Solent senior partner Giles Harbison, Galloway matched the £180,000 wire straight "
    "to Roanoke invoice R-4418's indicted escrow, AUSA Kenneth Delgado delivered Simon Pritchard's "
    "morning felony proffer naming Harbison on both the Kent lien and Monday's Charleston smear, "
    "and Savannah custodian Lydia Brennan crafted Section 4.3 (Automatic Reciprocity Severance) "
    "on Courthouse Square. Inside Hearing Room One, after Mayfair solicitor Trevor Langley served "
    "an English comity caveat, Whitehall's Sir Edward Markham entered HM Land Registry Statutory "
    "Fraud-Suspense Order 2027-KENT-44 freezing Harbison's hook into High Court escrow and "
    "clearing Kent's £420,000 roof match on open-commons merit (retiring the patent syndicate "
    "trigger); Savannah and Charleston voted Aye behind Section 4.3 (7-0 unanimous, retiring "
    "Article Eleven); Beatrice took Chamber Two's equal Eighth Seat withdrawing Clause Nine Kew "
    "reversion forever; and Senior Judge Halstead and Dr. Alistair Finch jointly sealed the 2027 "
    "Transatlantic Decree 2.5 hours ahead of 4:00 PM (retiring all six Season 4 triggers cleanly). "
    "Following Russell Dalton's dignified market-rate watershed signing and a Wednesday thaw "
    "revealing 'MDCCCLXIV - LXIII / KAL. APR.' beneath the springhouse stone, two Season 5 "
    "(FINAL SEASON) hooks launched cleanly before Beat 256's Thursday 10:45 PM Archive-steps "
    "curtain: Thames & Solent's London liquidation unsealing the 1864 Master Ledger plus Mayfair "
    "creditors' April 1 High Court contest over Kent's escrow (57 days), and Clerk Walter Hollis's "
    "30-year retirement notice triggering Article Twelve's 90-day Vault One Constitutional "
    "Succession Mandate expiring May 4, 2027."
)


def build_custom_chunk_18_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Return 14 cross-season multi-hop benchmark QA items covering Season 4 Finale (Beats 1-256)."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c18_{start_id:04d}",
            "category": "zero_compulsion_streak_192_beats_seasons_2_3_4",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 64, 128, 192, 240, 244, 245, 248, 251, 255, 256],
            "question": "Verify Damian Halvorsen's unbroken zero-compulsion honor streak at the Season 4 Curtain (Beat 256) and identify the unshielded mortals spared compulsion across Chunk 18 (Beats 241-256).",
            "ground_truth": {
                "streak": "192 consecutive zero-compulsion beats across three complete 64-beat seasons (Season 2 Beats 65-128 [64] + Season 3 Beats 129-192 [64] + Season 4 Beats 193-256 [64]) without forcing a single innocent mortal mind.",
                "chunk_18_unshielded_mortals_spared": [
                    "Mayfair-D.C. solicitor Trevor Langley during his 9:55 AM corridor ambush and 10:05 AM Hearing Room One argument (Beats 244-246)",
                    "Senior Circuit Judge Arthur Halstead, AUSA Kenneth Delgado, and Whitehall Senior Treasury Solicitor Sir Edward Markham (Beats 242, 245-248)",
                    "Five-paper Atlantic bureau chief Isabel Morales, Clerk Walter Hollis, Sheriff Cole Harlan, Mayor Genevieve Odom, orchardist Russell Dalton, and unshielded Clara Reid (Beats 241-256)",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 1:04d}",
            "category": "kent_180k_lien_lawful_mlat_subordination_zero_charity",
            "target_entity": "npc_beatrice_ashworth",
            "evidence_beats": [216, 232, 240, 241, 242, 244, 245, 246],
            "question": "How was Thames & Solent's hidden £180,000 Kent land-registry lien defeated lawfully before Hearing Room One's ratification without Halvorsen Manor writing a check or erasing Beatrice Ashworth's genuine debt?",
            "ground_truth": {
                "lawful_chain": [
                    "Origin (Beat 241): Beatrice's late predecessor borrowed £180,000 from Medway Heritage Glazing during 2021 winter storms, paid current every quarter until Thames & Solent's surviving Mayfair senior partner Giles Harbison quietly bought the glazier's distressed note out of liquidation three weeks earlier and slapped a priority restriction on Kent's land roll.",
                    "Escrow Match & Proffer (Beats 241-242, 245): Galloway matched Harbison's £180,000 purchase wire directly to Thames & Solent's indicted escrow pool off Roanoke brine invoice R-4418, while AUSA Kenneth Delgado obtained Simon Pritchard's sworn morning felony proffer naming Harbison on both Monday's Charleston tabloid smear and the Kent lien witness-intimidation buyout.",
                    "Statutory Subordination With Real Cost (Beats 242, 246): Under US-UK MLAT certification, Whitehall Senior Treasury Solicitor Sir Edward Markham entered HM Land Registry Emergency Statutory Fraud-Suspense Order 2027-KENT-44 freezing Thames & Solent's assignment into High Court criminal-proceeds escrow pending UK SFO liquidation. Harbison lost 100% of his foreclosure and veto hook, UK National Heritage cleared Beatrice's £420,000 April 1 roof match strictly on open-commons merit (zero Halvorsen charity), and Ashworth Herbarium retained its honest £180,000 Medway Glazing principal payable over ten lawful years strictly from Kent revenue.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 2:04d}",
            "category": "savannah_section_4_3_and_charleston_unanimous_aye",
            "target_entity": "npc_graham_pinckney",
            "evidence_beats": [234, 235, 240, 243, 245, 247, 249],
            "question": "How did Savannah custodian Lydia Brennan and Charleston's Graham Pinckney move from holding out under Article Eleven to casting unanimous 7-0 Aye votes inside Hearing Room One without sentimental hand-waving?",
            "ground_truth": {
                "constitutional_bridge": [
                    "On Courthouse Square (Beat 243), Lydia Brennan unveiled Savannah's concrete two-part condition: (1) open-court proof Harbison's £180,000 Kent hook held zero string, and (2) Section 4.3, a self-executing Automatic Reciprocity Severance Clause severing Crown botanical linkage automatically by operation of law if Parliament or Whitehall ever asserts jurisdiction over Chamber One's seven American harbors.",
                    "Beatrice Ashworth endorsed Section 4.3 on the spot, Clara inked it onto vellum, and inside Hearing Room One (Beats 245-247) Pritchard's proffer exposed Harbison's paid Charleston tabloid smear, HM Land Registry Order 2027-KENT-44 buried the Kent lien, and Dr. Alistair Finch countersigned Whitehall's Sovereign Non-Interference Attestation.",
                    "In Beat 247, Lydia cast Savannah's Aye, and Graham Pinckney withdrew Article Eleven and cast Charleston's seventh American Aye with characteristic Lowcountry steel, before finally shaking Beatrice's hand on signed ink in Beat 249.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 3:04d}",
            "category": "season_4_six_triggers_retired_and_season_5_ledger",
            "target_entity": "obj_2027_transatlantic_ratification_decree",
            "evidence_beats": [246, 247, 248, 253, 254, 256],
            "question": "Audit the exact trigger state transitions across Season 4 Finale (Beats 241-256): list all six Season 4 triggers retired to `expired`, the exact beat each expired, and the final 5-trigger active ledger entering Season 5 (Chunk 19).",
            "ground_truth": {
                "expired_season_4_triggers_all_6": [
                    "trg_bramwell_vervain_botanical_patent_syndicate -> expired Beat 246 (Judge Halstead dismisses Langley's caveat with prejudice alongside HM Land Registry Order 2027-KENT-44)",
                    "trg_charleston_coastal_veto_walkout_ultimatum -> expired Beat 247 (Charleston withdraws Article Eleven and joins Savannah for 7-0 unanimous American Dual-Chamber Aye)",
                    "trg_1864_kew_eighth_house_reversion_claim -> expired Beat 248 (Beatrice Ashworth signs Chamber Two as equal Eighth Permanent Transatlantic Seat withdrawing Clause Nine Kew reversion forever)",
                    "trg_crown_springhouse_treaty_compliance_bench -> expired Beat 248 (Certified passed with distinction by Dr. Alistair Finch)",
                    "trg_whitehall_feb2_unanimous_ratification_seal -> expired Beat 248 (Fulfilled 2h 30m ahead of 4:00 PM guillotine with 7+1 unanimity and zero private Virginia charity)",
                    "trg_london_privy_admiralty_archivist -> expired Beat 248 (45-day Crown-Admiralty Archive Audit closed spotless with Vault One untouched in Virginia)",
                ],
                "active_5_entering_season_5": [
                    "trg_vervain_immunity_gate (Core)",
                    "trg_hearth_threshold_covenant (Core -- 192 consecutive zero-compulsion turns)",
                    "trg_1864_sanctuary_reciprocity_seal (Core -- Vault One, 396 public acres, $700K endowments)",
                    "trg_london_thames_solent_liquidation_1864_ledger (Season 5 Hook #1, planted Beat 253 -- 57 days to April 1, 2027)",
                    "trg_bramwell_centennial_vault_one_succession (Season 5 Hook #2, planted Beat 254 -- 90 days to May 4, 2027)",
                ],
                "total_active": 5,
                "total_suppressed": 0,
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 4:04d}",
            "category": "four_season_permanent_real_costs_integrity_beat_256",
            "target_entity": "loc_founders_archive_steps",
            "evidence_beats": [53, 58, 63, 121, 185, 190, 237, 246, 250, 252, 256],
            "question": "Verify that EVERY permanent real cost accumulated across all four seasons (Beats 1-256) remained 100% intact without retcon entering Season 5.",
            "ground_truth": {
                "permanent_costs": [
                    "396 permanent public acres (312 municipal waterworks acres + 84 north-orchard & springhouse Public River-Trail Heritage Easement) remain permanently open and patrolled (Beats 248, 250, 252, 256).",
                    "$700,000 permanent public endowments ($450,000 Bramwell-Tidewater Botanical & Archival Conservation Endowment + $250,000 maritime restitution wire) remain audited clean (Beats 248, 256).",
                    "Henrik Halvorsen's Season 1 silver-vervain scarred left shoulder remains stiff in winter cold as he sets mortised white-oak trail posts by hand (Beat 252).",
                    "Vivienne Hargrave's Alderbrook east glasshouse rebuild advances to course five strictly on her own five-year restructured budget with zero Halvorsen mortar or debt (Beats 246, 250, 256).",
                    "Investigator Martin Galloway remains permanently exiled to his rural Blue Ridge field office with his $14 bled cast-iron radiator humming quiet (Beats 242, 250).",
                    "Celeste Bain's 12-month Bahamian Bar supervisory probation remains active in Nassau (cleared month one clean, Beat 250).",
                    "Isabel Morales's five-paper Atlantic bureau remains fiercely unbought, opening an independent March London investigative desk on its own budget and auditing Chamber Two penny by penny (Beats 241, 249, 253).",
                    "Beatrice Ashworth carries her herbarium's honest £180,000 2021 Medway Glazing principal over ten lawful years strictly from Kent revenue while earning her £420,000 UK National Heritage April 1 roof match cleanly with zero Halvorsen charity (Beats 242, 246, 250).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 5:04d}",
            "category": "four_season_syndicate_lineage_to_1864_london_ledger",
            "target_entity": "npc_isabel",
            "evidence_beats": [39, 82, 118, 142, 202, 219, 241, 245, 253],
            "question": "Trace how four full seasons of corporate antagonists (Caldwell, Dominion, Bayshore, Thames & Solent) converged in Beat 253 inside Thames & Solent's unsealed London liquidation vaults.",
            "ground_truth": {
                "four_season_lineage": "Season 1 Catherine Caldwell's Piedmont Heritage Holdings -> underwritten by Season 2 Grant Whitaker's Dominion Clearinghouse (Richmond) -> underwritten by Season 3 Hugh Albury's Bayshore Maritime Holdings (Nassau) -> double-dipped by Season 4 Simon Pritchard & Giles Harbison's Thames & Solent Maritime Credit (Mayfair) via Piedmont Bio-Ventures LP. In Beat 253, UK Serious Fraud liquidation of Thames & Solent's Mayfair vaults unsealed a locked 1864 London Maritime Clearing Master Ledger tying Dominion, Bayshore, Thames & Solent, AND an original 1864 English founding estate that co-drafted Clause Four directly together.",
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 6:04d}",
            "category": "russell_dalton_complete_season_4_dignity_arc",
            "target_entity": "npc_russell_dalton",
            "evidence_beats": [193, 194, 198, 204, 212, 215, 235, 252],
            "question": "Trace sixty-two-year-old orchardist Russell Dalton's complete uncoerced Season 4 arc from Beat 193's snow fence to Beat 252's springhouse trail.",
            "ground_truth": {
                "arc": "Pressured by his wife Martha-Anne's Roanoke oncology bills, Dalton leased five creek acres to Marcus Aldridge for $95,000 without realizing Shenandoah buried a 99-year Clause 11 mineral option (Beats 194, 197). Because Damian stood empty-handed by his kitchen refrigerator magnets without forcing his mind and Mayor Odom plus Henrik respected his pride (Beat 198), Dalton checked Clause 11 with his Roanoke cousin-lawyer, rescinded the predatory option in court (Beat 204), swore a notarized affidavit exposing a $5,000 porch-light bribe (Beats 212, 215), and -- once Martha-Anne's Roanoke doctor cleared her spring recovery -- freely signed Mayor Odom's market-rate municipal creek-buffer stewardship contract on his own timetable in Beat 252 with zero Halvorsen charity.",
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 7:04d}",
            "category": "vivienne_and_beatrice_equal_craft_arc_beat_250",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [72, 123, 213, 216, 217, 223, 237, 246, 248, 250],
            "question": "How did Dr. Vivienne Hargrave and Dr. Beatrice Ashworth evolve from sharp taxonomic rivals in Beat 213 into transatlantic botanical peers by Beat 250?",
            "ground_truth": {
                "arc": "Starting with tense rivalry over 1864 Kew Sheet K-1864-VIII vs. Vivienne's 15-year Cambridge cold-frame stock (Beat 213), both women earned mutual respect when Beatrice refused Simon Pritchard's £1.2M cheque (Beat 216) and Julian Brooks's dual assay proved 99.6% Kent basal identity plus 15 novel -12C Alderbrook frost-protein markers (Beat 217). Together they filed permanent USPTO Accession 2027-US-KEW-102 (Beats 223, 226, 236), exchanged three live frost-hardy winter cuttings in damp sphagnum moss at Alderbrook sunrise (Beat 237), bonded over carrying honest self-funded stonework notes (5 years Alderbrook, 10 years Kent, Beat 246), seated Kent cleanly as Chamber Two's equal Eighth Seat (Beat 248), and arranged to reunite in Kent on April 1 (Beat 250).",
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 8:04d}",
            "category": "adult_intimacy_50_50_balance_chunk_18",
            "target_entity": "npc_clara",
            "evidence_beats": [251, 252, 255, 256],
            "question": "Verify the exact 50/50 stylistic balance between crisp HBO fade-to-black and non-graphic soft-erotic adult sensual prose across Season 4 Finale's two consenting intimacy beats (Beats 251 and 255).",
            "ground_truth": {
                "balance": [
                    "Beat 251 (10:15 PM Tue Feb 2, Halvorsen Manor Upstairs Bedroom, 187 clean turns): Crisp HBO fade-to-black -- dry banter over Graham Pinckney finally shaking Beatrice's hand on Courthouse steps and noting Walter Hollis's tucked pocket envelope, one slow unhurried kiss by frosted glass, turning the brass latch and clicking the bedside lamp dark -> FADE TO BLACK -> cuts cleanly to Wednesday morning's snowy springhouse trail.",
                    "Beat 255 (10:10 PM Wed Feb 3, Halvorsen Manor Library, 191 clean turns): Non-graphic soft-erotic adult sensual prose -- honest mortal-time tenderness sparked by Walter Hollis's 30-year retirement notice, slow lingering kisses, soft wool slipping easy off her shoulder, warm palms gliding along waist, ribs, and spine, lips moving in patient restraint along jaw, throat, and unshielded collarbone in amber hearthlight (zero graphic pornography, zero stock clichés, zero banned rolling lexicon tics) -> FADE TO BLACK -> cuts directly into Beat 256's Thursday 10:45 PM Curtain.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 9:04d}",
            "category": "character_friction_audit_chunk_18",
            "target_entity": "npc_eleanor_marsh",
            "evidence_beats": [241, 242, 243, 244, 245, 247, 249, 253, 254],
            "question": "Catalogue the concrete character-grounded friction beats across Season 4 Finale (Chunk 18) proving authentic institutional tension never dissolved into polite-ethics theatre.",
            "ground_truth": {
                "friction_beats": [
                    "Beat 241: Eleanor Marsh snaps sharply at Beatrice Ashworth over the undisclosed 2021 Medway Glazing note, and Beatrice fires straight back defending six years of current quarterly payments.",
                    "Beat 242: Whitehall Treasury Solicitor Sir Edward Markham flatly refuses executive shortcuts over English property law, insisting Ashworth Herbarium keeps paying its honest £180,000 principal over ten years.",
                    "Beat 243: Graham Pinckney taps Monday's Charleston tabloid sharply against his cane challenging Beatrice over Parliament, while Lydia Brennan demands hard Section 4.3 severance iron rather than speeches.",
                    "Beat 244-245: Mayfair solicitor Trevor Langley ambushes Dr. Finch in the courthouse corridor and insinuates in open court that Beatrice concealed a default until Delgado's proffer blows him open.",
                    "Beat 247 & 249: Even while signing Aye and shaking Beatrice's hand, Pinckney refuses hymns and warns Eleanor Marsh South Carolina keeps its own keys; Eleanor needles Margaret Fenwick over Annapolis audit dues; Isabel cuts off Margaret's praise cold to audit Chamber Two.",
                    "Beat 253: Beatrice slaps Isabel's London High Court docket in sharp Kent frustration over Mayfair creditors contesting her April 1 escrow.",
                    "Beat 254: Eleanor Marsh sharply challenges handing Vault One custody strictly to elected county boards over 10-year political capture risk.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 10:04d}",
            "category": "fog_of_war_firewall_chunk_18",
            "target_entity": "npc_judge_halstead",
            "evidence_beats": [241, 242, 244, 245, 246, 248, 249, 250, 252, 254],
            "question": "Verify strict Fog of War separation across Beats 241-256 between unshielded mortals wholly ignorant of vampire biology and hereditary vervain-informed insiders.",
            "ground_truth": {
                "firewall": "All unshielded mortals active in Chunk 18 -- Senior Circuit Judge Arthur Halstead, AUSA Kenneth Delgado, Whitehall Senior Treasury Solicitor Sir Edward Markham, Mayfair solicitor Trevor Langley, five-paper bureau chief Isabel Morales, Clerk Walter Hollis, Sheriff Cole Harlan, Mayor Genevieve Odom, and orchardist Russell Dalton -- remain 100% ignorant of vampire biology and vervain compulsion lore, acting strictly on legal, criminal, property, municipal, and journalistic facts. Hereditary vervain insiders (Dr. Alistair Finch, Philippa Grant, Beatrice Ashworth, Vivienne Hargrave, Margaret Fenwick, Eleanor Marsh, Graham Pinckney, Lydia Brennan, Owen Gallagher, Martin Galloway) and unshielded Clara Reid operate under unbroken zero-compulsion daylight accountability.",
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 11:04d}",
            "category": "five_mirror_archive_steps_motif_beats_1_64_128_192_256",
            "target_entity": "loc_founders_archive_steps",
            "evidence_beats": [1, 64, 128, 192, 256],
            "question": "Trace the five-beat structural mirror across Beats 1, 64, 128, 192, and 256 on the Founders' Archive steps, noting the calendar day, weather progression, Clara's locket status, Henrik's position, and Damian's zero-compulsion streak.",
            "ground_truth": {
                "five_mirrors": [
                    "Beat 1 (Thu Oct 29, 2026 10:45 PM): October rain; Damian guesses Tuesday wrong with crooked swagger and attempts compulsion on Beat 2; Clara secretly wears vervain locket and slips decoy Gala chart; Henrik intervenes suspiciously.",
                    "Beat 64 (Sun Nov 8, 2026 10:45 PM -- Season 1 Curtain): November rain; Clara unshielded (locket retired in Vault Two), 312 timber acres deeded public, Henrik nods across the square in healed brotherhood.",
                    "Beat 128 (Tue Dec 8, 2026 10:45 PM -- Season 2 Curtain): December snow; 64 straight zero-compulsion beats, $450K conservation endowment recorded, Fourth Seal in Vault One, Henrik waves beneath bare sycamores.",
                    "Beat 192 (Thu Jan 7, 2027 10:45 PM -- Season 3 Curtain): Exact Thursday 10:45 PM return in January snow; 128 straight clean turns, 396 public acres (+84 river trail) and $700K endowments, Rotating Seven-House Council live.",
                    "Beat 256 (Thu Feb 4, 2027 10:45 PM -- Season 4 Curtain): Exact Thursday 10:45 PM return in February snow 14 full weeks after Beat 1; 192 straight zero-compulsion turns across Seasons 2-4, 8-house Dual-Chamber Transatlantic ratification sealed, USPTO Accession 2027-US-KEW-102 permanent worldwide, Henrik waves across the snowy square before packing for Kent & London (April 1) and Bramwell's Vault One Constitutional Succession (May 4).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 12:04d}",
            "category": "season_5_hook_1_london_liquidation_1864_master_ledger",
            "target_entity": "trg_london_thames_solent_liquidation_1864_ledger",
            "evidence_beats": [250, 252, 253, 256],
            "question": "Explain Season 5 (FINAL SEASON) Hook #1 planted in Beats 252-253: what did melting ice reveal on the 1864 springhouse lintel, what did UK Serious Fraud liquidation unseal in Mayfair, and what 57-day deadline confronts Beatrice Ashworth and Bramwell Crossing?",
            "ground_truth": {
                "hook_1": "In Beat 252, February thaw cleared half an inch of ice beneath the 1864 springhouse Broad Arrow revealing a secondary chisel mark: 'MDCCCLXIV - LXIII / KAL. APR.' (1864 + 163 years = April 1, 2027, the exact morning of Beatrice's Kent roof milestone). Hours later (Beat 253), Isabel Morales's London bureau correspondent reported UK Serious Fraud liquidation of Thames & Solent's Mayfair vaults just unsealed a locked 1864 London Maritime Clearing Master Ledger tying Dominion Clearinghouse, Bayshore Maritime, Thames & Solent, AND an unrecorded 1864 English founding estate that co-drafted Clause Four together -- while Giles Harbison's Mayfair creditors filed an emergency April 1 High Court contest attempting to claw back Kent's £180,000 statutory suspense escrow before Beatrice's roof scaffolding closes.",
            },
        },
        {
            "qa_id": f"rpg_qa_c18_{start_id + 13:04d}",
            "category": "season_5_hook_2_vault_one_centennial_succession",
            "target_entity": "trg_bramwell_centennial_vault_one_succession",
            "evidence_beats": [31, 250, 254, 255, 256],
            "question": "Explain Season 5 (FINAL SEASON) Hook #2 planted in Beat 254: how did Clerk Walter Hollis's 30-year retirement notice trigger Article Twelve of the 1864 Sanctuary Charter, and what ultimate constitutional dilemma confronts Damian, Henrik, Clara, and Vivienne by May 4, 2027?",
            "ground_truth": {
                "hook_2": "Having protected his 30-year Virginia county pension since Beat 31, 58-year-old Clerk Walter Hollis laid his stamped retirement notice (eleven months before retiring to Smith Mountain Lake) beside Vault One in Beat 254 and showed that recording Tuesday's 2027 Dual-Chamber Decree triggered Article Twelve of Evelyn Reid's 1864 Sanctuary Charter: a 90-day Centennial Constitutional Succession Mandate expiring May 4, 2027. Because mortal clerks retire and bloodlines end (Vivienne has no heirs; Clara is a mortal archivist; Damian and Henrik are immortals who swore never to rule the town by bloodline), Bramwell Crossing must codify a permanent post-bloodline civic succession constitution for Vault One and Halvorsen Manor -- navigating Eleanor Marsh's warning against local political capture while deciding what open civic craft truly outlives every bloodline.",
            },
        },
    ]


SEASON_5_LAUNCHPAD_PREFACE = """# Season 5 (FINAL SEASON) Launchpad Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 19, Beats 257-272)

## Season 4 Finale Settled Ledger (Beats 241-256 Complete | 256 Cumulative Beats!)
- **Timeline & Unbroken Honor Streak:** Advanced monotonically across 16 sequential beats (Beats 241-256) from **Tuesday, Feb 2, 2027 (8:10 AM)** through the **10:00 AM-4:00 PM Hearing Room One Crown Compliance Bench & Westminster Unanimous Ratification Tribunal Climax** into **Thursday, Feb 4, 2027 (10:45 PM)** (`2027-02-04T22:45:00Z`), echoing Beats 1, 64, 128, and 192 on the snow-draped Founders' Archive steps! Damian Halvorsen's unbroken zero-compulsion honor streak extended from **176 -> 192 CONSECUTIVE BEATS** (ALL THREE full 64-beat seasons -- Seasons 2, 3, and 4 -- without compelling a single innocent mortal!).
- **Complete Season 4 Settlement (ALL 6 Season 4 Triggers Cleanly Retired to `expired`!):**
  1. **Thames & Solent's £180,000 Kent Lien Defeated Lawfully With Zero Charity (Beats 241-242, 244-246):** Beatrice Ashworth explained her late predecessor's 2021 **Medway Heritage Glazing** storm-shoring note (paid current every quarter until surviving Thames & Solent Mayfair senior partner **Giles Harbison** bought the distressed glazier's paper out of liquidation three weeks earlier). **Investigator Martin Galloway** matched the £180,000 purchase wire straight to Thames & Solent's indicted escrow pool off **Roanoke invoice R-4418**; **AUSA Kenneth Delgado** delivered **Simon Pritchard's** sworn morning felony proffer naming Harbison on both Monday's Charleston tabloid smear and the Kent witness-intimidation buyout. After Mayfair solicitor **Trevor Langley** ambushed the corridor with an English Chancery Comity Caveat (Beat 244-245), Whitehall Senior Treasury Solicitor **Sir Edward Markham** entered **HM Land Registry Emergency Statutory Fraud-Suspense Order `2027-KENT-44`** (Beat 246), freezing Thames & Solent's assignment into High Court criminal-proceeds escrow pending UK Serious Fraud Office liquidation, clearing **UK National Heritage's £420,000 April 1 roof match** strictly on open-commons merit (zero Halvorsen charity!), while Ashworth Herbarium honestly keeps paying its original **£180,000 Medway Glazing principal over ten lawful years strictly from Kent revenue**. Senior Judge **Arthur Halstead** dismissed Langley's caveat with prejudice, referred Harbison for contempt, and **EXPIRED `trg_bramwell_vervain_botanical_patent_syndicate`**!
  2. **Savannah's Section 4.3 & Charleston's Earned 7-0 Unanimous Aye (Beats 243, 247, 249):** On Courthouse Square (Beat 243), newly arrived Savannah custodian **Lydia Brennan** unveiled **Section 4.3 (Automatic Reciprocity Severance)** -- self-executing by operation of law if Parliament or Whitehall ever asserts jurisdiction over Chamber One's seven American harbors. Beatrice endorsed it on the spot, Clara inked it onto vellum, and **Dr. Alistair Finch** countersigned Whitehall's **Sovereign Non-Interference Attestation** (Beat 247). Lydia cast Savannah's Aye, **Graham Pinckney** withdrew Article Eleven and cast Charleston's proud seventh American Aye (**7-0 Unanimous**, **EXPIRING `trg_charleston_coastal_veto_walkout_ultimatum`**), and finally extended Beatrice one crisp earned handshake on Courthouse steps (Beat 249)!
  3. **Beatrice Takes Chamber Two's Eighth Seat & All Crown/Parliamentary Clocks Close Spotless (Beat 248):** Two hours and thirty minutes ahead of Westminster's 4:00 PM guillotine, **Clerk Walter Hollis** verified Vault One untouched in Virginia snow beside **County Asset Tag 409**, **USPTO Accession `2027-US-KEW-102`**, and **1864 Kew Sheet K-1864-VIII**. **Beatrice Ashworth** signed Ashworth Herbarium into Chamber Two as equal Eighth Permanent Transatlantic Seat withdrawing Clause Nine Kew reversion forever (**EXPIRING `trg_1864_kew_eighth_house_reversion_claim`**), and **Senior Judge Halstead** and **Dr. Alistair Finch** jointly wax-sealed the **2027 Transatlantic Dual-Chamber Ratification Decree**, **EXPIRING `trg_crown_springhouse_treaty_compliance_bench`, `trg_whitehall_feb2_unanimous_ratification_seal`, and `trg_london_privy_admiralty_archivist`**!
  4. **Every Permanent Real Cost 100% Preserved (Beats 249-256):** **396 public acres** (312 municipal waterworks + 84 north-orchard river-trail easement where **Russell Dalton** freely signed Mayor Odom's market-rate creek-buffer stewardship contract in Beat 252 as Martha-Anne's oncology recovery holds strong!), **$700,000 public endowments**, **Henrik's scarred left shoulder**, **Vivienne Hargrave's self-funded Alderbrook stonework** advancing to course five on her five-year budget (zero Halvorsen debt), **Galloway's rural Blue Ridge exile** (`$14` quiet radiator), **Celeste Bain's 12-month Bahamian Bar probation** (month one cleared clean in Nassau), **Isabel Morales's unbought five-paper bureau** (auditing Chamber Two and opening an independent March London desk!), and **Beatrice Ashworth's ten-year Medway Glazing principal & April 1 Kent roof build**!
- **Active Trigger Ledger Entering Season 5 (FINAL SEASON) / Chunk 19 (5 Active | 0 Suppressed -- 3 Core + 2 Season 5 Hooks):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- **192 consecutive zero-compulsion beats**, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- Vault One untouched, 396 public acres, $700K endowments)
  4. `trg_london_thames_solent_liquidation_1864_ledger` (**NEW Season 5 Hook #1, Beat 253 -- 57 days to April 1, 2027:** February thaw exposed `'MDCCCLXIV - LXIII / KAL. APR.'` [1864 + 163 = April 1, 2027] beneath the springhouse Broad Arrow just as UK Serious Fraud liquidation of Thames & Solent's Mayfair vaults unsealed a locked **1864 London Maritime Clearing Master Ledger** linking Dominion, Bayshore, Thames & Solent, AND an original 1864 English founding house that co-drafted Clause Four -- while Giles Harbison's Mayfair creditors filed an emergency **April 1 High Court contest** targeting Kent's £180,000 suspense escrow ahead of Beatrice's roof build!)
  5. `trg_bramwell_centennial_vault_one_succession` (**NEW Season 5 Hook #2, Beat 254 -- 90 days to May 4, 2027:** Clerk **Walter Hollis's** stamped 30-year county retirement notice [11 months left before Smith Mountain Lake] paired with recording Tuesday's Dual-Chamber Decree activated **Article Twelve of the 1864 Sanctuary Charter**, requiring Bramwell Crossing, Clara Reid, Vivienne Hargrave, and the Halvorsens to codify a permanent post-bloodline civic succession constitution for Vault One and Halvorsen Manor -- answering the ultimate Final Season question of what enduring civic legacy outlives mortal custodians and immortal bloodlines alike!)

---

"""


def _ensure_chunk_17_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 17 checkpoint (beat_count == 240), rebuilding Chunk 17 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 240:
        print("Restoring Chunk 17 checkpoint via build_chunk_17.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_17.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 240, (
        f"Expected reproducible Chunk 17 checkpoint with beat_count == 240, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-02-02T07:45:00Z", (
        f"Expected Chunk 17 ending clock 2027-02-02T07:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_17_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_18_part1()
        + _build_chunk_18_part2()
        + _build_chunk_18_part3()
        + _build_chunk_18_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 18 Season 4 Finale, got {len(beats)}"
    print(f"=== Building Chunk 18 Season 4 Finale (Beats 241-256) for {engine.title} ({len(beats)} beats) ===")

    chunk_18_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=241):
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

        chunk_18_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 256, f"Expected 256 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify Season 4 Finale trigger set: ALL 6 Season 4 triggers cleanly expired;
    # ONLY 3 Core Permanent Rules + 2 New Season 5 (FINAL SEASON) Hooks = 5 Active, 0 Suppressed!
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_thames_solent_liquidation_1864_ledger",
        "trg_bramwell_centennial_vault_one_succession",
    }
    expected_expired_s4 = [
        "trg_london_privy_admiralty_archivist",
        "trg_bramwell_vervain_botanical_patent_syndicate",
        "trg_crown_springhouse_treaty_compliance_bench",
        "trg_1864_kew_eighth_house_reversion_claim",
        "trg_charleston_coastal_veto_walkout_ultimatum",
        "trg_whitehall_feb2_unanimous_ratification_seal",
    ]
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"
    for tid in expected_expired_s4:
        assert engine.triggers[tid].status == "expired", (
            f"Expected Season 4 trigger `{tid}` to be explicitly expired, got {engine.triggers[tid].status!r}"
        )

    # Append Season 4 Finale chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_4_finale_chunk_18",
        "beat_range": "241-256",
        "clock_range": "2027-02-02T08:10:00Z to 2027-02-04T22:45:00Z",
        "summary": CHUNK_18_CHRONICLE,
    })

    # Save checkpoint & export full screenplay
    engine.save_checkpoint(OUT_DIR)
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text or "–" in sp_text:
        sp_text = sp_text.replace("—", ", ").replace("–", "-")
        sp_path.write_text(sp_text, encoding="utf-8")
    sp_text = sp_path.read_text(encoding="utf-8")
    assert "—" not in sp_text, "FULL_SCREENPLAY.fountain contains em-dashes!"
    assert "–" not in sp_text, "FULL_SCREENPLAY.fountain contains en-dashes!"

    # Export benchmark QA preserving Chunk 6..18 custom QA items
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
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 960, f"Expected 960+ benchmark QA items, got {total_qa_items}"

    # Export Season 5 (FINAL SEASON) Launchpad Handoff Pack (Chunk 19, Beats 257-272)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=19,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_19_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_LAUNCHPAD_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_18_visible_words = sum(b["visible_words"] for b in engine.beat_log[240:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 192,
        "chunk_18_visible_words": chunk_18_visible_words,
        "chunk_18_avg_visible_words": round(chunk_18_visible_words / 16.0, 1),
        "chunk_18_min_visible_words": min(m["clean_words"] for m in chunk_18_metrics),
        "chunk_18_max_visible_words": max(m["clean_words"] for m in chunk_18_metrics),
        "chunk_18_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_18_metrics),
        "chunk_18_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_18_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "retired_season_4_triggers": expected_expired_s4,
        "new_season_5_hooks": [
            "trg_london_thames_solent_liquidation_1864_ledger",
            "trg_bramwell_centennial_vault_one_succession",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_18_chronicle_words": len(CHUNK_18_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_18_beat_metrics": chunk_18_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_18.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_19_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 18 SEASON 4 FINALE BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
