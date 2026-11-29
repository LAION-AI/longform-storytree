"""Build Chunk 19 -- Season 5 (FINAL SEASON) Act I: The Post-Bloodline Question & Kalends of April (Beats 257-272)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 18 Season 4 Finale checkpoint
(`beat_count == 256` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 18 if needed), advances 16 sequential beats
(Beats 257-272) monotonically from Thursday, Feb 18, 2027 (9:15 AM) across
late-February Bramwell municipal succession debates and Alderbrook's fifth
stone course into their mid-March Atlantic crossing to Kent and London,
culminating on Sunday, Mar 14, 2027 (4:40 PM) on the steps of London's Royal
Courts of Justice 18 days ahead of April 1, 2027 and 51 days ahead of May 4,
2027.

Validates every beat with zero errors, zero warnings, 350-500 visible screenplay
words, and >=0.80 dialogue ratio, folds world/mind/narrative state
deterministically, extends the unbroken zero-compulsion honor streak from 192
to 208 consecutive beats across Seasons 2, 3, 4, and 5 Act I, preserves every
permanent real cost intact (396 public acres, $700,000 public endowments,
Henrik's scarred left shoulder, Vivienne's self-funded Alderbrook stonework
advancing cleanly past course five, Galloway's rural Blue Ridge exile with his
$14 quiet radiator, Celeste Bain's 12-month Bahamian Bar probation, Isabel's
fiercely unbought 5-paper Atlantic bureau opening its independent March
Clerkenwell London desk, Beatrice Ashworth's honest 10-year Medway Glazing
principal and April 1 Kent roof build with zero Halvorsen charity, and Vault
One bolted untouched in Virginia), plants 2 tightly plotted Season 5 Act I
conditional triggers (`trg_bramwell_council_vault_one_plebiscite` and
`trg_1864_kalends_april_langford_clause_four_audit`), appends a Season 5 Act I
chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (272 cumulative beats)
  - beats.jsonl (272 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 272 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-19 cross-season QA items)
  - chunk_20_handoff.md (Season 5 Act II handoff for Beats 273-288)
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
            "Whitehall archivists, Beatrice Ashworth, Vivienne Hargrave, Colin Langford, and rotating coastal custodians maintain hereditary vervain discipline while Clara stands wholly unshielded and municipal/legal/English court mortals remain unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian maintains unbroken zero compulsion across every unshielded mortal in Virginia and England (Tessa Whitmore, Councilman Calvin Briggs, Russell Dalton, Gareth Pym, Barrister Clive Redfern, Sir Edward Markham, Isabel Morales, Clerk Walter Hollis, Sheriff Cole Harlan, Mayor Odom) with Clara's 'Close the ledger' live.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One stays bolted untouched in Bramwell Crossing beside 312 municipal waterworks acres, 84 north-orchard public river-trail acres, and $700,000 in public endowments.",
        ),
        "trg_london_thames_solent_liquidation_1864_ledger": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch", "npc_isabel"],
            "firing",
            "Countdown to April 1, 2027: UK Serious Fraud liquidation of Thames & Solent unsealing the 1864 London Maritime Clearing Master Ledger while Barrister Clive Redfern's Mayfair creditors contest Kent's £180,000 suspense escrow ahead of Beatrice Ashworth's April 1 roof build.",
        ),
        "trg_bramwell_centennial_vault_one_succession": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_clerk_hollis", "npc_vivienne_hargrave", "npc_margaret_fenwick", "npc_eleanor_marsh"],
            "firing",
            "90-day Article Twelve constitutional succession clock expiring May 4, 2027 triggered by Clerk Walter Hollis's 30-year retirement notice: codifying a permanent post-bloodline Tri-Pillar Civic Succession Constitution for Vault One and Halvorsen Manor.",
        ),
        "trg_bramwell_council_vault_one_plebiscite": (
            ["pc_damian", "npc_clara", "npc_clerk_hollis", "npc_tessa_whitmore", "npc_calvin_briggs", "npc_mayor_odom", "npc_russell_dalton"],
            "firing",
            "Councilman Calvin Briggs's 45-day Bramwell Town Council Article Twelve Public Plebiscite & Charter Freeze requiring full plain-daylight disclosure of London's unsealed 1864 Master Ledger and voter ratification of the Tri-Pillar Civic Constitution by May 4, or Vault One defaults to five-vote council control.",
        ),
        "trg_1864_kalends_april_langford_clause_four_audit": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch"],
            "active_latent",
            "18-day Kalends of April (April 1, 2027) Origin Audit served by Langford Charter Trust heir Colin Langford requiring open transatlantic proof that Clause Four survived without bloodline monopoly, immortal paternalism, or private bailout charity.",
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


FIVE_START = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_london_thames_solent_liquidation_1864_ledger",
    "trg_bramwell_centennial_vault_one_succession",
]

SIX_POST_262 = FIVE_START + [
    "trg_bramwell_council_vault_one_plebiscite",
]


def _build_chunk_19_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 257-260 (Course Five and the Clerk's Bench, The New Seat on Main Street, Radiator Quiet Cable Loud, Three Pillars Zero Bloodlines)."""

    # =========================================================================
    # BEAT 257: Course Five and the Clerk's Bench (Thursday, Feb 18, 2027 | 9:15 AM)
    # =========================================================================
    move_257 = (
        "Two weeks after our snowy February fourth curtain on the Founders' Archive steps, I walk "
        "unhurriedly into the sunlit Founders' Archive Reading Room at nine-fifteen Thursday morning "
        "beside unshielded Clara and Henrik while thaw runoff murmurs across Bramwell's three "
        "hundred ninety-six permanent public acres outside. Keeping both hands open at my coat "
        "pockets with zero compulsion across one hundred and ninety-three consecutive beats as "
        "retiring Clerk Walter Hollis introduces his nine-year Senior Deputy Clerk Tessa Whitmore "
        "beside Vault One and oiled County Asset Tag four-oh-nine, I drop my eyes politely off "
        "unshielded Whitmore and ask Sheriff Cole Harlan mildly what newly elected Councilman "
        "Calvin Briggs just slid across the clerk's blotter."
    )
    beat_257: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 257,
            "scene_title": "Course Five and the Clerk's Bench",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-02-18T09:15:00Z",
            "in_world_day_label": "Thursday, Feb 18, 2027 -- 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 days 10 hours 30 minutes",
            "calendar_check": "Advances monotonically +13d 10h 30m from 2027-02-04T22:45:00Z to 2027-02-18T09:15:00Z (Thursday morning; 42 days to April 1, 75 days to May 4).",
            "why_cut_here": "Opens Season 5 Act I with grounded local succession friction via Deputy Clerk Tessa Whitmore and newly elected Councilman Calvin Briggs while Vivienne's self-funded course five clears in Goochland and Isabel reveals the 1864 English surname 'Langford-on-Medway' before departing for her March London desk.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Retiring Clerk Walter Hollis wants Clara and Bramwell to recognize Tessa Whitmore as a clean non-partisan civil-service successor while Tessa demands honest answers to Councilman Briggs's inquiry; Isabel wants to verify Langford-on-Medway before opening her London desk.",
                    "what_if_they_fail": "Briggs frames Vault One as an unaccountable private estate monopoly and forces a hostile municipal seizure before May 4.",
                    "why_now": "Two weeks into the 90-day Article Twelve succession clock, Briggs just served his first formal charter inquiry and Whitehall just cracked the outer seal of Thames & Solent's 1864 Master Ledger.",
                },
                "value_charge_flip": "winter_calm: settled -> dual_transatlantic_pressure_live",
                "active_opposition_and_clock": "75 days to May 4 Article Twelve succession deadline and 42 days to April 1 London High Court contest.",
                "someone_behaves_badly": "Senior Deputy Clerk Tessa Whitmore refuses polite deference to Halvorsen Manor, flatly telling Clara and Henrik that municipal archives cannot survive another century on family legends and unspoken nods.",
            },
            "core_problem": "IS: Retiring Clerk Walter Hollis leaves in ten months, newly elected Councilman Calvin Briggs just challenged unelected bloodline control over Vault One and $700,000 in public endowments, and London's unsealed 1864 Master Ledger bears the English surname Langford-on-Medway. SHOULD: Build a transparent post-bloodline constitution in Bramwell without leaving Kent's April 1 court contest undefended.",
            "pressure_and_dilemma": "Dismissing Briggs as another Arthur Penn alienates honest Bramwell voters, yet surrendering Vault One to bare partisan council votes risks political capture within a decade.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_START),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "She has served nine spotless years as Bramwell County's Senior Deputy Clerk under Walter Hollis",
                        "Newly elected Councilman Calvin Briggs served a formal municipal inquiry yesterday questioning bloodline custody of Vault One and oversight of the $700,000 endowments",
                    ],
                    "falsely_believes": [
                        "That the 1864 Sanctuary Charter is purely an eccentric nineteenth-century historic-preservation deed",
                    ],
                    "hides": [
                        "Quiet ambition to earn Walter Hollis's clerk chair strictly on civil-service merit without owing either Halvorsen Manor or Councilman Briggs a favor",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or vervain immunity",
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Whitehall receivers lifted the outer brass cover of Thames & Solent's unsealed 1864 Master Ledger yesterday and logged one English founding estate stamped beside Clause Four: Langford-on-Medway",
                        "Her five-paper Atlantic bureau opens its independent London Clerkenwell desk on March 1 strictly on syndicate budget",
                    ],
                    "falsely_believes": [
                        "That Langford-on-Medway is simply a secretive nineteenth-century English legal-banking dynasty",
                    ],
                    "hides": [
                        "Electric investigative focus tracing four seasons of financial syndicates back to one Medway valley estate",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vivienne's self-funded Alderbrook stonework cleared course five cleanly with zero Halvorsen debt",
                        "Briggs's challenge forces Bramwell to confront Article Twelve openly at Town Hall tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "None yet regarding Colin Langford's motives",
                    ],
                    "hides": [
                        "Deep respect for Tessa Whitmore's blunt refusal to play deferential politics",
                    ],
                    "must_not_know": [
                        "That Francis Langford co-drafted Clause Four specifically with a 163-year terminal review clause",
                    ],
                },
            },
            "cause_and_effect": "Beats 253-254 planted London's 1864 Master Ledger clock and Walter Hollis's Article Twelve retirement trigger -> Because of that, Walter brings Senior Deputy Clerk Tessa Whitmore to Vault One right as newly elected Councilman Calvin Briggs challenges bloodline custody and Isabel brings the English estate name 'Langford-on-Medway' -> Bramwell enters tomorrow's Town Hall roundtable facing genuine democratic scrutiny.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Gushing over Clara Reid's heroism and promising loyal allegiance to Halvorsen Manor.",
                    "original_chosen_reaction": "Setting Councilman Briggs's municipal inquiry squarely beside County Asset Tag 409 and telling Clara bluntly that good civil servants guard statutes, not surnames.",
                    "new_light_reframe": "Establishes Tessa immediately as a credible, grounded, non-sycophantic pillar for a real post-bloodline future.",
                    "voice_fingerprint_check": "Crisp county-clerk pragmatism ('nine years balancing tax rolls', 'statutes outlast surnames').",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Offering to share hotel rooms or coordinate research with Clara in London.",
                    "original_chosen_reaction": "Confirming her March 1 Clerkenwell desk runs strictly on five-paper bureau ink, dropping the verified public estate name Langford-on-Medway, and reminding Clara she is covering tomorrow's Briggs roundtable on the record too.",
                    "new_light_reframe": "Keeps Isabel fiercely autonomous across both hemispheres.",
                    "voice_fingerprint_check": "Sharp wire-bureau cadence ('Clerkenwell desk opens March first', 'zero favors owed').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 193-beat restraint listening to a sharp 34-year-old deputy clerk speak without a trace of fear or flattery.",
                    "whole_life_pressure": "Henrik's scarred shoulder still stiff in damp February thaw, plus March London travel documents to finalize.",
                    "sensory_perceptions": {
                        "sight": "Bright thaw sun across Vault One's steel door, oiled County Asset Tag 409, and Tessa Whitmore's crisp blue municipal folder.",
                        "hearing": "Vivienne's brisk voice over speakerphone and the metallic snap of Isabel's camera latch.",
                        "touch_and_kinesthetics": "Warm wool lining inside his coat pockets, hands relaxed and open.",
                        "smell": "Old rag vellum, damp limestone thaw, and fresh black coffee.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Walter Hollis nervously clutching his rubber stamp in Beat 31 before choosing county duty over fear."],
                    "emotions": {
                        "surface_emotion": "Dry, attentive ease",
                        "hidden_underlying_emotion": "Quiet admiration hearing a new generation of Bramwell civil servants refuse deference",
                    },
                    "needs": ["Hear Briggs's real municipal challenge clearly without interfering in local county democracy"],
                    "intentions": "Keep hands empty and let Clara, Walter, Tessa, and Harlan lay out tomorrow's Town Hall docket.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Nine years of quiet ledger discipline making her allergic to backroom understandings.",
                    "whole_life_pressure": "Her father's hardware shop inventory audit tonight plus preparing next quarter's Bramwell county property roll.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen Manor's two immaculately still brothers flanking Clara beside Vault One.",
                        "hearing": "Walter Hollis chuckling warmly over her bluntness.",
                        "touch_and_kinesthetics": "Crisp blue folder squared tightly against her hip.",
                        "smell": "Floor wax and aged county ink.",
                        "taste": "Faint peppermint.",
                    },
                    "triggered_memories": ["Watching Arthur Penn's old cronies treat county books like private club property three years ago."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental poise",
                        "hidden_underlying_emotion": "Quiet pride that Walter trusts her to guard Vault One cleanly after he retires",
                    },
                    "needs": ["Make clear to Clara and the Halvorsens that municipal custody belongs to open rules, not surnames"],
                    "intentions": "Place Calvin Briggs's formal inquiry squarely on the table and commit to helping draft a real statutory succession code.",
                    "internal_monologue": "Walter spent thirty years keeping these shelves clean, and I respect Miss Reid's nerve. Still, Councilman Briggs is asking a question half this county already whispers over coffee: what happens when the Reid surname retires too?",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded clarity welcoming honest civic scrutiny rather than hiding behind heritage prestige.",
                    "whole_life_pressure": "Drafting an Article Twelve outline while coordinating Kent's April 1 High Court calendar.",
                    "sensory_perceptions": {
                        "sight": "Tessa Whitmore's squared shoulders and Isabel's bold ink note reading 'Langford-on-Medway'.",
                        "hearing": "Vivienne confirming course five of Alderbrook's lime stone cleared plumb this morning.",
                        "touch_and_kinesthetics": "Cool brass vault rail steady under her ungloved fingertips.",
                        "smell": "Cedar storage and wet wool.",
                        "taste": "Crisp winter coffee.",
                    },
                    "triggered_memories": ["Walter Hollis laying his 30-year retirement notice on this exact table two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Warm, incisive command",
                        "hidden_underlying_emotion": "Deep relief seeing someone as sharp as Tessa ready to carry county records forward",
                    },
                    "needs": ["Welcome Tessa's bluntness, prepare for Briggs's Town Hall roundtable tomorrow, and trace Langford-on-Medway"],
                    "intentions": "Meet Tessa as an equal partner and confirm tomorrow's 2:30 PM Town Hall drafting session.",
                    "internal_monologue": "Tessa Whitmore did not flinch once looking at either brother or at Calvin Briggs's inquiry. If Bramwell builds a vault that outlives my name, it starts with people exactly like her.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Unburdened 1864 peace paired with faint physical stiffness in his scarred left shoulder from damp February thaw.",
                    "whole_life_pressure": "Checking the springhouse trail footbridge drainage after snowmelt.",
                    "sensory_perceptions": {
                        "sight": "Isabel tapping the unfamiliar English name Langford-on-Medway beside Walter's ledger.",
                        "hearing": "Vivienne's crisp Goochland voice on speaker.",
                        "touch_and_kinesthetics": "Left shoulder pulling subtly under dry wool.",
                        "smell": "Damp pine thaw and rag paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Hearing a whispered English barrister's name mentioned once in Thomas Hargrave's 1864 correspondence."],
                    "emotions": {
                        "surface_emotion": "Quiet, steady composure",
                        "hidden_underlying_emotion": "Sharp alertness at the English surname linked to Clause Four",
                    },
                    "needs": ["Support Clara openly without stepping over Bramwell's elected or civil-service boundary"],
                    "intentions": "Keep hands empty and prepare to verify every Bramwell record before tomorrow's Town Hall.",
                    "internal_monologue": "Langford-on-Medway stamped straight beside Clause Four inside a Mayfair vault. And back home, a thirty-four-year-old deputy clerk just told us statutes outlast surnames. She is right.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "February thaw sunlight brightens Vault One and oiled County Asset Tag 409. CLERK WALTER HOLLIS stands beside Senior Deputy Clerk TESSA WHITMORE, thirty-four, opposite Damian, unshielded CLARA, HENRIK, and SHERIFF COLE HARLAN while VIVIENNE HARGRAVE speaks live on speaker.\n\n"
                "VIVIENNE HARGRAVE (V.O.)\n"
                "Course five of Alderbrook's lime stone cleared plumb before breakfast, Clara, paid strictly off my five-year budget with zero Halvorsen mortar. Tell Walter congratulations on training a real successor before he heads to Smith Mountain Lake. "
                + sc("W", "person_or_agent", "npc_vivienne_hargrave", 25, {"status": "alderbrook_course_five_cleared_self_funded"}, "Vivienne's self-funded Alderbrook stonework clears course five cleanly with zero Halvorsen debt")
                + "\n\n"
                "CLERK HOLLIS\n"
                "Nine spotless years beside me, Vivienne, and Tessa balances county tax rolls faster than I ever did. Show Miss Reid what Councilman Calvin Briggs filed across our marble counter yesterday afternoon, Tessa.\n\n"
                "TESSA WHITMORE sets a crisp blue municipal inquiry squarely beside County Asset Tag 409, meeting Clara and Henrik without a flicker of deference.\n\n"
                "TESSA WHITMORE\n"
                "Good morning, Miss Reid, gentlemen. Let us skip polite county flattery from day one: I respect your winter record, and I also think Councilman Briggs asked a sharp question. Why does an unelected family surname still hold sole custodial keys over Vault One and oversight over seven hundred thousand public dollars once Walter retires? Good civil servants guard statutes, not bloodlines. "
                + sc("M", "person_or_agent", "npc_tessa_whitmore", 50, {"location": "founders_archive_reading_room", "age": 34, "role": "senior_deputy_clerk_bramwell_county", "vervain_protected": False, "emotional": "crisp_unsentimental_civic_independence"}, "Senior Deputy Clerk Tessa Whitmore enters Season 5 challenging bloodline custody purely on civil-service principle")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "To answer Damian's question cleanly: Calvin Briggs won Arthur Penn's old council seat promising open municipal books, not crooked timber deals. He called an Article Twelve public drafting roundtable at Town Hall tomorrow at two-thirty sharp, and Russell Dalton is already walking up from his creek-buffer rows to attend.\n\n"
                "CLARA\n"
                "Do not soften a single word, Tessa; you just handed Bramwell the exact spine Article Twelve needs. Tomorrow afternoon we build a charter that survives every surname in this room.\n\n"
                "The glass vestibule door swings open. ISABEL strides in beside her packed London travel satchel, laying a fresh Whitehall receivership cable squarely onto the oak.\n\n"
                "ISABEL\n"
                "Before my five-paper bureau opens its independent Clerkenwell London desk March first on our own dime, zero favors owed, read what UK Serious Fraud pulled off the outer cover of Thames and Solent's unsealed eighteen sixty-four Master Ledger yesterday: one English founding estate stamped dead center beside Clause Four. Langford-on-Medway. And yes, Clara, I am covering Calvin Briggs's Town Hall roundtable on the record tomorrow before I fly. "
                + sc("M", "person_or_agent", "npc_clara", 25, {"knowledge_gained": "langford_on_medway_named_beside_clause_four_in_1864_london_ledger"}, "Isabel delivers Whitehall's unsealed cover note naming Langford-on-Medway beside Clause Four")
                + "\n\n"
                "HENRIK\n"
                "Langford-on-Medway in London, Calvin Briggs at Town Hall tomorrow, and forty-two days left to Kalends of April. Spring arrived early, Damian."
            )
        },
        "player_handoff": {
            "active_dilemma": "Senior Deputy Clerk Tessa Whitmore just grounded Bramwell's Article Twelve debate in unsentimental civil-service law right as newly elected Councilman Calvin Briggs calls a Friday 2:30 PM Town Hall challenge and Isabel uncovers the 1864 English surname 'Langford-on-Medway' on London's unsealed Master Ledger.",
            "prompt": "Take a quiet seat in the rear citizen row of Bramwell Town Hall at 2:30 PM Friday beside Henrik with empty hands as Councilman Calvin Briggs challenges Mayor Odom, Clara, Walter Hollis, and Tessa Whitmore over who governs Vault One after bloodlines end.",
        },
    }

    # =========================================================================
    # BEAT 258: The New Seat on Main Street (Friday, Feb 19, 2027 | 2:30 PM)
    # =========================================================================
    move_258 = (
        "Twenty-nine hours and fifteen minutes later at two-thirty bright Friday afternoon inside "
        "Bramwell Town Hall's oak assembly chamber, I sit completely motionless in the rear citizen "
        "row beside Henrik with both hands resting open on my knees and zero compulsion across one "
        "hundred and ninety-four consecutive beats. Watching wholly unshielded newly elected "
        "Councilman Calvin Briggs tap his ledger beside Mayor Genevieve Odom, Clara, retiring Clerk "
        "Walter Hollis, Deputy Clerk Tessa Whitmore, and sixty-two-year-old orchardist Russell "
        "Dalton while Isabel Morales holds the press rail, I drop my gaze politely clear of Briggs "
        "and let Bramwell Crossing argue its own constitution in daylight."
    )
    beat_258: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 258,
            "scene_title": "The New Seat on Main Street",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2027-02-19T14:30:00Z",
            "in_world_day_label": "Friday, Feb 19, 2027 -- 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d 5h 15m from 2027-02-18T09:15:00Z to 2027-02-19T14:30:00Z (Friday afternoon Article Twelve public roundtable).",
            "why_cut_here": "Introduces Councilman Calvin Briggs as a grounded, non-cartoonish democratic challenger rather than a greedy villain, forcing Clara to unveil her Tri-Pillar Civic Succession concept under a real eight-day drafting deadline.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Councilman Calvin Briggs wants Vault One and the $700,000 public endowments placed directly under five elected Town Council votes; Clara and Mayor Odom want permanent structural insulation against partisan capture without clinging to bloodline privilege.",
                    "what_if_they_fail": "Briggs files a binding municipal plebiscite freeze next Saturday putting Vault One under simple majority council control.",
                    "why_now": "Article Twelve's 90-day clock is live, Walter Hollis retires in ten months, and Bramwell citizens are listening with Isabel's recorder running.",
                },
                "value_charge_flip": "bloodline_stewardship: assumed -> democratically_challenged",
                "active_opposition_and_clock": "8-day drafting deadline until Saturday, Feb 27 Town Hall before Briggs moves for a council plebiscite freeze (`trg_bramwell_centennial_vault_one_succession`).",
                "someone_behaves_badly": "Councilman Calvin Briggs cuts briskly across Mayor Odom's heritage tribute, bluntly comparing hereditary Vault One custody to an English manor house while reminding neighbors Halvorsen Manor did not stand for election.",
            },
            "core_problem": "IS: Calvin Briggs articulates a legitimate small-town democratic critique against hereditary bloodline custody of public vaults and endowments, proposing direct 5-vote Town Council control. SHOULD: Forge a Tri-Pillar Civic Constitution that ends bloodline monopoly forever while locking Vault One safely beyond any future partisan buyer.",
            "pressure_and_dilemma": "Clinging to Reid-Hargrave bloodline privilege loses Bramwell's voters; handing Vault One to a bare 3-of-5 elected majority invites another Arthur Penn ten years after Walter Hollis retires.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_START),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Halvorsen Manor deeded 396 public acres and $700,000 cleanly and Arthur Penn fell for real corruption",
                        "Article Twelve requires a permanent Vault One succession charter by May 4, 2027",
                    ],
                    "falsely_believes": [
                        "That direct 5-seat elected Town Council oversight is inherently safer than any heritage trust",
                    ],
                    "hides": [
                        "Genuine small-town fiscal skepticism mixed with sharp political ambition to make his mark in his first term",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik or vervain compulsion lore",
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "Mayor Odom's market-rate creek-buffer stewardship contract is honest work with zero charity",
                        "Both Briggs's distrust of private dynasties and Clara's warning about future council crooks carry hard county truth",
                    ],
                    "falsely_believes": [
                        "None; grounded 62-year-old orchardist listening to both sides on his own feet",
                    ],
                    "hides": [
                        "Quiet gratitude that Martha-Anne's spring oncology checkups keep holding strong",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural compulsion",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian and Henrik are prepared to renounce hereditary Halvorsen veto over Vault One completely",
                        "She has eight days until Feb 27 to bring Briggs, Tessa, Odom, and the coastal houses a concrete Tri-Pillar constitutional draft",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Quiet exhilaration realizing this argument is the exact civic maturity Season 1's town never had",
                    ],
                    "must_not_know": [
                        "That Francis Langford's 1864 Master Ledger in London tests this exact post-bloodline question on April 1",
                    ],
                },
            },
            "cause_and_effect": "Beat 257 introduced Briggs's inquiry via Tessa Whitmore -> Because of that, Briggs challenges hereditary custody openly at Town Hall -> Clara concedes the end of bloodline monopoly and commits to bringing a concrete Tri-Pillar Civic Constitution back by Saturday, Feb 27.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Sneering like a corrupt Richmond puppet secretly taking bribes from London.",
                    "original_chosen_reaction": "Praising Halvorsen Manor's 396 public acres fairly while arguing sharply on plain democratic principle that permanent municipal vaults should never pass by grandmother's surname, and giving Clara eight fair days to put real non-bloodline law on paper.",
                    "new_light_reframe": "Makes Bramwell's Season 5 home-front dilemma genuinely adult, principled, and morally compelling.",
                    "voice_fingerprint_check": "Plainspoken Virginia fiscal councilman ('taxpayers do not elect grandmothers', 'put real law on the table Saturday week').",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "obvious_cliche_reaction": "Jumping up to deliver a tearful speech defending Clara and Damian.",
                    "original_chosen_reaction": "Pointing out dryly from row two that Arthur Penn sat in Calvin's exact elected chair four months ago, so neither bloodlines nor five council votes should hold the key alone.",
                    "new_light_reframe": "Grounds the Tri-Pillar compromise straight in ordinary Bramwell lived experience.",
                    "voice_fingerprint_check": "Weathered Winesap orchardist bluntness ('Arthur Penn warmed that exact oak seat four months ago').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep 194-beat steadiness refusing to treat an honest local councilman as an enemy.",
                    "whole_life_pressure": "Listening cleanly while his own estate's 163-year hereditary standing is debated by mortal neighbors.",
                    "sensory_perceptions": {
                        "sight": "Calvin Briggs tapping his yellow legal pad beside Mayor Odom while Russell Dalton leans forward in row two.",
                        "hearing": "The low scrape of wooden benches and Isabel's pencil moving fast.",
                        "touch_and_kinesthetics": "Open palms resting cool against dark wool knees.",
                        "smell": "Floor polish, wet wool coats, and faint diner coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in this exact rear aisle during Beat 58 when Clara spoke 'Close the ledger' under live cameras."],
                    "emotions": {
                        "surface_emotion": "Still, attentive composure",
                        "hidden_underlying_emotion": "Unexpected pride hearing a town debate its future cleanly without fear",
                    },
                    "needs": ["Keep zero interference while Bramwell's neighbors hammer out real constitutional guardrails"],
                    "intentions": "Wait quietly beside Henrik and support Clara's Tri-Pillar draft once the chamber adjourns.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine democratic pride blended with competitive relish testing Bramwell's celebrated archivist.",
                    "whole_life_pressure": "His feed-and-lumber supply ledger back on Route 29 plus constituents asking how the $700,000 trusts get audited.",
                    "sensory_perceptions": {
                        "sight": "Clara meeting his challenge without a trace of condescension, and Russell Dalton raising a sharp county reminder.",
                        "hearing": "Isabel's recorder clicking clean.",
                        "touch_and_kinesthetics": "Brass pen steady between thick knuckles.",
                        "smell": "Old oak paneling and winter damp.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Watching Piedmont Heritage nearly freeze town school payroll in November while private trusts fought behind closed doors."],
                    "emotions": {
                        "surface_emotion": "Blunt populist sharpness",
                        "hidden_underlying_emotion": "Grudging respect when Clara refuses to defend bloodline privilege",
                    },
                    "needs": ["Force real public accountability onto Vault One before Walter Hollis retires"],
                    "intentions": "Set a hard Saturday, Feb 27 drafting deadline before invoking a formal council plebiscite freeze.",
                    "internal_monologue": "I expected Miss Reid to wave eighteen sixty-four parchment and lecture me about heritage. Instead she agreed bloodlines have to end and hit me back with Arthur Penn's chair. Fair enough; show me real ink Saturday week.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear archival conviction that a sanctuary worth saving must survive without her surname.",
                    "whole_life_pressure": "Coordinating rotating coastal council input while keeping London's April 1 clock in sight.",
                    "sensory_perceptions": {
                        "sight": "Russell Dalton nodding quietly beside Tessa Whitmore's open statute binder.",
                        "hearing": "Calvin Briggs setting Saturday, Feb 27 as his line in the oak.",
                        "touch_and_kinesthetics": "Warm fountain pen uncapped cleanly over her yellow pad.",
                        "smell": "Oak rail varnish and rain coats.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Evelyn Reid writing Article Twelve in 1864 knowing mortal generations eventually turn over."],
                    "emotions": {
                        "surface_emotion": "Calm, candid parity",
                        "hidden_underlying_emotion": "Quiet joy realizing Damian and Henrik are genuinely ready to let go of bloodline control",
                    },
                    "needs": ["Win eight clean days to draft a Tri-Pillar Civic Constitution that answers both Briggs and Eleanor Marsh"],
                    "intentions": "Concede the end of bloodline custody openly and accept Briggs's Feb 27 Town Hall date.",
                    "internal_monologue": "Calvin Briggs is not Arthur Penn, and pretending otherwise would poison the next fifty years. Give this town a Tri-Pillar Constitution nobody can buy and nobody can inherit.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - AFTERNOON\n\n"
                "Oak benches fill with neighbors beneath winter windows. Newly elected Councilman CALVIN BRIGGS, fifty-four, taps his yellow pad opposite MAYOR ODOM, unshielded CLARA, CLERK WALTER HOLLIS, and TESSA WHITMORE while RUSSELL DALTON sits in row two, ISABEL holds the press rail, and Damian sits motionless beside HENRIK in back.\n\n"
                "MAYOR ODOM\n"
                "Before we argue commas, Calvin, remember Halvorsen Manor deeded three hundred ninety-six acres and seven hundred thousand public dollars straight into Bramwell's schools and waterworks with zero strings.\n\n"
                "CALVIN BRIGGS\n"
                "Do not confuse gratitude with monarchy, Genevieve. Nobody disputes those deeds, and nobody misses Arthur Penn. Yet under Article Twelve, Walter hangs up his keys next winter. In Virginia, permanent public vaults and seven-hundred-thousand-dollar trusts do not pass by grandmother's surname like an English manor! Put Vault One directly under five elected Town Council seats where voters can fire us every four years. "
                + sc("M", "person_or_agent", "npc_calvin_briggs", 50, {"location": "bramwell_town_hall", "age": 54, "role": "bramwell_town_councilman_fiscal_populist", "vervain_protected": False, "emotional": "blunt_democratic_challenge"}, "Councilman Calvin Briggs challenges hereditary bloodline custody of Vault One on plain municipal grounds")
                + "\n\n"
                "RUSSELL DALTON leans cleanly forward in row two, weathered cap resting on his knee.\n\n"
                "RUSSELL DALTON\n"
                "Hold on half a second, Calvin. Arthur Penn warmed that exact oak seat you are sitting in four months ago and nearly sold Mill Creek's water to Richmond behind our backs. I do not want a private family owning our vault forever, and I sure as hell do not want three out of five council votes able to auction it off in one bad November either.\n\n"
                "CLARA\n"
                "Mr. Briggs is half right, and Russell just named the other half. Bloodline custody ends with my generation; neither Reid nor Halvorsen should hold a hereditary veto over Bramwell Crossing fifty years from now. Give us until next Saturday, February twenty-seventh, to lay a Tri-Pillar Civic Succession Constitution on this table: independent civil-service clerk, elected municipal watershed seat, and an outside rotating peer trustee so neither dynasties nor crooked elections can touch Vault One. "
                + sc("N", "rule_or_effect", "trg_bramwell_centennial_vault_one_succession", 25, {"intensity_level": "tri_pillar_civic_constitution_drafting_initiated"}, "Clara commits to ending hereditary custody via a Tri-Pillar Civic Succession Constitution before May 4", trigger_id="trg_bramwell_centennial_vault_one_succession")
                + "\n\n"
                "TESSA WHITMORE\n"
                "Put clear statutory audit teeth on every pillar, Miss Reid, and my office will certify the county clerk rules cleanly.\n\n"
                "CALVIN BRIGGS\n"
                "Saturday, February twenty-seventh, one-thirty sharp, right here in open daylight. Bring real post-bloodline law I can read without a decoder ring, Miss Reid, or I file a formal Town Council plebiscite freeze before you board any airplane to England. Fair enough?\n\n"
                "CLARA\n"
                "More than fair, Councilman. Saturday at one-thirty, every clause open on the table."
            )
        },
        "player_handoff": {
            "active_dilemma": "Councilman Calvin Briggs set an eight-day deadline (Saturday, Feb 27) for Clara's Tri-Pillar Civic Succession draft before filing a council plebiscite freeze, just as Investigator Martin Galloway gets fresh word from Whitehall and Richmond about Kent's April 1 High Court contest.",
            "prompt": "Step into Investigator Martin Galloway's quiet Blue Ridge field office at 10:40 AM Monday beside unshielded Clara, Henrik, and Sheriff Cole Harlan as London, Kent, and Richmond link live over speakerphone.",
        },
    }

    # =========================================================================
    # BEAT 259: Radiator Quiet, Cable Loud (Monday, Feb 22, 2027 | 10:40 AM)
    # =========================================================================
    move_259 = (
        "Sixty-eight hours and ten minutes later at ten-forty crisp Monday morning inside "
        "Investigator Martin Galloway's rural Blue Ridge field office where his fourteen-dollar "
        "bled cast-iron radiator hums completely silent, I lean quietly against the frosted doorjamb "
        "beside Henrik with open hands and zero compulsion across one hundred and ninety-five "
        "consecutive beats. Listening calmly beside unshielded Clara and Sheriff Cole Harlan as "
        "Galloway connects Dr. Alistair Finch, Philippa Grant, and Beatrice Ashworth live from "
        "England right beside a fresh Richmond federal proffer addendum, I ask Galloway dryly what "
        "Simon Pritchard finally remembered about Langford-on-Medway."
    )
    beat_259: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 259,
            "scene_title": "Radiator Quiet, Cable Loud",
            "location_id": "loc_galloway_field_office",
            "in_world_timestamp": "2027-02-22T10:40:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 -- 10:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 20 hours 10 minutes",
            "calendar_check": "Advances monotonically +2d 20h 10m from 2027-02-19T14:30:00Z to 2027-02-22T10:40:00Z (Monday morning; 3:40 PM GMT in London; 38 days to April 1).",
            "why_cut_here": "Bridges Bramwell's home front to Kent and London: introduces Mayfair insolvency barrister Clive Redfern targeting Kent's £180,000 suspense escrow AND unmasks 1864 English barrister Francis Langford as the forgotten co-drafter of Clause Four who carved 'Kalends of April' into Bramwell's springhouse stone.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Ashworth and Dr. Alistair Finch need Chamber Two witnesses in Kent and London before April 1 as Mayfair barrister Clive Redfern expands his liquidation claim; Galloway wants to tie Pritchard's proffer cleanly into English High Court.",
                    "what_if_they_fail": "Redfern stalls UK National Heritage's April 1 release past master glazier Gareth Pym's payroll window, leaving Kent's rafters open to spring rain while Langford's 1864 Master Ledger stays locked.",
                    "why_now": "Redfern served his expanded Threadneedle & Bishopsgate commercial liquidation brief this morning (London time) and Pritchard's Richmond proffer addendum just hit Galloway's desk.",
                },
                "value_charge_flip": "1864_english_estate: suspected_enemy_banker -> clause_four_origin_co_drafter",
                "active_opposition_and_clock": "38 days to April 1 Royal Courts of Justice contest (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Beatrice Ashworth cuts sharply across Alistair Finch's cautious Whitehall phrasing to report blunt Medway reality: her master glazier Gareth Pym has six Kent tradesmen waiting on April 1 scaffolding pay, not Oxford footnotes.",
            },
            "core_problem": "IS: Mayfair insolvency barrister Clive Redfern is attacking Kent's £180,000 statutory suspense escrow AND claiming subrogated liquidation rights over Thames & Solent's unsealed 1864 Master Ledger, while Richmond's proffer reveals Francis Langford co-drafted Clause Four itself. SHOULD: Verify Langford's 1864 key before Redfern turns a historic treaty ledger into a commercial liquidation chip.",
            "pressure_and_dilemma": "Halvorsen Manor still cannot pay a penny toward Kent's £180,000 glazing balance without voiding UK National Heritage's £420,000 zero-charity grant; Beatrice and Bramwell must defeat Redfern strictly in English High Court.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_START),
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Simon Pritchard's morning Richmond proffer addendum confirms Thames & Solent did not create the 1864 Master Ledger; English barrister Francis Langford of Langford-on-Medway deposited it in 1864 as the co-drafter of Clause Four",
                        "Celeste Bain just cleared month two of her 12-month Bahamian Bar probation cleanly in Nassau",
                    ],
                    "falsely_believes": [
                        "That Francis Langford's 1864 Master Ledger is solely a historical fiduciary trust protecting maritime watersheds",
                    ],
                    "hides": [
                        "Quiet satisfaction that his rural Blue Ridge exile desk keeps feeding clean federal paper straight into Whitehall",
                    ],
                    "must_not_know": [
                        "What Colin Langford plans to serve on April 1 regarding bloodline termination",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Vivienne's three transplanted Appalachian cuttings rooted cleanly in Kent's cold-frames and her first quarterly Medway Glazing civic payment cleared on time",
                        "Mayfair silk Clive Redfern representing Threadneedle & Bishopsgate creditors filed an expanded April 1 High Court contest threatening Gareth Pym's spring scaffolding schedule",
                    ],
                    "falsely_believes": [
                        "That Langford-on-Medway might simply be a quiet allied English preservation house",
                    ],
                    "hides": [
                        "Sharp worry for Gareth Pym's six Kent glaziers if Redfern drags escrow release past late March",
                    ],
                    "must_not_know": [
                        "That Councilman Briggs just challenged Bramwell's Vault One custody at home",
                    ],
                },
                "npc_alistair_finch": {
                    "knows": [
                        "Whitehall confirmed the 1864 Master Ledger is sealed with a dual brass lock requiring two separate keys",
                        "Francis Langford's 1864 handwriting matches the 'MDCCCLXIV - LXIII / KAL. APR.' chisel instruction logged in Kew's private correspondence",
                    ],
                    "falsely_believes": [
                        "None yet on Redfern's hidden Bayshore nominees",
                    ],
                    "hides": [
                        "Deep Oxford unease over what Francis Langford wrote inside Page Two of that sealed Master Ledger",
                    ],
                    "must_not_know": [
                        "That Isabel's London desk is already tracing Redfern's syndicate nominees",
                    ],
                },
            },
            "cause_and_effect": "Beat 257 flagged Langford-on-Medway on London's unsealed ledger -> Because of that, Galloway matches Richmond's fresh Pritchard proffer to Whitehall's dual-lock inspection -> The company learns Francis Langford co-drafted Clause Four itself while Clive Redfern's Mayfair creditors threaten Beatrice's April 1 Kent roof crew.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Pleading helplessly for Damian and Clara to fly over immediately and rescue her.",
                    "original_chosen_reaction": "Reporting her thriving Kent cuttings and paid-current Medway quarterly installment briskly, snapping cleanly over Alistair's diplomacy to put master glazier Gareth Pym's six real workers' payroll front and center, and warning Henrik to leave his checkbook in Virginia.",
                    "new_light_reframe": "Anchors London's High Court contest in real working tradesmen and honest craft rather than abstract millions.",
                    "voice_fingerprint_check": "Brisk Kent pragmatism ('Gareth Pym's six glaziers do not eat Oxford footnotes', 'quarterly installment paid to the penny').",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Delivering a dramatic monologue about how all four seasons connect.",
                    "original_chosen_reaction": "Tapping his quiet $14 bled radiator once, tossing in a dry update that Celeste Bain cleared month two of probation clean in Nassau, and reading Pritchard's exact proffer lines naming Francis Langford flat as a court exhibit.",
                    "new_light_reframe": "Maintains Galloway's incorruptible rural-exile voice while turning a 4-season conspiracy into a razor-sharp 1864 origin reveal.",
                    "voice_fingerprint_check": "Dry Blue Ridge investigator cadence ('fourteen-dollar bleed valve still dead quiet', 'straight off AUSA Delgado's desk').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp historical recognition hearing that the author of Clause Four ('No Forced Mind Within the County Seal') lived in Kent.",
                    "whole_life_pressure": "Five days until Councilman Briggs's Feb 27 Town Hall draft deadline before flying to Heathrow.",
                    "sensory_perceptions": {
                        "sight": "Galloway's quiet cast-iron radiator, neat manila proffer folders, and Clara's pen racing across her legal pad.",
                        "hearing": "Beatrice's crisp Kent cadence and Finch's Oxford baritone across the transatlantic line.",
                        "touch_and_kinesthetics": "Cool painted doorframe steady against his shoulder, hands empty.",
                        "smell": "Stale office coffee and dry paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Reading Evelyn Reid's torn Clause Four margin inside Vault One back in November."],
                    "emotions": {
                        "surface_emotion": "Cool, attentive focus",
                        "hidden_underlying_emotion": "Deep curiosity to face the English house that wrote the exact rule that remade his life",
                    },
                    "needs": ["Track both Redfern's High Court contest and Langford's dual-lock 1864 Master Ledger cleanly"],
                    "intentions": "Listen in silence and confirm with Clara and Henrik that they lock Bramwell's Tri-Pillar draft before flying March 5.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn pride proving his rural mountain office still anchors transatlantic criminal cases.",
                    "whole_life_pressure": "Richmond court depositions for Grant Whitaker and Marcus Aldridge stacking on his left tray.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Harlan jotting Mayfair creditor names cleanly onto his patrol pad.",
                        "hearing": "Beatrice refusing Virginia money all over again across three thousand miles.",
                        "touch_and_kinesthetics": "Warm steel thermos resting against his palm.",
                        "smell": "Plain black coffee and old filing cabinets.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["First matching Roanoke invoice R-4418 in this exact room three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Gruff, steady competence",
                        "hidden_underlying_emotion": "Quiet satisfaction watching honest tradesmen and clean law outlast Mayfair syndicates",
                    },
                    "needs": ["Deliver Pritchard's proffer addendum to Sir Edward Markham and keep Virginia's side spotless"],
                    "intentions": "Read Pritchard's Francis Langford note cleanly onto speaker and promise immediate DOJ treaty certification.",
                    "internal_monologue": "Four seasons chasing Richmond, Nassau, and Mayfair money, and the guy who actually wrote Clause Four was a nineteenth-century barrister in Kent. Let Whitehall crack that dual lock wide open.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival awe realizing Francis Langford linked Bramwell's springhouse stone straight to London's Master Ledger.",
                    "whole_life_pressure": "Three days to convene the Rotating Council on her Tri-Pillar Constitution before Briggs's Saturday deadline.",
                    "sensory_perceptions": {
                        "sight": "Galloway's highlighted line reading 'Francis Langford, co-drafter of Clause Four, April 1864'.",
                        "hearing": "Philippa Grant describing the dual brass lock on the unsealed Master Ledger.",
                        "touch_and_kinesthetics": "Fountain pen moving briskly across her notebook.",
                        "smell": "Paper dust and dry radiator warmth.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Philippa Grant kneeling by the thawed springhouse lintel reading 'MDCCCLXIV - LXIII / KAL. APR.' aloud."],
                    "emotions": {
                        "surface_emotion": "Bright, sharp focus",
                        "hidden_underlying_emotion": "Sudden realization that April 1 in Kent and May 4 in Bramwell are two halves of one final lock",
                    },
                    "needs": ["Ask Julian Brooks to inspect Whitehall's scan of the second brass lock before they cross the Atlantic"],
                    "intentions": "Confirm their March 5 arrival in Kent and alert Julian Brooks and Vivienne about the dual brass clasp.",
                    "internal_monologue": "A dual brass lock on an eighteen sixty-four Master Ledger, and Francis Langford co-drafted Clause Four itself. Wait until Julian Brooks runs his eyes over Whitehall's scan of that second keyhole.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. GALLOWAY'S BLUE RIDGE FIELD OFFICE - MORNING\n\n"
                "Galloway's fourteen-dollar bled radiator hums silent beside frosted blinds. INVESTIGATOR GALLOWAY leans over his transatlantic speakerphone before unshielded CLARA, HENRIK, SHERIFF COLE HARLAN, and Damian as DR. ALISTAIR FINCH, PHILIPPA GRANT, and BEATRICE ASHWORTH join live from England.\n\n"
                "BEATRICE ASHWORTH (V.O.)\n"
                "Good morning, Virginia. Vivienne's three Appalachian cuttings rooted cleanly in Kent's cold-frames, and my first quarterly Medway Glazing payment cleared on schedule. Now skip Oxford diplomacy ten seconds, Alistair: my third-generation master glazier Gareth Pym staged oak rafters for April first with six Kent tradesmen on his payroll, and this morning Mayfair insolvency silk Clive Redfern expanded Threadneedle and Bishopsgate Creditors' High Court contest over my one-hundred-eighty-thousand-pound suspense escrow AND claimed subrogated liquidation rights over Thames and Solent's unsealed eighteen sixty-four Master Ledger. Leave your wallets bolted shut in Virginia, Henrik! "
                + sc("M", "person_or_agent", "npc_clive_redfern", 50, {"location": "london_lincolns_inn", "age": 56, "role": "insolvency_barrister_threadneedle_bishopsgate_creditors", "vervain_protected": False, "emotional": "clinical_mayfair_liquidation_aggression"}, "Mayfair insolvency barrister Clive Redfern expands April 1 High Court contest over Kent's £180,000 suspense escrow and the 1864 Master Ledger")
                + "\n\n"
                "ALISTAIR FINCH (V.O.)\n"
                "Beatrice states the peril cleanly. Worse, Whitehall's vault inspection confirmed the unsealed eighteen sixty-four Master Ledger sits bolted under a dual brass lock requiring two distinct antique keys before UK Serious Fraud can even turn page one.\n\n"
                "INVESTIGATOR GALLOWAY taps a fresh crimson-stamped Richmond page straight beneath Clara's eyes.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "First, quick sidebar off my morning wire: Nassau confirmed Celeste Bain cleared month two of her twelve-month bar probation spotless. Second, to answer Damian's question, Simon Pritchard just signed an addendum in Richmond naming who actually deposited that eighteen sixty-four Master Ledger with Thames and Solent: nineteenth-century English barrister Francis Langford of Langford-on-Medway. He was not a creditor shark, folks. He co-drafted Clause Four, 'No Forced Mind Within the County Seal,' alongside Evelyn Reid and Thomas Hargrave! "
                + sc("M", "person_or_agent", "npc_investigator_galloway", 25, {"knowledge_gained": "francis_langford_co_drafted_clause_four_and_deposited_1864_master_ledger"}, "Galloway delivers Pritchard's proffer addendum identifying Francis Langford as co-drafter of Clause Four")
                + "\n\n"
                "PHILIPPA GRANT (V.O.)\n"
                "And Francis Langford's private eighteen sixty-four correspondence inside Kew matches the exact 'Kalends of April' chisel hand we found under your springhouse Broad Arrow, Clara!\n\n"
                "SHERIFF COLE HARLAN\n"
                "I will transmit Martin's DOJ proffer addendum straight into Sir Edward Markham's Whitehall queue before noon, and Bramwell's Vault One stays double-bolted right here while you cross.\n\n"
                "CLARA\n"
                "Send Julian Brooks high-resolution scans of that dual brass lock tonight, Philippa! We lock our Bramwell succession draft Saturday afternoon, then Henrik, Vivienne, Damian, and I land in Kent on March sixth ready for Redfern and Langford alike."
            )
        },
        "player_handoff": {
            "active_dilemma": "Mayfair barrister Clive Redfern is squeezing Kent master glazier Gareth Pym's April 1 payroll via High Court contest just as Richmond's proffer reveals Francis Langford co-drafted Clause Four itself; first, Clara must win over the Rotating Coastal Council on her Tri-Pillar Civic Constitution before Councilman Briggs's Saturday deadline.",
            "prompt": "Stand calmly beside Henrik inside Founders' Archive Reading Room at 4:15 PM Wednesday as Rotating Chair Margaret Fenwick, Eleanor Marsh, Graham Pinckney, Vivienne Hargrave, Walter Hollis, Tessa Whitmore, and Mayor Odom clash over Clara's Tri-Pillar post-bloodline constitution.",
        },
    }

    # =========================================================================
    # BEAT 260: Three Pillars, Zero Bloodlines (Wednesday, Feb 24, 2027 | 4:15 PM)
    # =========================================================================
    move_260 = (
        "Fifty-three hours and thirty-five minutes later at four-fifteen crisp Wednesday afternoon "
        "inside Founders' Archive Reading Room beside Vault One and County Asset Tag four-oh-nine, "
        "I stand motionless near Henrik with both hands visible and zero compulsion across one "
        "hundred and ninety-six consecutive beats. Listening quietly as unshielded Clara lays her "
        "draft Article Twelve Tri-Pillar Civic Succession Constitution plus our signed voluntary "
        "renunciation of any hereditary Halvorsen veto flat across oak before Mayor Odom, Walter "
        "Hollis, and Deputy Clerk Tessa Whitmore while Margaret Fenwick, Eleanor Marsh, Graham "
        "Pinckney, Owen Gallagher, and Vivienne Hargrave join live on screen, I wait steadily as "
        "old coastal loyalties collide head-on with post-bloodline democracy."
    )
    beat_260: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 260,
            "scene_title": "Three Pillars, Zero Bloodlines",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-02-24T16:15:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 -- 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 5 hours 35 minutes",
            "calendar_check": "Advances monotonically +2d 5h 35m from 2027-02-22T10:40:00Z to 2027-02-24T16:15:00Z (Wednesday late afternoon; 3 days before Briggs's Saturday Town Hall).",
            "why_cut_here": "Forces an authentic ideological clash between Baltimore's hereditary caution (Eleanor Marsh) and post-bloodline civic architecture (Clara, Vivienne, Owen Gallagher), then lets Deputy Clerk Tessa Whitmore spot a genuine legal vulnerability in Pillar Two that makes the draft bulletproof.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants all seven American houses plus Bramwell's civil servants to endorse her Tri-Pillar Civic Constitution ending bloodline custody forever; Eleanor Marsh fears democratic capture; Tessa Whitmore demands an anti-amendment lock.",
                    "what_if_they_fail": "Councilman Briggs rejects a weak draft on Saturday and drives a hostile 5-vote municipal seizure before May 4.",
                    "why_now": "Only seventy hours remain until Saturday's 1:30 PM Town Hall deadline and nine days until Clara, Vivienne, and the Halvorsens fly to England.",
                },
                "value_charge_flip": "constitutional_draft: idealized -> stress_tested_and_hardened",
                "active_opposition_and_clock": "70 hours to Saturday, Feb 27 Town Hall deadline (`trg_bramwell_centennial_vault_one_succession`).",
                "someone_behaves_badly": "Eleanor Marsh snaps sharply across the conference screen warning that ending Reid-Hargrave hereditary standing will sell Vault One to Richmond within ten years, prompting Vivienne Hargrave to cut her off flatly with unsentimental honesty.",
            },
            "core_problem": "IS: Eleanor Marsh distrusts elected municipal seats on Vault One, while Tessa Whitmore proves an unfortified Pillar Two could still be amended away by a future partisan council. SHOULD: Hard-code a Tri-Pillar Supermajority & Judicial-Review Lock so neither bloodlines nor future council blocs can capture Vault One.",
            "pressure_and_dilemma": "Excluding elected citizens alienates Bramwell's voters and Calvin Briggs; leaving the municipal pillar easily amendable proves Eleanor Marsh's worst fear right.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_START),
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Damian and Henrik have voluntarily signed a permanent renunciation of any hereditary Halvorsen veto over Vault One",
                        "Clara's draft splits custody equally among Civil-Service Clerk/Archivist (Pillar 1), Elected Municipal & Watershed Steward (Pillar 2), and Rotating Chamber One Coastal Peer (Pillar 3)",
                    ],
                    "falsely_believes": [
                        "Initially fears local small-town voters cannot hold the line against corporate bond sharks over fifty years",
                    ],
                    "hides": [
                        "Deep reluctant admiration seeing Vivienne and Clara voluntarily walk away from hereditary power",
                    ],
                    "must_not_know": [
                        "That Francis Langford's 1864 Master Ledger explicitly demands this exact post-bloodline proof on April 1",
                    ],
                },
                "npc_tessa_whitmore": {
                    "knows": [
                        "Under standard Virginia municipal bylaws, a simple 3-of-5 future council vote can quietly amend Pillar Two's appointment rules unless locked under Chancery supermajority review",
                    ],
                    "falsely_believes": [
                        "That Chamber One's coastal custodians are strictly historic preservation boards",
                    ],
                    "hides": [
                        "Sharp professional relish catching a statutory loophole before Councilman Briggs can",
                    ],
                    "must_not_know": [
                        "Vampire biology or vervain compulsion lore",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "She has no children to inherit Alderbrook Hall and refuses to pretend mortal family trees last forever",
                        "Julian Brooks is driving to Alderbrook Friday morning with Whitehall's scans of the 1864 Master Ledger's dual brass lock",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Quiet peace knowing her craft and open USPTO commons will outlast her surname",
                    ],
                    "must_not_know": [
                        "What Julian Brooks is about to discover about Lock Two matching Hargrave Foundry Alloy Pour Three",
                    ],
                },
            },
            "cause_and_effect": "Beat 258 forced Clara to draft a real post-bloodline constitution by Feb 27 -> Because of that, she convenes Chamber One, Vivienne, Walter, Tessa, and Mayor Odom -> Eleanor's warning and Tessa's statutory loophole catch harden the Tri-Pillar Charter with a Chancery Supermajority Lock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Politely asking Eleanor to trust Clara's good heart.",
                    "original_chosen_reaction": "Cutting straight across Eleanor's hereditary anxiety with unsentimental Tidewater candor: she has zero children behind her glasshouse, bloodlines end, and honest institutions outlast surnames.",
                    "new_light_reframe": "Elevates the constitutional debate straight to Season 5's deepest human-legacy theme.",
                    "voice_fingerprint_check": "Dry Tidewater precision ('I have zero heirs waiting behind course five', 'build masonry that stands without a family crest').",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Nodding passively while coastal elders debate above her head.",
                    "original_chosen_reaction": "Pointing a yellow highlighter dead onto Section 6 of Clara's draft and catching the exact Virginia municipal-bylaw amendment gap Calvin Briggs would spot inside ten minutes on Saturday.",
                    "new_light_reframe": "Proves why ordinary civil-service mastery beats hereditary mystique.",
                    "voice_fingerprint_check": "Crisp clerk-of-records steel ('Virginia Code fifteen-point-two', 'lock Pillar Two under Chancery supermajority').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded stillness watching his own voluntary renunciation of hereditary estate veto rest on oak.",
                    "whole_life_pressure": "Driving east to Alderbrook Friday morning to see Julian Brooks's Whitehall lock scans before Saturday's Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Henrik's neat signature beside his own on the Halvorsen hereditary-veto renunciation sheet.",
                        "hearing": "Graham Pinckney grunting rare approval over Tessa Whitmore's statutory catch.",
                        "touch_and_kinesthetics": "Warm brass rail cool beneath his open knuckles.",
                        "smell": "Old vellum and cedar shelving.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 121 counter-initialing Vivienne's plain-English margin edit on Nathaniel Hargrave without flinching."],
                    "emotions": {
                        "surface_emotion": "Dry, unburdened calm",
                        "hidden_underlying_emotion": "Deep quiet certainty that letting go of ownership is the cleanest strength he has ever held",
                    },
                    "needs": ["Keep out of Bramwell's civic vote and honor every line of the Tri-Pillar renunciation"],
                    "intentions": "Stand steady beside Henrik and watch Tessa and Clara seal the supermajority clause.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-bright archival joy watching Tessa Whitmore strengthen her draft in real time.",
                    "whole_life_pressure": "Getting the revised Tri-Pillar draft printed for every Bramwell voter before Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Tessa's yellow highlighter cutting straight across Section 6 while Eleanor Marsh slowly lowers her pen.",
                        "hearing": "Owen Gallagher reminding the screen that St. Michaels survived because neighbors backed neighbors.",
                        "touch_and_kinesthetics": "Ink-warm nib scratching crisp edits into the margin.",
                        "smell": "Printer toner and aged paper.",
                        "taste": "Faint tea.",
                    },
                    "triggered_memories": ["Standing on Beat 254's threshold realizing Walter Hollis's thirty mortal years were the real treasure."],
                    "emotions": {
                        "surface_emotion": "Luminous, pragmatic resolve",
                        "hidden_underlying_emotion": "Gratitude knowing Bramwell's future rests on craft rather than her last name",
                    },
                    "needs": ["Lock Tessa's Chancery Supermajority clause in ink and drive east to Vivienne and Julian Friday morning"],
                    "intentions": "Adopt Tessa's edit immediately and confirm unanimous Chamber One backing for Saturday's Town Hall.",
                    "internal_monologue": "Tessa just saved us from a five-year municipal trap Calvin Briggs would have torn open in ten seconds. Now even Eleanor Marsh sees that real statutory craft beats hereditary pride.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled brotherhood watching Halvorsen Manor surrender its 163-year hereditary veto cleanly.",
                    "whole_life_pressure": "Packing his modest wool kit for England while ensuring Mill Creek's 396 acres stay patrolled.",
                    "sensory_perceptions": {
                        "sight": "His own ink dry beside Damian's on the voluntary renunciation rider.",
                        "hearing": "Vivienne cutting across Eleanor Marsh with clean Tidewater flint.",
                        "touch_and_kinesthetics": "Scarred left shoulder relaxed beneath gray wool.",
                        "smell": "Oak wood and crisp winter air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on the west portico in Beat 188 watching Mrs. Holloway's grandson wave along the open trail."],
                    "emotions": {
                        "surface_emotion": "Quiet, unhurried peace",
                        "hidden_underlying_emotion": "Profound relief seeing the house finally outgrow its own surname",
                    },
                    "needs": ["Stand beside Clara and Tessa cleanly without overstepping into county governance"],
                    "intentions": "Confirm their voluntary renunciation stays irrevocable on the county record.",
                    "internal_monologue": "A hundred sixty-three years guarding stone by bloodline, and signing away our own hereditary veto feels lighter than laying down heavy timber.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Clara's Tri-Pillar Civic Succession Draft lies beside Damian and Henrik's signed hereditary-veto renunciation before MAYOR ODOM, CLERK HOLLIS, and TESSA WHITMORE while MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY, OWEN GALLAGHER, and VIVIENNE HARGRAVE glow live on screen.\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Stop rushing into noble applause, Margaret! Hereditary Reid and Hargrave standing kept commercial speculators out of Vault One for a hundred sixty-three years! Hand one-third of custody to an elected town seat and strip bloodline veto forever, and one bad November sells Bramwell back to Richmond inside a decade!\n\n"
                "VIVIENNE HARGRAVE (V.O.)\n"
                "Cut the romantic dynasty lecture, Eleanor! I have zero children waiting behind course five of Alderbrook's lime stone, and bloodlines end whether Baltimore likes it or not! You do not protect a watershed by praying a family tree never runs dry; you build masonry that stands upright without a crest!\n\n"
                "OWEN GALLAGHER (V.O.)\n"
                "Vivienne is right, Eleanor. St. Michaels nearly drowned under hereditary silence; neighbors watching neighbors in open daylight is what pulled us clear.\n\n"
                "TESSA WHITMORE slides a yellow highlighter sharply across Section Six of Clara's draft without raising her voice.\n\n"
                "TESSA WHITMORE\n"
                "Both halves of this room missed the actual Virginia statute, Miss Reid. Under County Code fifteen-point-two, Pillar One's civil-service clerk and Pillar Three's rotating coastal peer hold clean walls, yet nothing in Section Six stops a future three-of-five Town Council from amending Pillar Two's watershed seat into a partisan appointment five years from now. Calvin Briggs will spot that hole in thirty seconds Saturday afternoon. Lock all three pillars under an unamendable Virginia Chancery Supermajority Covenant requiring unanimous tri-pillar consent plus public judicial review. "
                + sc("M", "person_or_agent", "npc_tessa_whitmore", 25, {"social_relational": "earned_transatlantic_constitutional_respect"}, "Tessa Whitmore catches the municipal-bylaw amendment gap and designs the Chancery Supermajority Lock")
                + "\n\n"
                "GRAHAM PINCKNEY (V.O.)\n"
                "Well now. Whoever trained that deputy clerk earned every dime of his thirty-year pension, Walter. Put Miss Whitmore's Chancery Supermajority Lock straight onto Section Six, and Charleston backs Bramwell's post-bloodline charter without blinking.\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "Grudgingly, Miss Whitmore, that closes my objection cleanly. Baltimore endorses the hardened Tri-Pillar Constitution.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Seven American houses unanimous, Clara! Put it in print for Calvin Briggs Saturday afternoon. And Vivienne, Julian Brooks drives down to Alderbrook Friday morning carrying Whitehall's high-resolution scans of London's dual brass lock."
            )
        },
        "player_handoff": {
            "active_dilemma": "Deputy Clerk Tessa Whitmore's Chancery Supermajority Lock won unanimous Chamber One backing for Clara's Tri-Pillar Constitution ahead of Saturday's Town Hall showdown; tomorrow morning Chief Conservation Chemist Julian Brooks unveils Whitehall's scans of London's 1864 dual brass lock at Alderbrook Hall.",
            "prompt": "Drive east to Alderbrook Hall at 11:20 AM Friday beside unshielded Clara and Henrik to stand clear of Vivienne Hargrave's completed fifth stone course as Julian Brooks lays Whitehall's dual-lock spectral scans across her timber sawhorse.",
        },
    }

    return [
        (move_257, beat_257),
        (move_258, beat_258),
        (move_259, beat_259),
        (move_260, beat_260),
    ]


def _build_chunk_19_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 261-264 (Course Five in Goochland Thaw, The Councilman's Ballot, Clerkenwell Wire Bramwell Porch, Rain on the Pack Lamp Clicked Dark)."""

    # =========================================================================
    # BEAT 261: Course Five in Goochland Thaw (Friday, Feb 26, 2027 | 11:20 AM)
    # =========================================================================
    move_261 = (
        "Forty-three hours and five minutes later at eleven-twenty crisp Friday morning east along "
        "the thawing James River at Alderbrook Hall, I step calmly clear of the wrought-iron gate "
        "beside unshielded Clara and Henrik with both hands open and zero compulsion across one "
        "hundred and ninety-seven consecutive beats. Admiring five pale, plumb courses of "
        "self-funded lime-and-stone masonry rising around Dr. Vivienne Hargrave's steaming winter "
        "cold-frames without offering a single brick or word of carpentry advice, I lean quietly "
        "beside Chief Conservation Chemist Julian Brooks as he spreads Whitehall's high-resolution "
        "dual-lock scans across her timber sawhorse."
    )
    beat_261: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 261,
            "scene_title": "Course Five in Goochland Thaw",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2027-02-26T11:20:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 -- 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 19 hours 5 minutes",
            "calendar_check": "Advances monotonically +1d 19h 5m from 2027-02-24T16:15:00Z to 2027-02-26T11:20:00Z (Friday late morning in Goochland; 26h before Saturday Town Hall).",
            "why_cut_here": "Delivers a crisp multi-season physical forensic payoff: Julian Brooks proves Lock Two of London's 1864 Master Ledger was cast in Thomas Hargrave's November 1864 Alloy Pour Three brass, proving England and Virginia built the Kalends of April lock together and bringing Vivienne into the Kent crossing as a necessary co-keyholder.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian Brooks and Clara want to know what opens Lock Two of Thames & Solent's unsealed 1864 Master Ledger; Vivienne wants to verify whether her ancestor's 1864 foundry ledger holds the missing transatlantic counter-key without abandoning her Goochland masonry crew.",
                    "what_if_they_fail": "Whitehall cannot lawfully unseal the 1864 Master Ledger before April 1, leaving Mayfair barrister Clive Redfern free to claim corporate liquidation priority.",
                    "why_now": "Whitehall transmitted spectral scans last night and Vivienne's stone foreman needs two-week instructions before she boards a Heathrow flight.",
                },
                "value_charge_flip": "dual_lock_riddle: opaque -> alloy_pour_three_match_confirmed",
                "active_opposition_and_clock": "26 hours to Briggs's Saturday Town Hall and 34 days to April 1 in London.",
                "someone_behaves_badly": "Vivienne Hargrave gently but firmly waves Henrik back when he reaches to tap a plumb line on course five, reminding him with dry Tidewater edge that not one ounce of Halvorsen lime sits in her walls.",
            },
            "core_problem": "IS: London's 1864 Master Ledger carries two locks -- Lock One belonging to Langford-on-Medway and Lock Two cast in 1864 Hargrave Foundry Alloy Pour Three brass matching Thomas Hargrave's private study key. SHOULD: Carry Vivienne's authenticated 1864 foundry counter-key to Whitehall beside USPTO Accession 2027-US-KEW-102 while keeping Alderbrook's self-funded masonry rolling.",
            "pressure_and_dilemma": "Leaving Alderbrook's east glasshouse crew mid-winter tests Vivienne's hard-won budget, yet without her grandfather's Alloy Pour Three counter-key London cannot open Page One of the 1864 Master Ledger.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_START),
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Whitehall's XRF scan of Lock Two on the 1864 Master Ledger registers 71% copper, 27% zinc, and trace Tidewater antimony -- an exact four-decimal match to Hargrave Foundry Alloy Pour Three",
                        "USPTO Accession 2027-US-KEW-102 mirrors remain live and spotless across USDA Beltsville and Kew Gardens",
                    ],
                    "falsely_believes": [
                        "That the dual lock was simply nineteenth-century maritime security against bank clerks",
                    ],
                    "hides": [
                        "Boyish conservationist thrill connecting a four-season metallurgy thread straight into Whitehall",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her self-funded stonework cleared course five plumb with zero Halvorsen debt and course six starts March 10 under her foreman",
                        "An unmarked triangular sand-cast bronze ward-key tucked inside the back ribbon of Thomas Hargrave's scorched 1864 pour-book matches Julian's Lock Two caliper tracing to the millimeter",
                    ],
                    "falsely_believes": [
                        "None yet regarding Colin Langford's April 1 Terminal Review notice",
                    ],
                    "hides": [
                        "Quiet awe realizing her great-great-grandfather built a lock meant to wait 163 years for honest hands",
                    ],
                    "must_not_know": [
                        "What Calvin Briggs plans to file at Bramwell Town Hall tomorrow afternoon",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Thomas Hargrave, Evelyn Reid, and Francis Langford co-designed the Kalends of April lock across both sides of the ocean",
                        "Tomorrow at 1:30 PM she faces Councilman Briggs with Tessa Whitmore's hardened Tri-Pillar draft",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Deep pride seeing Vivienne stand beside five clean stone courses wholly free of federal plastic and private debt",
                    ],
                    "must_not_know": [
                        "That Redfern's syndicate hides two Bayshore offshore nominees",
                    ],
                },
            },
            "cause_and_effect": "Beat 259 alerted Clara and Julian to London's dual-lock 1864 Master Ledger -> Because of that, Julian compares Whitehall's scan to his Vault Two XRF baselines at Alderbrook Hall -> Lock Two matches 1864 Hargrave Foundry Alloy Pour Three, bringing Vivienne and Thomas Hargrave's counter-key into the March Atlantic crossing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Thanking Henrik warmly for inspecting her stonework and offering to travel together as one happy family.",
                    "original_chosen_reaction": "Waving Henrik cleanly back from her plumb line with dry Tidewater humor, pulling Thomas Hargrave's dull triangular bronze key off her scorched 1864 pour-book spine, and instructing her masonry foreman on course six before agreeing to fly east strictly as Chamber Two's co-custodian.",
                    "new_light_reframe": "Preserves Vivienne's fierce self-reliance while linking Season 2's foundry melt straight to Season 5's London climax.",
                    "voice_fingerprint_check": "Crisp Tidewater botanist precision ('not one trowel of Halvorsen mortar', 'triangular ward-key sewn inside my grandfather's spine').",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Lecturing dramatically about mystical destiny uniting England and Virginia.",
                    "original_chosen_reaction": "Reading four decimal places off his caliper overlay like a delighted museum chemist and immediately booking his own March 10 Heathrow flight under Rotating Council budget to witness the Whitehall unsealing.",
                    "new_light_reframe": "Grounds a 163-year transatlantic clue in crisp, believable conservation science.",
                    "voice_fingerprint_check": "Enthusiastic bench-chemist clarity ('seventy-one percent copper, twenty-seven zinc, trace Tidewater antimony', 'exact ward-pitch match').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 197-beat satisfaction watching honest metallurgy connect every chapter since Season 1's brass locket.",
                    "whole_life_pressure": "Driving back west through Route 6 thaw to stand beside Clara at Calvin Briggs's Saturday Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Five crisp pale courses of lime stone gleaming beside steaming glass frames free of federal plastic.",
                        "hearing": "The clean metallic clink of Thomas Hargrave's dull bronze key settling onto Julian's caliper sheet.",
                        "touch_and_kinesthetics": "Cool river wind across his wool lapel, hands open and still.",
                        "smell": "Wet lime mortar, winter earth, and crimson vervain leaves.",
                        "taste": "Crisp river air.",
                    },
                    "triggered_memories": ["Standing in these charred ruins on December 22 when Vivienne first pulled out the 1864 foundry pour-book."],
                    "emotions": {
                        "surface_emotion": "Dry, admiring stillness",
                        "hidden_underlying_emotion": "Genuine respect watching Vivienne's glasshouse rise strictly on her own honest labor",
                    },
                    "needs": ["Keep clear of Vivienne's stonework pride and back Clara cleanly for tomorrow's Bramwell Town Hall"],
                    "intentions": "Watch Julian verify the ward-pitch match without offering unsolicited advice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride in five clean courses built on her own five-year budget, paired with sharp curiosity about Francis Langford.",
                    "whole_life_pressure": "Paying her stone crew's February draw cleanly before flying to Kent next week.",
                    "sensory_perceptions": {
                        "sight": "Her triangular sand-cast bronze ward-key matching Whitehall's Lock Two scan down to the chamfer.",
                        "hearing": "Henrik laughing dryly and stepping cleanly back from her plumb string.",
                        "touch_and_kinesthetics": "Chalky lime dust dry on her canvas work gloves.",
                        "smell": "Damp mortar and green vervain sap.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Holding her late father's ledger in December frost swearing Alderbrook would stand on its own feet."],
                    "emotions": {
                        "surface_emotion": "Brisk, unyielding composure",
                        "hidden_underlying_emotion": "Deep thrill knowing Thomas Hargrave built half of London's Kalends of April lock",
                    },
                    "needs": ["Leave airtight course-six instructions for her foreman and carry the Alloy Pour Three counter-key safely to Kent"],
                    "intentions": "Lock the bronze key inside her leather specimen box and confirm her March 5 flight beside Clara.",
                    "internal_monologue": "Five clean stone courses, zero yellow federal plastic, zero Halvorsen debt, and my great-great-grandfather cast the exact key London needs to open Page One. Beatrice is going to have quite a morning in Kent.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded archival electricity seeing Seasons 1 through 5 snap into one unbroken 1864 circuit.",
                    "whole_life_pressure": "Finalizing printed copies of Tessa's hardened Tri-Pillar Constitution for Bramwell voters tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks grinning over his brass calipers beside five courses of Virginia limestone.",
                        "hearing": "The James River running brisk below the winter bluff.",
                        "touch_and_kinesthetics": "Warm linen envelope holding her Saturday Town Hall draft tucked under her arm.",
                        "smell": "River mist and pale lime stone.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 84 inspecting Thomas Hargrave's slanted-Roman chisel inside her retired brass locket."],
                    "emotions": {
                        "surface_emotion": "Bright archival command",
                        "hidden_underlying_emotion": "Quiet awe at how carefully Evelyn Reid, Thomas Hargrave, and Francis Langford planned 163 years ahead",
                    },
                    "needs": ["Drive west tonight so Bramwell's voters get every comma of the Tri-Pillar Constitution at 1:30 PM tomorrow"],
                    "intentions": "Log Julian's spectral match cleanly and confirm March 5 travel with Vivienne.",
                    "internal_monologue": "Alloy Pour Three forged Evelyn's locket, the Fourth Seal underside, Charleston's Sixth Seal, AND Lock Two of London's Master Ledger. Tomorrow we face Calvin Briggs with spotless ink, and next week we open Page One in Whitehall.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - MORNING\n\n"
                "February sun warms five crisp courses of pale lime stone beside steaming cold-frames wholly clear of yellow plastic. VIVIENNE HARGRAVE waves HENRIK smoothly back off her plumb line as JULIAN BROOKS flattens Whitehall's XRF scans across a timber sawhorse before unshielded CLARA and Damian.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Hands off my plumb string, Henrik Halvorsen! Course five stands square on my own five-year budget without a single trowel of Halvorsen lime, and my mason crew starts course six March tenth on schedule. Now show us what Whitehall wired overnight, Julian.\n\n"
                "HENRIK lifts both empty hands in dry, amused retreat.\n\n"
                "HENRIK\n"
                "Lesson permanently learned, Doctor. Straightest lime masonry on the James River, strictly yours.\n\n"
                "JULIAN BROOKS lays a translucent brass caliper sheet straight over Whitehall's glowing Lock Two photograph.\n\n"
                "JULIAN BROOKS\n"
                "First, USPTO Accession Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two mirrors across Beltsville and Kew both pinged green this morning. Second, look at Whitehall's spectral alloy reading off Lock Two on Thames and Solent's unsealed eighteen sixty-four Master Ledger: seventy-one percent copper, twenty-seven zinc, trace Tidewater antimony. Exact four-decimal match to Hargrave Foundry Alloy Pour Three from November eighteen sixty-four! Lock One belongs to Langford-on-Medway in Kent, and Thomas Hargrave cast Lock Two right here on the James River! "
                + sc("M", "person_or_agent", "npc_julian_brooks", 25, {"knowledge_gained": "london_1864_master_ledger_lock_two_matches_hargrave_alloy_pour_three"}, "Julian Brooks matches Lock Two of London's 1864 Master Ledger to Hargrave Foundry Alloy Pour Three")
                + "\n\n"
                "VIVIENNE HARGRAVE goes completely still for two beats, then reaches inside the scorched calfskin spine of Thomas Hargrave's 1864 pour-book and slides out a dull, triangular sand-cast bronze ward-key.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Stitched inside my great-great-grandfather's ledger ribbon for a hundred sixty-three years; I always assumed it belonged to a lost greenhouse cabinet. Lay your brass calipers across those teeth, Julian. "
                + sc("W", "object", "obj_hargrave_alloy_pour_three_ward_key", 75, {"ownership_possession": "npc_vivienne_hargrave", "spatial_location": "alderbrook_hall_conservatory_ruins", "physical_condition": "authenticated_1864_alloy_pour_three_triangular_ward_key_matching_london_lock_two"}, "Vivienne produces Thomas Hargrave's 1864 Alloy Pour Three counter-key matching London Master Ledger Lock Two")
                + "\n\n"
                "JULIAN BROOKS\n"
                "Dead-on ward-pitch match to the tenth of a millimeter! Francis Langford, Evelyn Reid, and Thomas Hargrave built that April first lock together across an ocean! I am booking my own Rotating Council flight to Heathrow on March tenth to witness Whitehall turn both keys.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Then I leave my foreman signed stone specs for course six and fly to Kent beside you three on March fifth strictly as Chamber Two's co-custodian. Nobody opens Hargrave brass behind my back.\n\n"
                "CLARA\n"
                "One clean transatlantic circuit from Beat One's locket straight to London's Master Ledger. Drive west tonight, gentlemen; tomorrow at one-thirty Calvin Briggs gets our hardened Tri-Pillar Constitution in broad daylight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Julian Brooks proved Lock Two of London's 1864 Master Ledger was cast in Hargrave Foundry Alloy Pour Three and Vivienne uncovered Thomas Hargrave's matching bronze counter-key; now Clara returns west to face Councilman Calvin Briggs's Saturday 1:30 PM Town Hall deadline.",
            "prompt": "Take your seat quietly in the rear citizen row of packed Bramwell Town Hall at 1:30 PM Saturday beside Henrik with empty hands as Clara presents Tessa Whitmore's hardened Tri-Pillar Constitution to Councilman Calvin Briggs and two hundred Bramwell neighbors.",
        },
    }

    # =========================================================================
    # BEAT 262: The Councilman's Ballot (Saturday, Feb 27, 2027 | 1:30 PM)
    # [PLANTS SEASON 5 ACT I TRIGGER #1: trg_bramwell_council_vault_one_plebiscite]
    # =========================================================================
    move_262 = (
        "Twenty-six hours and ten minutes later at one-thirty crisp Saturday afternoon inside packed "
        "Bramwell Town Hall, I sit utterly still in the rear oak row beside Henrik with both hands "
        "open on my knees and zero compulsion across one hundred and ninety-eight consecutive beats. "
        "Dropping my eyes calmly off wholly unshielded Councilman Calvin Briggs as unshielded Clara "
        "lays our hardened Tri-Pillar Civic Succession Constitution, Tessa Whitmore's Chancery "
        "Supermajority Lock, and Halvorsen Manor's signed hereditary-veto renunciation onto Mayor "
        "Odom's oak table before Sheriff Harlan, Walter Hollis, Russell Dalton, and two hundred "
        "neighbors, I wait cleanly for Bramwell's newest councilman to cast his hardball counter-move."
    )
    beat_262: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 262,
            "scene_title": "The Councilman's Ballot",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2027-02-27T13:30:00Z",
            "in_world_day_label": "Saturday, Feb 27, 2027 -- 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d 2h 10m from 2027-02-26T11:20:00Z to 2027-02-27T13:30:00Z (Saturday afternoon Town Hall deadline; 33 days to April 1, 66 days to May 4).",
            "why_cut_here": "Plants Season 5 Act I Trigger #1 (`trg_bramwell_council_vault_one_plebiscite`) cleanly: Calvin Briggs respects Tessa's Chancery lock yet invokes a binding 45-day Bramwell Public Plebiscite & Charter Freeze requiring full plain-daylight disclosure of London's unsealed 1864 Master Ledger before voters ratify Vault One's constitution by May 4.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Councilman Calvin Briggs wants full democratic voter ratification and zero hidden London footnotes before Bramwell surrenders council amendment rights under Tessa's supermajority lock; Clara and Mayor Odom want Bramwell to pass the Tri-Pillar Constitution cleanly by May 4.",
                    "what_if_they_fail": "If London's 1864 Master Ledger stays sealed or conceals an undisclosed obligation over Bramwell, voters reject the Tri-Pillar Charter on May 4 and Vault One defaults to simple five-vote council control.",
                    "why_now": "Today is Briggs's Feb 27 deadline and Clara, Vivienne, and both Halvorsens fly to England in six days.",
                },
                "value_charge_flip": "local_constitutional_settlement: within_reach -> tied_directly_to_london_daylight",
                "active_opposition_and_clock": "Councilman Briggs's binding 45-day Article Twelve Public Plebiscite & Charter Freeze (`trg_bramwell_council_vault_one_plebiscite`) colliding straight with London's April 1 Master Ledger clock.",
                "someone_behaves_badly": "Councilman Calvin Briggs deliberately points out across a packed hall that Clara and the Halvorsen brothers are boarding a plane to England for a whole month right while asking taxpayers to sign an unamendable Chancery lock.",
            },
            "core_problem": "IS: Briggs files a formal Article Twelve Public Plebiscite & Charter Freeze demanding every Bramwell voter read every word of London's unsealed 1864 Master Ledger before May 4 ratification. SHOULD: Win London's April 1 High Court & Master Ledger fight in complete daylight and bring the whole unedited text home to Bramwell voters.",
            "pressure_and_dilemma": "Fighting Briggs's voter plebiscite makes Clara look like she is hiding London secrets; accepting it means London's April 1 unsealing MUST end spotless or Bramwell's voters default Vault One to five partisan council votes on May 4.",
            "active_triggers_and_rules_audit": _audit_triggers(FIVE_START),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Tessa Whitmore's Chancery Supermajority Lock genuinely blocks both hereditary dynasties and partisan buyouts",
                        "Clara, Vivienne, and the Halvorsens are flying to London next week over an unsealed 1864 English ledger touching Kent and Bramwell",
                    ],
                    "falsely_believes": [
                        "Suspects there may be an inconvenient 1864 financial or legal fine-print tie buried inside London's ledger",
                    ],
                    "hides": [
                        "Real respect for Tessa Whitmore's clean drafting alongside determination to make sure voters sign with eyes wide open",
                    ],
                    "must_not_know": [
                        "Vampire biology or supernatural compulsion lore",
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "Clara and Mayor Odom kept every promise on his honest creek-buffer contract",
                        "Asking to read London's 1864 ledger before locking a hundred-year town charter is plain common sense",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Quiet hope that Bramwell finally writes a charter his grandkids never have to fight lawyers over",
                    ],
                    "must_not_know": [
                        "Vampire biology or vervain immunity",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Accepting Briggs's voter plebiscite cleanly is the only honorable path consistent with Season 1-4's open-daylight ethos",
                        "Every word she uncovers in Whitehall and Kent now goes straight onto Bramwell's public ballot packet before May 4",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Fierce quiet joy watching Bramwell Crossing insist on reading its own fine print",
                    ],
                    "must_not_know": [
                        "That Colin Langford is preparing an April 1 Terminal Review notice in London",
                    ],
                },
            },
            "cause_and_effect": "Beat 260 produced Tessa Whitmore's hardened Tri-Pillar Constitution -> Because of that, Briggs respects the craftsmanship yet refuses to let an unamendable lock pass while London's 1864 ledger sits unopened -> Briggs plants `trg_bramwell_council_vault_one_plebiscite`, fusing Bramwell's May 4 vote directly to London's April 1 unsealing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Shredding Clara's draft in rage and storming out shouting insults.",
                    "original_chosen_reaction": "Tipping his hat grudgingly to Tessa Whitmore's Chancery lock, then sliding a wholly lawful Article Twelve Public Plebiscite & Charter Freeze across the desk so Bramwell's voters only lock the vault AFTER seeing every word of London's 1864 ledger in daylight.",
                    "new_light_reframe": "Turns a local political obstacle into a rock-solid thematic bridge uniting both Season 5 fronts.",
                    "voice_fingerprint_check": "Sharp fiscal-populist cadence ('read the whole horse's teeth before locking the barn', 'five-vote council default on May fourth').",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Arguing nervously that London's 1864 ledger is too sensitive for ordinary voters.",
                    "original_chosen_reaction": "Accepting Briggs's voter plebiscite outright on the microphone and promising to lay every unsealed London page straight onto Bramwell's library table before May 4.",
                    "new_light_reframe": "Proves Clara's unshielded integrity matches Bramwell's democratic maturity beat for beat.",
                    "voice_fingerprint_check": "Calm, crystalline archival candor ('every word we unseal in London comes straight onto this oak table before May fourth').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Steady 198-beat restraint admiring how cleanly a mortal councilman just tightened the stakes without a drop of corruption.",
                    "whole_life_pressure": "Six days until boarding Heathrow while ensuring Vault One stays untouched in Virginia under Harlan and Whitmore.",
                    "sensory_perceptions": {
                        "sight": "Two hundred Bramwell neighbors leaning forward as Briggs sets his cream plebiscite motion beside Walter Hollis's brass seal.",
                        "hearing": "Russell Dalton's deep orchardist drawl backing open daylight from row two.",
                        "touch_and_kinesthetics": "Empty hands calm on dark wool knees.",
                        "smell": "Wet February wool, oak polish, and warm hall radiator air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 56 sitting in this same hall watching Catherine Caldwell wave a $40M waterworks gun at these same teachers and farmers."],
                    "emotions": {
                        "surface_emotion": "Dry, attentive poise",
                        "hidden_underlying_emotion": "Deep respect seeing a small Virginia town refuse to sign anything blind ever again",
                    },
                    "needs": ["Keep zero interference in Bramwell's municipal vote and stand ready to unseal London's ledger cleanly"],
                    "intentions": "Watch Clara accept Briggs's plebiscite openly without flinching.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine pride refusing to be steamrolled by heritage eloquence while respecting Tessa's real legal rigor.",
                    "whole_life_pressure": "Town council budget hearings next Tuesday plus answering his Main Street neighbors honestly.",
                    "sensory_perceptions": {
                        "sight": "Clara accepting his plebiscite straight at the brass microphone without blinking.",
                        "hearing": "Low murmurs of approval rippling down the oak pews.",
                        "touch_and_kinesthetics": "Fountain pen clicking crisply over his motion docket.",
                        "smell": "Floor wax and winter wool.",
                        "taste": "Diner coffee.",
                    },
                    "triggered_memories": ["Swearing during his special election campaign never to rubber-stamp another backroom deal."],
                    "emotions": {
                        "surface_emotion": "Crisp, unapologetic resolve",
                        "hidden_underlying_emotion": "Reluctant admiration that Clara did not try to dodge a single voter question",
                    },
                    "needs": ["Get his Article Twelve Plebiscite Freeze entered cleanly onto Clerk Hollis's municipal roll"],
                    "intentions": "File the 45-day public drafting and plebiscite clock and hold Clara to bringing London's 1864 pages home in daylight.",
                    "internal_monologue": "Miss Whitmore wrote tight law, I will give her that. Now let us see whether whatever sits locked inside London's eighteen sixty-four safe can actually survive two hundred Bramwell voters reading it.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded certainty that transparency is never a liability.",
                    "whole_life_pressure": "Signing Vault One's dual custody handover with Walter, Tessa, and Cole Harlan Tuesday before flying March 5.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik nodding once from the rear rail in complete quiet support.",
                        "hearing": "Walter Hollis stamping Briggs's plebiscite docket onto the official town roll.",
                        "touch_and_kinesthetics": "Warm brass microphone steady beneath her fingertips.",
                        "smell": "Old oak and crisp paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 17 promising Damian that a town worth staying in is mostly dull Tuesdays lived honestly."],
                    "emotions": {
                        "surface_emotion": "Steady, open command",
                        "hidden_underlying_emotion": "Quiet determination to earn Bramwell's vote without a single hidden clause",
                    },
                    "needs": ["Accept the plebiscite cleanly and keep Tessa and Walter anchored at Vault One while she crosses to England"],
                    "intentions": "Commit on the public record to place every unsealed page of London's 1864 Master Ledger before Bramwell voters ahead of May 4.",
                    "internal_monologue": "Russell Dalton said it better than any lawyer: do not leave a single London footnote hidden under our stone. We open that ledger in Whitehall, beat Clive Redfern in daylight, and bring every page home to Main Street.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - AFTERNOON\n\n"
                "Two hundred neighbors fill the oak pews. Unshielded CLARA sets the hardened Tri-Pillar Civic Succession Draft and Halvorsen Manor's signed hereditary-veto renunciation before MAYOR ODOM, CLERK HOLLIS, TESSA WHITMORE, and CALVIN BRIGGS while SHERIFF COLE HARLAN guards the rail and Damian sits motionless beside HENRIK in back.\n\n"
                "CALVIN BRIGGS\n"
                "Credit where honestly due, Miss Whitmore, Miss Reid: locking all three pillars under a Virginia Chancery Supermajority Covenant plus a signed Halvorsen veto renunciation is real law, not museum lace. Now here is the catch nobody at that front table mentioned aloud. Next Friday, half this stewardship committee boards an airplane to England for a month over an unsealed eighteen sixty-four London ledger while asking Bramwell voters to sign an unamendable charter before May fourth!\n\n"
                "Briggs slides a crisp stamped municipal docket squarely beside Clerk Hollis's brass seal.\n\n"
                "CALVIN BRIGGS\n"
                "Under Article Twelve Municipal Procedure, I hereby enter a binding Forty-Five-Day Public Plebiscite and Charter Freeze! Zero closed-door adoption! Unless Bramwell voters receive full plain-daylight copies of every unsealed eighteen sixty-four London ledger clause touching this town AND ratify the Tri-Pillar Constitution by public ballot before May fourth, Vault One defaults automatically to five elected Town Council seats! "
                + sc("N", "rule_or_effect", "trg_bramwell_council_vault_one_plebiscite", 100, {"name": "Bramwell Town Council Article Twelve Public Plebiscite & Charter Freeze (45 Days)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_clerk_hollis", "npc_tessa_whitmore", "npc_calvin_briggs", "npc_mayor_odom", "npc_russell_dalton"], "cooldown_or_timer_hours": 1080, "condition": "Filed Feb 27 by Councilman Calvin Briggs under Article Twelve Municipal Procedure: halts closed-door adoption and requires full plain-daylight disclosure of London's unsealed 1864 Master Ledger plus public voter ratification of the Tri-Pillar Civic Succession Constitution before May 4, 2027, or Vault One defaults to simple five-vote elected Town Council control.", "exceptions": ["Cannot alter Bramwell's 396 permanent public acres, $700,000 endowments, USPTO Accession 2027-US-KEW-102, or Chamber One/Chamber Two transatlantic ratification"], "hard_invariants": ["Zero Halvorsen compulsion permitted on any Bramwell voter, councilman, clerk, or witness under permanent Clause Four and trg_hearth_threshold_covenant discipline", "Vault One remains physically bolted inside Bramwell Crossing under dual civil-service custody throughout the plebiscite window"], "intensity_driver": "season_5_act_1_trigger_1_bramwell_public_plebiscite_and_london_disclosure"}, "Season 5 Act I Trigger #1 planted: Councilman Calvin Briggs files a binding 45-day Article Twelve Public Plebiscite & Charter Freeze linking Bramwell's May 4 vote to full daylight disclosure of London's 1864 Master Ledger", trigger_id="trg_bramwell_council_vault_one_plebiscite")
                + "\n\n"
                "MAYOR ODOM\n"
                "Now wait one second, Calvin, tying our own county vault to London court speed risks rushing an honest vote!\n\n"
                "RUSSELL DALTON rises steadily from row two, meeting Clara's eyes with weathered neighborly candor.\n\n"
                "RUSSELL DALTON\n"
                "Hold on, Genevieve; Calvin just asked one dead-fair question. If my grandkids are voting to lock Bramwell's stone for a hundred years, do not leave a single London footnote hidden underneath it. Put every honest page in plain daylight, Clara, and I will campaign for your three pillars door to door myself.\n\n"
                "CLARA steps calmly to the brass microphone, completely unshielded and radiant with steady poise.\n\n"
                "CLARA\n"
                "No objection from this table, Councilman. Enter the forty-five-day public plebiscite cleanly, Walter. We have zero secrets to hide from Bramwell Crossing. Every single page we unseal inside Whitehall comes straight back onto this oak table in plain English well ahead of May fourth, and this town decides its own future with its eyes wide open.\n\n"
                "CLERK HOLLIS\n"
                "Stamped and entered onto the municipal roll at one-forty-eight PM. Tessa and I hold Vault One bolted tight in Virginia while you four cross the water."
            )
        },
        "player_handoff": {
            "active_dilemma": "Councilman Briggs's newly planted 45-day Public Plebiscite (`trg_bramwell_council_vault_one_plebiscite`) now binds Bramwell's May 4 vote directly to bringing every word of London's unsealed 1864 Master Ledger home in daylight; now Isabel Morales calls from her brand-new Clerkenwell London desk.",
            "prompt": "Step out onto Halvorsen Manor's rebuilt white-oak west portico at 5:15 PM Tuesday as Sheriff Cole Harlan, Clerk Walter Hollis, Tessa Whitmore, and Martin Galloway seal Virginia's Vault One custody protocol and Isabel Morales rings live from Clerkenwell, London.",
        },
    }

    # =========================================================================
    # BEAT 263: Clerkenwell Wire, Bramwell Porch (Tuesday, Mar 2, 2027 | 5:15 PM)
    # =========================================================================
    move_263 = (
        "Seventy-five hours and forty-five minutes later at five-fifteen crisp Tuesday afternoon on "
        "Halvorsen Manor's rebuilt white-oak west portico overlooking all three hundred ninety-six "
        "thawing permanent public acres where Russell Dalton's fresh creek-buffer saplings gleam "
        "along the lower fence, I stand quietly beside Henrik's damp-stiff scarred left shoulder "
        "with empty hands and zero compulsion across one hundred and ninety-nine consecutive beats. "
        "Watching Sheriff Cole Harlan, retiring Clerk Walter Hollis, Senior Deputy Clerk Tessa "
        "Whitmore, and rural-exile Investigator Martin Galloway countersign our Virginia Vault One "
        "stay-home custody receipt alongside unshielded Clara, I listen steadily as Isabel Morales "
        "rings live from her brand-new Clerkenwell London desk."
    )
    beat_263: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 263,
            "scene_title": "Clerkenwell Wire, Bramwell Porch",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2027-03-02T17:15:00Z",
            "in_world_day_label": "Tuesday, Mar 2, 2027 -- 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3d 3h 45m from 2027-02-27T13:30:00Z to 2027-03-02T17:15:00Z (Tuesday late afternoon; 10:15 PM GMT in London; 30 days to April 1).",
            "why_cut_here": "Locks Vault One securely inside Virginia under Tessa Whitmore, Walter Hollis, Cole Harlan, and Martin Galloway while Isabel Morales's fiercely independent Clerkenwell London desk breaks two urgent London moves: Clive Redfern's emergency Royal Courts application AND 62-year-old English barrister Colin Langford carrying an antique brass key straight into Whitehall.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Walter, and Tessa want Virginia's Vault One and County Asset Tag 409 legally untouchable during the crossing; Isabel wants to verify who Colin Langford is before Fleet Street catches wind of the 1864 Master Ledger.",
                    "what_if_they_fail": "Redfern convinces a High Court liquidation master to treat Thames & Solent's 1864 Master Ledger as a commercial bankruptcy asset before Vivienne's Alloy Pour Three counter-key even reaches London.",
                    "why_now": "Thirty days remain to April 1, Isabel just opened her Clerkenwell desk yesterday, and Colin Langford was just spotted entering Whitehall's Treasury Solicitor office carrying Lock One's key.",
                },
                "value_charge_flip": "atlantic_departure: orderly_prep -> urgent_two_party_race_in_london",
                "active_opposition_and_clock": "30 days to April 1 High Court contest (`trg_london_thames_solent_liquidation_1864_ledger`) + 42 days left on Briggs's plebiscite (`trg_bramwell_council_vault_one_plebiscite`).",
                "someone_behaves_badly": "Isabel snaps sharply over speakerphone when Henrik mentions picking up her Clerkenwell press rent if needed, cutting him off cold before he finishes the sentence.",
            },
            "core_problem": "IS: Redfern just filed an emergency Royal Courts application claiming the 1864 Master Ledger as a liquidatable Thames & Solent corporate asset, while 62-year-old barrister Colin Langford just walked into Whitehall carrying Lock One's antique brass key. SHOULD: Secure Vault One untouched in Virginia and cross to Kent March 5 ready to confront both Redfern and Langford in daylight.",
            "pressure_and_dilemma": "Bramwell's plebiscite requires leaving Vault One spotless at home while London's High Court requires Vivienne, Clara, Henrik, and Damian physically in Kent and London before Redfern freezes Gareth Pym's roof build.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Atlantic bureau opened its Clerkenwell London desk yesterday strictly on syndicate budget, zero favors",
                        "Barrister Clive Redfern lodged an emergency Royal Courts application claiming Thames & Solent's 1864 Master Ledger holds recoverable commercial collateral",
                        "Her street camera caught 62-year-old English barrister Colin Langford entering Sir Edward Markham's Whitehall corridor carrying an antique brass ledger key",
                    ],
                    "falsely_believes": [
                        "Believes Colin Langford may simply be an opposing aristocratic estate lawyer protecting family secrecy",
                    ],
                    "hides": [
                        "Sharp pride running a real transatlantic investigative desk three thousand miles from Main Street",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik or Langford's hereditary vervain standing",
                    ],
                },
                "npc_tessa_whitmore": {
                    "knows": [
                        "She and Walter Hollis signed dual-key custody keeping Vault One, Vault Two's retired brass locket, Deed Book C, and County Asset Tag 409 bolted inside Bramwell",
                        "Calvin Briggs already scheduled a March 28 Town Hall interim review on his plebiscite clock",
                    ],
                    "falsely_believes": [
                        "None; crisp county record keeper",
                    ],
                    "hides": [
                        "Quiet steady pride stepping up to guard Bramwell's vault while Clara crosses the Atlantic",
                    ],
                    "must_not_know": [
                        "Vampire biology or vervain lore",
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "His quiet $14 bled radiator office stays five miles down Mill Creek watching county lines while Simon Pritchard's federal trial docket grinds forward in Richmond",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Warm unsentimental respect for Clara and both Halvorsen brothers reaching 199 straight clean turns",
                    ],
                    "must_not_know": [
                        "That two Bayshore offshore nominees are hiding inside Redfern's Mayfair creditor list",
                    ],
                },
            },
            "cause_and_effect": "Beat 262 tied Bramwell's May 4 voter plebiscite to London's 1864 Master Ledger -> Because of that, Clara locks Vault One securely under Tessa, Walter, Harlan, and Galloway -> Isabel's Clerkenwell call reveals Clive Redfern's emergency liquidation bid and Colin Langford arriving at Whitehall with Lock One's brass key.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Happily welcoming Henrik's offer to subsidize her London office expenses.",
                    "original_chosen_reaction": "Slicing Henrik off cold over transatlantic speakerphone -- five Atlantic mastheads pay every pound of her Clerkenwell desk -- before laying down hard Companies House and Whitehall sightings on Redfern and Colin Langford.",
                    "new_light_reframe": "Reaffirms Isabel's permanent unbought integrity across five full seasons.",
                    "voice_fingerprint_check": "Acid independent-bureau cadence ('Clerkenwell rent clears off five American mastheads', 'Colin Langford walked past Whitehall guards holding antique brass').",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Promising timidly to call Clara if Councilman Briggs looks at the door.",
                    "original_chosen_reaction": "Checking Vault One's dual padlock numbers like an auditor, noting Briggs's March 28 interim Town Hall date crisply, and telling Clara to bring back clean English transcripts rather than excuses.",
                    "new_light_reframe": "Shows Bramwell's next generation is already sturdy enough to hold the fort on its own feet.",
                    "voice_fingerprint_check": "Plainspoken civil-service steel ('dual key stays bolted in Virginia', 'March twenty-eighth interim check').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded 199-beat steadiness standing on his own rebuilt portico overlooking 396 thawing public acres.",
                    "whole_life_pressure": "Three days before Heathrow departure while making sure Mill Creek's road and springhouse stay cared for.",
                    "sensory_perceptions": {
                        "sight": "Russell Dalton's freshly planted creek-buffer saplings along the thawing south verge and Tessa's crisp ink signature beside Walter's.",
                        "hearing": "Isabel's crackling Clerkenwell voice cutting Henrik off flat over speakerphone.",
                        "touch_and_kinesthetics": "Cool oak rail smooth under his open palms.",
                        "smell": "Thawing pine earth, wet white oak, and faint hearth smoke.",
                        "taste": "Clean March air.",
                    },
                    "triggered_memories": ["Beat 188 standing on this exact porch watching Mrs. Holloway's grandson wave along the newly opened river trail."],
                    "emotions": {
                        "surface_emotion": "Wry, quiet ease",
                        "hidden_underlying_emotion": "Deep gratitude knowing Bramwell's vault rests in honest mortal hands while they cross the sea",
                    },
                    "needs": ["Confirm Vault One's Virginia custody receipt and get ready to meet Colin Langford and Clive Redfern in England"],
                    "intentions": "Listen cleanly as Isabel drops London's latest chessboard moves.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Amused acceptance getting his wallet slapped shut by Isabel too, while damp March wind pulls lightly at his scarred shoulder.",
                    "whole_life_pressure": "Checking the manor shutters before a month-long absence across the Atlantic.",
                    "sensory_perceptions": {
                        "sight": "Three hundred ninety-six thawing public acres gleaming cleanly beneath March dusk.",
                        "hearing": "Isabel naming sixty-two-year-old barrister Colin Langford entering Whitehall.",
                        "touch_and_kinesthetics": "Left wool sleeve pulling faintly across his Season 1 scar.",
                        "smell": "Cedar rail and wet earth.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Beat 232 Beatrice Ashworth slapping his ledger checkbook down in the library."],
                    "emotions": {
                        "surface_emotion": "Dry fraternal amusement",
                        "hidden_underlying_emotion": "Sharp focus preparing to stand face to face with Francis Langford's living heir",
                    },
                    "needs": ["Leave Mill Creek cleanly in Cole Harlan's and Martin Galloway's watch"],
                    "intentions": "Accept Isabel's scolding gracefully and confirm Heathrow logistics for Friday.",
                    "internal_monologue": "Vivienne, Beatrice, and now Isabel across an ocean -- three formidable women curing me of ever offering money again. And Colin Langford is already standing in Whitehall holding Lock One's key.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded resolve feeling both halves of Season 5 pull tight.",
                    "whole_life_pressure": "Finishing her packing list and confirming Vivienne's Friday airport ride from Goochland.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis handing Tessa Whitmore the secondary Vault One ring with quiet pride.",
                        "hearing": "Galloway confirming his quiet radiator office sits five miles away watching the valley.",
                        "touch_and_kinesthetics": "Warm brass custody receipt tucked neatly inside her wool coat.",
                        "smell": "Cold twilight and oak resin.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Leaving Bramwell for Charleston in December snow knowing Vault One never leaves Virginia."],
                    "emotions": {
                        "surface_emotion": "Steady, grounded warmth",
                        "hidden_underlying_emotion": "Quiet electric readiness to cross the Atlantic for the final stretch",
                    },
                    "needs": ["Thank Walter, Tessa, Cole, and Martin cleanly and hit Kent Saturday morning ready for Monday's Clerkenwell briefing"],
                    "intentions": "Confirm Vault One stays untouched in Virginia and promise Isabel zero back-channel spin in London.",
                    "internal_monologue": "Vault One stays bolted under Tessa Whitmore and Walter Hollis, Russell Dalton's saplings are in the ground, and Colin Langford just carried Lock One's brass key into Whitehall. Two nights left at home before England.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - DUSK\n\n"
                "March twilight clears over all 396 thawing public acres and Russell Dalton's freshly planted creek-buffer saplings below Henrik's rebuilt white-oak rail. CLERK HOLLIS, TESSA WHITMORE, SHERIFF COLE HARLAN, and INVESTIGATOR GALLOWAY countersign the Virginia Vault One stay-home receipt beside unshielded CLARA, HENRIK, and Damian as ISABEL crackles live from London.\n\n"
                "CLERK HOLLIS\n"
                "Dual civil-service receipt stamped clean, Clara: Vault One's eighteen sixty-four Charter, the mahogany Fourth Seal box, February's Dual-Chamber Decree, Vault Two's retired brass locket, Deed Book C, and County Asset Tag four-oh-nine never leave Virginia soil.\n\n"
                "TESSA WHITMORE\n"
                "Councilman Briggs already posted a March twenty-eighth interim review on his forty-five-day plebiscite clock, Miss Reid. Keep your London transcripts plain and unedited, and my desk keeps Vault One spotless until you walk home. "
                + sc("W", "object", "obj_vault_one_stay_home_custody_receipt", 50, {"ownership_possession": "npc_tessa_whitmore", "spatial_location": "halvorsen_manor_west_portico", "physical_condition": "countersigned_dual_civil_service_custody_protocol_locking_vault_one_in_virginia"}, "Tessa Whitmore, Walter Hollis, and Sheriff Harlan lock Vault One permanently in Virginia throughout the London crossing")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "All three hundred ninety-six public acres stay on regular patrol, Henrik, and Martin is five miles down Mill Creek beside his quiet fourteen-dollar radiator.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "AUSA Delgado verified Simon Pritchard's Richmond plea dates this morning, folks, and my Virginia desk already transmitted Pritchard's Francis Langford addendum straight to Sir Edward Markham. Keep your eyes wide open on British pavement; London creditors play twice as polished as Richmond bankers and cut just as deep.\n\n"
                "HENRIK\n"
                "Isabel, if your new Clerkenwell office hits winter exchange-rate headaches, Halvorsen Manor can easily wire...\n\n"
                "ISABEL (V.O.)\n"
                "Stop talking right there, Henrik Halvorsen! Five Atlantic mastheads pay every single pound of my Clerkenwell desk rent strictly on syndicate ink, zero Virginia money! Now grab a pen, Clara: an hour ago Barrister Clive Redfern filed an emergency Royal Courts of Justice application claiming Thames and Solent's unsealed eighteen sixty-four Master Ledger constitutes a liquidatable corporate bankruptcy asset!\n\n"
                "ISABEL (V.O.)\n"
                "And sharper still: at three-fifteen London time my street lens caught an austere sixty-two-year-old English barrister named Colin Langford, trustee of Langford-on-Medway, walking straight into Sir Edward Markham's Whitehall corridor carrying an antique brass ledger key! Come by my Clerkenwell desk Monday morning strictly on the record. "
                + sc("M", "person_or_agent", "npc_isabel", 50, {"location": "london_clerkenwell_atlantic_bureau", "emotional": "fierce_transatlantic_investigative_independence", "knowledge_gained": "redfern_claimed_1864_ledger_as_bankruptcy_asset_and_colin_langford_entered_whitehall_with_key"}, "Isabel opens her independent Clerkenwell London desk and spots Colin Langford carrying Lock One's key into Whitehall")
                + "\n\n"
                "CLARA\n"
                "See you Monday morning in Clerkenwell, Isabel, strictly on the record. Thank you, Walter, Tessa, Cole, and Martin for holding Bramwell's stone clean while we cross. Thirty days to April first, gentlemen; let us pack our raincoats."
            )
        },
        "player_handoff": {
            "active_dilemma": "Vault One is legally locked safe in Virginia under Tessa Whitmore, Walter Hollis, and Sheriff Harlan while Isabel's independent Clerkenwell desk warns that Clive Redfern claimed the 1864 Master Ledger as a liquidation asset and 62-year-old barrister Colin Langford just walked into Whitehall carrying Lock One's antique brass key.",
            "prompt": "Step into Halvorsen Manor's quiet upstairs bedroom at 10:20 PM Thursday on the eve of your Heathrow flight -- marking 200 consecutive zero-compulsion turns -- beside packed leather bags and unshielded Clara.",
        },
    }

    # =========================================================================
    # BEAT 264: Rain on the Pack, Lamp Clicked Dark (Thursday, Mar 4, 2027 | 10:20 PM)
    # [200 CONSECUTIVE ZERO-COMPULSION BEATS! | INTIMACY #1 OF 2: CRISP HBO FADE-TO-BLACK]
    # =========================================================================
    move_264 = (
        "Fifty-three hours and five minutes later at ten-twenty quiet Thursday night upstairs in "
        "Halvorsen Manor's firelit bedroom on the eve of our Heathrow flight, crossing two hundred "
        "consecutive turns without compelling a single living soul as cool March rain taps dark "
        "windowpanes above our three hundred ninety-six thawing public acres and Henrik sleeps "
        "peacefully downstairs beside packed wool satchels, I drape my dark travel coat neatly "
        "across the carved oak chair. Crossing unhurriedly to unshielded Clara beside the rain-wet "
        "sash, I rest my warm palm lightly over hers on the sill and ask with dry, unarmored "
        "warmth whether the archivist who tested my calendar in October rain ever pictured packing "
        "a raincoat for Kent to face the man who invented Clause Four."
    )
    beat_264: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 264,
            "scene_title": "Rain on the Pack, Lamp Clicked Dark",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-03-04T22:20:00Z",
            "in_world_day_label": "Thursday, Mar 4, 2027 -- 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 5 hours 5 minutes",
            "calendar_check": "Advances monotonically +2d 5h 5m from 2027-03-02T17:15:00Z to 2027-03-04T22:20:00Z (Thursday night eve of March 5 Dulles-to-Heathrow flight; 200 straight zero-compulsion turns!).",
            "why_cut_here": "Delivers the 200-beat zero-compulsion milestone as Intimacy Beat #1 of 2 (crisp HBO fade-to-black for exact 50/50 adult intimacy balance across Chunk 19), grounding Damian and Clara's adult partnership in honest reflection before crossing the Atlantic.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants one unhurried, unarmored night at home before a month of English High Court pressure and Bramwell's May 4 voter plebiscite; Damian wants to honor 200 clean turns beside the woman who held him to real craft.",
                    "what_if_they_fail": "Letting transatlantic deadlines swallow their quiet partnership right before stepping into London's crucible.",
                    "why_now": "Two hundred consecutive zero-compulsion turns just clicked home on the final Thursday night in Virginia before flying to Heathrow.",
                },
                "value_charge_flip": "pre_crossing_strain: taut -> quiet_200_beat_parity",
                "active_opposition_and_clock": "Tomorrow's Heathrow flight into Redfern's High Court contest (28 days to April 1) and Briggs's plebiscite (61 days to May 4).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow morning pulls them across the Atlantic into Redfern's liquidation challenge and Colin Langford's 1864 origin lock while Bramwell's voters watch from home. SHOULD: Claim one unhurried night of chosen quiet before locking the door on March rain.",
            "pressure_and_dilemma": "Even two hundred clean turns do not guarantee an easy victory in London or at May 4's ballot box, making every quiet hour earned in daylight irreplaceable.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian has held 200 consecutive turns without compelling a single living soul across Seasons 2, 3, 4, and 5 Act I",
                        "Tessa Whitmore and Walter Hollis hold Vault One bolted in Virginia while Vivienne meets them at Dulles with Thomas Hargrave's Alloy Pour Three counter-key",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Deep, serene awe realizing how completely Bramwell's town and Damian both grew without a single forced mind",
                    ],
                    "must_not_know": [
                        "What Francis Langford's Page Two Terminal Review demands on April 1",
                    ],
                },
            },
            "cause_and_effect": "Beat 263 sealed Vault One in Virginia and confirmed London's dual threat -> Because of that, Damian and Clara claim one crisp, unhurried farewell night on their 200-beat milestone -> Both cross to Kent rested and completely aligned.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Giving a melodramatic farewell speech fearing they will never return to Virginia.",
                    "original_chosen_reaction": "Teasing Damian dryly about Henrik getting his wallet slapped shut by three different women across two continents, celebrating Tessa Whitmore's backbone and 200 clean turns, sharing one slow kiss by the rain-wet pane, and clicking the brass lamp cleanly dark.",
                    "new_light_reframe": "Executes crisp HBO fade-to-black intimacy (#1 of 2) with dry adult warmth and zero melodrama.",
                    "voice_fingerprint_check": "Wry, luminous archivist parity ('two hundred clean turns', 'three women cured your brother of checkbooks', 'click the lamp dark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled 200-beat honor needing zero swagger or control to feel whole beside Clara.",
                    "whole_life_pressure": "Five-thirty AM alarm for Dulles departure to Heathrow alongside Henrik and Vivienne.",
                    "sensory_perceptions": {
                        "sight": "Packed leather satchels beside the bedroom hearth and rain streaking across familiar leaded glass.",
                        "hearing": "Soft March rain on cedar eaves and the gentle click of the brass bedside lamp.",
                        "touch_and_kinesthetics": "Clara's warm fingers curling softly beneath his palm on the dark wood sill.",
                        "smell": "Oak coals, rain-chilled pine, and clean wool.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Beat 1's Thursday rain on the Archive steps, 18 full weeks ago."],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored warmth",
                        "hidden_underlying_emotion": "Profound steadiness crossing the two-hundred-turn mark completely free of his oldest addiction",
                    },
                    "needs": ["Hold Clara cleanly through their final night at home before England"],
                    "intentions": "Set tomorrow's Atlantic crossing outside the door and rest beside Clara.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded serenity resting beside the man who lived 200 turns by free will.",
                    "whole_life_pressure": "Double-checking passports and Tessa Whitmore's emergency county phone number before dawn.",
                    "sensory_perceptions": {
                        "sight": "Amber coals reflecting warm across Damian's calm face and the dark packed bags.",
                        "hearing": "Steady March rain washing the last winter snow off Mill Creek.",
                        "touch_and_kinesthetics": "Warm linen collar smooth beneath her palm as she leans up to kiss him.",
                        "smell": "Cedar smoke and rain-wet glass.",
                        "taste": "Warm skin and quiet evening air.",
                    },
                    "triggered_memories": ["Watching Tessa Whitmore draw a yellow highlighter straight across Section 6 without blinking."],
                    "emotions": {
                        "surface_emotion": "Dry, radiant tenderness",
                        "hidden_underlying_emotion": "Deep confidence that neither Redfern nor Langford can shake what they built in daylight",
                    },
                    "needs": ["Share one crisp, unhurried night at home before Heathrow"],
                    "intentions": "Tease him gently over 200 clean turns, kiss him slowly by the pane, lock the brass latch, and click the lamp dark.",
                    "internal_monologue": "Two hundred straight turns without forcing one living mind. Tessa Whitmore holds Vault One, Russell Dalton planted his buffer saplings, and tomorrow we cross the Atlantic together with nothing left to hide.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Cool March rain taps dark leaded panes beside two packed leather satchels while oak coals glow steady in the hearth. Unshielded CLARA curls her warm fingers beneath Damian's palm on the wooden sill, dry fondness brightening her smile.\n\n"
                "CLARA\n"
                "Not in a million years, Mr. Halvorsen. Back in October rain I figured surviving Thursday night meant keeping dried herbs under my wool collar and getting Councilman Penn's misspelled seating chart back by Friday. Never once did I imagine packing raincoats for Kent to meet the English heir whose great-great-grandfather wrote Clause Four itself.\n\n"
                "She turns cleanly from the wet glass, resting one warm hand lightly against Damian's dark linen collar.\n\n"
                "CLARA\n"
                "Two hundred consecutive turns without forcing a single living mind, Damian. Think about this past week alone: you sat motionless in Town Hall while Calvin Briggs challenged your own surname, stood clear while Tessa Whitmore fixed my statute draft, and watched Isabel Morales scold Henrik across three thousand miles for daring to offer Clerkenwell rent. Three formidable women across two continents have officially cured your brother of checkbooks forever. "
                + sc("M", "person_or_agent", "pc_damian", 50, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "sovereign_192_beat_honor_season_4_curtain -> serene_200_beat_parity_before_atlantic"}, "Damian reaches 200 consecutive zero-compulsion turns in crisp HBO fade-to-black stillness beside unshielded Clara")
                + "\n\n"
                "Her smile steadies by half a degree into candid, clear-eyed quiet beneath the amber hearthlight.\n\n"
                "CLARA\n"
                "Still, I know what awaits us past Heathrow on Saturday morning. Gareth Pym has six Kent glaziers waiting on honest April payroll, Clive Redfern wants to turn a hundred-sixty-three-year-old treaty ledger into bankruptcy cash, and Colin Langford already carried Lock One's brass key straight through Whitehall's doors. Meanwhile Bramwell's voters are waiting for us to bring every unsealed English page straight back onto Main Street before May fourth. "
                + sc("M", "person_or_agent", "npc_clara", 50, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "luminous_192_beat_season_4_curtain -> anchored_200_beat_pre_crossing_calm"}, "Unshielded Clara marks 200 straight clean turns with crisp, grounded parity ahead of Kent and London")
                + "\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, unhurried kiss wholly free of haste or armor. Drawing back half an inch, she reaches past his dark cuff, turns the brass latch softly, and clicks the bedside lamp dark.\n\n"
                "CLARA\n"
                "Until five-thirty dawn, though, London, Kent, and every ballot box stay outside that oak door. Leave tomorrow in the rain, Damian, and come to bed.\n\n"
                "Amber coals glow low across dark walnut floorboards as the room falls quiet.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Crossing 200 consecutive zero-compulsion turns in quiet Virginia stillness, Damian, unshielded Clara, Henrik, and Vivienne Hargrave board their Friday Heathrow flight carrying Thomas Hargrave's Alloy Pour Three counter-key straight into Kent.",
            "prompt": "Step through cool March drizzle into Ashworth Herbarium's brick-and-glass conservatory yard in Kent at 10:30 AM Saturday beside unshielded Clara, Henrik, and Vivienne Hargrave as Beatrice Ashworth introduces third-generation master glazier Gareth Pym beneath tarped oak roof trusses.",
        },
    }

    return [
        (move_261, beat_261),
        (move_262, beat_262),
        (move_263, beat_263),
        (move_264, beat_264),
    ]


def _build_chunk_19_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 265-268 (Medway Rain and Oak Rafters, Clerkenwell Ink, Lincoln's Inn Without Shortcuts, Langford-on-Medway)."""

    # =========================================================================
    # BEAT 265: Medway Rain and Oak Rafters (Saturday, Mar 6, 2027 | 10:30 AM)
    # =========================================================================
    move_265 = (
        "Thirty-six hours and ten minutes across the Atlantic crossing to ten-thirty damp Saturday "
        "morning inside Ashworth Herbarium's brick-and-glass conservatory yard in Kent, I step "
        "quietly onto rain-wet cobbles beside unshielded Clara, Henrik, and Vivienne Hargrave with "
        "empty hands and zero compulsion across two hundred and one consecutive beats. Keeping my "
        "gaze respectfully clear of unshielded third-generation master glazier Gareth Pym as he "
        "checks tarped oak roof trusses beside Dr. Beatrice Ashworth's steaming cold-frames where "
        "Vivienne's three transplanted Appalachian cuttings thrive in English soil, I listen calmly "
        "to the blunt payroll deadline hanging over Kent's spring roof."
    )
    beat_265: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 265,
            "scene_title": "Medway Rain and Oak Rafters",
            "location_id": "loc_ashworth_herbarium_kent",
            "in_world_timestamp": "2027-03-06T10:30:00Z",
            "in_world_day_label": "Saturday, Mar 6, 2027 -- 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 12 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d 12h 10m from 2027-03-04T22:20:00Z to 2027-03-06T10:30:00Z (Saturday morning in Kent; 26 days to April 1, 59 days to May 4).",
            "why_cut_here": "Grounds Season 5's English stage in tactile Kent rain, thriving transplanted Virginia cuttings, and real working tradesmen: master glazier Gareth Pym sets a hard March 24 payroll cutoff before his six glaziers must take a Canterbury church job, raising immediate human stakes on Redfern's High Court contest.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Master glazier Gareth Pym needs confirmed UK National Heritage scaffolding funds by March 24 so his six Kent tradesmen make spring payroll; Beatrice wants to beat Redfern strictly in High Court without touching a penny of Virginia charity.",
                    "what_if_they_fail": "Pym moves his six glaziers to a Canterbury church contract by April 1, leaving Beatrice's 1840s rafters unglazed into English spring rain and forfeiting her UK National Heritage milestone.",
                    "why_now": "Pym's oak trusses are stacked under wet tarps right now and High Court preliminary listings open next week.",
                },
                "value_charge_flip": "kent_arrival: warm_reunion -> hard_march_24_tradesman_clock",
                "active_opposition_and_clock": "18 days to Gareth Pym's March 24 payroll cutoff / 26 days to April 1 High Court contest (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Gareth Pym refuses polite transatlantic hospitality, sharply cutting off Henrik's admiring remark about seasoned oak to tell Beatrice flatly that his six Kent joiners cannot feed their families on heritage speeches.",
            },
            "core_problem": "IS: Clive Redfern's High Court contest has frozen UK National Heritage's scaffolding draw, putting Gareth Pym's six Kent glaziers on a hard March 24 payroll cliff. SHOULD: Break Redfern's liquidation hook cleanly inside the Royal Courts of Justice while keeping Beatrice's honest ten-year Medway Glazing principal and zero-Halvorsen-charity covenant intact.",
            "pressure_and_dilemma": "One private Virginia wire could pay Pym's scaffolding today, yet doing so immediately disqualifies UK National Heritage's £420,000 grant and shatters Beatrice's hard-earned independence.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_gareth_pym": {
                    "knows": [
                        "His late cousin's Medway Heritage Glazing note was always paid current by Ashworth Herbarium until Mayfair liquidators bought the paper",
                        "Unless UK National Heritage clears the first scaffolding draw by March 24, he must commit his six Kent craftsmen to a Canterbury church nave repair by April 1",
                    ],
                    "falsely_believes": [
                        "That Clara, Vivienne, Henrik, and Damian are strictly visiting American museum botanists and heritage trustees",
                    ],
                    "hides": [
                        "Deep pride in 1840s Medway timber-and-glass craft mixed with genuine fear of laying off six local men",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or hereditary vervain lore",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Vivienne's three Appalachian cuttings already pushed fresh crimson leaf shoots in Kent frames",
                        "Vivienne brought Thomas Hargrave's authentic 1864 Alloy Pour Three bronze ward-key across the ocean",
                    ],
                    "falsely_believes": [
                        "None yet regarding Colin Langford's April 1 Terminal Review clause",
                    ],
                    "hides": [
                        "Acute gratitude seeing Vivienne, Clara, Henrik, and Damian standing beside her in English rain",
                    ],
                    "must_not_know": [
                        "That Redfern's creditor syndicate conceals two surviving Bayshore Maritime offshore nominees",
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her three sphagnum-carried cuttings survived Heathrow customs cleanly and look right at home in Kent soil",
                        "Her Alloy Pour Three counter-key rests safely inside her locked leather travel satchel",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Deep professional kinship inspecting Beatrice's working 1840s brick glasshouse yard",
                    ],
                    "must_not_know": [
                        "How sharply Colin Langford views unshielded Clara standing beside Damian",
                    ],
                },
            },
            "cause_and_effect": "Beat 264 closed their Virginia departure -> Because of that, Damian, Clara, Henrik, and Vivienne arrive in Kent carrying Hargrave's Alloy Pour Three counter-key -> Master glazier Gareth Pym lays down a hard March 24 payroll deadline, turning Mayfair's High Court contest into an urgent real-world race.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gareth_pym",
                    "obvious_cliche_reaction": "Vowing nobly to glaze Beatrice's entire conservatory for free out of village loyalty.",
                    "original_chosen_reaction": "Tapping the wet blue tarps over seasoned English oak and telling Beatrice straight in Kent dialect that he respects her prompt quarterly payments, yet six joiners have mortgages, so March 24 is his hard line before Canterbury.",
                    "new_light_reframe": "Honors ordinary working-class realism just as Russell Dalton did in Season 4.",
                    "voice_fingerprint_check": "Blunt Medway tradesman cadence ('six lads with mortgages', 'Canterbury nave contract closes April first').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Apologizing profusely to her American guests for dragging them into a rainy yard.",
                    "original_chosen_reaction": "Meeting Gareth Pym's deadline squarely without flinching, showing Vivienne her thriving Appalachian shoots first, and setting Monday's Clerkenwell briefing with Isabel straight on the timetable.",
                    "new_light_reframe": "Keeps Beatrice's flinty Kent dignity rock-solid under real financial strain.",
                    "voice_fingerprint_check": "Brisk Kent botanist command ('March twenty-fourth stands noted cleanly', 'not one Virginia shilling').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded 201-beat restraint keeping eyes clear of an anxious, wholly unshielded Kent tradesman.",
                    "whole_life_pressure": "Jet lag mild on immortal stamina while Clara and Vivienne shake off an overnight Heathrow crossing.",
                    "sensory_perceptions": {
                        "sight": "Red-brick 1840s conservatory walls, gleaming wet oak trusses under blue canvas, and three thriving crimson vervain shoots behind glass.",
                        "hearing": "Medway drizzle pattering on glass panes and Gareth Pym's heavy boots crunching gravel.",
                        "touch_and_kinesthetics": "Rain-chilled wool coat cuffs, hands calm at his sides.",
                        "smell": "Wet English oak, potting loam, and sharp Medway valley air.",
                        "taste": "Cool rain mist.",
                    },
                    "triggered_memories": ["Standing silently by Russell Dalton's kitchen fridge magnets in January while honest wages were negotiated cleanly."],
                    "emotions": {
                        "surface_emotion": "Quiet, respectful stillness",
                        "hidden_underlying_emotion": "Genuine warmth watching Vivienne and Beatrice inspect living cuttings side by side",
                    },
                    "needs": ["Respect Gareth Pym's honest deadline and keep zero Halvorsen charity near Beatrice's rafters"],
                    "intentions": "Listen calmly and prepare for Monday's Clerkenwell briefing with Isabel.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gareth_pym",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty to his six tradesmen making him allergic to rich London lawyers and polite delays.",
                    "whole_life_pressure": "Canterbury Cathedral surveyor waiting on his signed spring crew schedule by March 25.",
                    "sensory_perceptions": {
                        "sight": "Two tall Virginia visitors admiring his mortised oak trusses beside Dr. Ashworth.",
                        "hearing": "Beatrice confirming her London court dates without a blink.",
                        "touch_and_kinesthetics": "Rough timber grain cold beneath his calloused palm.",
                        "smell": "Fresh-cut oak and damp linseed putty.",
                        "taste": "Strong builder's tea.",
                    },
                    "triggered_memories": ["Watching his late cousin's glazing yard collapse into liquidation last winter before Mayfair sharks bought the paper."],
                    "emotions": {
                        "surface_emotion": "Blunt, weathered pragmatism",
                        "hidden_underlying_emotion": "Genuine hope Beatrice beats Mayfair so his men can finish the 1840s glass properly",
                    },
                    "needs": ["Get a straight answer on whether UK National Heritage's scaffolding draw clears by March 24"],
                    "intentions": "State his March 24 line clearly, secure the oak tarps against rain, and hold Beatrice's slot until then.",
                    "internal_monologue": "I like Dr. Ashworth; she paid every quarter on time while my cousin's firm went under. Still, my six lads cannot eat High Court adjournments. Give me cleared money by March twenty-fourth and this roof stays dry for another century.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Kent responsibility balancing Gareth Pym's six families against UK National Heritage's strict zero-charity rule.",
                    "whole_life_pressure": "Preparing her sworn Kent escrow affidavit before Tuesday's Lincoln's Inn meeting.",
                    "sensory_perceptions": {
                        "sight": "Vivienne leaning down with rare unguarded warmth over her three thriving Appalachian shoots.",
                        "hearing": "Clara confirming Monday's 11:15 AM Clerkenwell session with Isabel.",
                        "touch_and_kinesthetics": "Wet tweed cuff brushing her plain silver vervain specimen tin.",
                        "smell": "Crushed vervain leaf, wet brick, and fresh oak.",
                        "taste": "Cool rain.",
                    },
                    "triggered_memories": ["Standing on Alderbrook's frosty walk five weeks ago wrapping those three cuttings in green sphagnum moss."],
                    "emotions": {
                        "surface_emotion": "Crisp, steady resilience",
                        "hidden_underlying_emotion": "Deep quiet relief that Chamber Two crossed the ocean right beside her",
                    },
                    "needs": ["Hold Gareth Pym's crew through March 24 by breaking Clive Redfern's liquidation bid cleanly in London"],
                    "intentions": "Honor Pym's deadline plainly and show her American colleagues the working conservatory before tea.",
                    "internal_monologue": "Eighteen days until Gareth's Canterbury deadline, twenty-six until April first. Not one Virginia penny touches these trusses; we break Clive Redfern's Mayfair bluff on English law.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ASHWORTH HERBARIUM CONSERVATORY YARD, KENT - MORNING\n\n"
                "March drizzle slicks 1840s red brick and blue tarps covering seasoned oak trusses. BEATRICE ASHWORTH stands beside master glazier GARETH PYM, forty-nine, opposite Damian, unshielded CLARA, HENRIK, and VIVIENNE HARGRAVE beside steaming cold-frames.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Every single cutting pushed clean basal shoots through English loam, Beatrice. My own course five back in Goochland holds plumb, and seeing Appalachian cold stock thriving under Kent glass feels remarkably right.\n\n"
                "HENRIK\n"
                "Fine mortise joints on those stacked oak rafters, Mr. Pym. That ridge beam looks built to carry another hundred winters.\n\n"
                "GARETH PYM pats the wet canvas sharply, cutting straight past polite masonry talk to look Beatrice in the eye.\n\n"
                "GARETH PYM\n"
                "Obliged, sir, though my six Kent joiners and glaziers cannot feed their families on compliments about oak. Straight talk, Dr. Ashworth: you paid my cousin's firm every quarter on the nail for six years, and I want to glaze your rafters right. Yet if those Mayfair liquidators keep UK National Heritage's scaffolding draw frozen past March twenty-fourth, I have to move my crew onto Canterbury's church nave contract by April first or miss spring payroll. "
                + sc("M", "person_or_agent", "npc_gareth_pym", 50, {"location": "ashworth_herbarium_kent", "age": 49, "role": "medway_master_glazier_ashworth_roof_build", "vervain_protected": False, "emotional": "blunt_tradesman_payroll_urgency"}, "Third-generation master glazier Gareth Pym sets a hard March 24 scaffolding payroll cutoff ahead of April 1")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "Fair and plain, Gareth. You get zero charity speeches from me and zero private American bailouts that disqualify UK Heritage. Hold our slot strictly until March twenty-fourth; we face Barrister Clive Redfern in London this week and break his escrow hold in daylight.\n\n"
                "GARETH PYM\n"
                "March twenty-fourth it is, Doctor. You always dealt straight with my cousin's yard, and I would sooner glaze your Victorian glasshouse right than haul ladders to Canterbury. Keep those tarps pinned tight if the Medway wind turns east tonight. Good morning, folks.\n\n"
                "Pym strides cleanly back toward his timber van. VIVIENNE HARGRAVE taps her locked leather satchel beside Clara.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Thomas Hargrave's eighteen sixty-four Alloy Pour Three ward-key landed dry in my bag, Beatrice, and Julian Brooks arrives Wednesday for Whitehall's dual-key unsealing. Let us see what Isabel Morales dug out of Fleet Street.\n\n"
                "CLARA\n"
                "Eleven-fifteen Monday morning at Isabel's new Clerkenwell desk, strictly on the record, then Lincoln's Inn Tuesday afternoon with Alistair Finch and Sir Edward Markham. Eighteen days to keep six Kent tradesmen on those rafters."
            )
        },
        "player_handoff": {
            "active_dilemma": "Master glazier Gareth Pym set a hard March 24 payroll cutoff for his six Kent craftsmen unless Mayfair barrister Clive Redfern's hold over UK National Heritage's release is broken cleanly in London; Monday morning Isabel Morales awaits them at her brand-new independent Clerkenwell desk.",
            "prompt": "Climb the narrow wooden stairs into Isabel Morales's rain-lit Clerkenwell five-paper Atlantic bureau desk at 11:15 AM Monday beside unshielded Clara, Henrik, Vivienne Hargrave, and Beatrice Ashworth strictly on the public record.",
        },
    }

    # =========================================================================
    # BEAT 266: Clerkenwell Ink (Monday, Mar 8, 2027 | 11:15 AM)
    # =========================================================================
    move_266 = (
        "Forty-eight hours and forty-five minutes later at eleven-fifteen gray Monday morning inside "
        "Isabel Morales's narrow, ink-scented Clerkenwell investigative desk two blocks off Fleet "
        "Street, I stand respectfully clear of her pine layout table beside Henrik with both hands "
        "open and zero compulsion across two hundred and two consecutive beats. Watching Isabel "
        "drop fresh British Companies House bundles and a stamped Royal Courts of Justice docket "
        "slip squarely in front of unshielded Clara, Vivienne Hargrave, and Beatrice Ashworth, I "
        "ask Isabel dryly what exact claim brought sixty-two-year-old Colin Langford onto the same "
        "High Court calendar as Mayfair's creditors."
    )
    beat_266: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 266,
            "scene_title": "Clerkenwell Ink",
            "location_id": "loc_isabel_london_desk_clerkenwell",
            "in_world_timestamp": "2027-03-08T11:15:00Z",
            "in_world_day_label": "Monday, Mar 8, 2027 -- 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 0 hours 45 minutes",
            "calendar_check": "Advances monotonically +2d 0h 45m from 2027-03-06T10:30:00Z to 2027-03-08T11:15:00Z (Monday late morning in London; 16 days to Pym's March 24 cutoff, 24 days to April 1).",
            "why_cut_here": "Showcases Isabel Morales's fiercely unbought March London desk on its own terms while delivering two major revelations: Redfern's creditors discovered dormant 1864 maritime indemnity schedules across all seven American ports AND Kent inside the Master Ledger's index, AND Colin Langford just filed an independent Intervener's Notice at the Royal Courts of Justice.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants verified public-record answers from Clara and Beatrice on what sits inside the 1864 Master Ledger while keeping her five-paper Fleet Street syndication spotless; Clara and Beatrice need to know what Redfern and Langford actually filed.",
                    "what_if_they_fail": "Redfern convinces High Court Chambers to treat dormant 1864 maritime schedules as recoverable Thames & Solent assets, dragging all seven American harbors and Kent's roof into British bankruptcy limbo.",
                    "why_now": "Both filings hit the Royal Courts of Justice public roll yesterday and Tuesday afternoon brings their first face-to-face conference with Clive Redfern at Lincoln's Inn.",
                },
                "value_charge_flip": "kent_escrow_dispute: single_roof -> all_eight_transatlantic_houses_on_high_court_roll",
                "active_opposition_and_clock": "16 days to Pym's March 24 payroll cutoff / 24 days to April 1 High Court contest (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Isabel cuts off Beatrice's polite English request to hold Colin Langford's name out of Tuesday's press copy until after their Medway visit, slapping her Fleet Street syndication pass flat onto pine.",
            },
            "core_problem": "IS: Redfern's liquidation brief targets both Kent's £180,000 suspense escrow AND dormant 1864 maritime indemnity schedules touching all seven American ports, while Colin Langford filed an independent High Court Intervener's Notice without telling Whitehall his terms. SHOULD: Meet Redfern cleanly at Lincoln's Inn Tuesday without touching Virginia cash, then face Colin Langford at Langford Hall Wednesday before Thursday's dual-key Whitehall unsealing.",
            "pressure_and_dilemma": "Isabel will print every verified High Court name across five American states and London regardless of diplomatic comfort -- meaning zero backroom deals survive daylight.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her Clerkenwell desk now syndicates verified investigative copy to five Atlantic American papers plus a Fleet Street legal partner strictly on independent bureau budget",
                        "Redfern's Threadneedle & Bishopsgate filing targets dormant 1864 maritime indemnity schedules listed in the Master Ledger's outer SFO inventory across Kent and all seven American harbors",
                        "Colin Langford filed an independent Intervener's Notice yesterday asserting Langford Charter Trust holds primary historic bailment title over the 1864 Master Ledger",
                    ],
                    "falsely_believes": [
                        "Assumes Colin Langford is simply an eccentric, fiercely private English barrister guarding a 163-year-old family bailment",
                    ],
                    "hides": [
                        "She is already running a quiet Companies House beneficiary trace on Threadneedle & Bishopsgate's offshore debt buyers",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik or Colin Langford's hereditary vervain standing",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Langford Hall sits only six miles down the Medway valley from Ashworth Herbarium, yet the Langfords kept wholly silent for three generations",
                        "Sir Edward Markham and Dr. Alistair Finch arranged tomorrow's 2:20 PM Lincoln's Inn chambers conference with Redfern",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Sharp surprise that an 1864 co-drafter of Clause Four lived six miles down her own Kent river without ever sending a card",
                    ],
                    "must_not_know": [
                        "What Francis Langford's Page Two Terminal Review clause says",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "If Redfern succeeds in attaching dormant 1864 schedules touching American harbors, Bramwell's voters will read it straight in Calvin Briggs's March 28 plebiscite",
                        "Meeting Colin Langford face to face at Langford Hall Wednesday is essential before Thursday's Whitehall unsealing",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Warm quiet admiration watching Isabel thrive in London without losing a millimeter of her Creek Tavern steel",
                    ],
                    "must_not_know": [
                        "That Redfern's syndicate hides two Bayshore Maritime offshore nominees",
                    ],
                },
            },
            "cause_and_effect": "Beat 265 established Gareth Pym's March 24 payroll cliff -> Because of that, the company checks Isabel's Clerkenwell desk ahead of Lincoln's Inn -> Isabel reveals Redfern's expanded claim across all eight houses AND Colin Langford's High Court Intervener's Notice, putting both targets cleanly on their week's docket.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Happily collaborating as Clara's off-the-record London intelligence asset.",
                    "original_chosen_reaction": "Slapping her Fleet Street syndication pass onto wet pine when Beatrice asks for a 48-hour press pause on Langford's name, declaring five American papers and London readers get every verified High Court filing in daylight, and dropping the exact docket numbers cleanly.",
                    "new_light_reframe": "Demonstrates Isabel's fiercely unbought five-paper bureau operating at full transatlantic maturity.",
                    "voice_fingerprint_check": "Crisp Clerkenwell wire-chief grit ('five American mastheads plus Fleet Street', 'public Royal Courts roll prints at six AM').",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Arguing bitterly with Isabel about British press manners.",
                    "original_chosen_reaction": "Taking Isabel's blunt refusal on the chin with dry Kent amusement, noting Langford Hall sits six miles down her own Medway road, and inviting Dr. Finch to request a Wednesday afternoon call on Colin Langford.",
                    "new_light_reframe": "Shows mutual steel between two grounded adult women who refuse flattery.",
                    "voice_fingerprint_check": "Dry English directness ('fair hit, Miss Morales; six miles down the Medway and never once sent a Christmas card').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 202-beat composure admiring how cleanly Isabel's independent pressroom holds both continents accountable.",
                    "whole_life_pressure": "Preparing to stand three feet from wholly unshielded Clive Redfern at Lincoln's Inn tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Red grease-pencil arrows linking Threadneedle & Bishopsgate directly to the Royal Courts of Justice docket stamp.",
                        "hearing": "London rain against Clerkenwell sash glass and distant Fleet Street traffic.",
                        "touch_and_kinesthetics": "Hands tucked calm at his coat pockets, standing well clear of Isabel's press desk.",
                        "smell": "Fresh newsprint, wet pavement, and strong dark roast.",
                        "taste": "Clean rainy air.",
                    },
                    "triggered_memories": ["Beat 45 Isabel standing on Bramwell's granite rail promising to keep an unbought notebook trained on him forever."],
                    "emotions": {
                        "surface_emotion": "Dry, steady calm",
                        "hidden_underlying_emotion": "Genuine quiet respect for how far Isabel's fierce independence has carried her",
                    },
                    "needs": ["Keep complete distance from Isabel's press files and prepare for Lincoln's Inn tomorrow"],
                    "intentions": "Listen steadily as Clara, Vivienne, and Beatrice align Tuesday's Lincoln's Inn conference and Wednesday's Medway visit.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic pride proving a Bramwell Chronicle reporter can break High Court stories two blocks off Fleet Street.",
                    "whole_life_pressure": "Filing tonight's five-paper syndicate deadline while her Companies House offshore-nominee query clears overnight.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Ashworth taking her blunt press boundary without blinking and Clara jotting docket numbers cleanly.",
                        "hearing": "Her space heater ticking softly beside damp brick walls.",
                        "touch_and_kinesthetics": "Blue grease pencil solid between ink-stained fingers.",
                        "smell": "Hot toner, damp London wool, and black coffee.",
                        "taste": "Strong espresso.",
                    },
                    "triggered_memories": ["Beat 83 turning down Hannah Greer's Washington fellowship on a frosted Main Street sidewalk."],
                    "emotions": {
                        "surface_emotion": "Brisk, unbought fire",
                        "hidden_underlying_emotion": "Deep thrill realizing her offshore-nominee trace on Threadneedle & Bishopsgate is about to blow wide open",
                    },
                    "needs": ["Keep zero favors owed to anyone in this room and finish her Companies House nominee trace before Friday"],
                    "intentions": "Deliver public Royal Courts filings cleanly, refuse Beatrice's embargo request, and keep digging into Redfern's syndicate backers.",
                    "internal_monologue": "Five Atlantic papers plus Fleet Street syndication, paid to the penny without a single corporate fellowship. Now let us see who actually funded Threadneedle and Bishopsgate behind Clive Redfern's shiny silk gown.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-clear archival urgency connecting Redfern's expanded claim straight back to Bramwell's May 4 plebiscite.",
                    "whole_life_pressure": "Keeping Tessa Whitmore and Margaret Fenwick updated in Virginia while facing Lincoln's Inn tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Colin Langford's neat Chancery Intervener's Notice citing 'Primary 1864 Bailment Title'.",
                        "hearing": "Vivienne confirming Thomas Hargrave's bronze ward-key sits ready for Whitehall's Thursday unsealing.",
                        "touch_and_kinesthetics": "Warm linen notebook pressed against her coat pocket.",
                        "smell": "Fresh ink and London rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Calvin Briggs warning Bramwell voters not to sign an unamendable charter while London's 1864 ledger sat dark."],
                    "emotions": {
                        "surface_emotion": "Crisp, steady determination",
                        "hidden_underlying_emotion": "Keen curiosity about why Colin Langford kept wholly quiet six miles from Beatrice's herbarium for sixty years",
                    },
                    "needs": ["Confront Redfern at Lincoln's Inn tomorrow and secure a Wednesday afternoon audience at Langford Hall"],
                    "intentions": "Log both docket numbers cleanly and thank Isabel strictly on public-record terms.",
                    "internal_monologue": "Redfern is reaching past Kent's roof straight toward all seven American harbors, and Colin Langford just intervened claiming primary 1864 bailment title. Tomorrow we test Redfern at Lincoln's Inn, and Wednesday we knock on Langford Hall.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ISABEL'S CLERKENWELL BUREAU DESK, LONDON - MORNING\n\n"
                "London rain streaks tall Clerkenwell glass beside stacks of Companies House binders and five Atlantic mastheads pinned above a folding pine desk. ISABEL slaps a Royal Courts of Justice docket slip squarely before unshielded CLARA, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, HENRIK, and Damian.\n\n"
                "BEATRICE ASHWORTH\n"
                "Before we inspect that docket, Miss Morales, could your London desk hold Mr. Colin Langford's name out of Tuesday's print edition for forty-eight hours until we call at Langford Hall?\n\n"
                "ISABEL taps her laminated Fleet Street syndication pass flat onto wet pine without blinking once.\n\n"
                "ISABEL\n"
                "Same answer I gave Senator Fenwick in Virginia, Dr. Ashworth: not in this lifetime! Five American mastheads and my Fleet Street syndication partner do not hold public Royal Courts of Justice filings for anybody's polite parlor call. Zero favors owed across either ocean. Now read what actually landed on the High Court roll yesterday.\n\n"
                "ISABEL circles two crisp docket numbers in blue grease pencil.\n\n"
                "ISABEL\n"
                "Item one: Barrister Clive Redfern's Threadneedle and Bishopsgate Creditors are NOT stopping at Kent's one-hundred-eighty-thousand-pound suspense escrow. After UK Serious Fraud listed the outer inventory of Thames and Solent's unsealed eighteen sixty-four Master Ledger, Redfern filed to attach dormant nineteenth-century maritime indemnity schedules naming Kent AND all seven American coastal harbors as recoverable corporate assets! "
                + sc("M", "person_or_agent", "npc_clara", 25, {"knowledge_gained": "redfern_targeting_dormant_1864_schedules_across_kent_and_seven_american_harbors"}, "Isabel reveals Clive Redfern's expanded High Court claim targeting dormant 1864 maritime schedules across Kent and all seven American ports")
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Attaching dormant eighteen sixty-four maritime schedules off a ledger Thames and Solent never owned? If Calvin Briggs reads that in Bramwell before April first, he will freeze Vault One solid.\n\n"
                "ISABEL\n"
                "Item two, answering Damian's question: yesterday afternoon sixty-two-year-old barrister Colin Langford, hereditary trustee of Langford Charter Trust in Kent, filed an independent High Court Intervener's Notice asserting primary historic bailment title over that exact eighteen sixty-four Master Ledger. And keep watching my desk by Saturday; my Companies House query on Threadneedle and Bishopsgate's real offshore debt buyers is still clearing. "
                + sc("M", "person_or_agent", "npc_colin_langford", 50, {"location": "langford_hall_kent", "age": 62, "role": "hereditary_trustee_langford_charter_trust_english_barrister", "vervain_protected": True, "emotional": "austere_victorian_vigilance"}, "Colin Langford files an independent High Court Intervener's Notice asserting primary 1864 bailment title over the Master Ledger")
                + "\n\n"
                "BEATRICE ASHWORTH\n"
                "Fair hit on press manners, Miss Morales. Langford Hall sits six miles down my own Medway river road and never sent Ashworth Herbarium a card in sixty years. Alistair Finch arranged our Lincoln's Inn meeting with Clive Redfern tomorrow at two-twenty, Clara; I will ask Whitehall to book us straight into Langford Hall Wednesday afternoon before Thursday's dual-key unsealing."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's unbought Clerkenwell desk revealed that Barrister Clive Redfern expanded his liquidation claim across Kent and all seven American harbors while 62-year-old Colin Langford intervened independently asserting primary 1864 bailment title.",
            "prompt": "Walk beneath the rain-slick limestone cloisters of Lincoln's Inn at 2:20 PM Tuesday beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Dr. Alistair Finch, and Sir Edward Markham to face wholly unshielded Barrister Clive Redfern with empty hands.",
        },
    }

    # =========================================================================
    # BEAT 267: Lincoln's Inn Without Shortcuts (Tuesday, Mar 9, 2027 | 2:20 PM)
    # =========================================================================
    move_267 = (
        "Twenty-seven hours and five minutes later at two-twenty damp Tuesday afternoon beneath "
        "the rain-wet limestone cloisters of Lincoln's Inn in London, I step calmly beside "
        "unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Dr. Alistair Finch, "
        "Philippa Grant, and Whitehall Senior Treasury Solicitor Sir Edward Markham with both "
        "hands open at my sides and zero compulsion across two hundred and three consecutive beats. "
        "Standing three feet from wholly unshielded Mayfair insolvency silk Clive Redfern where "
        "one four-second glance could drop his High Court contest on the spot, I deliberately "
        "lower my eyes to wet flagstones and ask him mildly how Threadneedle and Bishopsgate "
        "intends to liquidate an eighteen sixty-four Crown-bailment ledger it never owned."
    )
    beat_267: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 267,
            "scene_title": "Lincoln's Inn Without Shortcuts",
            "location_id": "loc_lincolns_inn_chambers_courtyard",
            "in_world_timestamp": "2027-03-09T14:20:00Z",
            "in_world_day_label": "Tuesday, Mar 9, 2027 -- 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 3 hours 5 minutes",
            "calendar_check": "Advances monotonically +1d 3h 5m from 2027-03-08T11:15:00Z to 2027-03-09T14:20:00Z (Tuesday afternoon at Lincoln's Inn; 15 days to Pym's March 24 cutoff, 23 days to April 1).",
            "why_cut_here": "Delivers a sharp, non-cartoonish zero-compulsion crucible in London: wholly unshielded Clive Redfern offers a sleek, deadly cash-settlement trap designed to bait Halvorsen Manor into paying Beatrice's £180,000 balance -- which would instantly void UK National Heritage's £420,000 zero-charity grant -- and Beatrice shuts him down cold.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Barrister Clive Redfern wants to squeeze an immediate £180,000 cash payout out of Beatrice's wealthy Virginia friends before Friday noon (knowing private charity poisons her UK Heritage grant OR stalls Gareth Pym past March 24); Beatrice and Sir Edward Markham want High Court dismissal on bailment and criminal-proceeds law.",
                    "what_if_they_fail": "Redfern holds Kent's suspense escrow frozen past March 24, costing Beatrice Gareth Pym's six glaziers and her April 1 roof build.",
                    "why_now": "Monday's preliminary High Court Chambers hearing sits six days away and Gareth Pym's payroll clock is ticking down.",
                },
                "value_charge_flip": "english_high_court_outlook: manageable -> cash_bait_trap_sprung",
                "active_opposition_and_clock": "15 days to Pym's March 24 payroll cutoff / 23 days to April 1 Royal Courts contest (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Clive Redfern smoothly taunts Beatrice about her leaking 1840s rafters and Gareth Pym's six local glaziers while glancing deliberately at Damian's tailored wool coat to bait a disqualifying Virginia check.",
            },
            "core_problem": "IS: Redfern argues innocent liquidation creditors outrank HM Land Registry's criminal suspense order unless Beatrice's £180,000 principal is paid in cash by Friday noon -- a lethal trap designed to trigger UK National Heritage's zero-private-charity forfeiture or bleed Pym's crew dry. SHOULD: Refuse every penny of private buyout, unlock the 1864 Master Ledger Thursday under dual Whitehall keys, and prove Thames & Solent never held corporate title.",
            "pressure_and_dilemma": "Paying Redfern £180,000 saves Pym's Monday draw only by killing Beatrice's £420,000 UK National Heritage match forever; refusing forces them to beat an elite Lincoln's Inn silk in open High Court before March 24.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_clive_redfern": {
                    "knows": [
                        "Gareth Pym has six Kent glaziers waiting on UK National Heritage's March 24 draw",
                        "UK National Heritage's grant rules strictly disqualify Kent's £420,000 match if private American money pays off Kent's glazing debt",
                        "Monday's High Court Chambers hearing lets him argue innocent-creditor commercial priority unless Whitehall proves strict 1864 fiduciary bailment",
                    ],
                    "falsely_believes": [
                        "Believes wealthy Virginia estate owners will either fold and write a quiet cheque by Friday or fail to unlock Thames & Solent's dual-locked 1864 Master Ledger in time",
                    ],
                    "hides": [
                        "Awareness that his Threadneedle & Bishopsgate syndicate includes aggressive offshore debt buyers desperate to recover Bayshore Maritime losses",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or that Vivienne already carries Thomas Hargrave's authentic 1864 Alloy Pour Three Lock Two ward-key",
                    ],
                },
                "npc_sir_edward_markham": {
                    "knows": [
                        "HM Land Registry Order 2027-KENT-44 froze Harbison's assignment cleanly, yet English insolvency law requires open-court proof that the 1864 Master Ledger sat under strict fiduciary bailment rather than partnership equity",
                        "Whitehall scheduled Thursday 11:30 AM court-supervised dual-key inspection of the 1864 Master Ledger",
                    ],
                    "falsely_believes": [
                        "None; crisp senior Whitehall litigator",
                    ],
                    "hides": [
                        "Dry professional admiration for Beatrice's nerve refusing Redfern's cash bait cold",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Redfern specifically aimed his Friday cash offer at voiding her £420,000 UK National Heritage grant",
                        "Colin Langford agreed to receive them at Langford Hall at 4:45 PM tomorrow afternoon",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Cold Kent fury seeing Mayfair try to weaponize Gareth Pym's six tradesmen against her roof",
                    ],
                    "must_not_know": [
                        "What Francis Langford wrote on Page Two of the 1864 Master Ledger",
                    ],
                },
            },
            "cause_and_effect": "Beat 266 exposed Redfern's expanded Royal Courts filing -> Because of that, Sir Edward Markham brings both sides face to face at Lincoln's Inn -> Damian honors 203 straight clean turns three feet from wholly unshielded Redfern while Beatrice rejects Redfern's cash-settlement trap cold, driving the fight straight to Langford Hall and Thursday's Whitehall unsealing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive_redfern",
                    "obvious_cliche_reaction": "Twirling his mustache and bragging about crushing poor villagers.",
                    "original_chosen_reaction": "Delivering cool, immaculate Lincoln's Inn insolvency logic -- emphasizing innocent third-party liquidation creditors and politely suggesting Beatrice's wealthy Virginia friends settle £180,000 by Friday noon so Mr. Pym's nice oak trusses stay dry -- knowing full well private charity kills her £420,000 grant.",
                    "new_light_reframe": "Makes Redfern a genuinely sharp, believable British commercial barrister rather than a caricature.",
                    "voice_fingerprint_check": "Dry Inns-of-Court silk polish ('innocent third-party liquidation pool', 'settle neatly by Friday noon before Mr. Pym packs his chisels').",
                },
                {
                    "character_id": "npc_sir_edward_markham",
                    "obvious_cliche_reaction": "Promising effortlessly that Whitehall will throw Redfern out of court.",
                    "original_chosen_reaction": "Acknowledging Redfern's technical insolvency point candidly once Redfern walks away, and pressing Vivienne and Alistair to ensure both 1864 keys turn cleanly in Whitehall Thursday morning so bailment proof is airtight.",
                    "new_light_reframe": "Maintains authentic institutional friction and real legal stakes in London.",
                    "voice_fingerprint_check": "Clipped Whitehall Treasury Solicitor realism ('English insolvency masters demand primary bailment ink, not virtuous speeches').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable 203-beat zero-compulsion discipline dropping his gaze cleanly to wet cloister flags three feet from an unshielded barrister holding Beatrice's roof hostage.",
                    "whole_life_pressure": "Tomorrow afternoon's Medway drive to face Colin Langford at Langford Hall.",
                    "sensory_perceptions": {
                        "sight": "Wet gray Lincoln's Inn limestone, Redfern's crisp black umbrella, and Beatrice's flinty squared shoulders.",
                        "hearing": "Rain tapping cloister arches and Redfern's silk-smooth voice naming Gareth Pym's six glaziers.",
                        "touch_and_kinesthetics": "Empty hands loose beside dark wool, gaze calm on wet stone.",
                        "smell": "Wet London soot, rain-chilled stone, and faint vervain on Finch and Beatrice.",
                        "taste": "Cool rain air.",
                    },
                    "triggered_memories": ["Beat 139 dropping his gaze to wet Charleston cobbles beside Simone Duval and Beat 150 beside Nadia Bethel in Nassau."],
                    "emotions": {
                        "surface_emotion": "Ice-calm, dry restraint",
                        "hidden_underlying_emotion": "Quiet admiration hearing Beatrice slice straight through Redfern's polished trap",
                    },
                    "needs": ["Keep zero compulsion on British soil and back Thursday's dual-key unsealing cleanly"],
                    "intentions": "Let Beatrice and Sir Edward Markham handle Redfern on English law and prepare for Langford Hall tomorrow.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive_redfern",
                    "entity_type": "human",
                    "unconscious_effects": "Inns-of-Court intellectual confidence assuming wealthy Americans always crack when local tradesmen face layoffs.",
                    "whole_life_pressure": "His Threadneedle & Bishopsgate syndicate clients demanding fast recovery before April quarter-end.",
                    "sensory_perceptions": {
                        "sight": "Beatrice refusing his Friday noon offer without a flicker and the taller Virginia gentleman keeping his eyes politely off him.",
                        "hearing": "Sir Edward Markham confirming Thursday's Whitehall inspection.",
                        "touch_and_kinesthetics": "Polished horn umbrella handle warm in his gloved palm.",
                        "smell": "Damp limestone and fine Savile Row wool.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Settling three commercial liquidation disputes in five minutes once local contractors threatened to walk off site."],
                    "emotions": {
                        "surface_emotion": "Urbane, clinical courtesy",
                        "hidden_underlying_emotion": "Mild surprise that neither the Kent botanist nor the Virginia estate owners flinched at his cash trap",
                    },
                    "needs": ["Force either a disqualifying cash settlement or an April 1 adjournment that bleeds Kent dry"],
                    "intentions": "Deliver his Friday noon offer calmly, note Monday's preliminary Royal Courts listing, and withdraw cleanly under his umbrella.",
                    "internal_monologue": "Stubborn lot. If they refuse cash by Friday, Mr. Pym's six glaziers walk on March twenty-fourth anyway, unless Whitehall somehow conjures both antique keys to an eighteen sixty-four ledger nobody has opened since Victoria sat on the throne.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Flinty Kent indignation refusing to let Mayfair weaponize honest glaziers against her rafters.",
                    "whole_life_pressure": "Sixteen days left before Gareth Pym must commit to Canterbury.",
                    "sensory_perceptions": {
                        "sight": "Redfern smiling politely beside his black umbrella while Damian keeps both hands wholly empty.",
                        "hearing": "Sir Edward Markham laying out Thursday's Whitehall bailment path.",
                        "touch_and_kinesthetics": "Gloved fingers solid around her leather satchel strap.",
                        "smell": "London rain and damp wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Telling Simon Pritchard in Bramwell's parlor she would glaze Kent in tin before taking dirty capital."],
                    "emotions": {
                        "surface_emotion": "Glacial Kent steel",
                        "hidden_underlying_emotion": "Focused grit counting down to Langford Hall tomorrow afternoon",
                    },
                    "needs": ["Secure Colin Langford's Lock One key for Thursday's Whitehall inspection and defeat Redfern Monday"],
                    "intentions": "Reject Redfern's cash trap flatly and confirm tomorrow's 4:45 PM appointment at Langford Hall.",
                    "internal_monologue": "Trying to bait Henrik or Damian into wiring one hundred eighty thousand pounds so UK Heritage voids my grant on the spot -- clever snake. Not one Virginia penny touches my roof, Mr. Redfern.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. LINCOLN'S INN CHAMBERS COURTYARD, LONDON - AFTERNOON\n\n"
                "Rain slicks limestone cloisters. Wholly unshielded insolvency silk CLIVE REDFERN, fifty-six, pauses beneath a black umbrella opposite SIR EDWARD MARKHAM, DR. ALISTAIR FINCH, PHILIPPA GRANT, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and Damian, whose gaze stays lowered cleanly onto wet flagstones three feet away.\n\n"
                "CLIVE REDFERN\n"
                "Quite straightforward English insolvency law, Mr. Halvorsen. HM Land Registry Order Twenty-Twenty-Seven-Kent-Forty-Four froze Mr. Harbison's personal assignment, yet innocent third-party liquidation creditors of Thames and Solent still hold statutory priority over recoverable partnership paper -- both Kent's one-hundred-eighty-thousand-pound Medway balance AND any unindexed eighteen sixty-four maritime schedules resting inside Thames and Solent's safe.\n\n"
                "Redfern glances smoothly from Beatrice's damp tweed sleeve toward Damian and Henrik's dark coats.\n\n"
                "CLIVE REDFERN\n"
                "Still, my Threadneedle and Bishopsgate clients prefer swift commercial closure over protracted April litigation. Settle Kent's one-hundred-eighty-thousand-pound balance in cash by Friday noon -- surely your remarkably well-capitalized Virginia colleagues value dry Victorian glass -- and my creditors withdraw our High Court contest before Mr. Gareth Pym's six glaziers walk off to Canterbury.\n\n"
                "BEATRICE ASHWORTH\n"
                "Do not insult my intelligence under Lincoln's Inn stone, Mr. Redfern. You know perfectly well a single private Virginia pound voids UK National Heritage's four-hundred-twenty-thousand-pound grant on the spot! Ashworth Herbarium pays its honest ten-year civic principal strictly from Kent revenue, zero American charity. Take your Friday noon offer back to Mayfair and see us before the High Court Master Monday! "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 25, {"emotional": "flinty_kent_grit -> glacial_unbought_defiance"}, "Beatrice rejects Clive Redfern's £180,000 Virginia cash-settlement trap cold to protect her zero-charity UK Heritage covenant")
                + "\n\n"
                "CLIVE REDFERN\n"
                "Admirable tenacity, Dr. Ashworth. Good luck unlocking an eighteen sixty-four double-keyed ledger before March twenty-fourth. Good afternoon, Sir Edward.\n\n"
                "Redfern glides away beneath his black umbrella. SIR EDWARD MARKHAM exhales dryly beside Finch and Clara.\n\n"
                "SIR EDWARD MARKHAM\n"
                "Brilliantly refused, Beatrice, yet do not underestimate Clive Redfern. English insolvency masters require primary eighteen sixty-four bailment ink proving Thames and Solent never owned that ledger. Thursday at eleven-thirty AM Whitehall opens its court-supervised vault for dual-key unsealing.\n\n"
                "ALISTAIR FINCH\n"
                "Which brings us straight to tomorrow afternoon: Colin Langford just cabled confirmation. Four-forty-five sharp at Langford Hall down the Medway valley. Mind your footing, all of you; the Langfords have guarded their silence since eighteen sixty-four."
            )
        },
        "player_handoff": {
            "active_dilemma": "Damian passed another sharp zero-compulsion test three feet from wholly unshielded Clive Redfern while Beatrice rejected Redfern's disqualifying £180,000 cash-settlement trap cold; now Whitehall's Thursday unsealing hinges on facing 62-year-old hereditary trustee Colin Langford at Langford Hall tomorrow afternoon.",
            "prompt": "Drive six miles down the misty Medway valley road to austere Langford Hall at 4:45 PM Wednesday beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, and Dr. Alistair Finch to face Francis Langford's living heir, Colin Langford.",
        },
    }

    # =========================================================================
    # BEAT 268: Langford-on-Medway (Wednesday, Mar 10, 2027 | 4:45 PM)
    # =========================================================================
    move_268 = (
        "Twenty-six hours and twenty-five minutes later at four-forty-five misty Wednesday dusk "
        "inside the rain-shadowed walnut study of Langford Hall along Kent's Medway valley, I step "
        "quietly across the stone threshold beside unshielded Clara, Henrik, Vivienne Hargrave, "
        "Beatrice Ashworth, and Dr. Alistair Finch with empty hands and zero compulsion across two "
        "hundred and four consecutive beats. Catching the sharp, unmistakable scent of fresh "
        "crushed garden vervain steeped inside the hearth air as austere sixty-two-year-old "
        "barrister-archivist Colin Langford sets an antique iron ledger key squarely beside his "
        "teacup, I meet his probing Victorian gaze calmly and ask why the English house that "
        "co-drafted Clause Four stayed silent for a hundred and sixty-three years."
    )
    beat_268: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 268,
            "scene_title": "Langford-on-Medway",
            "location_id": "loc_langford_hall_library_kent",
            "in_world_timestamp": "2027-03-10T16:45:00Z",
            "in_world_day_label": "Wednesday, Mar 10, 2027 -- 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 25 minutes",
            "calendar_check": "Advances monotonically +1d 2h 25m from 2027-03-09T14:20:00Z to 2027-03-10T16:45:00Z (Wednesday late afternoon in Kent; 14 days to Pym's March 24 cutoff, 22 days to April 1).",
            "why_cut_here": "Introduces Season 5's formidable, deeply principled English foil: Colin Langford (62, hereditary vervain-steeped heir of Clause Four co-drafter Francis Langford), who despises Clive Redfern's Mayfair vultures YET challenges Damian and unshielded Clara head-on over whether any immortal house truly deserves sanctuary past April 1, 2027.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Vivienne, Beatrice, and Finch need Colin Langford to bring Lock One's antique iron key to Whitehall tomorrow at 11:30 AM to crush Redfern's liquidation bid; Colin Langford wants to measure Damian, Henrik, and unshielded Clara directly before Kalends of April.",
                    "what_if_they_fail": "Without Lock One's key, Whitehall cannot lawfully unseal Page One tomorrow and Redfern stalls High Court past Gareth Pym's March 24 cutoff.",
                    "why_now": "Whitehall's court-supervised inspection convenes in less than nineteen hours and Langford already filed his independent Intervener's Notice.",
                },
                "value_charge_flip": "langford_encounter: hoped_ally -> stern_1864_judge_of_clause_four",
                "active_opposition_and_clock": "19 hours to Whitehall's dual-key unsealing; 14 days to Pym's March 24 cutoff; 22 days to April 1 (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Colin Langford deliberately ignores Damian's offered calm to fix his cold Victorian scrutiny straight onto Clara's unshielded throat, asking sharply whether an unguarded twenty-five-year-old truly imagines she is anything more than a velvet prisoner of a hundred-sixty-three-year-old man.",
            },
            "core_problem": "IS: Colin Langford despises Clive Redfern's creditors and holds Lock One's key, YET believes his great-great-grandfather Francis Langford wrote Kalends of April (April 1, 2027) as a finite 163-year probation because immortal houses inevitably turn mortal stewards into velvet prisoners. SHOULD: Answer Langford's hard ethical challenge cleanly without anger and unlock Page One together inside Whitehall tomorrow morning.",
            "pressure_and_dilemma": "Langford is neither corrupt nor cruel -- his skepticism about immortal paternalism hits the exact thematic nerve of Seasons 1 through 5, and only unvarnished daylight proof (never charm or force) can meet him.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_colin_langford": {
                    "knows": [
                        "His great-great-grandfather Francis Langford co-drafted Clause Four ('No Forced Mind Within the County Seal') in April 1864 alongside Evelyn Reid, Thomas Hargrave, and Judge Thomas Caldwell",
                        "Francis Langford deposited the 1864 Master Ledger at Thames & Solent purely under Crown Fiduciary Bailment with a 163-year Terminal Review set for Kalends of April (April 1, 2027)",
                        "He holds Lock One's antique iron key and hates Mayfair insolvency speculators trying to turn a fiduciary ledger into bankruptcy loot",
                    ],
                    "falsely_believes": [
                        "Strongly suspects Clara's unshielded partnership with Damian may still mask subtle immortal paternalism or bloodline control over Bramwell Crossing",
                    ],
                    "hides": [
                        "Faint, reluctant surprise seeing Vivienne lay Thomas Hargrave's genuine Alloy Pour Three ward-key cleanly on his walnut desk without flinching",
                    ],
                    "must_not_know": [
                        "That Damian and Henrik already voluntarily signed away their hereditary veto over Vault One in Bramwell Town Hall",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Colin Langford is steeped in fresh garden vervain and knows every syllable of vampire compulsion lore",
                        "Langford's question about 'velvet prisoners' echoes her own sharpest Beat 17 test of Damian",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Razor-bright steel meeting a sixty-two-year-old English barrister eye for eye without raising her voice",
                    ],
                    "must_not_know": [
                        "The exact legal text of Francis Langford's Page Two Terminal Review clause until Whitehall opens it tomorrow",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Francis Langford was the unnamed London barrister who reviewed Thomas Hargrave's 1864 foundry notes",
                        "Tomorrow at 11:30 AM Julian Brooks joins them at Whitehall to verify both keys under court seal",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Deep quiet respect for Francis Langford's foresight even while bristling at Colin's cold tone toward Clara",
                    ],
                    "must_not_know": [
                        "What Clive Redfern's syndicate is hiding on Companies House",
                    ],
                },
            },
            "cause_and_effect": "Beat 267 proved Whitehall needs both antique keys Thursday to defeat Redfern's bankruptcy claim -> Because of that, Finch brings the company to Langford Hall -> Colin Langford unveils Francis Langford's 163-year Clause Four probation and agrees to bring Lock One's iron key to Whitehall tomorrow at 11:30 AM, setting up the Act I dual-key unsealing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Cackling like a secret-society mastermind plotting to wipe out vampires.",
                    "original_chosen_reaction": "Speaking with austere, dry English-bar gravity: he detests Clive Redfern's Mayfair vultures and will bring Lock One's key to Whitehall tomorrow strictly to uphold 1864 bailment law, while bluntly warning Damian and unshielded Clara that Francis Langford's Kalends of April probation was never meant to rubber-stamp immortal comfort.",
                    "new_light_reframe": "Elevates Season 5's antagonist/judge into a morally serious equal whose challenge validates every permanent cost of Seasons 1-4.",
                    "voice_fingerprint_check": "Austere English Chancery precision ('velvet prisoner', 'one hundred sixty-three years of finite probation', 'eleven-thirty sharp at Whitehall').",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Getting tearfully defensive about her love for Damian.",
                    "original_chosen_reaction": "Answering Colin Langford with dry, crystalline Virginia poise: she retired her grandmother's brass locket into Vault Two by choice, holds 'Close the ledger' live, and already put a post-bloodline Tri-Pillar Constitution onto Bramwell's May 4 ballot where neither Reid nor Halvorsen holds a veto.",
                    "new_light_reframe": "Catches Colin Langford genuinely off-guard by proving Bramwell is already building the exact post-bloodline future his ancestor doubted possible.",
                    "voice_fingerprint_check": "Unflinching archivist parity ('we already signed away hereditary veto in Town Hall', 'judge the ledger tomorrow, Mr. Langford').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 204-beat equilibrium refusing to bridle at Colin Langford's blunt 1864 skepticism.",
                    "whole_life_pressure": "Watching Clara stand wholly upright in an English study steeped in fresh garden vervain.",
                    "sensory_perceptions": {
                        "sight": "Dark walnut bookcases, Colin Langford's weathered antique iron key resting beside white porcelain, and Vivienne's dull bronze Alloy Pour Three key matching its silhouette.",
                        "hearing": "Medway mist pattering along leaded glass and Langford's crisp baritone.",
                        "touch_and_kinesthetics": "Open palms steady at his wool pockets, shoulders completely relaxed.",
                        "smell": "Fresh crushed garden vervain, old calfskin bindings, and coal hearth smoke.",
                        "taste": "Sharp herbal air.",
                    },
                    "triggered_memories": ["Beat 70 laying his open hands flat on oak to confess December 1864 to Clara without a single excuse."],
                    "emotions": {
                        "surface_emotion": "Cool, unruffled candor",
                        "hidden_underlying_emotion": "Respect for a mortal barrister who cannot be flattered, bribed, or frightened",
                    },
                    "needs": ["Keep complete restraint and let tomorrow's dual-key Whitehall unsealing speak in broad daylight"],
                    "intentions": "Meet Langford's scrutiny levelly and confirm 11:30 AM at Whitehall.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Three generations of quiet English vigilance making him deeply skeptical of immortal charm.",
                    "whole_life_pressure": "Preparing his Chancery intervener's skeleton argument before Monday's High Court listing while keeping Langford Hall out of London tabloids.",
                    "sensory_perceptions": {
                        "sight": "Clara's completely unshielded throat and steady eyes, plus Vivienne's unmistakable Alloy Pour Three bronze ward-key.",
                        "hearing": "Clara calmly stating that Halvorsen Manor already renounced hereditary veto in Bramwell Town Hall.",
                        "touch_and_kinesthetics": "Cold antique iron key heavy beneath his thumb.",
                        "smell": "Steeped garden vervain and wet coal smoke.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": ["Reading Francis Langford's private 1864 codicil notebook at age twenty-five upon entering Lincoln's Inn."],
                    "emotions": {
                        "surface_emotion": "Austere Victorian chill",
                        "hidden_underlying_emotion": "Startled intellectual intrigue hearing Bramwell already drafted a post-bloodline constitution",
                    },
                    "needs": ["Protect 1864 bailment law from Clive Redfern's vultures while enforcing Francis Langford's April 1 Terminal Review cleanly"],
                    "intentions": "Test Clara and Damian hard, acknowledge Vivienne's genuine Lock Two key, and agree to unseal the Master Ledger at Whitehall at 11:30 AM tomorrow.",
                    "internal_monologue": "An unshielded twenty-five-year-old archivist who did not flinch once, a genuine Hargrave Alloy Pour Three key, and a Virginia manor that already signed away its own hereditary veto? Tomorrow at Whitehall is going to be far more interesting than I expected.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Crystalline unshielded dignity answering Langford's sharpest moral challenge without a flicker of heat.",
                    "whole_life_pressure": "Julian Brooks lands at Heathrow tonight ready for tomorrow's 11:30 AM Whitehall unsealing.",
                    "sensory_perceptions": {
                        "sight": "Colin Langford's silver eyebrow lifting a fraction the moment she names Halvorsen Manor's voluntary hereditary-veto renunciation.",
                        "hearing": "Beatrice murmuring quiet approval beside Vivienne's leather satchel.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked neatly in her left hand.",
                        "smell": "Fresh vervain tea and old leather folios.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 17 telling Damian she was not signing up to babysit a bored immortal on dull Tuesdays."],
                    "emotions": {
                        "surface_emotion": "Diamond-clear poise",
                        "hidden_underlying_emotion": "Quiet exhilaration realizing Francis Langford's 1864 test asks the exact question she has lived since October",
                    },
                    "needs": ["Secure Langford's presence at Whitehall at 11:30 AM tomorrow with Lock One's iron key"],
                    "intentions": "Answer Langford's challenge cleanly and lock tomorrow's Whitehall appointment.",
                    "internal_monologue": "Francis Langford did not design a trap out of hatred; he designed a real audit to make sure Clause Four never turned into polite ownership. Eleven-thirty tomorrow in Whitehall, both keys turn together.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. LANGFORD HALL WALNUT STUDY, KENT - DUSK\n\n"
                "Rain darkens leaded Medway windows as sharp crushed garden vervain scents the coal-warmed study. Austere barrister COLIN LANGFORD, sixty-two, rests an antique iron key beside his bone-china cup opposite Damian, unshielded CLARA, HENRIK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, and DR. ALISTAIR FINCH.\n\n"
                "COLIN LANGFORD\n"
                "Why did Langford-on-Medway stay silent a hundred sixty-three years, Mr. Halvorsen? Because my great-great-grandfather Francis Langford co-drafted Clause Four in April eighteen sixty-four with Thomas Hargrave and Evelyn Reid to restrain your kind, never to socialize with it. And hear me clearly, Alistair: I detest Clive Redfern's Mayfair vultures trying to loot a Crown-bailment ledger, so I filed my Intervener's Notice strictly to keep bankruptcy sharks off nineteenth-century law.\n\n"
                "Langford's cool gray gaze shifts straight onto Clara's unshielded collar without blinking.\n\n"
                "COLIN LANGFORD\n"
                "Yet do not mistake hating Redfern for endorsing Halvorsen Manor. Francis Langford carved Kalends of April into Bramwell's springhouse stone as a finite one-hundred-sixty-three-year probation because he never believed an immortal house could live beside mortals without turning its human custodians into velvet prisoners. Look at yourself standing here completely unguarded beside a hundred-sixty-three-year-old vampire, Miss Reid, and tell me why London should not terminate your sanctuary on sight April first.\n\n"
                "CLARA\n"
                "First, Mr. Langford, nobody made me a velvet prisoner: I retired my grandmother's brass locket into Vault Two by choice, I hold 'Close the ledger' live every hour, and Damian has walked two hundred and four consecutive turns without forcing a single living mind. Second, twelve days ago in open Bramwell Town Hall, Damian and Henrik voluntarily signed away every hereditary Halvorsen veto over Vault One so ordinary neighbors can ratify a post-bloodline Tri-Pillar Constitution on May fourth. "
                + sc("M", "person_or_agent", "npc_colin_langford", 25, {"knowledge_gained": "halvorsen_manor_signed_voluntary_hereditary_veto_renunciation_and_204_clean_turns", "emotional": "austere_victorian_vigilance -> startled_measured_scrutiny"}, "Clara answers Colin Langford's velvet-prisoner challenge with 204 clean turns and Halvorsen Manor's signed hereditary-veto renunciation")
                + "\n\n"
                "Langford holds dead still for two quiet clock ticks. VIVIENNE HARGRAVE lays Thomas Hargrave's dull triangular bronze ward-key squarely beside Langford's iron key.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Hargrave Foundry Alloy Pour Three, November eighteen sixty-four, verified by Chief Chemist Julian Brooks. Lock Two to your Lock One, Mr. Langford.\n\n"
                "COLIN LANGFORD\n"
                "Genuine sand-cast Virginia antimony, and an unshielded archivist who does not blink. Very well, Alistair. Eleven-thirty sharp tomorrow morning inside Whitehall's Sovereign Archive under Sir Edward Markham's seal. Both keys turn together, and Page Two will judge all of you in daylight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Colin Langford met Clara's unshielded dignity and Vivienne's authentic Alloy Pour Three counter-key with startled respect and agreed to bring Lock One's iron key to Whitehall at 11:30 AM tomorrow -- where Page One and Page Two of the 1864 Master Ledger finally open after 163 years.",
            "prompt": "Step inside Whitehall's court-supervised Sovereign Archive inspection room in London at 11:30 AM Thursday beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, newly arrived Julian Brooks, Dr. Alistair Finch, Philippa Grant, Sir Edward Markham, and Colin Langford as both 1864 keys turn together.",
        },
    }

    return [
        (move_265, beat_265),
        (move_266, beat_266),
        (move_267, beat_267),
        (move_268, beat_268),
    ]


def _build_chunk_19_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 269-272 (Two Brass Keys Under Whitehall Glass, Kent Rain and Unhurried Warmth, Two Fronts on One Wire, Eighteen Days to Kalends of April)."""

    # =========================================================================
    # BEAT 269: Two Brass Keys Under Whitehall Glass (Thursday, Mar 11, 2027 | 11:30 AM)
    # =========================================================================
    move_269 = (
        "Eighteen hours and forty-five minutes later at eleven-thirty crisp Thursday morning inside "
        "Whitehall's court-supervised Sovereign Archive vault in London, I stand motionless beside "
        "Henrik near the steel inspection glass with both hands open and zero compulsion across "
        "two hundred and five consecutive beats. Watching Sir Edward Markham and a UK Serious Fraud "
        "Office custody clerk verify seals beside Dr. Alistair Finch, Philippa Grant, unshielded "
        "Clara, Beatrice Ashworth, and newly arrived Chief Conservation Chemist Julian Brooks, I "
        "hold wholly still as Colin Langford inserts Lock One's antique iron key and Vivienne "
        "Hargrave slides Thomas Hargrave's eighteen sixty-four Alloy Pour Three bronze ward-key "
        "into Lock Two of the unsealed London Master Ledger."
    )
    beat_269: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 269,
            "scene_title": "Two Brass Keys Under Whitehall Glass",
            "location_id": "loc_whitehall_archive_vault_london",
            "in_world_timestamp": "2027-03-11T11:30:00Z",
            "in_world_day_label": "Thursday, Mar 11, 2027 -- 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 45 minutes",
            "calendar_check": "Advances monotonically +18h 45m from 2027-03-10T16:45:00Z to 2027-03-11T11:30:00Z (Thursday late morning in Whitehall; 13 days to Pym's March 24 cutoff, 21 days to April 1).",
            "why_cut_here": "Delivers the physical centerpiece of Season 5 Act I: turning both 1864 keys unseals Page One (crushing Clive Redfern's claim that Thames & Solent owned the Master Ledger) AND Page Two (revealing Francis Langford's April 1 Terminal Review directly tying London's court date to Bramwell's May 4 post-bloodline constitution).",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sir Edward Markham, Beatrice, Clara, and Colin Langford want primary 1864 bailment proof to defeat Redfern's bankruptcy seizure; Langford also demands Page Two's Kalends of April Terminal Review be entered verbatim on the court record.",
                    "what_if_they_fail": "If both keys fail or Page One proves corporate equity, Redfern attaches all eight houses; if Page Two's post-bloodline criteria fail on April 1, Langford Trust invokes permanent termination of transatlantic sanctuary reciprocity.",
                    "why_now": "Monday's preliminary High Court Chambers hearing sits four days away and Gareth Pym's March 24 payroll cliff looms in thirteen days.",
                },
                "value_charge_flip": "1864_master_ledger: sealed_mystery -> dual_edged_verdict_on_redfern_and_bloodlines",
                "active_opposition_and_clock": "13 days to Pym's March 24 payroll cutoff / 21 days to April 1 High Court & Kalends of April Terminal Review (`trg_london_thames_solent_liquidation_1864_ledger`).",
                "someone_behaves_badly": "Colin Langford flatly insists Sir Edward Markham certify Page Two's Kalends of April Terminal Review verbatim right beside Page One's bailment clause so nobody in Whitehall or Virginia can quietly pocket the convenient half of 1864.",
            },
            "core_problem": "IS: Page One proves Thames & Solent held the 1864 Master Ledger strictly under non-seizable Crown Fiduciary Bailment (destroying Redfern's eight-house attachment claim), while Page Two reveals Francis Langford's April 1 Terminal Review auditing whether Clause Four survived strictly through self-sustaining mortal civic governance without bloodline monopoly or immortal charity. SHOULD: Enter BOTH pages cleanly into London High Court AND wire every verbatim line straight back to Bramwell Crossing's May 4 voter packet.",
            "pressure_and_dilemma": "Suppressing Page Two to spare Bramwell's voters would betray Clara's Town Hall pledge to Calvin Briggs and confirm Colin Langford's worst suspicion; publishing both pages puts Bramwell's post-bloodline constitution under live transatlantic judgment.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_sir_edward_markham": {
                    "knows": [
                        "Page One certifies in primary 1864 iron-gall ink that Thames & Solent held the Master Ledger strictly under non-seizable Crown Fiduciary Bailment with zero corporate liquidation equity",
                        "Monday's High Court Chambers skeleton argument now carries lethal primary bailment proof against Clive Redfern's eight-house ledger attachment",
                    ],
                    "falsely_believes": [
                        "Reads Page Two's 'No Forced Mind' and 'mortal civic governance' clauses strictly as grand Victorian constitutional prose against oligarchic estate trusts",
                    ],
                    "hides": [
                        "Crisp barrister's satisfaction knowing Clive Redfern's bankruptcy claim on the 1864 Master Ledger just lost its legal floor",
                    ],
                    "must_not_know": [
                        "Supernatural vampire biology or vervain immunity lore",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Both keys turned cleanly -- his antique iron key and Vivienne's Hargrave Foundry Alloy Pour Three ward-key -- confirming authentic 1864 provenance",
                        "Page Two legally binds April 1, 2027 to verifying independent mortal civic governance, zero coercion, and zero private charity across Kent and Virginia",
                    ],
                    "falsely_believes": [
                        "Still reserves full judgment until he sees how Bramwell's voters, Beatrice's rafters, and Damian's restraint hold through April 1",
                    ],
                    "hides": [
                        "Quiet solemn awe hearing Clara immediately demand verbatim copies of Page Two sent straight to Councilman Briggs and Bramwell's Town Hall roll",
                    ],
                    "must_not_know": [
                        "That Isabel Morales is about to uncover two Bayshore offshore nominees buried inside Redfern's syndicate",
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Iron-gall ink spectra on Page One and Page Two match Bramwell's Vault One Charter and 1864 Kew Sheet K-1864-VIII to four decimal places",
                        "Zero 1920s tampering or modern alteration touches a single folio of the unsealed Master Ledger",
                    ],
                    "falsely_believes": [
                        "None; spotless conservation science",
                    ],
                    "hides": [
                        "Deep professional joy witnessing the final 1864 puzzle piece open clean",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik",
                    ],
                },
            },
            "cause_and_effect": "Beat 268 won Colin Langford's presence with Lock One's key -> Because of that, Langford and Vivienne turn both 1864 keys together under Whitehall seal -> Page One hands Sir Edward Markham primary bailment proof against Redfern's ledger grab while Page Two binds April 1 directly to Bramwell's post-bloodline May 4 constitution.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Softening immediately into a warm ally the moment the lock clicks open.",
                    "original_chosen_reaction": "Acknowledging Page One's bailment proof crisply to sink Clive Redfern's ledger grab, then planting two fingers straight onto Page Two and insisting Sir Edward Markham certify Francis Langford's April 1 Terminal Review verbatim so nobody skips the hard half of 1864.",
                    "new_light_reframe": "Maintains Langford's razor-sharp integrity while linking Kent, London, and Bramwell into one unified Series Finale test.",
                    "voice_fingerprint_check": "Crisp English Chancery discipline ('certify Page Two verbatim beside Page One', 'neither bloodline monopoly nor private bailout').",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Hesitating over whether Bramwell voters should see Francis Langford's harsh Page Two language.",
                    "original_chosen_reaction": "Requesting a certified Whitehall duplicate of BOTH Page One and Page Two on the spot so she can transmit every single syllable straight to Tessa Whitmore's public Bramwell binder ahead of Calvin Briggs's plebiscite.",
                    "new_light_reframe": "Demonstrates radical daylight honesty that visibly earns a beat of silent respect from Colin Langford.",
                    "voice_fingerprint_check": "Clear, unhurried archival authority ('send every word of Page Two straight to Tessa Whitmore's public counter').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 205-beat stillness hearing Francis Langford's 163-year words align cleanly with every hard choice since Season 1.",
                    "whole_life_pressure": "Watching Henrik absorb Francis Langford's exact ink alongside Clara's fearless openness.",
                    "sensory_perceptions": {
                        "sight": "The heavy leather-bound 1864 Master Ledger lying open under museum glass, two antique keys resting beside brass weights.",
                        "hearing": "The crisp double click of iron and Virginia bronze tumblers releasing after 163 years.",
                        "touch_and_kinesthetics": "Cool stainless vault rail beneath his open hands.",
                        "smell": "Dry archival vellum, old iron-gall ink, and cool Whitehall stone.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 41 breaking open Halvorsen Manor's northeast cornerstone in pre-dawn fog to read Evelyn Reid's third diary page."],
                    "emotions": {
                        "surface_emotion": "Steady, quiet composure",
                        "hidden_underlying_emotion": "Deep wonder seeing Evelyn Reid, Thomas Hargrave, and Francis Langford's 1864 craft finally speak whole",
                    },
                    "needs": ["Keep zero shortcuts as Sir Edward Markham prepares Monday's High Court Chambers strike against Redfern"],
                    "intentions": "Stand steady beside Henrik and watch Clara wire both pages cleanly home to Bramwell.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sir_edward_markham",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp senior-counsel gratification holding airtight 1864 bailment ink against Clive Redfern.",
                    "whole_life_pressure": "Filing his certified bailment bundle with the Royal Courts of Justice Registry before 4:00 PM Friday.",
                    "sensory_perceptions": {
                        "sight": "Unaltered 1864 copperplate script reading 'Deposited Solely in Crown Fiduciary Bailment, Exempt From Partnership Equity'.",
                        "hearing": "Julian Brooks certifying four-decimal iron-gall provenance.",
                        "touch_and_kinesthetics": "Crisp white cotton gloves sliding over the brass ledger clasps.",
                        "smell": "Aged calfskin and sterile Whitehall vault air.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Listening to Clive Redfern smirking beneath his black umbrella at Lincoln's Inn forty-five hours ago."],
                    "emotions": {
                        "surface_emotion": "Crisp Whitehall satisfaction",
                        "hidden_underlying_emotion": "Cautious reminder that Kent's separate £180,000 Medway escrow still needs High Court disposal before March 24",
                    },
                    "needs": ["Enter Page One into High Court Chambers Monday while honoring Langford's demand to log Page Two verbatim"],
                    "intentions": "Certify both pages cleanly and warn Beatrice that Redfern will still fight hard over Kent's £180,000 Medway escrow.",
                    "internal_monologue": "Redfern's attempt to attach eight historic harbors through bankruptcy just hit solid Victorian granite. Now we clear Kent's one-hundred-eighty-thousand-pound Medway escrow cleanly so Mr. Pym's men keep working.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous unshielded clarity seeing Francis Langford's Page Two echo every line she built in Bramwell.",
                    "whole_life_pressure": "Transmitting certified verbatim transcripts straight to Tessa Whitmore and Margaret Fenwick by Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Francis Langford's upright copperplate script reading 'MDCCCLXIV - LXIII / KAL. APR.' directly beside Evelyn Reid's counter-flourish.",
                        "hearing": "Colin Langford reading Page Two aloud with unhurried Chancery gravity.",
                        "touch_and_kinesthetics": "Warm pen steady in her fingers.",
                        "smell": "Old vellum and cedar cases.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Promise made to Russell Dalton and Calvin Briggs at Bramwell Town Hall twelve days ago."],
                    "emotions": {
                        "surface_emotion": "Radiant archival steadiness",
                        "hidden_underlying_emotion": "Quiet awe knowing Evelyn Reid signed her name to a 163-year bridge built for ordinary citizens",
                    },
                    "needs": ["Transmit certified copies of both pages back to Bramwell cleanly and support Beatrice ahead of Monday's Chambers listing"],
                    "intentions": "Request certified duplicates of Page One and Page Two immediately and confirm Saturday's Atlantic call from Kent.",
                    "internal_monologue": "Page One breaks Redfern's grab at all eight houses, and Page Two is Evelyn Reid's exact post-bloodline message waiting a hundred sixty-three years to meet Tessa Whitmore and Bramwell's voters.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. WHITEHALL SOVEREIGN ARCHIVE VAULT, LONDON - MORNING\n\n"
                "Museum lamps gleam over the leather-bound 1864 Master Ledger. COLIN LANGFORD turns Lock One's antique iron key while VIVIENNE HARGRAVE slides Thomas Hargrave's bronze Alloy Pour Three ward-key into Lock Two. Twin brass clasps click free cleanly before SIR EDWARD MARKHAM, DR. ALISTAIR FINCH, PHILIPPA GRANT, JULIAN BROOKS, BEATRICE ASHWORTH, unshielded CLARA, HENRIK, and Damian.\n\n"
                "JULIAN BROOKS\n"
                "Four-decimal iron-gall and rag-stock match to Bramwell's Vault One Charter and Kew Sheet K-eighteen-sixty-four-Eight, Sir Edward. Zero modern tampering anywhere on either binding stitch.\n\n"
                "SIR EDWARD MARKHAM lifts Page One gently in white cotton gloves, crisp satisfaction touching his voice.\n\n"
                "SIR EDWARD MARKHAM\n"
                "Read Page One straight onto my High Court affidavit, Philippa: 'Deposited solely under Crown Fiduciary Bailment by Francis Langford, Thomas Hargrave, and Evelyn Reid; zero partnership equity vests in Thames and Solent, and all Medway glazing and transatlantic watershed covenants remain strictly exempt from private commercial seizure.' Clive Redfern's bid to liquidate eight historic harbors as bankruptcy collateral just died on primary ink! "
                + sc("W", "object", "obj_1864_london_master_ledger", 100, {"ownership_possession": "whitehall_sfo_court_supervised_custody", "spatial_location": "whitehall_archive_vault_london", "physical_condition": "unsealed_dual_key_verified_page_one_crown_bailment_page_two_kalends_april_terminal_review"}, "Both 1864 keys unseal the London Master Ledger confirming Page One Crown Fiduciary Bailment and exposing Page Two's Kalends of April Terminal Review")
                + "\n\n"
                "COLIN LANGFORD rests two gloved fingers flat onto the facing parchment without letting Markham close the glass.\n\n"
                "COLIN LANGFORD\n"
                "Do not close that lid yet, Sir Edward. Certify Page Two verbatim right beside Page One so nobody in Whitehall or Virginia pockets the convenient half of eighteen sixty-four. Read Francis Langford's exact Kalends of April Terminal Review Covenant aloud: 'One hundred sixty-three years hence, on April first, twenty-twenty-seven, Langford Charter Trust shall audit whether Clause Four endures strictly through independent, self-sustaining mortal civic governance without bloodline monopoly or private bailout charity; failing proof, transatlantic reciprocity terminates.'\n\n"
                "BEATRICE ASHWORTH\n"
                "Zero private Virginia charity, self-sustaining civic governance, and honest daylight across both oceans. Notice how Sir Edward's bailment proof kills Redfern's eight-house grab, yet Redfern STILL contests my separate one-hundred-eighty-thousand-pound Medway escrow Monday!\n\n"
                "CLARA\n"
                "Certify BOTH Page One and Page Two verbatim for me before noon, Sir Edward. I promised Councilman Calvin Briggs and Bramwell's voters every unsealed London word in plain English, and Saturday afternoon I am transmitting Page Two straight onto Tessa Whitmore's public counter.\n\n"
                "COLIN LANGFORD studies Clara's calm face two silent seconds before inclining his silver head one crisp millimeter.\n\n"
                "COLIN LANGFORD\n"
                "Sending Page Two straight to your own town voters without trimming a comma? Remarkable, Miss Reid. I will testify against Redfern on bailment law Monday, and I will deliver my formal April first audit terms on the Royal Courts steps Sunday afternoon."
            )
        },
        "player_handoff": {
            "active_dilemma": "Both 1864 keys unsealed the London Master Ledger cleanly: Page One wrecks Clive Redfern's bankruptcy grab at all eight harbors while Page Two binds April 1 directly to independent post-bloodline civic governance across Kent and Virginia -- and Redfern still threatens Beatrice's £180,000 Medway escrow ahead of Monday.",
            "prompt": "Step into the quiet timber-framed upstairs suite of your Kent coaching inn at 10:30 PM Friday after five relentless days across Kent and Whitehall -- marking 206 consecutive zero-compulsion turns -- beside unshielded Clara as March rain softens against leaded diamond panes.",
        },
    }

    # =========================================================================
    # BEAT 270: Kent Rain and Unhurried Warmth (Friday, Mar 12, 2027 | 10:30 PM)
    # [206 CONSECUTIVE ZERO-COMPULSION BEATS! | INTIMACY #2 OF 2: NON-GRAPHIC SOFT-EROTIC ADULT SENSUAL PROSE]
    # =========================================================================
    move_270 = (
        "Thirty-five hours later at ten-thirty quiet Friday night upstairs in our timber-framed "
        "Georgian coaching inn overlooking misty Kent orchards while March rain hushes against "
        "leaded diamond panes and Henrik plus Vivienne wind down beside the downstairs coal grate, "
        "I set our certified Whitehall copies of Page One and Page Two neatly aside behind two "
        "hundred and six consecutive zero-compulsion turns. Crossing unhurriedly to unshielded "
        "Clara beside the warm hearthlight, I slide both gentle palms smoothly along her waist and "
        "admit softly that hearing Francis Langford's hundred-sixty-three-year-old probation read "
        "aloud yesterday felt less like a threat than like finally reading the exact promise I "
        "made her at eight-thirteen on a November night."
    )
    beat_270: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 270,
            "scene_title": "Kent Rain and Unhurried Warmth",
            "location_id": "loc_kent_coaching_inn_suite",
            "in_world_timestamp": "2027-03-12T22:30:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 -- 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 11 hours 0 minutes",
            "calendar_check": "Advances monotonically +1d 11h 0m from 2027-03-11T11:30:00Z to 2027-03-12T22:30:00Z (Friday night in Kent; 206 straight zero-compulsion beats!).",
            "why_cut_here": "Balances Beat 264's crisp HBO fade-to-black with Intimacy Beat #2 of 2 (non-graphic soft-erotic adult sensual prose for exact 50/50 balance), anchoring Damian and Clara's enduring unshielded partnership in Kent rain ahead of Saturday's dual-front convergence and Sunday's Strand climax.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want unhurried physical and emotional closeness across 206 straight clean turns before Saturday's Bramwell wire and Sunday's Royal Courts steps showdown.",
                    "what_if_they_fail": "Letting transatlantic lawsuits hollow out the lived human warmth they spent five seasons earning.",
                    "why_now": "Whitehall's unsealing just linked Francis Langford's 1864 test straight to Beat 18's unshielded threshold covenant on the quiet night before Act I's finale.",
                },
                "value_charge_flip": "transatlantic_strain: intense -> deep_206_beat_sensual_certainty",
                "active_opposition_and_clock": "12 days to Gareth Pym's March 24 payroll cutoff, 20 days to April 1, 53 days to May 4.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow brings Bramwell's plebiscite wire, Isabel's Clerkenwell exclusive, and Colin Langford's Sunday Strand audit notice. SHOULD: Honor 206 clean turns in unhurried, unshielded closeness without holding back behind old armor.",
            "pressure_and_dilemma": "Even across an ocean, real devotion demands choosing each other freely every quiet night without shortcuts or fear.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian has held 206 consecutive zero-compulsion turns across Virginia, Charleston, Nassau, Kent, and London",
                        "Francis Langford's Page Two Terminal Review mirrors her own Beat 17 question about building something honest that outlasts mortal years",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Deep, incandescent tenderness feeling how effortlessly Damian's restraint now lives in his hands",
                    ],
                    "must_not_know": [
                        "What Isabel Morales's Companies House trace just found on Clive Redfern's Bayshore nominees",
                    ],
                },
            },
            "cause_and_effect": "Beat 269 unsealed Page One and Page Two of Francis Langford's 1864 Master Ledger -> Because of that, Damian and Clara pause in Kent rain to recognize how completely their unshielded partnership already answers 1864's test -> Both step into Saturday's dual-front climax wholly aligned.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Delivering stiff philosophical speeches about constitutional theory while ignoring physical warmth.",
                    "original_chosen_reaction": "Smiling dryly at how thoroughly Colin Langford underestimated them in his vervain-scented study, stepping smoothly into Damian's warmth, letting soft knit slip easy off her shoulder, and welcoming slow, patient, non-graphic sensual closeness in amber hearthlight.",
                    "new_light_reframe": "Completes Chunk 19's exact 50/50 adult intimacy pacing cleanly (zero graphic pornography, zero stock clichés, zero rolling lexicon tics).",
                    "voice_fingerprint_check": "Warm, wry, unshielded intimacy ('two hundred and six clean turns', 'velvet prisoner indeed', 'slow, love').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, patient 206-beat devotion holding immortal strength in gentle, unhurried tenderness.",
                    "whole_life_pressure": "Saturday afternoon's joint Kent-Bramwell call and Monday's preliminary Royal Courts listing.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight across dark Kent timber beams and rain shining on diamond-leaded glass.",
                        "hearing": "Soft orchard rain and Clara's low, warm laugh against his collar.",
                        "touch_and_kinesthetics": "Warm skin beneath soft knit slipping off her shoulder, her fingers threading slowly into the dark hair at his nape.",
                        "smell": "Applewood smoke, English rain, and warm skin.",
                        "taste": "Warm lips and quiet evening air.",
                    },
                    "triggered_memories": ["Beat 18's 8:13 PM kiss when Clara first pushed her brass locket away on the mahogany desk."],
                    "emotions": {
                        "surface_emotion": "Patient, devoted stillness",
                        "hidden_underlying_emotion": "Profound peace realizing he has nothing left to defend or conceal",
                    },
                    "needs": ["Hold unshielded Clara slowly and wholly through the quiet Kent rain"],
                    "intentions": "Meet her unhurried closeness with complete tenderness and restraint.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant unshielded certainty welcoming physical closeness completely free of armor or rush.",
                    "whole_life_pressure": "Wiring certified Page One and Page Two copies to Tessa Whitmore tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Warm coal glow softening the curve of Damian's jaw and dark linen sleeves.",
                        "hearing": "Steady rain on mossy Kent tiles and his quiet breath beside her neck.",
                        "touch_and_kinesthetics": "His palms warm and steady along her waist, ribs, and spine as his lips move slow along her throat and collarbone.",
                        "smell": "Coal smoke, rain-washed orchard air, and faint cedar.",
                        "taste": "Warmth against his mouth.",
                    },
                    "triggered_memories": ["Colin Langford blinking in surprise when she told him Bramwell already signed away hereditary veto."],
                    "emotions": {
                        "surface_emotion": "Dry, luminous warmth",
                        "hidden_underlying_emotion": "Complete chosen belonging across two hundred six clean turns",
                    },
                    "needs": ["Stay wholly present with Damian until English rain clears at dawn"],
                    "intentions": "Draw him close in unhurried, consenting warmth while leaving tomorrow's courts outside the shutter.",
                    "internal_monologue": "Velvet prisoner indeed. Colin Langford spent sixty years studying parchment and never saw what two stubborn adults look like when every lock is open and neither of them wants to leave.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. KENT COACHING INN UPSTAIRS SUITE - NIGHT\n\n"
                "English rain murmurs across diamond-leaded panes while coal firelight warms low oak beams. Unshielded CLARA leans effortlessly into Damian's steady palms, sliding both warm hands smoothly up to unfasten his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "Velvet prisoner indeed, Mr. Halvorsen. Did you see Colin Langford's face inside Whitehall yesterday the second I asked Sir Edward to certify Page Two straight for Bramwell's voters? Two hundred and six consecutive turns without forcing one living mind, and a sixty-two-year-old English barrister finally had to blink twice. Come here. "
                + sc("M", "person_or_agent", "pc_damian", 50, {"location": "kent_coaching_inn_suite", "emotional": "serene_200_beat_parity_before_atlantic -> deep_206_beat_kent_sensual_devotion"}, "Damian meets unshielded Clara in patient, non-graphic sensual closeness across 206 unbroken zero-compulsion turns in Kent")
                + "\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his lips in a slow, lingering kiss rich with quiet heat and unhurried certainty.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this soft wool slips easy off my shoulder. Tomorrow afternoon we wire Page One and Page Two straight to Tessa Whitmore's counter, hear whatever Isabel pulled out of Clerkenwell, and face the Strand on Sunday. Tonight I want only your mouth moving unhurriedly along my jaw and throat while Kent rain hushes every road outside.\n\n"
                "Amber firelight glides softly across warm skin as Damian's lips trace in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide slowly down his spine. "
                + sc("M", "person_or_agent", "npc_clara", 50, {"location": "kent_coaching_inn_suite", "emotional": "anchored_200_beat_pre_crossing_calm -> radiant_206_beat_kent_belonging"}, "Unshielded Clara embraces unhurried, consenting sensual closeness in Kent rain")
                + "\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while orchard rain taps the glass and our own quiet pulse fills the room. Zero brass lockets resting cold between us, zero parlor games, zero debts left hiding behind locked iron. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn people who earned every honest inch across an ocean. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as amber hearthlight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Grounded across 206 unbroken clean turns, Damian and unshielded Clara wake Saturday in Kent ready to link Ashworth Herbarium live with Bramwell Crossing's plebiscite watch right as Isabel Morales arrives from Clerkenwell holding hot Companies House print proofs.",
            "prompt": "Step into Ashworth Herbarium's rain-washed potting shed beside Gareth Pym's tarped oak rafters at 2:15 PM Saturday with Clara, Henrik, Vivienne, Beatrice, Julian Brooks, and Alistair Finch as Bramwell Crossing connects live on speaker and Isabel Morales strides in from London.",
        },
    }

    # =========================================================================
    # BEAT 271: Two Fronts on One Wire (Saturday, Mar 13, 2027 | 2:15 PM)
    # =========================================================================
    move_271 = (
        "Fifteen hours and forty-five minutes across the fade-to-black to two-fifteen crisp Saturday "
        "afternoon inside Ashworth Herbarium's warm potting shed overlooking Gareth Pym's tarped "
        "oak rafters, I stand calmly beside Henrik with open hands and zero compulsion across two "
        "hundred and seven consecutive beats. Listening steadily as unshielded Clara, Beatrice "
        "Ashworth, Vivienne Hargrave, Julian Brooks, and Dr. Alistair Finch link Bramwell "
        "Crossing's Tessa Whitmore, Walter Hollis, Mayor Odom, Sheriff Harlan, Investigator "
        "Galloway, and Rotating Chair Margaret Fenwick live across the Atlantic right as wind-flushed "
        "Isabel Morales pushes through the Dutch door waving fresh five-paper Fleet Street proofs, "
        "I ask Isabel dryly whose names finally surfaced behind Threadneedle and Bishopsgate."
    )
    beat_271: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 271,
            "scene_title": "Two Fronts on One Wire",
            "location_id": "loc_ashworth_herbarium_kent",
            "in_world_timestamp": "2027-03-13T14:15:00Z",
            "in_world_day_label": "Saturday, Mar 13, 2027 -- 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 45 minutes",
            "calendar_check": "Advances monotonically +15h 45m from 2027-03-12T22:30:00Z to 2027-03-13T14:15:00Z (Saturday afternoon in Kent / 9:15 AM EST in Virginia; 11 days to Pym's March 24 cutoff, 19 days to April 1).",
            "why_cut_here": "Fuses both Season 5 fronts live on one wire: Clara transmits certified Page One & Page Two transcripts straight into Tessa Whitmore's public Bramwell binder ahead of Briggs's March 28 review, while Isabel's independent Clerkenwell desk exposes two surviving Bayshore Maritime offshore nominees buried inside Clive Redfern's syndicate!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa Whitmore and Mayor Odom need verified London 1864 transcripts to keep Calvin Briggs's March 28 Town Hall honest; Beatrice and Finch need hard proof of tainted money inside Redfern's syndicate before Monday's High Court Chambers hearing; Gareth Pym needs cleared pay by March 24.",
                    "what_if_they_fail": "Redfern keeps Kent's £180,000 suspense escrow tied up past March 24, Pym's six glaziers take Canterbury, and Briggs tells Bramwell voters London stayed murky.",
                    "why_now": "Isabel's five-paper plus Fleet Street Sunday morning edition locks in twelve hours and Gareth Pym's March 24 deadline sits eleven days out.",
                },
                "value_charge_flip": "redfern_creditor_shield: clean_innocent_creditors -> tainted_bayshore_nominees_exposed",
                "active_opposition_and_clock": "11 days to Pym's March 24 cutoff / 19 days to April 1 Royal Courts contest / 15 days to Briggs's March 28 interim Town Hall.",
                "someone_behaves_badly": "Isabel cuts off Margaret Fenwick's speakerphone plea to share raw offshore corporate tables with Whitehall before Sunday print, snapping that five American mastheads and Fleet Street publish on journalists' clocks, never committees'.",
            },
            "core_problem": "IS: Bramwell's Councilman Briggs just circulated his March 28 Town Hall notice demanding London's unsealed 1864 pages while Isabel's Companies House trace reveals two surviving offshore nominees from Hugh Albury's collapsed Bayshore Maritime hiding inside Clive Redfern's Threadneedle & Bishopsgate creditor pool. SHOULD: Put verified Page One and Page Two onto Bramwell's public counter today AND use Isabel's Sunday print expose plus Page One bailment law to break Redfern's innocent-creditor shield in London.",
            "pressure_and_dilemma": "Even with Bayshore nominees exposed, Clive Redfern still represents genuine minority British creditors inside Threadneedle & Bishopsgate who will test English insolvency law hard tomorrow on the Strand and Monday in Chambers.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Certified Companies House and Cayman beneficial-ownership filings prove 62% of Threadneedle & Bishopsgate's liquidation debt purchase was funded by two offshore nominees tied straight to Hugh Albury's collapsed Bayshore Maritime receivership",
                        "Her five-paper Atlantic bureau AND Fleet Street syndication partner print that expose Sunday morning at 6:00 AM GMT sharp",
                    ],
                    "falsely_believes": [
                        "That Redfern's whole consortium is solely another financial clawback play by Bayshore's burned remnants",
                    ],
                    "hides": [
                        "Quiet triumph cracking a Fleet Street financial story three thousand miles from Bramwell Chronicle's brick sidewalk",
                    ],
                    "must_not_know": [
                        "Supernatural vampire nature of Damian and Henrik or Francis Langford's hereditary Clause Four origin lore",
                    ],
                },
                "npc_tessa_whitmore": {
                    "knows": [
                        "Vault One, Vault Two's retired locket, Deed Book C, County Asset Tag 409, and all 396 public acres sit spotless in Virginia",
                        "Clara just transmitted certified Whitehall copies of BOTH Page One and Page Two straight to her clerk desk for Calvin Briggs and every Bramwell voter to read Monday morning",
                    ],
                    "falsely_believes": [
                        "Reads Francis Langford's Page Two purely as a proud 1864 civic independence clause supporting her own Tri-Pillar draft",
                    ],
                    "hides": [
                        "Crisp satisfaction knowing Calvin Briggs will have zero excuse to claim London hid a single word",
                    ],
                    "must_not_know": [
                        "Vampire biology or vervain compulsion lore",
                    ],
                },
                "npc_gareth_pym": {
                    "knows": [
                        "Monday's High Court Chambers hearing is the first real test of whether UK National Heritage releases his March 24 draw",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Genuine admiration watching Beatrice and her friends fight Mayfair clean without asking him to gamble his men's wages",
                    ],
                    "must_not_know": [
                        "Vampire biology or hereditary vervain lore",
                    ],
                },
            },
            "cause_and_effect": "Beat 269 unsealed Page One and Page Two -> Because of that, Clara sends both verbatim pages straight to Tessa Whitmore's public Bramwell binder while Isabel's Clerkenwell bureau exposes Bayshore Maritime offshore nominees inside Redfern's syndicate -> Both fronts converge cleanly onto tomorrow's Strand steps climax.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Happily emailing her unpublished corporate spreadsheets to Margaret Fenwick and Sir Edward Markham.",
                    "original_chosen_reaction": "Refusing Margaret Fenwick flatly over speakerphone -- pick up Sunday's six-AM Fleet Street and Atlantic editions like every other reader -- while confirming on verified public record that two surviving Bayshore Maritime offshore nominees bought 62% of Threadneedle & Bishopsgate's debt pool.",
                    "new_light_reframe": "Links Season 3's Nassau collapse straight into Season 5's London High Court fight while keeping Isabel's unbought press ethics 100% spotless.",
                    "voice_fingerprint_check": "Sharp transatlantic wire voice ('sixty-two percent backed by two surviving Bayshore nominees', 'buy Sunday's six-AM paper on Fleet Street').",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Worrying nervously that Page Two will panic Councilman Briggs.",
                    "original_chosen_reaction": "Scanning Clara's transmitted Page Two straight off her Bramwell printer and declaring crisply that Francis Langford's call for independent mortal civic governance is the strongest campaign pamphlet Bramwell's Tri-Pillar Constitution could ask for.",
                    "new_light_reframe": "Turns Page Two from a scary deadline into Bramwell's own democratic rallying banner.",
                    "voice_fingerprint_check": "Dry, grounded clerk pragmatism ('printing fifty clean copies for Main Street Monday morning', 'Vault One untouched').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear 207-beat focus seeing every thread from Seasons 1 through 5 align in plain daylight.",
                    "whole_life_pressure": "Tomorrow's 4:40 PM Strand steps meeting with Colin Langford and Clive Redfern ahead of Monday's High Court Chambers.",
                    "sensory_perceptions": {
                        "sight": "Potted clay trays, rain dripping off blue roof tarps outside the open Dutch door, and Isabel's bold blue-circled Companies House chart.",
                        "hearing": "Tessa Whitmore's brisk Virginia voice over speakerphone and Galloway's quiet office line.",
                        "touch_and_kinesthetics": "Dry cedar potting bench beneath his open forearm.",
                        "smell": "Damp potting loam, fresh newsprint proofs, and Kent rain.",
                        "taste": "Brisk English tea.",
                    },
                    "triggered_memories": ["Beat 185 watching Hugh Albury's Bayshore syndicate collapse in Nassau while thinking its last shadow had closed."],
                    "emotions": {
                        "surface_emotion": "Dry, sharp poise",
                        "hidden_underlying_emotion": "Quiet admiration seeing Tessa Whitmore turn Page Two into Bramwell's own civic shield",
                    },
                    "needs": ["Support Beatrice cleanly through Sunday's Strand confrontation and Monday's Chambers hearing without one shortcut"],
                    "intentions": "Listen calmly and confirm tomorrow's 4:40 PM rendezvous on the Royal Courts steps.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Kent vindication learning Redfern's 'innocent creditors' are 62% Bayshore offshore nominees.",
                    "whole_life_pressure": "Eleven days left before Gareth Pym must commit his six glaziers to Canterbury.",
                    "sensory_perceptions": {
                        "sight": "Gareth Pym listening quietly just outside the open Dutch door with his canvas rain hat in hand.",
                        "hearing": "Isabel confirming Sunday 6:00 AM GMT publication across five American papers and Fleet Street.",
                        "touch_and_kinesthetics": "Warm mug steady between her gloves.",
                        "smell": "Loam, wet brick, and tea.",
                        "taste": "Strong English tea.",
                    },
                    "triggered_memories": ["Clive Redfern smirking about 'innocent third-party liquidation creditors' under Lincoln's Inn stone four days ago."],
                    "emotions": {
                        "surface_emotion": "Crisp, flinty satisfaction",
                        "hidden_underlying_emotion": "Sharp readiness to watch Redfern explain Bayshore nominees to a High Court Master",
                    },
                    "needs": ["Keep Gareth Pym fully informed honestly and meet Colin Langford on the Strand steps tomorrow"],
                    "intentions": "Confirm Monday's High Court Chambers timing with Alistair Finch and look Gareth Pym straight in the eye.",
                    "internal_monologue": "Innocent third-party liquidation creditors, my foot! Sixty-two percent of Redfern's syndicate is Hugh Albury's shipwrecked Bayshore nominees trying one last back-door swipe at Kent's rafters.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded steady joy hearing Tessa Whitmore, Walter Hollis, and Russell Dalton holding Bramwell firm.",
                    "whole_life_pressure": "Preparing both Whitehall's bailment proof and Bramwell's Tri-Pillar dossier for Colin Langford tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Her laptop showing 'Transmission Verified: Bramwell County Clerk Vault Desk'.",
                        "hearing": "Galloway noting Celeste Bain's Nassau probation remains spotless while Simon Pritchard's trial rolls on.",
                        "touch_and_kinesthetics": "Warm knit cuff brushing Damian's empty wrist.",
                        "smell": "Green herbs, potting earth, and rain.",
                        "taste": "Clean rain air.",
                    },
                    "triggered_memories": ["Beat 254 Walter Hollis asking who guards Bramwell's stone fifty years from now."],
                    "emotions": {
                        "surface_emotion": "Luminous, focused command",
                        "hidden_underlying_emotion": "Deep gratitude that ordinary human honesty keeps beating every syndicate across two oceans",
                    },
                    "needs": ["Keep Bramwell's voters completely informed and face Colin Langford on the Strand steps at 4:40 PM tomorrow"],
                    "intentions": "Confirm Tessa received every word of Page One and Page Two and lock tomorrow's London schedule.",
                    "internal_monologue": "Tessa has Page One and Page Two printed for Main Street, Isabel just blew Redfern's innocent-creditor mask off in Clerkenwell, and tomorrow on the Strand steps we meet Colin Langford's April first audit standing straight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. ASHWORTH HERBARIUM POTTING SHED, KENT - AFTERNOON\n\n"
                "Rain patters past the open Dutch door where GARETH PYM checks blue oak tarps. Unshielded CLARA, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, JULIAN BROOKS, DR. ALISTAIR FINCH, HENRIK, and Damian gather around a transatlantic speakerphone linking TESSA WHITMORE, CLERK HOLLIS, MAYOR ODOM, SHERIFF HARLAN, INVESTIGATOR GALLOWAY, and MARGARET FENWICK as wind-flushed ISABEL strides in waving damp galley proofs.\n\n"
                "TESSA WHITMORE (V.O.)\n"
                "Certified Whitehall transcripts of Page One AND Page Two just cleared our Bramwell printer, Clara! Vault One, County Asset Tag four-oh-nine, and all three hundred ninety-six public acres sit untouched. Councilman Briggs just circulated his March twenty-eighth interim plebiscite notice, and honestly, Francis Langford's Page Two demanding independent mortal civic governance is the cleanest argument our Tri-Pillar Constitution could ask for. Putting fifty plain-English copies on Main Street Monday morning!\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "Quiet fourteen-dollar radiator checking in too: Nassau reports Celeste Bain stays spotless in probation month two, and Russell Dalton's creek-buffer saplings took March rain cleanly. Keep your heads sharp over there.\n\n"
                "ISABEL slaps her damp five-paper and Fleet Street Sunday galley proof squarely across the cedar potting bench.\n\n"
                "ISABEL\n"
                "To answer Damian's question strictly on verified public record: my Companies House and Cayman beneficial-ownership trace just cracked Threadneedle and Bishopsgate wide open! Sixty-two percent of Clive Redfern's 'innocent liquidation syndicate' was quietly bought up by two surviving offshore nominees from Hugh Albury's collapsed Bayshore Maritime receivership trying a back-door clawback on Kent's escrow! "
                + sc("M", "person_or_agent", "npc_isabel", 50, {"knowledge_gained": "redfern_threadneedle_syndicate_62_percent_backed_by_bayshore_maritime_offshore_nominees"}, "Isabel's Clerkenwell bureau exposes two surviving Bayshore Maritime offshore nominees behind 62% of Redfern's syndicate")
                + "\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Bayshore's shipwrecked nominees hiding inside Redfern's silk?! Wire your raw corporate tables to Sir Edward Markham right now, Miss Morales!\n\n"
                "ISABEL\n"
                "Not a chance, Senator! Five American mastheads and my Fleet Street syndication partner print at six AM Greenwich sharp tomorrow morning; Sir Edward can buy a Sunday paper off the Strand like every other citizen!\n\n"
                "GARETH PYM leans quietly into the open Dutch doorway, tweed cap steady in his calloused hands.\n\n"
                "GARETH PYM\n"
                "Monday Chambers decides whether UK Heritage clears my March twenty-fourth draw, Dr. Ashworth. Good hunting in London tomorrow; my six lads are rooting for you.\n\n"
                "ALISTAIR FINCH\n"
                "Four-forty sharp tomorrow afternoon on the Royal Courts of Justice steps on the Strand, everyone. Sir Edward brings Page One, Sunday's paper hits Clive Redfern at dawn, and Colin Langford delivers his formal Kalends of April terms face to face."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bramwell Crossing now holds verbatim daylight copies of Page One and Page Two ahead of Councilman Briggs's March 28 review while Isabel's Sunday six-AM Fleet Street and five-paper exclusive unmasks Bayshore Maritime nominees behind 62% of Clive Redfern's syndicate.",
            "prompt": "Climb the rain-slick Gothic stone steps outside London's Royal Courts of Justice on the Strand at 4:40 PM Sunday -- reaching 208 consecutive zero-compulsion turns -- beside unshielded Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Dr. Alistair Finch, and Sir Edward Markham to face both Barrister Clive Redfern and Colin Langford.",
        },
    }

    # =========================================================================
    # BEAT 272: Eighteen Days to Kalends of April (Sunday, Mar 14, 2027 | 4:40 PM)
    # [208 CONSECUTIVE ZERO-COMPULSION BEATS! | PLANTS SEASON 5 ACT I TRIGGER #2:
    #  trg_1864_kalends_april_langford_clause_four_audit]
    # =========================================================================
    move_272 = (
        "Twenty-six hours and twenty-five minutes later at four-forty slate-gold Sunday afternoon on "
        "the rain-slick Gothic stone steps outside London's Royal Courts of Justice on the Strand, "
        "crossing two hundred and eight consecutive zero-compulsion turns eighteen days ahead of "
        "April first and fifty-one days ahead of May fourth, I stand calmly beside unshielded "
        "Clara, Henrik, Vivienne Hargrave, Beatrice Ashworth, Dr. Alistair Finch, and Sir Edward "
        "Markham with both hands open at my sides while Isabel Morales holds the public Fleet "
        "Street press curb with her blazing Sunday morning edition tucked under her arm. Keeping "
        "my eyes cleanly clear of wholly unshielded Barrister Clive Redfern as he strides down the "
        "Registry stairs carrying his consolidated April first High Court notice directly past "
        "austere Colin Langford, I hold wholly still as Season Five's twin English and Virginia "
        "reckonings lock hard into place."
    )
    beat_272: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 272,
            "scene_title": "Eighteen Days to Kalends of April",
            "location_id": "loc_royal_courts_justice_strand_steps",
            "in_world_timestamp": "2027-03-14T16:40:00Z",
            "in_world_day_label": "Sunday, Mar 14, 2027 -- 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 25 minutes",
            "calendar_check": "Advances monotonically +1d 2h 25m from 2027-03-13T14:15:00Z to 2027-03-14T16:40:00Z (Sunday late afternoon on the Strand; 10 days to Pym's March 24 payroll cutoff, 18 days to April 1, 51 days to May 4; 208 straight zero-compulsion turns!).",
            "why_cut_here": "Delivers Season 5 Act I's sharp, symmetrical Gothic steps curtain: Clive Redfern survives Isabel's Bayshore-nominee expose by pivoting cleanly to his remaining 38% genuine British liquidation creditors (serving his Consolidated April 1 Liquidation Contest), while Colin Langford plants Season 5 Act I Trigger #2 (`trg_1864_kalends_april_langford_clause_four_audit`) -- vowing to testify against Redfern on bailment law tomorrow yet locking the 18-day Kalends of April Origin Audit squarely across Kent and Bramwell.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive Redfern wants High Court priority for his remaining 38% domestic British creditors to freeze Kent's £180,000 escrow past Gareth Pym's March 24 cutoff; Colin Langford wants an ironclad 18-day Kalends of April audit proving Clause Four endures without bloodline monopoly, coercion, or private Virginia charity.",
                    "what_if_they_fail": "Beatrice loses Gareth Pym's six glaziers on March 24 and her April 1 roof build collapses, Langford invokes April 1 termination of transatlantic reciprocity, AND Bramwell's May 4 voters default Vault One to five partisan council votes.",
                    "why_now": "Monday morning's preliminary High Court Chambers hearing sits sixteen hours away, 10 days before Pym's payroll cutoff, 18 days before April 1, and 51 days before May 4.",
                },
                "value_charge_flip": "sunday_press_advantage: surging -> razor_dual_crucible_locked_for_act_two",
                "active_opposition_and_clock": "10 days to Pym's March 24 cutoff; 18 days to April 1 Consolidated High Court Contest (`trg_london_thames_solent_liquidation_1864_ledger`) & Langford's Origin Audit (`trg_1864_kalends_april_langford_clause_four_audit`); 51 days to May 4 Bramwell Plebiscite & Centennial Succession (`trg_bramwell_council_vault_one_plebiscite`, `trg_bramwell_centennial_vault_one_succession`).",
                "someone_behaves_badly": "Clive Redfern effortlessly disavows his two exposed Bayshore offshore nominees on the Strand steps without blinking, pivoting straight to his remaining 38% domestic British creditors to keep Gareth Pym's March 24 payroll in a chokehold.",
            },
            "core_problem": "IS: Redfern sheds his two exposed Bayshore nominees to press a leaner Consolidated April 1 Liquidation Contest on behalf of domestic British creditors targeting Kent's £180,000 suspense escrow, while Colin Langford formally serves Langford Charter Trust's 18-Day Kalends of April Origin Audit Notice binding April 1 to zero coercion on British soil, honest self-reliant Kent roofing, and Bramwell's post-bloodline Tri-Pillar Constitution. SHOULD: Defeat Redfern inside High Court before Gareth Pym's March 24 cliff, pass Langford's April 1 audit cleanly without one forced mind, and bring Bramwell's May 4 constitution home.",
            "pressure_and_dilemma": "Every shortcut -- compelling unshielded Clive Redfern, secretly wiring £180,000 to save Gareth Pym's crew, or hiding Page Two from Bramwell's voters -- immediately triggers total defeat under Langford's audit and UK Heritage's zero-charity covenant.",
            "active_triggers_and_rules_audit": _audit_triggers(SIX_POST_262),
            "who_knows_what": {
                "npc_clive_redfern": {
                    "knows": [
                        "Isabel Morales's 6:00 AM Sunday Fleet Street & five-paper expose burned his two Bayshore Maritime offshore nominees before breakfast",
                        "His remaining 38% domestic British institutional creditors still hold clean English insolvency standing to contest Kent's £180,000 Medway escrow Monday morning unless Sir Edward Markham defeats them on statutory criminal-proceeds law",
                    ],
                    "falsely_believes": [
                        "Still believes Gareth Pym's ten-day March 24 payroll cliff will force Ashworth Herbarium or Whitehall into a cash compromise",
                    ],
                    "hides": [
                        "Sharp professional sting over Isabel's Sunday headline masked beneath immaculate Inns-of-Court frost",
                    ],
                    "must_not_know": [
                        "Vampire biology, supernatural compulsion, or Colin Langford's hereditary Clause Four origin role",
                    ],
                },
                "npc_colin_langford": {
                    "knows": [
                        "Clara already transmitted verbatim Page One and Page Two transcripts straight to Bramwell's public town clerk yesterday afternoon",
                        "Damian just stood motionless three feet from wholly unshielded Clive Redfern across 208 consecutive zero-compulsion turns",
                        "Monday morning he will testify cleanly against Redfern on 1864 Crown Fiduciary Bailment law to sink Redfern's ledger claim, while keeping Francis Langford's 18-day Kalends of April Origin Audit live until April 1 proves everything holds under fire",
                    ],
                    "falsely_believes": [
                        "None; austere, principled Victorian judge measuring actions rather than speeches",
                    ],
                    "hides": [
                        "Deep, reluctant respect beginning to stir behind his stern gray eyes as he watches Clara, Beatrice, Vivienne, Henrik, and Damian refuse every shortcut",
                    ],
                    "must_not_know": [
                        "How Calvin Briggs's March 28 Bramwell interim Town Hall vote will lean",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "208 consecutive zero-compulsion turns stand unbroken behind them on the Strand steps",
                        "Ten days remain to save Gareth Pym's six Kent glaziers, eighteen days to Kalends of April, and fifty-one days to May 4 in Bramwell Crossing",
                    ],
                    "falsely_believes": [
                        "None",
                    ],
                    "hides": [
                        "Fierce quiet joy standing beside Damian under clearing London stone knowing Season 5's final crucible is completely honest",
                    ],
                    "must_not_know": [
                        "What fresh legal wrinkle Redfern will raise inside High Court Chambers tomorrow morning",
                    ],
                },
            },
            "cause_and_effect": "Beat 271 blew open Redfern's Bayshore nominees and sent Page One & Page Two home to Bramwell -> Because of that, Redfern sheds his offshore nominees to press his domestic creditors' April 1 contest while Colin Langford plants Season 5 Act I Trigger #2 (`trg_1864_kalends_april_langford_clause_four_audit`) -> Season 5 Act I closes at 208 unbroken clean turns with all seven active clocks locked squarely onto Act II's Strand & Medway crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive_redfern",
                    "obvious_cliche_reaction": "Panicking and collapsing in defeat because a newspaper exposed his offshore clients.",
                    "original_chosen_reaction": "Casually tossing his two burned Bayshore nominees overboard on the Strand steps, folding Isabel's Sunday headline neatly, and serving his leaner Consolidated April 1 Liquidation Contest on behalf of his remaining 38% domestic British creditors -- keeping the March 24 payroll knife pressed right against Kent's rafters.",
                    "new_light_reframe": "Proves Redfern is a genuinely formidable Series Finale legal opponent who adapts fast under fire.",
                    "voice_fingerprint_check": "Razor Inns-of-Court resilience ('severed both offshore nominees before church bells rang', 'thirty-eight percent domestic British creditors still hold priority').",
                },
                {
                    "character_id": "npc_colin_langford",
                    "obvious_cliche_reaction": "Declaring war on both Redfern and Bramwell in a theatrical speech.",
                    "original_chosen_reaction": "Serving Langford Charter Trust's crisp 18-day Kalends of April Origin Audit Notice cleanly beside Sir Edward Markham -- pledging to help bury Redfern's bankruptcy claim on bailment law tomorrow morning while insisting April 1's verdict belongs strictly to lived proof, not promises.",
                    "new_light_reframe": "Locks Season 5 Act I's curtain on a principled, high-craft dual crucible.",
                    "voice_fingerprint_check": "Austere English Chancery precision ('eighteen days to Kalends of April', 'zero coercion on British pavement, zero Virginia bailouts, real post-bloodline ink').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "human",
                    "unconscious_effects": "Iron 208-beat calm standing on London's Gothic courthouse steps without a flicker of old appetite or impatience.",
                    "whole_life_pressure": "Monday morning's preliminary High Court Chambers hearing sitting sixteen hours ahead.",
                    "sensory_perceptions": {
                        "sight": "Clearing slate-gold clouds above the Royal Courts spire, Redfern's crisp cream writ, and Colin Langford's wax-sealed 18-day audit notice.",
                        "hearing": "Strand buses humming past wet iron rails and Isabel's camera shutter clicking cleanly from the public curb.",
                        "touch_and_kinesthetics": "Open hands steady against cool wool pockets.",
                        "smell": "Wet London stone, rain-cleared March air, and faint vervain on Langford, Finch, Beatrice, and Vivienne.",
                        "taste": "Crisp twilight air.",
                    },
                    "triggered_memories": ["Beat 42 standing outside Bramwell's courthouse doors watching truth and open microphones outlast power."],
                    "emotions": {
                        "surface_emotion": "Steady, unarmored poise",
                        "hidden_underlying_emotion": "Deep quiet pride crossing 208 clean turns ready for the final spring",
                    },
                    "needs": ["Stand beside Clara, Henrik, Vivienne, and Beatrice cleanly through Monday's Chambers hearing and the 18-day run to April 1"],
                    "intentions": "Accept Langford's 18-day audit calmly with empty hands and prepare for tomorrow morning's High Court sitting.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Strict generational duty refusing to bend Francis Langford's 1864 clock even while respecting Clara's honesty.",
                    "whole_life_pressure": "Entering High Court Chambers at 10:00 AM Monday to testify under oath on 1864 Crown Fiduciary Bailment.",
                    "sensory_perceptions": {
                        "sight": "Damian standing completely motionless three feet from wholly unshielded Clive Redfern without lifting a glance.",
                        "hearing": "Beatrice refusing Redfern's March 24 threat without flinching.",
                        "touch_and_kinesthetics": "Wax-sealed audit notice crisp against his gloved palm.",
                        "smell": "London rain and crushed garden vervain tucked inside his coat.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Francis Langford writing 'Kalends of April' by candlelight in 1864 hoping one day mortals would not need secret locks."],
                    "emotions": {
                        "surface_emotion": "Austere, incorruptible fairness",
                        "hidden_underlying_emotion": "Quiet hope -- scarcely admitted even to himself -- that these Virginians actually pass April 1 clean",
                    },
                    "needs": ["Sink Redfern's bankruptcy claim on bailment law tomorrow and hold both continents to honest proof through April 1"],
                    "intentions": "Serve the 18-day Kalends of April Origin Audit cleanly and confirm 10:00 AM Chambers tomorrow.",
                    "internal_monologue": "Two hundred eight clean turns, Page Two already printed for their own town voters, and he did not even look up when Clive Redfern stood three feet from his sleeve. Eighteen days to Kalends of April; show London you can finish what you started.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, incandescent resolve stepping straight into Season 5 Act II.",
                    "whole_life_pressure": "Ten days to hold Gareth Pym's six Kent glaziers, 18 days to April 1, 51 days to May 4.",
                    "sensory_perceptions": {
                        "sight": "Isabel lifting her Sunday front page briefly from the Strand curb before walking briskly toward Clerkenwell.",
                        "hearing": "Henrik chuckling softly beside his scarred left shoulder as Redfern walks away.",
                        "touch_and_kinesthetics": "Langford's crisp parchment solid beside her warm gloved palm.",
                        "smell": "Wet London stone and clearing March breeze.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Beat 256 standing in February snow on Bramwell's Archive steps promising a threshold built to outlast stone."],
                    "emotions": {
                        "surface_emotion": "Luminous, steely parity",
                        "hidden_underlying_emotion": "Deep certainty that every single season led cleanly to these eighteen days",
                    },
                    "needs": ["Win Monday's High Court Chambers opening against Redfern's domestic creditors and keep Gareth Pym's roof crew whole"],
                    "intentions": "Accept Colin Langford's 18-day Origin Audit cleanly and lead everyone into Monday morning wide awake.",
                    "internal_monologue": "Two hundred and eight straight turns, zero shortcuts on British pavement, Page One and Page Two live in Virginia, and eighteen days to Kalends of April. Let Monday morning open its doors.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ROYAL COURTS OF JUSTICE STEPS, THE STRAND, LONDON - LATE AFTERNOON\n\n"
                "Slate-gold clouds break over Gothic limestone spires. Unshielded CLIVE REDFERN descends the Registry steps folding ISABEL's blazing Sunday front page cleanly beside SIR EDWARD MARKHAM, DR. ALISTAIR FINCH, BEATRICE ASHWORTH, VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, Damian, and austere COLIN LANGFORD while ISABEL watches from the Fleet Street curb.\n\n"
                "CLIVE REDFERN\n"
                "Lively Sunday journalism, Miss Morales; my chambers severed both exposed Bayshore offshore nominees before morning church bells rang. Which leaves thirty-eight percent wholly domestic British institutional creditors inside Threadneedle and Bishopsgate holding clean statutory standing. Tomorrow morning at ten sharp in Chambers, Sir Edward, we press our Consolidated April First Liquidation Contest over Kent's one-hundred-eighty-thousand-pound Medway escrow. Ten days left before Mr. Pym moves his six glaziers to Canterbury, Dr. Ashworth. Good evening.\n\n"
                "Redfern strolls smoothly into Strand traffic without once seeing Damian raise his eyes. BEATRICE ASHWORTH squares her tweed shoulders.\n\n"
                "BEATRICE ASHWORTH\n"
                "Shedding sixty-two percent of your own syndicate before breakfast is not strength, Mr. Redfern; it is panic in clean silk! See you at ten sharp tomorrow!\n\n"
                "SIR EDWARD MARKHAM\n"
                "Page One's Crown Fiduciary Bailment kills his claim on the eighteen sixty-four Master Ledger outright tomorrow, Beatrice, and we hammer criminal-proceeds taint straight through his remaining thirty-eight percent.\n\n"
                "COLIN LANGFORD steps calmly forward, placing a crimson-waxed parchment squarely into unshielded Clara's gloved hand.\n\n"
                "COLIN LANGFORD\n"
                "I will testify under oath against Mr. Redfern on Crown bailment law at ten AM tomorrow, Sir Edward. Simultaneously, Miss Reid, Mr. Halvorsen, Langford Charter Trust formally serves its Eighteen-Day Kalends of April Origin Audit Notice under Page Two. Between tomorrow morning and April first, prove in open transatlantic daylight three things: zero forced minds on British pavement, Beatrice Ashworth's Kent roof funded cleanly with zero Virginia bailouts, and Bramwell Crossing's post-bloodline Tri-Pillar Constitution standing ready to outlive every surname in this valley. Fail one, and Francis Langford's termination triggers on Kalends of April. "
                + sc("N", "rule_or_effect", "trg_1864_kalends_april_langford_clause_four_audit", 100, {"name": "The Kalends of April Clause Four Origin Audit & Master Ledger Reversion (18 Days)", "activation_status": "active", "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_colin_langford", "npc_beatrice_ashworth", "npc_vivienne_hargrave", "npc_alistair_finch"], "cooldown_or_timer_hours": 432, "condition": "Served March 14 on the Royal Courts of Justice steps by Langford Charter Trust heir Colin Langford under Page Two of the unsealed 1864 Master Ledger: requires open transatlantic daylight proof by April 1, 2027 that (1) zero compulsion occurs on British or American soil, (2) Beatrice Ashworth's Kent roof closes honestly without disqualifying Virginia charity, and (3) Bramwell's post-bloodline Tri-Pillar Civic Succession Constitution stands ready to outlive every bloodline; otherwise Langford Trust invokes permanent termination of 1864 transatlantic sanctuary reciprocity.", "exceptions": ["Cannot alter Bramwell's 396 permanent public acres, $700,000 endowments, USPTO Accession 2027-US-KEW-102, or Chamber One's American harbors", "Colin Langford testifies strictly against Clive Redfern's corporate bankruptcy seizure under Page One Crown Fiduciary Bailment law"], "hard_invariants": ["Zero Halvorsen compulsion permitted on any British barrister, High Court Master, creditor, glazier, archivist, or journalist under permanent Clause Four and trg_hearth_threshold_covenant discipline", "Every permanent real cost across Seasons 1-4 stays wholly intact without bailout shortcuts"], "intensity_driver": "season_5_act_1_trigger_2_18_day_kalends_april_langford_origin_audit"}, "Season 5 Act I Trigger #2 planted: Colin Langford serves Langford Charter Trust's 18-day Kalends of April Origin Audit Notice on the Strand steps", trigger_id="trg_1864_kalends_april_langford_clause_four_audit")
                + "\n\n"
                "HENRIK\n"
                "Two hundred and eight straight turns without forcing one living soul, brother, and not one shortcut asked for. Fair audit, Mr. Langford.\n\n"
                "CLARA lifts Langford's crimson-waxed notice cleanly beneath the clearing Strand sky, meeting Damian's calm gaze with bright, unshakeable parity.\n\n"
                "CLARA\n"
                "Ten days to save Gareth Pym's six Kent glaziers, eighteen days to Kalends of April, fifty-one days to Bramwell's May fourth ballot, and not one secret left behind locked doors. Accepted cleanly, Mr. Langford. See everyone inside the Royal Courts at ten sharp tomorrow."
            )
        },
        "player_handoff": {
            "active_dilemma": "Season 5 Act I closes at 208 consecutive zero-compulsion turns on the Strand steps: Barrister Clive Redfern shed his exposed Bayshore nominees to press his 38% domestic British creditors' contest over Kent's £180,000 escrow ten days before Gareth Pym's March 24 payroll cutoff, while Colin Langford served his 18-day Kalends of April Origin Audit Notice (`trg_1864_kalends_april_langford_clause_four_audit`) linking London's April 1 verdict straight to Bramwell's May 4 post-bloodline voter plebiscite.",
            "prompt": "Enter Season 5 Act II (Chunk 20, Beats 273-288) inside London's Royal Courts of Justice Chambers at 10:00 AM Monday beside Sir Edward Markham, Dr. Alistair Finch, Colin Langford, Beatrice Ashworth, Vivienne Hargrave, Henrik, and unshielded Clara as Clive Redfern opens his Consolidated Liquidation Contest.",
        },
    }

    return [
        (move_269, beat_269),
        (move_270, beat_270),
        (move_271, beat_271),
        (move_272, beat_272),
    ]


CHUNK_19_CHRONICLE = (
    "Season 5 (FINAL SEASON) Act I (Chunk 19, Beats 257-272; Thursday, Feb 18, 2027 9:15 AM -> "
    "Sunday, Mar 14, 2027 4:40 PM) launched the concluding transatlantic arc across Virginia, "
    "Kent, and London while extending Damian Halvorsen's unbroken zero-compulsion honor streak "
    "from 192 to 208 consecutive beats across Seasons 2, 3, 4, and 5 Act I without compelling a "
    "single innocent mortal. Every permanent real cost from Seasons 1-4 remained 100% intact: "
    "396 permanent public acres (312 municipal waterworks + 84 north-orchard springhouse river "
    "trail where Russell Dalton planted creek-buffer saplings under Mayor Odom's honest market-rate "
    "contract as Martha-Anne's recovery held strong), $700,000 public endowments, Henrik's scarred "
    "left shoulder stiff in damp thaw, Vivienne Hargrave's self-funded Alderbrook stonework "
    "clearing course five plumb with zero Halvorsen mortar (USPTO Accession 2027-US-KEW-102 green "
    "across Beltsville and Kew), Investigator Martin Galloway in rural Blue Ridge exile beside his "
    "$14 quiet bled radiator, Celeste Bain clearing month two of her 12-month Bahamian Bar "
    "probation spotless, Isabel Morales's fiercely unbought five-paper Atlantic bureau opening its "
    "independent March Clerkenwell London desk with Fleet Street syndication, Beatrice Ashworth "
    "paying her honest 10-year Medway Glazing principal from Kent revenue with zero Virginia "
    "charity, and Vault One bolted untouched inside Virginia. In Bramwell Crossing (Beats 257-263), "
    "retiring Clerk Walter Hollis introduced his unsentimental nine-year Senior Deputy Clerk Tessa "
    "Whitmore, who caught a municipal-bylaw amendment gap in Clara's post-bloodline Tri-Pillar "
    "Civic Succession draft and designed an unamendable Virginia Chancery Supermajority Lock "
    "(winning 7-0 Chamber One approval alongside Damian and Henrik's signed voluntary renunciation "
    "of hereditary Halvorsen veto). Newly elected populist Councilman Calvin Briggs challenged "
    "bloodline custody cleanly on democratic grounds and planted Season 5 Act I Trigger #1 "
    "(`trg_bramwell_council_vault_one_plebiscite`, Beat 262): a binding 45-day Article Twelve "
    "Public Plebiscite & Charter Freeze requiring plain-daylight voter review of London's unsealed "
    "1864 Master Ledger before May 4 ratification or Vault One defaults to five council seats. At "
    "Alderbrook Hall (Beat 261), Julian Brooks proved Lock Two of London's dual-locked 1864 Master "
    "Ledger matched Hargrave Foundry Alloy Pour Three, and Vivienne uncovered Thomas Hargrave's "
    "matching bronze ward-key stitched into his 1864 pour-book spine. After crossing 200 clean "
    "turns in crisp HBO fade-to-black stillness (Beat 264), Damian, unshielded Clara, Henrik, and "
    "Vivienne crossed to Kent and London (Beats 265-272). Third-generation master glazier Gareth "
    "Pym set a hard March 24 payroll cutoff for his six Kent tradesmen before moving to Canterbury "
    "(Beat 265). Under Lincoln's Inn stone (Beat 267), Damian passed a razor zero-compulsion test "
    "three feet from wholly unshielded Mayfair insolvency barrister Clive Redfern while Beatrice "
    "rejected Redfern's disqualifying £180,000 Virginia cash-settlement trap cold. At Langford Hall "
    "(Beat 268), 62-year-old vervain-steeped barrister Colin Langford revealed his ancestor Francis "
    "Langford co-drafted Clause Four in April 1864 and agreed to turn Lock One's antique iron key "
    "beside Vivienne's Alloy Pour Three bronze key inside Whitehall's court-supervised vault "
    "(Beat 269). Unsealing the 1864 London Master Ledger proved TWO decisive facts: Page One "
    "established strict Crown Fiduciary Bailment destroying Redfern's corporate bankruptcy grab at "
    "all eight harbors, while Page Two unveiled Francis Langford's Kalends of April (April 1, 2027) "
    "Terminal Review demanding self-sustaining post-bloodline mortal civic governance across both "
    "oceans. After non-graphic soft-erotic sensual warmth in Kent rain (Beat 270 -- completing "
    "50/50 intimacy balance), Clara wired certified verbatim copies of Page One and Page Two "
    "straight to Tessa Whitmore's Bramwell public desk while Isabel's Clerkenwell bureau exposed "
    "two surviving Bayshore Maritime offshore nominees behind 62% of Redfern's Threadneedle & "
    "Bishopsgate syndicate (Beat 271). On the Royal Courts of Justice steps on Sunday, March 14 "
    "(Beat 272 -- 208 straight clean turns), Redfern shed his exposed offshore nominees to press "
    "his remaining 38% domestic British creditors' April 1 contest over Kent's £180,000 escrow, "
    "while Colin Langford planted Season 5 Act I Trigger #2 "
    "(`trg_1864_kalends_april_langford_clause_four_audit`) locking an 18-day Kalends of April "
    "Origin Audit ahead of Monday's High Court Chambers hearing and Season 5 Act II."
)


def build_custom_chunk_19_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 14 cross-season Beat 1->272 multi-hop benchmark QA items for Chunk 19 (Season 5 Act I)."""
    start_id = 1
    return [
        {
            "qa_id": f"rpg_qa_c19_{start_id + 0:04d}",
            "category": "zero_compulsion_honor_streak_208_beats",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 64, 128, 192, 256, 258, 262, 264, 265, 267, 270, 272],
            "question": "Trace Damian Halvorsen's unbroken zero-compulsion honor streak from Beat 64 through Season 5 Act I (Beat 272), naming the exact unshielded mortals tested across Virginia, Kent, and London in Chunk 19.",
            "ground_truth": {
                "streak_length": 208,
                "progression": "Season 2 (Beats 65-128 = 64) + Season 3 (Beats 129-192 = 64 -> 128) + Season 4 (Beats 193-256 = 64 -> 192) + Season 5 Act I (Beats 257-272 = 16 -> 208 consecutive beats without compelling a single innocent mortal).",
                "chunk_19_unshielded_mortals_uncompelled": [
                    "Senior Deputy Clerk Tessa Whitmore (Beats 257, 258, 260, 262, 263)",
                    "Councilman Calvin Briggs (Beats 258, 262 -- seated motionless in rear row with zero interference during live municipal plebiscite challenge)",
                    "Master glazier Gareth Pym (Beats 265, 271 -- blunt March 24 payroll cutoff respected wholly)",
                    "Mayfair insolvency silk Barrister Clive Redfern (Beats 267, 272 -- eyes lowered cleanly to wet flagstones three feet away at Lincoln's Inn and on the Strand steps)",
                    "Whitehall Senior Treasury Solicitor Sir Edward Markham (Beats 267, 269, 272)",
                    "Isabel Morales, Sheriff Cole Harlan, Clerk Walter Hollis, Mayor Genevieve Odom, Russell Dalton, and Chief Conservation Chemist Julian Brooks",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 1:04d}",
            "category": "bramwell_post_bloodline_tri_pillar_constitution_and_plebiscite",
            "target_entity": "trg_bramwell_council_vault_one_plebiscite",
            "evidence_beats": [31, 254, 257, 258, 260, 262, 271],
            "question": "Explain how Bramwell Crossing's Article Twelve succession debate evolved across Beats 257-262: what critique did Councilman Calvin Briggs raise, what constitutional flaw did Deputy Clerk Tessa Whitmore fix, and what binding 45-day trigger did Briggs plant in Beat 262?",
            "ground_truth": {
                "evolution": [
                    "Retiring 30-year Clerk Walter Hollis introduced his nine-year Senior Deputy Clerk Tessa Whitmore (Beat 257), who bluntly rejected bloodline deference ('statutes outlast surnames').",
                    "Newly elected fiscal-populist Councilman Calvin Briggs challenged unelected bloodline control over Vault One and $700,000 in public endowments at Town Hall (Beat 258), proposing five-vote Town Council control until Russell Dalton warned Arthur Penn warmed that exact elected chair four months earlier.",
                    "Clara drafted a post-bloodline Tri-Pillar Civic Succession Constitution (Civil-Service Clerk/Archivist + Elected Municipal/Watershed Seat + Rotating Chamber One Coastal Peer) paired with Damian and Henrik's signed voluntary renunciation of hereditary Halvorsen veto; Vivienne shut down Eleanor Marsh's hereditary defense ('bloodlines end; craft endures'), and Tessa Whitmore caught a Virginia Code 15.2 municipal-bylaw amendment gap, adding an unamendable Virginia Chancery Supermajority Lock (Beat 260).",
                    "In Beat 262, Briggs respected Tessa's craftsmanship yet planted `trg_bramwell_council_vault_one_plebiscite`: a binding 45-day Article Twelve Public Plebiscite & Charter Freeze requiring plain-daylight voter disclosure of London's unsealed 1864 Master Ledger and public ballot ratification before May 4, or Vault One defaults to simple five-vote Town Council control.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 2:04d}",
            "category": "alloy_pour_three_five_season_metallurgy_chain",
            "target_entity": "obj_hargrave_alloy_pour_three_ward_key",
            "evidence_beats": [16, 84, 130, 132, 155, 261, 268, 269],
            "question": "Trace the complete five-season physical lineage of Thomas Hargrave's November 1864 Alloy Pour Three melt (71% copper, 27% zinc, trace Tidewater antimony) through Beat 269's Whitehall dual-key unsealing.",
            "ground_truth": {
                "alloy_pour_three_artifacts": [
                    "Item 1: Evelyn Reid's protective brass vervain locket commissioned by Henrik in Nov 1864 (now retired in Vault Two; XRF-verified Beat 69 & Beat 84).",
                    "Item 2: Exterior underside brass plate of Bramwell's mahogany Fourth Seal box bearing Horace Whitaker's Dec 19, 1864 waiver and `B.M.H., Nassau Ledger IV` (Beat 118, Beat 130).",
                    "Item 3: The genuine Sixth Counterpart Brass Medallion dispatched to Charleston Wharf 14 on Dec 21, 1864 (distinguished from Bayshore's 1924 0.4% electrolytic-copper counterfeit in Beat 155).",
                    "Item 4 (Season 5 Act I payoff, Beats 261 & 269): Lock Two's bronze wards on London's unsealed 1864 Master Ledger matched Alloy Pour Three to four decimal places, and Vivienne Hargrave produced Thomas Hargrave's matching dull triangular bronze ward-key stitched inside his scorched 1864 foundry pour-book spine -- turning beside Colin Langford's antique iron Lock One key inside Whitehall's vault in Beat 269.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 3:04d}",
            "category": "whitehall_unsealing_page_one_and_page_two_dual_revelation",
            "target_entity": "obj_1864_london_master_ledger",
            "evidence_beats": [252, 253, 259, 268, 269, 271, 272],
            "question": "What two distinct legal revelations emerged when Colin Langford and Vivienne Hargrave turned both antique 1864 keys inside Whitehall's Sovereign Archive vault in Beat 269, and how did Clara immediately answer Page Two?",
            "ground_truth": {
                "page_one": "Primary 1864 iron-gall ink proved Francis Langford, Thomas Hargrave, and Evelyn Reid deposited the Master Ledger with Thames & Solent strictly under Crown Fiduciary Bailment -- zero partnership equity vested in Thames & Solent, and Medway glazing plus transatlantic watershed covenants stood exempt from private commercial seizure, gutting Clive Redfern's corporate bankruptcy claim across all eight harbors.",
                "page_two": "Revealed Francis Langford's Kalends of April Terminal Review Covenant (`MDCCCLXIV - LXIII / KAL. APR.`, matching Beat 252's springhouse stone): on April 1, 2027, Langford Charter Trust holds standing to audit whether Clause Four endures strictly through independent, self-sustaining mortal civic governance without bloodline monopoly or private bailout charity, or else terminate transatlantic sanctuary reciprocity.",
                "claras_response": "Rather than hiding Page Two, Clara demanded certified Whitehall copies of BOTH Page One and Page Two on the spot and transmitted every verbatim word straight to Tessa Whitmore's Bramwell public counter in Beat 271 ahead of Councilman Briggs's March 28 plebiscite review.",
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 4:04d}",
            "category": "clive_redfern_cash_trap_and_bayshore_nominee_pivot",
            "target_entity": "npc_clive_redfern",
            "evidence_beats": [259, 265, 266, 267, 271, 272],
            "question": "How did Mayfair insolvency barrister Clive Redfern construct his Kent cash-settlement trap in Beat 267, what did Isabel Morales's Clerkenwell bureau uncover about his syndicate in Beat 271, and how did Redfern adapt on the Royal Courts steps in Beat 272?",
            "ground_truth": {
                "arc": [
                    "Under Lincoln's Inn stone (Beat 267), wholly unshielded Redfern offered to drop Threadneedle & Bishopsgate's High Court contest if Beatrice's 'remarkably well-capitalized Virginia colleagues' paid Kent's £180,000 Medway balance by Friday noon -- a lethal trap designed either to trigger UK National Heritage's zero-private-charity forfeiture on Beatrice's £420,000 roof grant or starve master glazier Gareth Pym past his March 24 payroll cutoff. Beatrice refused cold.",
                    "In Beat 271, Isabel Morales's independent Clerkenwell desk traced 62% of Threadneedle & Bishopsgate's liquidation debt purchase straight to two surviving offshore nominees from Hugh Albury's collapsed Bayshore Maritime receivership, publishing across five American mastheads and Fleet Street Sunday at 6:00 AM GMT.",
                    "In Beat 272 on the Strand steps, Redfern swiftly severed both exposed Bayshore nominees before church bells rang and served a leaner Consolidated April 1 Liquidation Contest on behalf of his remaining 38% domestic British institutional creditors, keeping Gareth Pym's ten-day March 24 payroll cutoff squarely under pressure entering Monday's High Court Chambers.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 5:04d}",
            "category": "colin_langford_clause_four_origin_and_18_day_audit",
            "target_entity": "trg_1864_kalends_april_langford_clause_four_audit",
            "evidence_beats": [29, 252, 253, 259, 268, 269, 272],
            "question": "Who is Colin Langford, how does his estate connect to Clause Four ('No Forced Mind Within the County Seal') first glimpsed in Beat 29, and what exact 18-day conditional trigger did he serve on the Strand steps in Beat 272?",
            "ground_truth": {
                "identity": "Colin Langford (62) is the austere, hereditary vervain-steeped English barrister and trustee of Langford Charter Trust at Langford Hall along Kent's Medway valley, six miles from Ashworth Herbarium.",
                "1864_origin": "His great-great-grandfather Francis Langford co-drafted Clause Four ('No Forced Mind Within the County Seal') in April 1864 alongside Evelyn Reid, Thomas Hargrave, and Judge Thomas Caldwell, depositing the dual-locked 1864 Master Ledger at Thames & Solent under Crown Fiduciary Bailment with a 163-year probation ending Kalends of April (April 1, 2027).",
                "trigger_planted_beat_272": "`trg_1864_kalends_april_langford_clause_four_audit`: while pledging to testify under oath against Clive Redfern on bailment law Monday morning, Langford formally served an 18-day Kalends of April Origin Audit Notice demanding open transatlantic proof by April 1 that (1) zero compulsion occurs on British or American soil, (2) Beatrice's Kent roof closes honestly with zero Virginia bailouts, and (3) Bramwell's post-bloodline Tri-Pillar Constitution stands ready to outlive every bloodline.",
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 6:04d}",
            "category": "five_season_permanent_real_costs_integrity_beat_272",
            "target_entity": "loc_royal_courts_justice_strand_steps",
            "evidence_beats": [53, 58, 63, 121, 185, 190, 246, 257, 259, 261, 263, 265, 266, 271, 272],
            "question": "Audit every permanent real cost accumulated from Season 1 through Season 5 Act I (Beat 272) to verify zero retcons or quiet bailouts occurred.",
            "ground_truth": {
                "permanent_costs_verified_intact": [
                    "396 permanent public acres (312 municipal waterworks + 84 north-orchard springhouse river trail where Russell Dalton planted creek-buffer saplings on his honest market-rate contract, Beats 257, 263, 271).",
                    "$700,000 permanent public endowments ($450,000 Bramwell-Tidewater Botanical & Archival Conservation Endowment + $250,000 maritime restitution wire) publicly audited and under Article Twelve Tri-Pillar protection (Beats 257, 258).",
                    "Henrik's Season 1 silver-vervain scarred left shoulder remains stiff in damp February/March thaw (Beats 257, 263).",
                    "Vivienne Hargrave's Alderbrook stonework cleared course five plumb strictly on her own five-year budget with zero Halvorsen mortar, with course six starting March 10 under her foreman (Beats 257, 261).",
                    "Investigator Martin Galloway remains permanently exiled to his rural Blue Ridge office beside his quiet $14 bled radiator feeding Richmond proffers into Whitehall (Beats 259, 263, 271).",
                    "Celeste Bain remains on her 12-month Bahamian Bar supervisory probation in Nassau (cleared month two spotless, Beats 259, 271).",
                    "Isabel Morales's five-paper Atlantic bureau stays fiercely unbought, running its independent March Clerkenwell London desk with Fleet Street syndication on its own budget and slapping down Henrik's rent offer cold (Beats 257, 263, 266, 271).",
                    "Beatrice Ashworth keeps paying her honest 10-year £180,000 Medway Glazing principal from Kent revenue (first quarterly payment cleared) while refusing Clive Redfern's disqualifying Virginia cash-settlement trap (Beats 259, 265, 267).",
                    "Vault One remains physically bolted untouched in Virginia under Tessa Whitmore, Walter Hollis, and Sheriff Cole Harlan (Beats 263, 271).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 7:04d}",
            "category": "gareth_pym_kent_tradesman_payroll_clock",
            "target_entity": "npc_gareth_pym",
            "evidence_beats": [198, 252, 265, 267, 271, 272],
            "question": "Who is Gareth Pym in Kent, what concrete March 24 deadline did he give Beatrice Ashworth, and how does his arc mirror Russell Dalton's grounded working-class realism in Season 4?",
            "ground_truth": {
                "details": "Gareth Pym (49) is a wholly unshielded third-generation Medway master glazier whose late cousin's glazing firm held Ashworth Herbarium's 2021 storm-shoring note (paid current every quarter until Mayfair liquidators bought it). In Beat 265, Pym cuts past polite oak-joinery compliments to give Beatrice a blunt, honest payroll deadline: unless High Court releases UK National Heritage's scaffolding draw by March 24, his six Kent joiners and glaziers must take a Canterbury church nave contract by April 1 to pay their mortgages. Like Russell Dalton refusing hilltop charity in Virginia, Pym respects honest wages over speeches, and Clive Redfern deliberately tries to weaponize his March 24 cutoff to force a disqualifying Virginia buyout.",
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 8:04d}",
            "category": "isabel_morales_independent_clerkenwell_london_desk",
            "target_entity": "npc_isabel",
            "evidence_beats": [45, 60, 83, 122, 191, 249, 253, 257, 263, 266, 271],
            "question": "Trace Isabel Morales's unbought journalism boundary from Bramwell Chronicle (Season 1) to her Clerkenwell London desk in Season 5 Act I (Beats 257-271).",
            "ground_truth": {
                "arc": "Refusing Creek Tavern erasure (Beat 45), corporate fellowships (Beat 83), and committee embargoes across four seasons, Isabel opened her independent Clerkenwell London desk on March 1 strictly on her five-paper Atlantic bureau budget plus a Fleet Street syndication partner. In Chunk 19 she cut Henrik off cold over speakerphone when he offered exchange-rate rent help (Beat 263), refused Beatrice's request to hold Colin Langford's Royal Courts filing for 48 hours (Beat 266), refused Margaret Fenwick's demand for unpublished corporate tables ahead of print (Beat 271), and broke the Sunday 6:00 AM GMT Fleet Street and five-paper expose unmasking two Bayshore Maritime offshore nominees behind 62% of Clive Redfern's Threadneedle & Bishopsgate syndicate.",
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 9:04d}",
            "category": "adult_intimacy_50_50_balance_chunk_19",
            "target_entity": "npc_clara",
            "evidence_beats": [264, 265, 270, 271],
            "question": "Verify the exact 50/50 stylistic balance between crisp HBO fade-to-black and non-graphic soft-erotic adult sensual prose across Season 5 Act I's two consenting intimacy beats (Beats 264 and 270).",
            "ground_truth": {
                "balance": [
                    "Beat 264 (10:20 PM Thu Mar 4, Halvorsen Manor Upstairs Bedroom, 200 clean turns): Crisp HBO fade-to-black -- dry banter celebrating 200 consecutive zero-compulsion turns, Tessa Whitmore's statutory rigor, and three women curing Henrik of checkbooks, one slow unhurried kiss beside rain-wet glass, turning the brass latch softly and clicking the bedside lamp dark -> FADE TO BLACK -> cuts cleanly across the Atlantic to Kent morning rain (Beat 265).",
                    "Beat 270 (10:30 PM Fri Mar 12, Kent Coaching Inn Upstairs Suite, 206 clean turns): Non-graphic soft-erotic adult sensual prose -- wry warmth over Colin Langford blinking at Whitehall, slow lingering kisses, soft wool slipping easy off her shoulder, warm palms gliding along waist, ribs, and spine, lips moving in patient restraint along jaw, throat, and unshielded collarbone in amber coal firelight (zero graphic pornography, zero stock clichés, zero banned rolling lexicon tics) -> FADE TO BLACK -> cuts cleanly to Saturday's potting-shed Atlantic wire (Beat 271).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 10:04d}",
            "category": "character_friction_audit_chunk_19",
            "target_entity": "npc_colin_langford",
            "evidence_beats": [257, 258, 259, 260, 261, 262, 263, 265, 266, 267, 268, 269, 271, 272],
            "question": "Catalogue the concrete character-grounded friction beats across Season 5 Act I (Beats 257-272) proving authentic civic, legal, and personal tension never collapsed into polite agreement.",
            "ground_truth": {
                "friction_beats": [
                    "Beat 257: Senior Deputy Clerk Tessa Whitmore refuses Halvorsen Manor deference on sight ('statutes outlast surnames').",
                    "Beat 258 & 262: Councilman Calvin Briggs rejects hereditary vault custody as 'an English manor' and files a binding 45-day public plebiscite freeze tying May 4 directly to unsealing London's ledger.",
                    "Beat 260: Eleanor Marsh snaps against ending Reid-Hargrave hereditary standing until Vivienne Hargrave cuts her off flat ('I have zero children waiting behind course five; bloodlines end').",
                    "Beat 261 & 263: Vivienne waves Henrik off her plumb line; Isabel cuts Henrik off cold over speakerphone for offering Clerkenwell rent.",
                    "Beat 265: Master glazier Gareth Pym cuts past Henrik's oak compliments to put six Kent joiners' March 24 mortgages on the line.",
                    "Beat 266 & 271: Isabel flatly refuses both Beatrice's 48-hour press pause and Margaret Fenwick's request for unpublished tables.",
                    "Beat 267 & 272: Clive Redfern baits a disqualifying Virginia buyout under Lincoln's Inn stone, then pivots cleanly off his exposed Bayshore nominees to keep his 38% domestic creditors pressing Kent's escrow.",
                    "Beat 268 & 269: Colin Langford calls unshielded Clara a potential 'velvet prisoner' and refuses to let Sir Edward Markham close the Whitehall vault without certifying Page Two's April 1 Terminal Review verbatim.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 11:04d}",
            "category": "fog_of_war_firewall_chunk_19",
            "target_entity": "npc_tessa_whitmore",
            "evidence_beats": [257, 258, 262, 265, 267, 269, 271, 272],
            "question": "Verify strict Fog of War separation across Beats 257-272 between wholly unshielded mortals ignorant of vampire biology and hereditary vervain-informed insiders.",
            "ground_truth": {
                "firewall": "All unshielded mortals active in Chunk 19 -- Senior Deputy Clerk Tessa Whitmore, Councilman Calvin Briggs, master glazier Gareth Pym, Mayfair insolvency silk Clive Redfern, Whitehall Senior Treasury Solicitor Sir Edward Markham, Isabel Morales, Clerk Walter Hollis, Sheriff Cole Harlan, Mayor Genevieve Odom, Russell Dalton, and Chief Conservation Chemist Julian Brooks -- remain 100% ignorant of vampire biology and vervain compulsion lore, acting purely on statutory, municipal, insolvency, tradesman, and journalistic facts. Hereditary vervain insiders (Colin Langford, Dr. Alistair Finch, Philippa Grant, Beatrice Ashworth, Vivienne Hargrave, Margaret Fenwick, Eleanor Marsh, Graham Pinckney, Owen Gallagher, Martin Galloway) and unshielded Clara Reid operate under unbroken 208-beat zero-compulsion daylight accountability.",
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 12:04d}",
            "category": "active_trigger_ledger_entering_season_5_act_ii",
            "target_entity": "trg_1864_kalends_april_langford_clause_four_audit",
            "evidence_beats": [253, 254, 262, 272],
            "question": "List the exact 7-trigger active ledger entering Season 5 Act II (Chunk 20, Beat 273), distinguishing the 3 Core Permanent Rules, 2 Season 5 Launchpad Hooks, and 2 New Season 5 Act I Triggers.",
            "ground_truth": {
                "active_7_triggers": [
                    "1. trg_vervain_immunity_gate (Core Permanent Rule)",
                    "2. trg_hearth_threshold_covenant (Core Permanent Rule -- 208 consecutive zero-compulsion turns, unshielded Clara, 'Close the ledger' live)",
                    "3. trg_1864_sanctuary_reciprocity_seal (Core Permanent Rule -- Vault One bolted in Virginia, 396 public acres, $700K endowments)",
                    "4. trg_london_thames_solent_liquidation_1864_ledger (Season 5 Launchpad Hook #1 -- 18 days to April 1, 2027 Royal Courts contest; 10 days to Gareth Pym's March 24 payroll cutoff)",
                    "5. trg_bramwell_centennial_vault_one_succession (Season 5 Launchpad Hook #2 -- 51 days to May 4, 2027 Article Twelve Constitutional Succession deadline)",
                    "6. trg_bramwell_council_vault_one_plebiscite (NEW Season 5 Act I Trigger #1, Beat 262 -- Councilman Calvin Briggs's binding 45-day Public Plebiscite & Charter Freeze; March 28 interim Town Hall review)",
                    "7. trg_1864_kalends_april_langford_clause_four_audit (NEW Season 5 Act I Trigger #2, Beat 272 -- Colin Langford's 18-day Kalends of April Origin Audit Notice under Page Two of the unsealed 1864 Master Ledger)",
                ],
                "total_active": 7,
                "total_suppressed": 0,
            },
        },
        {
            "qa_id": f"rpg_qa_c19_{start_id + 13:04d}",
            "category": "henrik_and_damian_voluntary_hereditary_veto_renunciation",
            "target_entity": "npc_henrik",
            "evidence_beats": [17, 58, 121, 185, 188, 254, 260, 262, 268],
            "question": "Trace how Damian and Henrik Halvorsen's Season 5 Act I voluntary renunciation of hereditary Halvorsen veto over Vault One completes their five-season arc from coercive secrecy to lasting civic stewardship.",
            "ground_truth": {
                "arc": "Across Seasons 1-3, both brothers progressively surrendered private control for open civic durability -- deeding 312 waterworks acres (Beat 58), $450,000 conservation trust plus plain-English 1864 admission (Beat 121), and 84 river-trail acres plus $250,000 maritime restitution (Beat 185). In Season 5 Act I (Beats 260 & 262), confronted with Walter Hollis's 30-year retirement notice and Councilman Briggs's democratic critique, both brothers voluntarily signed an irrevocable renunciation of any hereditary Halvorsen veto over Vault One so Bramwell's voters can adopt Tessa Whitmore's Tri-Pillar Civic Constitution -- directly answering Francis Langford's 1864 Page Two test and visibly startling Colin Langford in Beat 268.",
            },
        },
    ]


SEASON_5_ACT_II_PREFACE = """# Season 5 (FINAL SEASON) Act II Handoff -- *Bramwell Crossing: The Red Vervain* (Chunk 20, Beats 273-288)

## Season 5 Act I Settled Ledger (Beats 257-272 Complete | 272 Cumulative Beats!)
- **Timeline & Unbroken Honor Streak:** Advanced monotonically across 16 sequential beats (Beats 257-272) from **Thursday, Feb 18, 2027 (9:15 AM)** across Bramwell's Article Twelve succession hearings and Alderbrook's fifth stone course into Kent and London, culminating on **Sunday, Mar 14, 2027 (4:40 PM)** (`2027-03-14T16:40:00Z`) on the Gothic stone steps of London's Royal Courts of Justice on the Strand! Damian Halvorsen's unbroken zero-compulsion honor streak extended cleanly from **192 -> 208 CONSECUTIVE BEATS** (zero innocent mortals compelled across Seasons 2, 3, 4, and 5 Act I -- passing live tests beside Tessa Whitmore, Councilman Calvin Briggs, Gareth Pym, and Mayfair insolvency silk Clive Redfern!).
- **Key Season 5 Act I Breakthroughs & New Cast (25+, Zero Promtonyms):**
  1. **Bramwell's Post-Bloodline Tri-Pillar Constitution & Briggs's Plebiscite (Beats 257-258, 260, 262-263):** Retiring 30-year Clerk **Walter Hollis** introduced nine-year Senior Deputy Clerk **Tessa Whitmore** (34, sharp, unsentimental, unshielded), who caught a Virginia Code 15.2 bylaw gap in Clara's **Tri-Pillar Civic Succession Constitution** (Civil-Service Clerk/Archivist + Elected Municipal/Watershed Seat + Rotating Chamber One Coastal Peer) and engineered an unamendable **Virginia Chancery Supermajority Lock** backed 7-0 by Chamber One alongside Damian and Henrik's signed **voluntary renunciation of hereditary Halvorsen veto**. Newly elected fiscal-populist Councilman **Calvin Briggs** (54, unshielded) respected Tessa's craft yet planted **Trigger #1 (`trg_bramwell_council_vault_one_plebiscite`, Beat 262)**: a binding 45-day Public Plebiscite & Charter Freeze requiring plain-daylight voter disclosure of London's unsealed 1864 Master Ledger (March 28 interim Town Hall check; May 4 final ballot or Vault One defaults to five council votes). Vault One, Vault Two's retired locket, Deed Book C, and County Asset Tag 409 stay physically bolted untouched in Virginia under Tessa, Walter, and Sheriff Harlan!
  2. **Alderbrook Course Five & Alloy Pour Three Lock Two Key (Beat 261):** Vivienne's self-funded Alderbrook stonework cleared **course five** plumb on her five-year budget (zero Halvorsen mortar, course six starting March 10 under her foreman). **Julian Brooks** proved Lock Two of Thames & Solent's dual-locked **1864 London Master Ledger** matched **Hargrave Foundry Alloy Pour Three** (71% copper, 27% zinc, trace Tidewater antimony), and Vivienne uncovered Thomas Hargrave's matching dull triangular bronze ward-key stitched into his scorched 1864 pour-book spine!
  3. **Kent Roof Build, Clerkenwell Desk & Clive Redfern's Cash Trap (Beats 265-267, 271-272):** In Kent, Vivienne's three transplanted Appalachian frost-vervain cuttings thrived in Ashworth Herbarium soil while third-generation master glazier **Gareth Pym** (49, unshielded) laid down a hard **March 24 payroll cutoff** (10 days away!) before his six Kent glaziers must move to a Canterbury church nave job. From her fiercely independent **Clerkenwell London five-paper bureau desk** (Fleet Street syndication, rejecting Henrik's rent offer cold!), **Isabel Morales** exposed two surviving **Bayshore Maritime offshore nominees** funding 62% of Mayfair silk **Clive Redfern's** Threadneedle & Bishopsgate creditor pool. Earlier at Lincoln's Inn (Beat 267), Beatrice rejected Redfern's disqualifying £180,000 Virginia cash-settlement trap cold (protecting UK National Heritage's £420,000 zero-charity grant); on Sunday's Strand steps (Beat 272), Redfern shed his exposed offshore nominees and served a leaner **Consolidated April 1 Liquidation Contest** on behalf of his remaining 38% domestic British creditors ahead of Monday 10:00 AM High Court Chambers!
  4. **Colin Langford & Whitehall Dual-Key Unsealing (Beats 268-269, 272):** At Langford Hall six miles down the Medway valley, 62-year-old vervain-steeped barrister **Colin Langford** revealed his ancestor **Francis Langford** co-drafted Clause Four ("No Forced Mind Within the County Seal") in April 1864. Turning Lock One's antique iron key beside Vivienne's Alloy Pour Three bronze key inside Whitehall's vault (Beat 269) unsealed: **Page One** (proving strict **1864 Crown Fiduciary Bailment** exempt from partnership seizure, wrecking Redfern's eight-house ledger claim!) and **Page Two** (Francis Langford's `MDCCCLXIV - LXIII / KAL. APR.` April 1 Terminal Review). Clara immediately wired certified verbatim copies of BOTH pages straight to Tessa Whitmore's public Bramwell counter (Beat 271). On Sunday's Strand steps (Beat 272), Langford pledged to testify against Redfern on bailment law Monday morning while formally serving **Trigger #2 (`trg_1864_kalends_april_langford_clause_four_audit`)**: an 18-day Kalends of April Origin Audit!
  5. **Every Permanent Real Cost 100% Intact & 50/50 Intimacy Balance:** 396 public acres (Dalton's creek-buffer saplings planted), $700,000 endowments, Henrik's scarred shoulder, Vivienne's self-funded Alderbrook stonework, Galloway's rural exile ($14 quiet radiator), Celeste Bain's 12-month bar probation (month two spotless), Isabel's unbought five-paper Clerkenwell desk, Beatrice's honest 10-year Medway Glazing principal (first quarterly payment cleared) & zero Halvorsen charity! Intimacy balanced 50/50 cleanly: Beat 264 crisp HBO fade-to-black (200-beat milestone) + Beat 270 non-graphic soft-erotic adult sensual prose in Kent rain (206 clean turns).
- **Active Trigger Ledger Entering Season 5 Act II / Chunk 20 (7 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` (Core)
  2. `trg_hearth_threshold_covenant` (Core -- **208 consecutive zero-compulsion beats**, unshielded Clara, `"Close the ledger"` armed)
  3. `trg_1864_sanctuary_reciprocity_seal` (Core -- Vault One bolted in Virginia, 396 public acres, $700K endowments)
  4. `trg_london_thames_solent_liquidation_1864_ledger` (Season 5 Hook #1 -- **10 days to Gareth Pym's March 24 cutoff / 18 days to April 1** Royal Courts Consolidated Liquidation Contest!)
  5. `trg_bramwell_centennial_vault_one_succession` (Season 5 Hook #2 -- **51 days to May 4, 2027** Article Twelve Constitutional Succession deadline!)
  6. `trg_bramwell_council_vault_one_plebiscite` (**NEW Season 5 Act I Trigger #1, Beat 262** -- Calvin Briggs's binding 45-day Public Plebiscite & Charter Freeze; March 28 interim Town Hall check!)
  7. `trg_1864_kalends_april_langford_clause_four_audit` (**NEW Season 5 Act I Trigger #2, Beat 272** -- Colin Langford's **18-day Kalends of April Origin Audit** under Page Two of the unsealed 1864 Master Ledger!)

---

"""


def _ensure_chunk_18_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 18 checkpoint (beat_count == 256), rebuilding Chunk 18 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 256:
        print("Restoring Chunk 18 checkpoint via build_chunk_18.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_18.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 256, (
        f"Expected reproducible Chunk 18 checkpoint with beat_count == 256, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2027-02-04T22:45:00Z", (
        f"Expected Chunk 18 ending clock 2027-02-04T22:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_18_checkpoint()
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_19_part1()
        + _build_chunk_19_part2()
        + _build_chunk_19_part3()
        + _build_chunk_19_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 19 Season 5 Act I, got {len(beats)}"
    print(f"=== Building Chunk 19 Season 5 Act I (Beats 257-272) for {engine.title} ({len(beats)} beats) ===")

    chunk_19_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=257):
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

        chunk_19_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 272, f"Expected 272 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify Season 5 Act I active trigger ledger: 3 Core + 2 Season 5 Launchpad Hooks + 2 New Act I Triggers = 7 Active, 0 Suppressed
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_london_thames_solent_liquidation_1864_ledger",
        "trg_bramwell_centennial_vault_one_succession",
        "trg_bramwell_council_vault_one_plebiscite",
        "trg_1864_kalends_april_langford_clause_four_audit",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"

    # Append Season 5 Act I chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_5_act_1_chunk_19",
        "beat_range": "257-272",
        "clock_range": "2027-02-18T09:15:00Z -> 2027-03-14T16:40:00Z",
        "summary": CHUNK_19_CHRONICLE,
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

    # Export benchmark QA preserving Chunk 6..19 custom QA items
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
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 1030, f"Expected 1030+ benchmark QA items, got {total_qa_items}"

    # Export Season 5 Act II Handoff Pack (Chunk 20, Beats 273-288)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=20,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_20_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_5_ACT_II_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_19_visible_words = sum(b["visible_words"] for b in engine.beat_log[256:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 208,
        "chunk_19_visible_words": chunk_19_visible_words,
        "chunk_19_avg_visible_words": round(chunk_19_visible_words / 16.0, 1),
        "chunk_19_min_visible_words": min(m["clean_words"] for m in chunk_19_metrics),
        "chunk_19_max_visible_words": max(m["clean_words"] for m in chunk_19_metrics),
        "chunk_19_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_19_metrics),
        "chunk_19_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_19_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "new_season_5_act_1_triggers": [
            "trg_bramwell_council_vault_one_plebiscite",
            "trg_1864_kalends_april_langford_clause_four_audit",
        ],
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_19_chronicle_words": len(CHUNK_19_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_19_beat_metrics": chunk_19_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_19.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_20_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 19 SEASON 5 ACT I BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
