"""Build Chunk 22 -- GRAND SERIES FINALE -- Season 5 Act IV: May Fourth & Two Hundred Fifty-Six Clean Turns (Beats 305-320)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 21 Season 5 Act III checkpoint
(`beat_count == 304` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 21 if needed), advances 16 sequential beats
(Beats 305-320) monotonically from Friday, Apr 30, 2027 (9:15 AM) across:
  - Isabel Morales's FCC public-file unmasking of Blue Ridge Corridor Land Group's
    $18,400 WBRM radio turnout-boycott campaign (Beat 305);
  - All 8 Chamber One/Two transatlantic harbors converging on Bramwell Crossing in
    person behind Senior Deputy Clerk Tessa Whitmore's brass counter rail (Beat 306);
  - Uncoerced neighbor-to-neighbor porch debate along Mill Creek with skeptical local
    mechanic Clyde Hensley and Councilman Calvin Briggs (Beat 307);
  - Crisp HBO fade-to-black stillness two nights before Tuesday's ballot (Beat 308);
  - Councilman Calvin Briggs going live on WBRM AM/FM opposite Blue Ridge Corridor
    Land Group chair Vernon Ashby (Beat 309);
  - Election Day dawn (Tuesday, May 4, 2027, 6:05 AM) at Bramwell Elementary as
    retiring 30-year Clerk Walter Hollis casts his final clerk-roll ballot beside
    Tessa Whitmore under gathering squall clouds (Beat 310);
  - The 4:40 PM rainy-afternoon turnout crisis at 41.2% countywide with Ridge Hollow
    Road blocked by a downed oak limb, met strictly by neighbor chainsaws and farm
    trucks with zero Halvorsen compulsion (Beat 311);
  - Tuesday night's hard-won, realistic rural-democracy certification: 56.4% verified
    county turnout (clearing Virginia's 45.0% statutory quorum) and 62.8% YES (1,214)
    to 37.2% NO (719), cleanly retiring `trg_may4_bramwell_centennial_ballot_reckoning`
    and `trg_bramwell_council_vault_one_plebiscite` to `expired` (Beat 312);
  - Wednesday morning Courthouse Hearing Room One certification before Senior Circuit
    Judge Arthur Halstead sealing the Virginia Chancery Supermajority Lock, Tri-Pillar
    Civic Succession Constitution, and Seven-House Reciprocal Chancery Show-Cause
    Parity, cleanly retiring `trg_bramwell_centennial_vault_one_succession` and
    `trg_bramwell_pillar_three_sovereignty_amendment` to `expired`, as retiring Clerk
    Walter Hollis passes Bramwell's worn brass clerk-desk key to County Clerk Tessa
    Whitmore (Beat 313);
  - All 8 transatlantic harbors bidding farewell along the blossoming 396-acre public
    river trail at 250 clean turns (Beat 314);
  - Isabel Morales's fiercely unbought 5-paper front page (Creek Tavern unpardoned!),
    Investigator Martin Galloway's quiet $14-radiator rural Blue Ridge exile, Celeste
    Bain spotless finishing month three of her 12-month Bahamian Bar probation, and
    Councilman Calvin Briggs dropping two quarters into the sidewalk box (Beat 315);
  - Earned, consenting non-graphic soft-erotic adult sensual intimacy between Damian
    and unshielded Clara Reid at 252 clean turns (Beat 316, exact 50/50 Chunk 22
    intimacy parity with Beat 308);
  - Dr. Vivienne Hargrave's self-funded Alderbrook Hall golden Virginia heart-pine
    ridge cap rising over dressed limestone sills on her own 5-year budget with zero
    Halvorsen debt (Beat 317);
  - Two brothers alone on Halvorsen Manor's rebuilt white-oak portico watching Russell
    and Martha-Anne Dalton walk freely down Mill Creek's open public trail (Beat 318);
  - Clara Reid's serene archival transition under County Clerk Tessa Whitmore beside
    Vault One, Vault Two's retired brass locket, Deed Book C, and County Asset Tag 409
    (Beat 319);
  - Beat 320 GRAND SERIES CURTAIN (*Two Hundred Fifty-Six Clean Turns*) on Thursday,
    May 6, 2027 at 10:45 PM -- echoing Beat 1, Beat 64, Beat 128, Beat 192, Beat 256,
    and Beat 304 on the Founders' Archive steps beneath blooming Virginia sycamores
    across FOUR COMPLETE 64-BEAT SEASONS (256 consecutive beats) WITHOUT COMPELLING A
    SINGLE INNOCENT MIND!

Validates every beat with 0 errors, 0 warnings, 350-500 visible screenplay words,
>=0.80 dialogue ratio, 0 em-dashes, 0 en-dashes, zero new rolling lexicon tics
(`{"calibrated": 1}`), and exports:
  - world_state.json (320 cumulative beats, SERIES COMPLETE)
  - beats.jsonl (320 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 320 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6-22 grand cross-season QA items)
  - SERIES_COMPLETE_CHRONICLE.md (definitive 5-Season Series Completion Chronicle)
  - chunk_23_handoff.md (marked SERIES COMPLETE @ BEAT 320)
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
            "Visiting coastal custodians, Vivienne Hargrave, Beatrice Ashworth, and Martin Galloway keep hereditary or voluntary vervain discipline while Clara stands wholly unshielded and Bramwell's voters, clerks, journalists, councilmen, and Judge Halstead remain completely unshielded.",
        ),
        "trg_hearth_threshold_covenant": (
            ["pc_damian", "npc_clara", "npc_henrik"],
            "firing",
            "Damian honors unbroken zero compulsion across every unshielded mortal in Bramwell Crossing and Goochland (Isabel Morales, Councilman Calvin Briggs, Russell Dalton, Clyde Hensley, Vernon Ashby, Walter Hollis, Tessa Whitmore, Mayor Odom, Sheriff Harlan, Judge Arthur Halstead, and every precinct voter) with Clara's 'Close the ledger' live.",
        ),
        "trg_1864_sanctuary_reciprocity_seal": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
            "active_latent",
            "Vault One stays bolted untouched in Bramwell Crossing beside 312 municipal waterworks acres, 84 north-orchard public river-trail acres, $700,000 in public endowments, Vault Two's retired brass locket, Deed Book C, and oiled County Asset Tag 409.",
        ),
        "trg_bramwell_centennial_vault_one_succession": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_clerk_hollis", "npc_vivienne_hargrave", "npc_margaret_fenwick", "npc_eleanor_marsh"],
            "firing",
            "90-day Article Twelve constitutional succession clock culminating in Tuesday May 4's public ballot and Wednesday May 5 Chancery certification as Clerk Walter Hollis passes Bramwell's brass keys to County Clerk Tessa Whitmore.",
        ),
        "trg_bramwell_council_vault_one_plebiscite": (
            ["pc_damian", "npc_clara", "npc_clerk_hollis", "npc_tessa_whitmore", "npc_calvin_briggs", "npc_mayor_odom", "npc_russell_dalton"],
            "firing",
            "Councilman Calvin Briggs's 45-day Article Twelve Public Plebiscite advancing cleanly to Tuesday May 4 polls after spotless April 1 London closeout and 7-0 ratification of Tessa Whitmore's reciprocal Chancery rider.",
        ),
        "trg_bramwell_pillar_three_sovereignty_amendment": (
            ["pc_damian", "npc_clara", "npc_calvin_briggs", "npc_tessa_whitmore", "npc_margaret_fenwick", "npc_graham_pinckney", "npc_eleanor_marsh"],
            "firing",
            "Tessa Whitmore's 7-0 ratified Seven-House Reciprocal Chancery Show-Cause Parity Rider answering Councilman Calvin Briggs's Pillar Three local-accountability challenge before Bramwell voters and Judge Halstead.",
        ),
        "trg_may4_bramwell_centennial_ballot_reckoning": (
            ["pc_damian", "npc_clara", "npc_henrik", "npc_tessa_whitmore", "npc_clerk_hollis", "npc_calvin_briggs", "npc_russell_dalton"],
            "firing",
            "Certified Tuesday May 4, 2027 Special Referendum Ballot requiring uncoerced 45% county turnout quorum and majority Yes vote against Blue Ridge Corridor Land Group's $18,400 WBRM 'Stay Home May Fourth' turnout-suppression blitz.",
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
    "trg_bramwell_centennial_vault_one_succession",
    "trg_bramwell_council_vault_one_plebiscite",
    "trg_bramwell_pillar_three_sovereignty_amendment",
    "trg_may4_bramwell_centennial_ballot_reckoning",
]

FIVE_POST_312 = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
    "trg_bramwell_centennial_vault_one_succession",
    "trg_bramwell_pillar_three_sovereignty_amendment",
]

THREE_CORE_ONLY = [
    "trg_vervain_immunity_gate",
    "trg_hearth_threshold_covenant",
    "trg_1864_sanctuary_reciprocity_seal",
]


def _build_chunk_22_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 305-308 (FCC Public File at Nine-Fifteen, Eight Harbors on Main Street, Porches Along Mill Creek, Two Nights Before Tuesday)."""

    # =========================================================================
    # BEAT 305: FCC Public File at Nine-Fifteen (Friday, Apr 30, 2027 | 9:15 AM)
    # =========================================================================
    move_305 = (
        "Ten hours and thirty minutes after our rainy six-month evening on the Founders' Archive "
        "steps, I stand quietly beside the brick doorway of the Bramwell Chronicle newsroom at "
        "nine-fifteen crisp Friday morning next to Henrik with both hands open and zero compulsion "
        "across two hundred and forty-one consecutive beats. Dropping my gaze politely clear of "
        "wholly unshielded Isabel Morales, Councilman Calvin Briggs, Mayor Genevieve Odom, and "
        "orchardist Russell Dalton while unshielded Clara reads over Isabel's illuminated layout "
        "table, I ask Isabel dryly how much cash Arthur Penn's old county-bank cronies just paid "
        "WBRM to tell mountain voters to sleep through Tuesday."
    )
    beat_305: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 305,
            "scene_title": "FCC Public File at Nine-Fifteen",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-04-30T09:15:00Z",
            "in_world_day_label": "Friday, Apr 30, 2027 -- 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 30 minutes",
            "calendar_check": "Advances monotonically +10h 30m from 2027-04-29T22:45:00Z to 2027-04-30T09:15:00Z (Friday morning, 4 days before Tuesday May 4 polls open).",
            "why_cut_here": "Exposes the exact dollar figure and precinct targeting behind Blue Ridge Corridor Land Group's WBRM turnout boycott while proving neither Calvin Briggs nor Isabel Morales accepts Halvorsen money or shortcuts.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel, Calvin Briggs, and Russell Dalton want hard FCC proof to blow open Blue Ridge Corridor Land Group's 'Stay Home May Fourth' radio boycott without letting a single Halvorsen dime touch the campaign.",
                    "what_if_they_fail": "Off-year apathy keeps Bramwell turnout at 42-44%, killing the referendum below Virginia's 45% statutory quorum and dropping Vault One into five-seat council capture.",
                    "why_now": "Forty paid radio spots are already airing every hour ahead of Tuesday morning, and WBRM's FCC political file just cleared public inspection at nine sharp.",
                },
                "value_charge_flip": "civic_turnout_visibility: rumor -> documented_money_trail",
                "active_opposition_and_clock": "Blue Ridge Corridor Land Group's $18,400 WBRM 'Stay Home May Fourth' blitz targeting Virginia's 45% statutory special-referendum quorum; 4 days to polls opening.",
                "someone_behaves_badly": "Councilman Calvin Briggs snaps sharply at Mayor Odom for floating manor-funded voter shuttles, and Isabel slices Henrik off cold when he tries praising her FCC legwork, reminding him Creek Tavern stays in permanent ink.",
            },
            "core_problem": "IS: Two former Arthur Penn bank directors spent $18,400 on WBRM trying to depress rural turnout below 45% because they cannot win on merits. SHOULD: Defeat cynicism strictly through unbought reporting, honest live debate, and neighbor boots on porches.",
            "pressure_and_dilemma": "Halvorsen Manor has both wealth and supernatural leverage that could guarantee turnout in an afternoon, yet touching either would poison the entire post-bloodline democratic foundation of May 4.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "WBRM's FCC political file logs $18,400 in cash-cleared Roanoke agency buys from Blue Ridge Corridor Land Group for 40 spots through Monday night",
                        "Former Arthur Penn bank director Vernon Ashby signed the station sponsorship attestation personally",
                    ],
                    "falsely_believes": [
                        "That Henrik still occasionally slips toward offering gentlemanly favors unless stopped fast",
                    ],
                    "hides": [
                        "Quiet satisfaction seeing Bramwell neighbors fight a clean local battle on straight public records",
                    ],
                    "must_not_know": [
                        "That Vernon Ashby will book an opposing live slot on WBRM Monday morning",
                    ],
                },
                "npc_calvin_briggs": {
                    "knows": [
                        "Tessa Whitmore's 7-0 ratified Reciprocal Chancery Show-Cause Parity answers his Pillar Three objection in real law",
                        "Vernon Ashby's PAC is betting on low turnout rather than winning an honest argument",
                    ],
                    "falsely_believes": [
                        "That Mayor Odom might still accept convenient private shuttle funding if he does not draw a hard line immediately",
                    ],
                    "hides": [
                        "Genuine worry that May squalls or farm chores could keep Precincts Three and Four under 45%",
                    ],
                    "must_not_know": [
                        "Anything about supernatural powers behind Halvorsen Manor's old 1864 history",
                    ],
                },
            },
            "cause_and_effect": "Because Tessa Whitmore posted the certified May 4 ballot after Charleston ratified Reciprocal Chancery Parity 7-0 -> Isabel pulled WBRM's FCC political file naming Vernon Ashby's $18,400 turnout-suppression buy -> Calvin Briggs demands equal-time live radio air Monday morning while Russell Dalton organizes pure neighbor porch canvassing with zero Halvorsen funds.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Thank Damian and Henrik warmly for standing behind Bramwell's voters and welcome their help organizing rides.",
                    "original_chosen_reaction": "Cut Mayor Odom off hard over manor shuttle money and insist both Halvorsen brothers stay forty yards off Main Street canvassing so nobody can claim rich ridge landlords bought Tuesday's roll.",
                    "new_light_reframe": "Proves rural democracy must be won by free citizens on their own pride, not rescued by immortal patrons.",
                    "voice_fingerprint_check": "Blunt hardware-store fiscal populist, crisp Appalachian cadence, zero deference.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Soften toward Damian and Henrik because the series is nearing its final week.",
                    "original_chosen_reaction": "Shut Henrik's compliment down flat, keep Creek Tavern permanently unpardoned on the record, and announce her noon five-paper extra strictly on syndicate authority.",
                    "new_light_reframe": "Maintains Isabel's fiercely unbought press integrity intact through the final week.",
                    "voice_fingerprint_check": "Sharp newsroom imperatives, concrete dollar figures, zero sentimentality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "241 consecutive zero-compulsion turns steady as habit; taking wry pride in standing cleanly back while Bramwell fights its own fight.",
                    "whole_life_pressure": "Eight transatlantic harbors arriving tomorrow afternoon while Henrik airs the manor guest rooms.",
                    "sensory_perceptions": {
                        "sight": "Glowing newsroom lightbox holding stamped yellow FCC invoices, Isabel's red grease pencil, Calvin Briggs's stubby work hands.",
                        "hearing": "Press rollers idling downstairs, rain clearing off Main Street awnings.",
                        "touch_and_kinesthetics": "Dry brick doorframe cool behind his shoulder, hands open in light linen pockets.",
                        "smell": "Fresh printer ink, damp newsprint, strong diner coffee.",
                        "taste": "Plain black morning roast.",
                    },
                    "triggered_memories": ["Standing in this same pressroom in November when Isabel swore she would keep a live notebook trained on Halvorsen Manor's gate forever."],
                    "emotions": {"surface_emotion": "dry_respectful_stillness", "hidden_underlying_emotion": "quiet_pride_in_free_neighbors"},
                    "needs": ["Keep zero compulsion and zero Halvorsen campaign cash spotless through Tuesday night"],
                    "intentions": "Listen cleanly, honor Calvin Briggs's boundary, and let Bramwell Crossing win its own quorum.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Old Creek Tavern wound keeps her editorial boundary razor-edged whenever Halvorsens praise her work.",
                    "whole_life_pressure": "Noon five-paper syndicate upload deadline and coordinating her London stringer's Friday copy.",
                    "sensory_perceptions": {
                        "sight": "Certified FCC Form 323 invoices glowing under glass, Briggs's jaw set hard, Clara taking neat archival notes.",
                        "hearing": "Keyboard clatter from her layout assistant in the back bay.",
                        "touch_and_kinesthetics": "Warm plastic casing of her red pocket recorder tucked beside her thumb.",
                        "smell": "Solvent ink and stale espresso.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Walking out of Creek Tavern in October swearing nobody would rent her memory or her ink again."],
                    "emotions": {"surface_emotion": "incisive_unbought_heat", "hidden_underlying_emotion": "fierce_loyalty_to_bramwell_readers"},
                    "needs": ["Publish verified FCC radio-buy sheets before noon without owing Halvorsen Manor a single line"],
                    "intentions": "Lay Vernon Ashby's signature in daylight and keep both brothers cleanly outside her press wall.",
                    "internal_monologue": "Eighteen thousand four hundred dollars to tell mountain folks to stay off the voter roll. Henrik can keep his compliments on the ridge; my readers get every penny printed at noon sharp.",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Deep pride in his hardware-store independence makes him bristle at any hint of ridge-house patronage.",
                    "whole_life_pressure": "Spring fertilizer pallet delivery arriving at his Main Street hardware loading bay at eleven.",
                    "sensory_perceptions": {
                        "sight": "Vernon Ashby's neat bank-director signature stamped across WBRM's political invoice.",
                        "hearing": "Mayor Odom floating shuttle ideas beside Russell Dalton's dry chuckle.",
                        "touch_and_kinesthetics": "Stiff denim cuffs smelling faintly of pine sawdust.",
                        "smell": "Newsprint ink and wet spring gravel.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Watching Arthur Penn trade favors behind closed doors for fifteen years while honest shops paid their taxes on time."],
                    "emotions": {"surface_emotion": "blunt_civic_anger", "hidden_underlying_emotion": "stubborn_hope_for_bramwell_turnout"},
                    "needs": ["Secure live equal-time studio debate on WBRM Monday morning", "Keep every Halvorsen dollar out of Main Street canvassing"],
                    "intentions": "Draw an iron line against manor funding and challenge Vernon Ashby face to face on county radio.",
                    "internal_monologue": "Vernon Ashby thinks forty slick spots buy forty-four percent turnout. Not while I still have breath and a working phone line to WBRM.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Relief over Martha-Anne walking the full Winesap lane unassisted frees him to pour honest energy back into his county.",
                    "whole_life_pressure": "Pruning thirty remaining creek-buffer saplings along the 84-acre easement before Saturday rain.",
                    "sensory_perceptions": {
                        "sight": "Mud-caked orchard boots beside marble tile, Mayor Odom nodding briskly, Clara's quiet gratitude.",
                        "hearing": "Calvin Briggs laying down the law in plain Blue Ridge English.",
                        "touch_and_kinesthetics": "Weathered cap brim pinched lightly between calloused thumbs.",
                        "smell": "Damp orchard earth and press ink.",
                        "taste": "Apple cider vinegar rinse from breakfast.",
                    },
                    "triggered_memories": ["Standing on his porch in January realizing honest wages and neighbor law beat corporate bribes every time."],
                    "emotions": {"surface_emotion": "steady_mountain_resolve", "hidden_underlying_emotion": "warm_joy_at_martha_annes_recovery"},
                    "needs": ["Organize Precinct Two and Four porch walks strictly neighbor-to-neighbor"],
                    "intentions": "Back Calvin's WBRM challenge and split rural mail routes on foot with church and orchard neighbors.",
                    "internal_monologue": "Martha-Anne walked every yard of the Winesap lane yesterday. Least I can do is walk forty gravel drives so Vernon Ashby does not steal our ballot by default.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed serenity seeing Bramwell's citizens defend their own constitution without needing Reid or Halvorsen protection.",
                    "whole_life_pressure": "Confirming arrival times for all eight transatlantic harbors converging Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Damian standing calm and empty-handed by the brick door, Henrik accepting Isabel's sharp boundary with dry grace.",
                        "hearing": "Russell Dalton listing precinct roads from memory.",
                        "touch_and_kinesthetics": "Cool wool cardigan light against her unshielded throat.",
                        "smell": "Ink and rain-washed lilac from Main Street.",
                        "taste": "Clean morning tea.",
                    },
                    "triggered_memories": ["Sitting beside Walter Hollis in February knowing bloodline custody had to end cleanly."],
                    "emotions": {"surface_emotion": "quiet_admiration", "hidden_underlying_emotion": "tender_awe_at_a_free_town"},
                    "needs": ["Support public plain-English ballot copies strictly inside county rules"],
                    "intentions": "Prepare tomorrow's eight-harbor greeting behind Tessa Whitmore's brass counter.",
                    "internal_monologue": "Nobody is asking Halvorsen Manor to rescue Bramwell Crossing. They are stepping up on their own boots, and Damian looks happier watching them do it than he ever looked holding the cards.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Scarred left shoulder aches mildly in damp morning air, an honest compass reminding him to keep his wallet shut.",
                    "whole_life_pressure": "Prepping guest rooms and firewood ahead of Saturday's eight-harbor arrival.",
                    "sensory_perceptions": {
                        "sight": "Isabel tapping her red pen sharp at his compliment, Calvin Briggs tapping his own spotless ledger.",
                        "hearing": "Printing press cylinders spinning up behind glass.",
                        "touch_and_kinesthetics": "Light wool coat resting easy across his scarred shoulder.",
                        "smell": "Newsprint and damp cedar.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Isabel scolding him across three thousand miles from Clerkenwell when he offered rent help."],
                    "emotions": {"surface_emotion": "dry_chastened_amusement", "hidden_underlying_emotion": "deep_fraternal_peace"},
                    "needs": ["Stay completely clear of county campaigning"],
                    "intentions": "Honor Isabel's and Calvin's boundaries with zero offense taken.",
                    "internal_monologue": "Still learning when to keep my mouth shut and my hands in my pockets. Best education a hundred-sixty-three-year-old man ever got.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Steely civil-service focus preparing four county precinct ballot boxes under Virginia election code.",
                    "whole_life_pressure": "Calibrating optical-scan seal logs beside retiring Clerk Walter Hollis before noon.",
                    "sensory_perceptions": {
                        "sight": "Stacked pale-blue certified May 4 ballots behind steel glass.",
                        "hearing": "Walter Hollis humming softly while stamping precinct envelopes.",
                        "touch_and_kinesthetics": "Brass seal cool against her palm.",
                        "smell": "Archival paper and lemon oil.",
                        "taste": "Plain office coffee.",
                    },
                    "triggered_memories": ["Walter showing her line fourteen of the county visitor log nine years ago."],
                    "emotions": {"surface_emotion": "crisp_order", "hidden_underlying_emotion": "quiet_pride_carrying_walters_desk"},
                    "needs": ["Keep election administration 100% impartial and airtight"],
                    "intentions": "Lock all four precinct transfer cases under dual clerk signature.",
                    "internal_monologue": "Four days until polls open. Not one smudged stamp or late seal leaves this desk.",
                    "offscreen_activity": "Completes dual-signature optical-scan testing with retiring Clerk Walter Hollis at the County Annex and posts official 6:00 AM to 7:00 PM precinct hours across Main Street.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - MORNING\n\n"
                "Yellow FCC invoices glow across ISABEL's lightbox before CALVIN BRIGGS, MAYOR ODOM, RUSSELL DALTON, unshielded CLARA, HENRIK, and empty-handed Damian near the brick door.\n\n"
                "ISABEL\n"
                "Eighteen thousand four hundred dollars cash-cleared through a Roanoke agency, Damian, buying forty W-B-R-M spots straight through Monday night. Signed personally by former county-bank director Vernon Ashby, who sat on indicted Arthur Penn's lending board three years running. Every single thirty-second spot targets Precincts Two, Three, and Four telling rural folks to skip an off-year Tuesday so turnout stalls below forty-five percent. "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"knowledge_gained": "wbrm_fcc_file_shows_18400_cash_buy_signed_by_vernon_ashby"}, "Isabel uncovers Vernon Ashby's $18,400 WBRM turnout-boycott invoices in the FCC public file")
                + "\n\n"
                "HENRIK\n"
                "Sharp reporting on tight notice, Isabel; Bramwell owes your bureau...\n\n"
                "ISABEL\n"
                "Save the bouquet, Henrik Halvorsen! Five Atlantic mastheads pay this pressroom strictly on syndicate ink, Creek Tavern stays unpardoned in my permanent clip file forever, and my noon extra runs those FCC receipts strictly because two crooked bank cronies think mountain voters cannot read a ballot!\n\n"
                "MAYOR ODOM\n"
                "Well then let us fight smart, Calvin! If Vernon Ashby is banking on low turnout in the hollows, perhaps Halvorsen Manor could sponsor free election-day vans...\n\n"
                "CALVIN BRIGGS slaps his palm flat on the wooden counter rail, cutting Odom off clean.\n\n"
                "CALVIN BRIGGS\n"
                "Not one dime of ridge-house gas buys a voter's boots on Tuesday, Genevieve! You want Vernon Ashby howling on every tractor radio that rich manor landlords bought the county roll? Both Halvorsen brothers stay forty yards off Main Street canvassing! "
                + sc("M", "person_or_agent", "npc_calvin_briggs", 25, {"emotional": "blunt_civic_anger -> fierce_grassroots_independence"}, "Councilman Calvin Briggs forbids Halvorsen campaign cash and insists Bramwell win turnout strictly on free citizens' feet")
                + "\n\n"
                "RUSSELL DALTON\n"
                "Calvin is dead right, Genevieve. Martha-Anne walked our whole Winesap lane unassisted yesterday, thank heaven, so my boots are free all weekend. Me and six orchard neighbors are splitting Precincts Two and Four on foot strictly porch to porch with Tessa's plain-English sheets.\n\n"
                "CALVIN BRIGGS\n"
                "And ten minutes ago I phoned W-B-R-M demanding equal-time live studio air at eight-fifteen Monday morning under FCC political rules. Tell Vernon Ashby if he has half a spine behind his eighteen thousand dollars, he can sit across the microphone from a Main Street hardware store live on county air!\n\n"
                "CLARA\n"
                "No manor vans, zero shortcuts, and plain daylight across every hollow. Tomorrow afternoon all eight transatlantic harbors arrive at the Archive strictly as quiet guests behind Tessa's brass rail; Tuesday belongs wholly to Bramwell Crossing."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel's noon FCC extra blows open Vernon Ashby's $18,400 radio boycott while Calvin Briggs bans every dime of Halvorsen cash from Main Street, leaving Tuesday's 45% quorum strictly in free neighbors' hands.",
            "prompt": "How does Damian welcome all eight converging transatlantic harbors at Founders' Archive Saturday afternoon without crossing Tessa Whitmore's civil-service rail?",
        },
    }

    # =========================================================================
    # BEAT 306: Eight Harbors on Main Street (Saturday, May 1, 2027 | 3:30 PM)
    # =========================================================================
    move_306 = (
        "Thirty hours and fifteen minutes later at three-thirty mild Saturday afternoon inside "
        "Founders' Archive Reading Room beside double-bolted Vault One and oiled County Asset Tag "
        "four-oh-nine, I stand quietly by the cedar bookshelves beside Henrik with empty hands and "
        "zero compulsion across two hundred and forty-two consecutive beats. Watching all seven "
        "Chamber One American harbors and Kent's Chamber Two Eighth Seat Beatrice Ashworth gather "
        "in person alongside Vivienne Hargrave -- fresh west from Goochland with Alderbrook's "
        "self-funded golden heart-pine rafters framed plumb -- and Chief Chemist Julian Brooks, I "
        "wait with dry amusement as thirty-four-year-old Senior Deputy Clerk Tessa Whitmore halts "
        "every single visiting dignitary cleanly behind her brass counter rail."
    )
    beat_306: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 306,
            "scene_title": "Eight Harbors on Main Street",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-05-01T15:30:00Z",
            "in_world_day_label": "Saturday, May 1, 2027 -- 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "30 hours 15 minutes",
            "calendar_check": "Advances monotonically +30h 15m from 2027-04-30T09:15:00Z to 2027-05-01T15:30:00Z (Saturday afternoon, 3 days before May 4 polls).",
            "why_cut_here": "Brings the entire Season 2-5 transatlantic ensemble together in one Virginia room while establishing Tessa Whitmore's crisp institutional command and Graham Pinckney's blunt warning about Tuesday's 45% turnout threshold.",
            "dramaturgy_pulse": {
                "beat_function": "convergence",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "All eight transatlantic harbors want proof Bramwell's voters will clear the 45% quorum Tuesday so Seven-House Reciprocal Chancery Parity actually takes legal life; Tessa Whitmore insists every visitor obey Bramwell's public civil-service rules first.",
                    "what_if_they_fail": "If Tuesday's turnout falls short of 45%, all seven American harbors' unanimous 7-0 ratification dies unborn and Vault One drops back into partisan five-seat politics.",
                    "why_now": "All eight harbors just arrived in Bramwell Crossing three days before polls open, and Walter Hollis holds his worn brass clerk-desk key for his final weekend.",
                },
                "value_charge_flip": "transatlantic_dignity: distant_treaty -> grounded_local_accountability",
                "active_opposition_and_clock": "45% statutory county turnout quorum under WBRM's continuing radio boycott; 3 days until Tuesday May 4 polls.",
                "someone_behaves_badly": "Tessa Whitmore stops Charleston's Graham Pinckney and Baltimore's Eleanor Marsh dead at her brass counter rail until every harbor custodian signs Bramwell's public visitor book in order.",
            },
            "core_problem": "IS: Eight centuries-old Atlantic harbors stand united in Bramwell Crossing for the first time since 1864, yet none of them hold a single vote on Tuesday's ballot. SHOULD: Respect mortal county sovereignty completely and let ordinary Virginia voters decide.",
            "pressure_and_dilemma": "The visiting dignitaries carry enormous prestige across two continents, yet stepping onto Main Street to lecture voters would hand Vernon Ashby instant ammunition on WBRM.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "All seven Chamber One harbors ratified her Reciprocal Chancery Show-Cause Parity 7-0",
                        "Vault One, Vault Two's retired locket, Deed Book C, and County Asset Tag 409 stay strictly under Virginia municipal clerk custody",
                    ],
                    "falsely_believes": [
                        "That Eleanor Marsh might still attempt to inspect Vault One without signing the county register",
                    ],
                    "hides": [
                        "Deep respect for Walter Hollis as his thirty-year brass key nears its handoff",
                    ],
                    "must_not_know": [
                        "That Tuesday afternoon's squall will drop a heavy oak limb across Ridge Hollow Road",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Gareth Pym's six Kent glaziers sealed her north roof slope weather-tight on UK National Heritage Phase Two funds",
                        "Bernard Troughton's first quarterly 100p direct civic-receiver payment cleared clean with zero Halvorsen charity",
                    ],
                    "falsely_believes": [
                        "That small-town Virginia turnout should clear 45% easily once neighbors read Isabel's FCC expose",
                    ],
                    "hides": [
                        "Warm delight seeing Vivienne's Alderbrook heart-pine rafters rising cleanly beside Kent's new glass",
                    ],
                    "must_not_know": [
                        "How fiercely Vernon Ashby intends to counterattack on WBRM Monday morning",
                    ],
                },
            },
            "cause_and_effect": "Because all eight Chamber One and Chamber Two harbors converged on Bramwell Crossing following 7-0 ratification -> Tessa Whitmore enforces equal civil-service clerk rules across every dignitary -> Graham Pinckney and Eleanor Marsh commit to silent courtroom observation while Tuesday's fate stays strictly in Bramwell voters' boots.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Feel awestruck by senators and English botanists filling her small county archive.",
                    "original_chosen_reaction": "Hold every last one of them behind the brass counter rail with a blue ballpoint until lines one through eight of Bramwell's visitor book are signed neatly.",
                    "new_light_reframe": "Demonstrates visibly why Walter Hollis chose Tessa Whitmore to inherit Vault One's civil-service pillar.",
                    "voice_fingerprint_check": "Crisp county-clerk authority, statute-first rhythm, zero flattery.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Still resent Tessa Whitmore for cutting her off back on April 23.",
                    "original_chosen_reaction": "Sign line two neatly and admit dryly to Walter Hollis that his deputy clerk is the finest thing to happen to county records in fifty years.",
                    "new_light_reframe": "Pays off Eleanor Marsh's five-season evolution from suspicious Baltimore gatekeeper to honest institutional ally.",
                    "voice_fingerprint_check": "Unsentimental Baltimore registrar cadence, brief clipped praise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "242 consecutive zero-compulsion turns; amused warmth watching eight powerful custodians queue patiently for Tessa's blue ballpoint.",
                    "whole_life_pressure": "Hosting Beatrice, Vivienne, and coastal guests respectfully without letting Halvorsen Manor overshadow Main Street.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick, Eleanor Marsh, Graham Pinckney, Lydia Brennan, Owen Gallagher, Thomas Okafor, Nora Kowalski, and Beatrice Ashworth lined cleanly behind Tessa's brass rail.",
                        "hearing": "Scratch of a county ballpoint signing lines one through eight.",
                        "touch_and_kinesthetics": "Warm cedar shelving solid behind his empty hands.",
                        "smell": "Beeswax, old rag parchment, spring lilac drifting through the open vestibule.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Standing in this same room in December when Victor Delacroix tried severing Bramwell Crossing four to two."],
                    "emotions": {"surface_emotion": "wry_quiet_satisfaction", "hidden_underlying_emotion": "deep_reverence_for_what_endures"},
                    "needs": ["Keep zero compulsion spotless and respect county boundaries"],
                    "intentions": "Watch Tessa own her future counter and prepare for tomorrow's Mill Creek porch gathering.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Determined that Vault One's post-bloodline era starts with identical rules for everyone who walks through the door.",
                    "whole_life_pressure": "Finalizing four precinct supply tubs with Walter Hollis before Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Graham Pinckney leaning his silver cane respectfully beside the counter rail as he signs line three.",
                        "hearing": "Walter Hollis chuckling softly beside Vault One.",
                        "touch_and_kinesthetics": "Heavy county visitor clipboard resting balanced on her forearm.",
                        "smell": "Archival linen and lemon polish on County Asset Tag 409.",
                        "taste": "Clear cold water.",
                    },
                    "triggered_memories": ["Stopping Eleanor Marsh over speakerphone on April 23 to read her two paragraphs aloud."],
                    "emotions": {"surface_emotion": "crisp_civil_service_poise", "hidden_underlying_emotion": "quiet_gratitude_at_walters_pride"},
                    "needs": ["Keep all eight visiting houses strictly outside Main Street electioneering"],
                    "intentions": "Log every visitor cleanly and brief them on Tuesday's strict Virginia 40-foot polling-place rules.",
                    "internal_monologue": "Eight historic harbors in one small room, and every single one of them signed line one through eight without arguing. Walter taught me well.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Hereditary vervain discipline active; sharp Lowcountry respect for Tessa paired with blunt realism about voter turnout.",
                    "whole_life_pressure": "Charleston Battery trustees waiting on Wednesday morning's Chancery certification wire.",
                    "sensory_perceptions": {
                        "sight": "Oiled County Asset Tag 409 gleaming beside double-bolted Vault One.",
                        "hearing": "Beatrice Ashworth describing Kent's weather-tight beveled glass.",
                        "touch_and_kinesthetics": "Silver cane ferrule tapping oak lightly.",
                        "smell": "Old calfskin bindings and spring air.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Standing on Charleston's fog-bound Battery in December refusing to submit Wharf Fourteen to northern oversight."],
                    "emotions": {"surface_emotion": "tart_lowcountry_respect", "hidden_underlying_emotion": "sharp_anxiety_over_tuesdays_quorum"},
                    "needs": ["Confirm Bramwell's voters know Charleston stays strictly silent off Main Street"],
                    "intentions": "Warn Clara bluntly that 42% turnout kills Reciprocal Chancery Parity unborn, then stay politely off the ballot trail.",
                    "internal_monologue": "Tessa Whitmore drafted the cleanest piece of interstate law since eighteen sixty-four. Just hope Bramwell's boots show up Tuesday so it does not die in an empty gym.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet joy arriving in Virginia with Kent's north roof slope finally glazed dry on honest English wages.",
                    "whole_life_pressure": "Checking Gareth Pym's morning text confirming Kent's south ridge putty cured clean.",
                    "sensory_perceptions": {
                        "sight": "Vivienne holding fresh photos of Alderbrook's golden heart-pine roof rafters, Julian Brooks nodding beside the thermometer log.",
                        "hearing": "Eleanor Marsh offering rare clipped praise to Tessa Whitmore.",
                        "touch_and_kinesthetics": "Light spring tweed dry across her shoulders.",
                        "smell": "Virginia spring pollen and cedar.",
                        "taste": "Earl Grey tea from the inn.",
                    },
                    "triggered_memories": ["Watching Gareth Pym tap the first beveled pane onto Bernard Troughton's oak rafters on April first."],
                    "emotions": {"surface_emotion": "warm_english_poise", "hidden_underlying_emotion": "deep_satisfaction_at_honest_craft"},
                    "needs": ["Witness Bramwell's ballot strictly as Chamber Two guest with zero interference"],
                    "intentions": "Share Kent's finished roof update and celebrate Vivienne's self-funded Alderbrook framing.",
                    "internal_monologue": "Dry glass over Kent, golden heart pine rising in Goochland, and zero charity owed across an ocean. Now let Virginia's voters finish the circle.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast Tidewater pride seeing Alderbrook's heart-pine rafters framed strictly on her own five-year restructured budget.",
                    "whole_life_pressure": "Foreman scheduled to hoist Alderbrook's final ridge cap next Thursday morning.",
                    "sensory_perceptions": {
                        "sight": "Clara's calm face beside Walter Hollis's worn brass desk key.",
                        "hearing": "Julian Brooks confirming USPTO 2027-US-KEW-102 mirrors green worldwide.",
                        "touch_and_kinesthetics": "Faint limestone dust still brushed clean off her cuff.",
                        "smell": "Resinous heart pine clinging faintly to her field jacket.",
                        "taste": "Crisp mountain water.",
                    },
                    "triggered_memories": ["Standing over charred glass in Goochland frost five months ago refusing Henrik's carpenters."],
                    "emotions": {"surface_emotion": "dry_sovereign_command", "hidden_underlying_emotion": "quiet_peace_with_the_river_ledger"},
                    "needs": ["Stand beside Clara and Beatrice through Wednesday's Chancery lock"],
                    "intentions": "Keep Henrik's wallet cleanly clear of Alderbrook and back Bramwell's silent witness rule.",
                    "internal_monologue": "Heart-pine rafters standing plumb over course six on my own five-year note, and eight harbors signing a small-town clerk's book like equals. Thomas Hargrave would have smiled once.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, unhurried stillness watching every thread since Beat 1 gather peacefully in one sunlit room.",
                    "whole_life_pressure": "Coordinating Walter Hollis's final transition folder ahead of Wednesday morning's courthouse sitting.",
                    "sensory_perceptions": {
                        "sight": "Walter's worn brass clerk-desk key glinting lightly beside Vault One's steel wheel.",
                        "hearing": "Lydia Brennan and Owen Gallagher laughing low behind the rail.",
                        "touch_and_kinesthetics": "Warm brass desk edge under her unshielded fingers.",
                        "smell": "Aged rag paper and May sunlight.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Unlocking Box Fourteen in November rain terrified one missing sheet would erase the town's charter."],
                    "emotions": {"surface_emotion": "luminous_steady_grace", "hidden_underlying_emotion": "profound_gratitude_for_walter_and_tessa"},
                    "needs": ["Honor Tuesday's forty-foot polling rules completely"],
                    "intentions": "Ensure all eight visiting houses observe silently while Bramwell Crossing votes free.",
                    "internal_monologue": "All eight harbors inside our reading room, not one bloodline claim left hanging, and Walter holding his brass key for one last weekend.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Press instinct locked onto Vernon Ashby's Roanoke PAC donors.",
                    "whole_life_pressure": "Tracking WBRM's Monday morning studio roster for her Sunday print edition.",
                    "sensory_perceptions": {
                        "sight": "Stack of Friday noon extras selling empty out of Main Street boxes.",
                        "hearing": "Phone ringing with a tip from WBRM's traffic desk.",
                        "touch_and_kinesthetics": "Ballpoint balanced across her knuckles.",
                        "smell": "Newsprint and diner coffee.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Watching voters pick up her Friday extra outside the hardware store."],
                    "emotions": {"surface_emotion": "razor_journalistic_focus", "hidden_underlying_emotion": "fierce_civic_resolve"},
                    "needs": ["Verify whether Vernon Ashby accepted Calvin Briggs's Monday live-air challenge"],
                    "intentions": "Confirm Monday's WBRM studio lineup and keep her bureau strictly unbought.",
                    "internal_monologue": "Every box on Main Street sold out by two o'clock. Now let us see if Vernon Ashby actually dares sit across from Calvin Briggs live.",
                    "offscreen_activity": "Confirms through WBRM's station manager that Vernon Ashby booked the opposing Monday 8:15 AM studio mic opposite Councilman Calvin Briggs.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "May sun gleams off Vault One and oiled County Asset Tag 409. TESSA WHITMORE holds a blue visitor book across the brass rail as MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY, LYDIA BRENNAN, OWEN GALLAGHER, THOMAS OKAFOR, NORA KOWALSKI, and BEATRICE ASHWORTH sign lines one through eight beside CLERK HOLLIS, VIVIENNE HARGRAVE, JULIAN BROOKS, unshielded CLARA, HENRIK, and empty-handed Damian.\n\n"
                "TESSA WHITMORE\n"
                "Thank you, Senator Fenwick, Registrar Marsh, Mr. Pinckney. Eight signatures clean on Bramwell's public roll. Vault One, Vault Two's retired brass locket, Deed Book C, and Asset Tag four-oh-nine stay double-bolted until Virginia voters speak Tuesday. And zero out-of-county visitors step within forty feet of any polling door! "
                + sc("M", "person_or_agent", "npc_tessa_whitmore", 25, {"emotional": "crisp_civil_service_poise -> undisputed_custodial_command"}, "Tessa Whitmore enforces identical Virginia civil-service visitor rules across all eight transatlantic harbors")
                + "\n\n"
                "ELEANOR MARSH sets the county ballpoint straight back into its brass cup, offering Walter Hollis one clipped, genuine nod.\n\n"
                "ELEANOR MARSH\n"
                "Your deputy clerk is the finest thing to happen to county records in fifty years, Walter. Baltimore observes strictly from the public gallery.\n\n"
                "CLERK HOLLIS\n"
                "Nine years training her, Eleanor, and Tuesday decides what legacy this worn brass clerk-desk key hands her Wednesday morning.\n\n"
                "BEATRICE ASHWORTH\n"
                "Chamber Two reports spotless from across the water too, Clara: Gareth Pym's six Kent glaziers sealed my north roof slope weather-tight on English heritage funds, Bernard Troughton's first quarterly civic-receiver payment cleared to the penny with zero American charity, and Julian confirmed Kew and USDA Accession One-Zero-Two green worldwide!\n\n"
                "VIVIENNE HARGRAVE\n"
                "And my golden Virginia heart-pine roof rafters cleared plumb atop Alderbrook's limestone window sills yesterday strictly on my own five-year budget, zero Halvorsen debt. Final ridge cap goes up next Thursday morning.\n\n"
                "GRAHAM PINCKNEY taps his silver cane once on oak, sharp Lowcountry realism cutting through the warm room.\n\n"
                "GRAHAM PINCKNEY\n"
                "Splendid roofs on both continents, ladies, and Miss Whitmore out-drafted the Eastern Seaboard bar. Still, hear plain brass tacks, Miss Reid: all seven American harbors ratified Reciprocal Chancery Parity seven to zero, yet if W-B-R-M's radio boycott holds Bramwell turnout to forty-two percent Tuesday, our entire treaty dies unborn at seven PM.\n\n"
                "LYDIA BRENNAN\n"
                "Which is why Savannah, Annapolis, St. Michaels, Cape May, Wilmington, Baltimore, Charleston, and Kent keep our mouths shut on Main Street and trust Virginia neighbors to walk into that school gym on their own two feet.\n\n"
                "CLARA\n"
                "Tomorrow afternoon Russell Dalton and Calvin Briggs hold an open porch sheet by our river trailhead. We stay forty yards back, keep our hands empty, and let Bramwell Crossing speak free."
            )
        },
        "player_handoff": {
            "active_dilemma": "All eight transatlantic harbors are gathered peacefully in Bramwell Crossing behind Tessa Whitmore's brass rail, yet Graham Pinckney reminds everyone that 42% turnout on Tuesday kills Seven-House Reciprocal Chancery Parity unborn.",
            "prompt": "How does Damian keep forty yards clear at Sunday afternoon's open Mill Creek trailhead Q&A as real rural skepticism tests Calvin Briggs and Russell Dalton?",
        },
    }

    # =========================================================================
    # BEAT 307: Porches Along Mill Creek (Sunday, May 2, 2027 | 1:45 PM)
    # =========================================================================
    move_307 = (
        "Twenty-two hours and fifteen minutes later at one-forty-five breezy Sunday afternoon along "
        "the grassy verge of our eighty-four-acre north-orchard Public River-Trail Heritage "
        "Easement overlooking all three hundred twelve orange-staked municipal waterworks acres, I "
        "stand deliberately forty yards back beside Henrik and unshielded Clara along the cedar "
        "trail fence with both hands empty and zero compulsion across two hundred and forty-three "
        "consecutive beats. Watching Russell Dalton, Councilman Calvin Briggs, retiring Clerk "
        "Walter Hollis, and off-duty Sheriff Cole Harlan in plain flannel field blunt questions "
        "from skeptical fifty-eight-year-old Bramwell tractor mechanic Clyde Hensley, I glance "
        "quietly toward the gravel road as Investigator Martin Galloway's clean blue sedan pulls "
        "up carrying late Sunday word from WBRM."
    )
    beat_307: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 307,
            "scene_title": "Porches Along Mill Creek",
            "location_id": "loc_mill_creek_dalton_verge",
            "in_world_timestamp": "2027-05-02T13:45:00Z",
            "in_world_day_label": "Sunday, May 2, 2027 -- 1:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 15 minutes",
            "calendar_check": "Advances monotonically +22h 15m from 2027-05-01T15:30:00Z to 2027-05-02T13:45:00Z (Sunday afternoon, 40 hours before Tuesday May 4 polls open).",
            "why_cut_here": "Shows real, unpolished rural democracy in action -- a skeptical local mechanic refusing to promise a Yes vote yet rejecting Vernon Ashby's radio boycott -- while Martin Galloway delivers Monday morning's WBRM live confrontation setup.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Calvin Briggs and Russell Dalton want skeptical neighbors like mechanic Clyde Hensley to read Tessa Whitmore's plain-English clause and show up Tuesday regardless of how they vote; Vernon Ashby just counter-booked Monday's 8:15 AM WBRM studio mic to bury Briggs live on air.",
                    "what_if_they_fail": "If Ashby rattles rural listeners Monday morning or keeps working folks like Hensley's shop home Tuesday, turnout falls short of 45%.",
                    "why_now": "Sunday afternoon is the last porch day before Monday's decisive WBRM live studio showdown and Tuesday's 6:00 AM opening bell.",
                },
                "value_charge_flip": "voter_apathy: cynical_stay_home -> engaged_independent_scrutiny",
                "active_opposition_and_clock": "Vernon Ashby counter-booking Monday 8:15 AM live WBRM studio air opposite Calvin Briggs; 40 hours to polls opening.",
                "someone_behaves_badly": "Bramwell tractor mechanic Clyde Hensley cuts brusquely across Calvin Briggs, refusing to promise a Yes vote and telling him bluntly he hates both slick Richmond charters and Roanoke radio ads alike.",
            },
            "core_problem": "IS: Ordinary mountain taxpayers like Clyde Hensley genuinely distrust grand charters and outside committees, which Vernon Ashby's radio blitz exploits. SHOULD: Respect their right to vote No while proving why staying home hands Mill Creek back to Penn's old bank circle.",
            "pressure_and_dilemma": "Damian and Henrik stay forty yards clear behind the cedar fence so Halvorsen Manor never casts a shadow over a single voter's porch conversation.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_clyde_hensley": {
                    "knows": [
                        "WBRM has been blasting 'Stay Home May Fourth' ads over his shop radio all weekend",
                        "Calvin Briggs fought Pillar Three publicly before endorsing Tessa Whitmore's two-paragraph Chancery Show-Cause clause",
                    ],
                    "falsely_believes": [
                        "That coastal committees might still find ways to stall local maintenance unless he reads the clause himself",
                    ],
                    "hides": [
                        "Quiet respect for Russell Dalton and Walter Hollis after thirty years in Bramwell County",
                    ],
                    "must_not_know": [
                        "Anything supernatural about Halvorsen Manor",
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "His $14 bled radiator in his rural Blue Ridge exile office stays silent",
                        "Celeste Bain completed month three of her 12-month Bahamian Bar probation spotless in Nassau",
                        "Vernon Ashby booked the opposing Monday 8:15 AM WBRM studio chair against Calvin Briggs",
                    ],
                    "falsely_believes": [
                        "That Ashby expects smooth bank-board polish to rattle a hardware-store councilman on live radio",
                    ],
                    "hides": [
                        "Genuine fondness watching Bramwell's citizens run a cleaner fight than Richmond ever managed",
                    ],
                    "must_not_know": [
                        "That a Tuesday afternoon squall will block Ridge Hollow Road",
                    ],
                },
            },
            "cause_and_effect": "Because Russell Dalton and Calvin Briggs held an open porch Q&A with zero Halvorsen money or intimidation -> skeptical mechanic Clyde Hensley takes Tessa Whitmore's plain-English text home refusing to let Roanoke radio tell him to stay home -> Galloway arrives with word Vernon Ashby counter-booked Monday morning's live WBRM studio debate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clyde_hensley",
                    "obvious_cliche_reaction": "Be immediately converted by an inspiring speech and pledge his whole shop to vote Yes.",
                    "original_chosen_reaction": "Take Tessa's plain-English sheet with grease-stained fingers, say plainly he might still vote No after reading it, yet swear he sure as hell is not letting Roanoke bank ads tell him to stay home.",
                    "new_light_reframe": "Captures authentic Appalachian civic dignity -- winning the right to a free vote, not manufactured unanimity.",
                    "voice_fingerprint_check": "Plainspoken Virginia tractor-shop rhythm, dry skepticism, concrete hours and tools.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Offer to investigate Vernon Ashby under state authority to intimidate him off radio.",
                    "original_chosen_reaction": "State dryly that buying ugly radio spots is legal under Virginia speech law, hand Briggs public FCC records, and note Celeste Bain's spotless third month in Nassau beside his silent $14 radiator.",
                    "new_light_reframe": "Honors strict rule-of-law boundaries right alongside real permanent costs.",
                    "voice_fingerprint_check": "Gruff Blue Ridge investigator cadence, dry humor about his bled radiator.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "243 consecutive zero-compulsion turns; grounded ease leaning against cedar forty yards clear of unshielded voters.",
                    "whole_life_pressure": "Keeping complete respectful distance while watching neighbors argue honestly over their own ballot.",
                    "sensory_perceptions": {
                        "sight": "Pink Winesap blossoms fading into green fruit, Russell Dalton's leafing creek-buffer willows, Clyde Hensley folding Tessa's plain-English sheet into a denim shirt pocket.",
                        "hearing": "Creek water rushing over limestone beneath Calvin Briggs's carrying voice.",
                        "touch_and_kinesthetics": "Sun-warmed white-oak fence rail dry under empty palms.",
                        "smell": "Crushed clover, creek water, faint diesel off Hensley's pickup.",
                        "taste": "Clear spring wind.",
                    },
                    "triggered_memories": ["Standing on this exact slope in January when Russell Dalton refused Henrik's charity at his kitchen table."],
                    "emotions": {"surface_emotion": "calm_grounded_respect", "hidden_underlying_emotion": "quiet_relief_at_belonging_without_ruling"},
                    "needs": ["Keep zero interference through Monday's WBRM broadcast and Tuesday's polls"],
                    "intentions": "Listen to Galloway's update and let Calvin Briggs own tomorrow morning's studio floor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clyde_hensley",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong distrust of polished outsiders makes him test every claim twice before giving an inch.",
                    "whole_life_pressure": "Two Massey Ferguson hydraulic pumps waiting on his shop lift Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Plain-English two-paragraph Chancery clause printed cleanly without lawyer clutter.",
                        "hearing": "Calvin Briggs admitting honestly he fought Pillar Three himself two weeks ago.",
                        "touch_and_kinesthetics": "Grease-darkened thumbs creasing clean county paper.",
                        "smell": "Hydraulic oil, grass, and apple leaves.",
                        "taste": "Black thermos coffee.",
                    },
                    "triggered_memories": ["Paying higher county water fees ten years ago after Arthur Penn pushed through a backroom bond."],
                    "emotions": {"surface_emotion": "blunt_working_skepticism", "hidden_underlying_emotion": "stubborn_local_pride"},
                    "needs": ["Read the actual ballot text himself without politicians hovering"],
                    "intentions": "Read Tessa's clause tonight after supper and decide his own vote free of radio tricks.",
                    "internal_monologue": "Might still mark No on Tuesday if I hate comma three, yet Vernon Ashby sure as hell does not get to tell my shop to skip Election Day.",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Energized by honest pushback from a neighbor he actually respects.",
                    "whole_life_pressure": "Prepping crisp notes for Monday's 8:15 AM live WBRM studio showdown.",
                    "sensory_perceptions": {
                        "sight": "Galloway stepping out of his salt-washed blue sedan holding a folded yellow station schedule.",
                        "hearing": "Clyde Hensley's blunt refusal to bow to Roanoke ads.",
                        "touch_and_kinesthetics": "Warm May breeze ruffling his ledger pages.",
                        "smell": "Fresh grass and cedar fence posts.",
                        "taste": "Dry spring air.",
                    },
                    "triggered_memories": ["Debating town drainage budgets on a cracker barrel in his own hardware aisle."],
                    "emotions": {"surface_emotion": "steady_fighting_grit", "hidden_underlying_emotion": "deep_satisfaction_hearing_clyde_engage"},
                    "needs": ["Meet Vernon Ashby head-on Monday morning with spotless facts"],
                    "intentions": "Bring Isabel's FCC invoice figures and Tessa's two-paragraph Chancery text straight to WBRM.",
                    "internal_monologue": "That is all democracy asks: read the page, vote your mind, and show up. Let Vernon Ashby sit across from me tomorrow at eight-fifteen.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet rural-exile contentment; zero desire to ever return to Richmond desk politics.",
                    "whole_life_pressure": "Filing his monthly circuit log before Grant Whitaker's federal pre-trial docket next week.",
                    "sensory_perceptions": {
                        "sight": "All 396 greening public acres stretching clean along Mill Creek without a single developer surveyor stake.",
                        "hearing": "Walter Hollis joking with Sheriff Harlan beside the trailhead map.",
                        "touch_and_kinesthetics": "Worn leather satchel resting easy against his hip.",
                        "smell": "Blossoming creek bank and pine.",
                        "taste": "Strong diner coffee.",
                    },
                    "triggered_memories": ["Bleeding his clanking Blue Ridge office radiator with a fourteen-dollar brass valve back in winter."],
                    "emotions": {"surface_emotion": "gruff_blue_ridge_calm", "hidden_underlying_emotion": "real_pride_in_bramwell"},
                    "needs": ["Keep state enforcement strictly neutral while passing public station schedules"],
                    "intentions": "Confirm Vernon Ashby took WBRM's Monday mic and share clean Nassau probation news with Clara.",
                    "internal_monologue": "Fourteen-dollar radiator still quiet, Celeste Bain spotless finishing month three in Nassau, and a tractor mechanic telling Roanoke to shove off. Worth every mile of rural exile.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet awe watching Clyde Hensley fold Tessa's paper into his pocket entirely uncompelled.",
                    "whole_life_pressure": "Checking weather radar showing a heavy Tuesday afternoon squall line forming west of the ridge.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik standing peacefully forty yards clear along the cedar fence.",
                        "hearing": "Galloway greeting Walter Hollis and Cole Harlan across the gravel.",
                        "touch_and_kinesthetics": "Warm sun resting lightly across her sleeves.",
                        "smell": "Spring willows and wet stone.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": ["Standing on this same verge in April listening to Russell tell her Martha-Anne walked the full Winesap lane."],
                    "emotions": {"surface_emotion": "quiet_radiant_steadiness", "hidden_underlying_emotion": "sharp_awareness_of_tuesdays_weather"},
                    "needs": ["Hold complete non-interference through Tuesday closing bell"],
                    "intentions": "Watch Monday morning's WBRM broadcast quietly from the waiting lobby.",
                    "internal_monologue": "Clyde Hensley might vote No, and he is still the finest sight I have seen all week. Free neighbors reading their own law.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Journalist adrenaline rising for Monday morning's live studio face-off.",
                    "whole_life_pressure": "Checking battery levels on two digital recorders for WBRM's lobby glass.",
                    "sensory_perceptions": {
                        "sight": "Printed roster of Vernon Ashby's old county-bank board votes beside Arthur Penn.",
                        "hearing": "Sunday newsroom silence broken only by the ceiling fan.",
                        "touch_and_kinesthetics": "Cool aluminum clip of her press badge.",
                        "smell": "Ink and brewed coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Recording Arthur Penn stumble over his own lies in Town Hall six months ago."],
                    "emotions": {"surface_emotion": "crisp_anticipation", "hidden_underlying_emotion": "editorial_hunger"},
                    "needs": ["Cover Monday's live WBRM clash accurately with zero bias"],
                    "intentions": "Stand at WBRM's lobby at 8:00 AM sharp with Ashby's verified public bank record.",
                    "internal_monologue": "Tomorrow at eight-fifteen Vernon Ashby leaves his cozy Roanoke ad agency behind and sits across live county microphones from Calvin Briggs.",
                    "offscreen_activity": "Prepares her five-paper bureau Monday morning broadcast coverage packet verifying Vernon Ashby's 2022-2025 lending board votes alongside Arthur Penn.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK DALTON VERGE - AFTERNOON\n\n"
                "Green creek-buffer willows sway below all 396 public acres. Forty yards clear along the cedar fence stand empty-handed Damian, HENRIK, and unshielded CLARA while tractor mechanic CLYDE HENSLEY, fifty-eight, faces CALVIN BRIGGS, RUSSELL DALTON, CLERK HOLLIS, and off-duty SHERIFF COLE HARLAN as INVESTIGATOR GALLOWAY steps from his blue sedan.\n\n"
                "CLYDE HENSLEY\n"
                "Hold on right there, Calvin! Why am I shutting down two hydraulic lifts Tuesday lunch hour to vote on an eighteen-sixties vault when county radio says out-of-state committees can lock our own clerk up?\n\n"
                "CALVIN BRIGGS\n"
                "Because I argued that exact objection harder than anybody in this county two weeks ago, Clyde! Read Tessa Whitmore's two paragraphs right there on page one: zero out-of-state deadlock, full Virginia Chancery show-cause court right here in Bramwell if any coastal peer drags its feet thirty days! Now ask yourself why Arthur Penn's old bank buddy Vernon Ashby spent eighteen thousand four hundred dollars begging you to stay home!\n\n"
                "CLYDE HENSLEY creases the plain-English sheet cleanly into his denim chest pocket with grease-darkened thumbs.\n\n"
                "CLYDE HENSLEY\n"
                "Fair answer, Calvin, and I know Walter Hollis never stamped a crooked sheet in thirty years. Do not go counting my vote yet; I am reading every line after supper, and I might still mark No if I hate the fine print. Yet I sure as hell am not staying home because Roanoke bank money told my shop to skip Election Day! "
                + sc("M", "person_or_agent", "npc_clyde_hensley", 25, {"emotional": "blunt_working_skepticism -> engaged_independent_voter"}, "Clyde Hensley refuses to promise a Yes vote yet rejects Vernon Ashby's turnout-suppression radio blitz")
                + "\n\n"
                "RUSSELL DALTON\n"
                "That is every ounce anybody asks, Clyde: read the page and vote free!\n\n"
                "Hensley nods once and strolls back to his pickup. INVESTIGATOR GALLOWAY walks calmly up beside Sheriff Harlan, tapping a folded yellow station sheet.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Quick house tallies from my quiet fourteen-dollar radiator desk first, Clara: Nassau confirmed Counselor Celeste Bain finished month three of her twelve-month bar probation spotless, and Grant Whitaker's federal trial date holds solid. "
                + sc("M", "person_or_agent", "npc_celeste_bain", 10, {"social_relational": "month_three_spotless_bahamian_bar_probation_verified"}, "Nassau Bar confirms Celeste Bain completed month three of her 12-month supervisory probation cleanly")
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "And the yellow sheet in your hand, Martin?\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Buying ugly radio spots is legal under Virginia speech law, Calvin, so my badge stays parked. Still, W-B-R-M's public desk just confirmed Vernon Ashby accepted your challenge and booked the opposite live studio chair tomorrow morning at eight-fifteen sharp.\n\n"
                "CALVIN BRIGGS\n"
                "Good! Let the whole county hear Vernon Ashby explain why forty-four percent turnout suits a former Arthur Penn banker just fine. Eight-fifteen sharp tomorrow, Walter, Russell; let us settle main street airwaves in broad daylight!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Skeptical neighbors like Clyde Hensley are choosing to read the ballot and vote free, yet Vernon Ashby just booked the opposing Monday 8:15 AM WBRM live studio mic against Councilman Calvin Briggs.",
            "prompt": "How does Damian spend Sunday night beside unshielded Clara two evenings before Tuesday's May 4 reckoning across 244 consecutive clean turns?",
        },
    }

    # =========================================================================
    # BEAT 308: Two Nights Before Tuesday (Sunday, May 2, 2027 | 10:20 PM)
    # 50% CRISP HBO FADE-TO-BLACK ADULT INTIMACY
    # =========================================================================
    move_308 = (
        "Eight hours and thirty-five minutes later at ten-twenty quiet Sunday night upstairs in "
        "Halvorsen Manor's lamplit bedroom, reaching two hundred and forty-four consecutive turns "
        "without compelling a single living soul while warm May air drifts through open shutters "
        "over our three hundred ninety-six blossoming public acres and Henrik plus our visiting "
        "friends settle peacefully downstairs. Draping my light linen coat neatly across the oak "
        "chair, I cross unhurriedly to unshielded Clara beside the open window sash, rest my warm "
        "palm lightly over hers on the sill, and admit with dry, unarmored honesty that after a "
        "hundred and sixty-three years of bending rooms to my will, waiting quietly on Clyde "
        "Hensley to finish reading page one after supper is the strangest, finest gamble I have "
        "ever taken."
    )
    beat_308: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 308,
            "scene_title": "Two Nights Before Tuesday",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-05-02T22:20:00Z",
            "in_world_day_label": "Sunday, May 2, 2027 -- 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 35 minutes",
            "calendar_check": "Advances monotonically +8h 35m from 2027-05-02T13:45:00Z to 2027-05-02T22:20:00Z (Sunday night, 10 hours before Monday's WBRM live studio showdown and 31h 40m before May 4 polls open).",
            "why_cut_here": "Delivers the crisp HBO fade-to-black half of Chunk 22's 50/50 adult intimacy pacing while capturing the real emotional core of the series: accepting vulnerability in free democracy after 244 clean turns.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara want one quiet, unhurried breath together accepting that Tuesday's outcome now rests entirely with free Bramwell citizens rather than any trick either of them can play.",
                    "what_if_they_fail": "Clinging to old control impulses under final-week anxiety would betray everything earned since Beat 1.",
                    "why_now": "Two nights remain before Tuesday May 4 polls open, and Monday morning's live WBRM broadcast starts the final 48-hour reckoning.",
                },
                "value_charge_flip": "pre_election_tension: restless_waiting -> serene_chosen_parity",
                "active_opposition_and_clock": "Monday 8:15 AM live WBRM showdown against Vernon Ashby and Tuesday May 4's 45% statutory turnout quorum under gathering spring squalls.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: After five months of courtrooms, admiralty harbors, and London High Court, the final test cannot be won by any clever move from Halvorsen Manor. SHOULD: Trust free citizens completely and rest unarmored beside Clara before the final two days.",
            "pressure_and_dilemma": "Everything built across 308 beats can still stall at 44% if mountain rain or apathy wins Tuesday, yet true honor means letting voters choose completely free.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian reached 244 consecutive zero-compulsion turns standing 40 yards clear of Mill Creek voters",
                        "Clyde Hensley took Tessa's plain-English sheet home refusing to let Roanoke radio dictate his Tuesday",
                        "All eight transatlantic harbors are resting calmly in Bramwell Crossing awaiting Tuesday's ballot",
                    ],
                    "falsely_believes": [
                        "That Tuesday's spring weather will pass as light rain rather than downing an oak across Ridge Hollow Road",
                    ],
                    "hides": [
                        "Quiet awe realizing how completely Damian has outgrown the crooked gambler of Beat 1",
                    ],
                    "must_not_know": [
                        "How close Tuesday afternoon's 4:30 PM turnout tally will sit to 45%",
                    ],
                },
            },
            "cause_and_effect": "Because Sunday afternoon proved Bramwell's neighbors are weighing the charter on their own independent judgment -> Damian and unshielded Clara release the illusion of controlling Tuesday -> Both enter Monday's WBRM broadcast and Tuesday's ballot wholly grounded and unarmored.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a dramatic speech promising everything will turn out perfectly on Tuesday.",
                    "original_chosen_reaction": "Laugh warmly at Damian cheering on a tractor mechanic who might still vote No, acknowledge Tuesday's real 45% risk candidly, share one slow unhurried kiss, and click the brass bedside lamp dark cleanly.",
                    "new_light_reframe": "Balances Chunk 22's exact 50/50 intimacy discipline (crisp HBO fade-to-black here, non-graphic sensual prose in Beat 316) with razor-true emotional realism.",
                    "voice_fingerprint_check": "Dry archival wit, warm grounded tenderness, zero melodrama.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "244 consecutive clean turns; peaceful acceptance of ordinary mortal choice replacing centuries of restless control.",
                    "whole_life_pressure": "Early Monday morning walk down to WBRM's waiting lobby at eight sharp.",
                    "sensory_perceptions": {
                        "sight": "Open shutters framing dark blooming sycamores and moonlit Mill Creek slopes, warm brass bedside lamp beside pale linen.",
                        "hearing": "Spring peepers down by the creek and quiet footsteps settling downstairs.",
                        "touch_and_kinesthetics": "Clara's warm fingers curling easily beneath his palm on the wooden sill.",
                        "smell": "Blossoming apple trees, warm cedar, clean linen.",
                        "taste": "Faint neat bourbon from downstairs supper.",
                    },
                    "triggered_memories": ["Standing on Beat One's wet granite pillar holding two tumblers convinced clever charm could steer any room."],
                    "emotions": {"surface_emotion": "wry_unarmored_ease", "hidden_underlying_emotion": "profound_chosen_peace"},
                    "needs": ["Hold complete restraint and quiet closeness before the final 48 hours"],
                    "intentions": "Let tomorrow wait outside the door and rest beside Clara.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly unshielded, utterly serene; feels complete parity with Damian on the threshold of Bramwell's post-bloodline future.",
                    "whole_life_pressure": "Morning alarm set for seven-fifteen ahead of WBRM's 8:15 AM studio broadcast.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady hands resting quiet beside hers on the sill, soft amber lamplight across dark walnut.",
                        "hearing": "Soft night wind moving through blossoming branches outside.",
                        "touch_and_kinesthetics": "Crisp linen collar warm beneath her fingertips.",
                        "smell": "May night air and faint woodsmoke.",
                        "taste": "Warm peppermint tea.",
                    },
                    "triggered_memories": ["Leaving her brass locket downstairs on November first knowing real trust could never be rigged."],
                    "emotions": {"surface_emotion": "dry_affectionate_calm", "hidden_underlying_emotion": "deep_unshakeable_devotion"},
                    "needs": ["Leave Tuesday's quorum anxiety outside the bedroom latch until sunrise"],
                    "intentions": "Meet Damian's honesty cleanly, kiss him unhurriedly, and click the bedside lamp dark.",
                    "internal_monologue": "Two hundred forty-four clean turns, and he is smiling over a tractor mechanic who promised nothing except showing up. No lockets, no shortcuts, just home.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Scarred left shoulder warm and quiet after banking the downstairs oak hearth for their guests.",
                    "whole_life_pressure": "Setting fresh coffee beans out for Vivienne and Beatrice before turning in.",
                    "sensory_perceptions": {
                        "sight": "Library table clear of court binders for the first time since October.",
                        "hearing": "Quiet chime of the downstairs hall clock.",
                        "touch_and_kinesthetics": "Warm brass kettle handle cooling beside the grate.",
                        "smell": "Applewood ash and cedar.",
                        "taste": "Single-malt scotch.",
                    },
                    "triggered_memories": ["Standing in rain across the square on Beat 3 fearing Damian would burn Bramwell down by Saturday."],
                    "emotions": {"surface_emotion": "serene_fraternal_stillness", "hidden_underlying_emotion": "grateful_peace"},
                    "needs": ["Rest well ahead of Monday's broadcast and Tuesday's ballot"],
                    "intentions": "Turn in quietly after latching the sunroom door.",
                    "internal_monologue": "Eight harbors sleeping quiet across this town, and my brother upstairs with zero games left on the table. Worth a hundred sixty-three years.",
                    "offscreen_activity": "Banks the downstairs library grate, sets out morning coffee cups for Vivienne and Beatrice, and turns in peacefully.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Warm May night air drifts past open shutters above all 396 blossoming public acres while soft amber lamplight glows across dark walnut. Unshielded CLARA curls her warm fingers beneath Damian's palm on the wooden sill, dry fondness brightening her smile.\n\n"
                "CLARA\n"
                "Listen to yourself, Mr. Halvorsen: a hundred and sixty-three years of commanding every table you walked into, and tonight you are smiling because a fifty-eight-year-old tractor mechanic told Calvin Briggs he might still vote No after supper. Two hundred and forty-four consecutive turns without forcing a single living mind, and you finally discovered what honest democracy feels like.\n\n"
                "She turns cleanly from the open window, resting one warm hand lightly against Damian's dark linen collar.\n\n"
                "CLARA\n"
                "Honestly, though, it really is the hardest part of the whole six months, is it not? In courtrooms you could bring an ultraviolet lamp or a verified wire receipt. Tomorrow morning Calvin Briggs steps up to a county microphone alone against Vernon Ashby, and Tuesday depends strictly on whether ordinary neighbors pull on their raincoats and push turnout past forty-five percent. Not one clever move left for Halvorsen Manor to play.\n\n"
                "Her smile eases by half a degree into candid, clear-eyed stillness beneath the amber bedside lamp. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "sovereign_240_beat_six_month_threshold -> serene_244_beat_pre_ballot_parity"}, "Damian releases control over Tuesday's ballot into crisp HBO fade-to-black stillness beside unshielded Clara across 244 clean turns")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "radiant_236_beat_spring_rain_devotion -> serene_244_beat_pre_ballot_parity"}, "Unshielded Clara shares crisp HBO fade-to-black parity with Damian two nights before May 4")
                + "\n\n"
                "CLARA\n"
                "And look how light this house feels tonight anyway. Beatrice's glass holds English rain, Vivienne's heart-pine rafters stand plumb over Goochland limestone on her own budget, all eight harbors signed Tessa Whitmore's blue visitor book like equals, and Russell Dalton's wife walked the full Winesap lane on her own feet. Whatever Tuesday afternoon brings, nothing crooked owns this valley anymore.\n\n"
                "She rises smoothly onto her toes, meeting Damian's mouth in one slow, unhurried kiss wholly free of haste or armor. Drawing back half an inch, she reaches past his dark linen cuff, turns the brass door latch softly, and clicks the bedside lamp dark.\n\n"
                "CLARA\n"
                "Until seven-fifteen dawn, though, W-B-R-M, Vernon Ashby, and every ballot box in Bramwell County stay outside that oak latch. Leave tomorrow in the blossoms, Damian, and come to bed.\n\n"
                "Cool May moonlight washes quietly across dark oak floorboards as the room falls still.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "With 244 clean turns behind them, Monday morning brings Councilman Calvin Briggs's live 8:15 AM WBRM radio face-off against Blue Ridge Corridor Land Group chair Vernon Ashby.",
            "prompt": "How does Damian watch from WBRM's modest brick waiting lobby Monday morning while Calvin Briggs takes on Vernon Ashby live on county airwaves?",
        },
    }

    return [
        (move_305, beat_305),
        (move_306, beat_306),
        (move_307, beat_307),
        (move_308, beat_308),
    ]


def _build_chunk_22_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 309-312 (Live on WBRM, Six-Oh-Five at Bramwell Elementary, Forty-One Percent in the Squall, Fifty-Six Point Four Percent)."""

    # =========================================================================
    # BEAT 309: Live on WBRM (Monday, May 3, 2027 | 8:15 AM)
    # =========================================================================
    move_309 = (
        "Nine hours and fifty-five minutes across the fade-to-black to eight-fifteen crisp Monday "
        "morning inside the modest wood-paneled waiting lobby of WBRM AM/FM off Main Street, I "
        "stand motionless near the glass coffee table beside Henrik and unshielded Clara with both "
        "hands open and zero compulsion across two hundred and forty-five consecutive beats. "
        "Watching through soundproof studio glass beside Russell Dalton, retiring Clerk Walter "
        "Hollis, Senior Deputy Clerk Tessa Whitmore, and Isabel Morales holding her blinking red "
        "recorder as station host Marge Callahan opens the live county microphones between "
        "Councilman Calvin Briggs and Blue Ridge Corridor Land Group chairman Vernon Ashby, I keep "
        "my gaze cleanly off every unshielded mortal in the booth and let Main Street settle the "
        "airwaves."
    )
    beat_309: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 309,
            "scene_title": "Live on WBRM",
            "location_id": "loc_wbrm_radio_lobby",
            "in_world_timestamp": "2027-05-03T08:15:00Z",
            "in_world_day_label": "Monday, May 3, 2027 -- 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m from 2027-05-02T22:20:00Z to 2027-05-03T08:15:00Z (Monday morning, 21 hours 45 minutes before Tuesday May 4 polls open).",
            "why_cut_here": "Pays off Isabel's FCC scoop and Clyde Hensley's porch encounter live on county air: Calvin Briggs dismantles Vernon Ashby's 'Stay Home' campaign without a single supernatural assist, and Hensley calls in live shutting his tractor bays at noon Tuesday so his mechanics can vote.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Councilman Calvin Briggs wants Bramwell's radio listeners to hear Vernon Ashby explain his $18,400 'Stay Home' buy and Arthur Penn bank-board history; Ashby wants to paint the charter as confusing out-of-state red tape.",
                    "what_if_they_fail": "If Ashby's polished bank-board charm convinces rural commuters Tuesday is a waste of time, turnout stalls below 45%.",
                    "why_now": "Morning drive time Monday is the final county-wide broadcast window before polls open at 6:00 AM Tuesday.",
                },
                "value_charge_flip": "airwave_momentum: boycott_fear -> galvanized_local_turnout",
                "active_opposition_and_clock": "Vernon Ashby live on WBRM AM/FM pushing voter apathy 22 hours before polls open.",
                "someone_behaves_badly": "Vernon Ashby snaps sharply at station host Marge Callahan when she opens live caller line one and tries lecturing Calvin Briggs like a junior loan applicant before Clyde Hensley cuts his legs out live on air.",
            },
            "core_problem": "IS: Vernon Ashby is betting $18,400 and smooth county-bank polish can keep ordinary working voters home Tuesday. SHOULD: Expose the 45% quorum trick live on morning radio and let working neighbors speak back.",
            "pressure_and_dilemma": "Everything depends on Briggs holding his temper to straight facts and ordinary listeners caring enough to call in and show up.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_calvin_briggs": {
                    "knows": [
                        "Isabel's certified FCC file proved Vernon Ashby signed $18,400 in 'Stay Home May Fourth' radio buys",
                        "Ashby sat three years beside indicted Arthur Penn on the county lending board",
                        "Tessa Whitmore's Reciprocal Chancery Show-Cause Parity gives Bramwell direct Virginia court recourse",
                    ],
                    "falsely_believes": [
                        "That Clyde Hensley might still stay quiet until Election Day",
                    ],
                    "hides": [
                        "Butterflies sitting under a red ON AIR light for the first time in his life",
                    ],
                    "must_not_know": [
                        "Anything supernatural about Halvorsen Manor",
                    ],
                },
                "npc_vernon_ashby": {
                    "knows": [
                        "Under Virginia special referendum law, turnout below 45% kills the charter automatically and drops Vault One back into five-seat Town Council control",
                        "Flipping three council seats next autumn opens Mill Creek commercial buffer variances",
                    ],
                    "falsely_believes": [
                        "That rural listeners will tune out dry statute talk if he paints Pillar Three as an outside takeover",
                    ],
                    "hides": [
                        "Panic as Isabel's printed FCC receipts and Clyde Hensley's live call blow up his paid boycott",
                    ],
                    "must_not_know": [
                        "Anything about 1864 supernatural covenants",
                    ],
                },
            },
            "cause_and_effect": "Because Isabel printed WBRM's FCC invoices and Clyde Hensley read Tessa's plain-English sheet Sunday night -> Calvin Briggs traps Vernon Ashby live on morning radio and Hensley calls in shutting his tractor bays at noon Tuesday -> Ashby's paid stay-home narrative collapses across Bramwell County.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Beg listeners to vote Yes on the Tri-Pillar Constitution.",
                    "original_chosen_reaction": "Tell listeners straight on county air to vote Yes OR vote No on their own conscience, just never let $18,400 of Arthur Penn's old bank money buy their silence below forty-five percent.",
                    "new_light_reframe": "Elevates Briggs into a genuinely unforgettable small-town constitutionalist.",
                    "voice_fingerprint_check": "Plain Main Street ledger phrasing, direct punchy sentences, zero campaign fluff.",
                },
                {
                    "character_id": "npc_clyde_hensley",
                    "obvious_cliche_reaction": "Give a soaring patriotic monologue over the radio.",
                    "original_chosen_reaction": "Call in over noisy hydraulic compressor hum saying he read Tessa's two paragraphs cover to cover, is shutting his tractor bays from twelve to one tomorrow so his three mechanics can vote, and Ashby can shove his radio spots.",
                    "new_light_reframe": "Grounds civic awakening in grease, lunch hours, and real rural dignity.",
                    "voice_fingerprint_check": "Short blue-collar cadence, concrete shop schedule, blunt humor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "245 consecutive zero-compulsion turns; deep quiet enjoyment watching Calvin Briggs dismantle a crooked banker strictly with paper and spine.",
                    "whole_life_pressure": "Keeping complete quiet visibility behind studio glass so Vernon Ashby has zero target to point at.",
                    "sensory_perceptions": {
                        "sight": "Glowing red ON AIR bulb above soundproof glass, Vernon Ashby's manicured knuckles gripping a yellow legal pad, Calvin Briggs leaning squared over his foam mic.",
                        "hearing": "Crisp studio monitor speakers carrying Marge Callahan's warm Virginia drawl and Clyde Hensley's shop compressor humming on line one.",
                        "touch_and_kinesthetics": "Cool faux-wood lobby chair arm resting near empty hands.",
                        "smell": "Stale broadcast-room coffee and spring rain outside the parking lot.",
                        "taste": "Clean morning coffee.",
                    },
                    "triggered_memories": ["Listening to Leland Pruitt unravel under Isabel's bright broadcast cameras in November when compulsion was still in the room, contrasted with how much cleaner this wholly free room sounds."],
                    "emotions": {"surface_emotion": "quiet_amused_respect", "hidden_underlying_emotion": "profound_vindication_of_free_will"},
                    "needs": ["Hold zero interference as Vernon Ashby stalks out past the lobby glass"],
                    "intentions": "Watch the studio showdown finish clean and prepare for tomorrow's 6:00 AM opening bell.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Calm clarity taking over the instant he hears Ashby patronize rural listeners.",
                    "whole_life_pressure": "Hardware store opens at nine sharp; his nephew is unlocking the cash drawer.",
                    "sensory_perceptions": {
                        "sight": "Red studio timer counting down, Ashby's slick smile thinning across the desk.",
                        "hearing": "Clyde Hensley's familiar gravel voice crackling clear through his headphones.",
                        "touch_and_kinesthetics": "Worn stapled FCC sheet flat beneath his calloused palm.",
                        "smell": "Warm microphone foam and coffee.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Swearing on his hardware-store counter never to let Arthur Penn's circle treat Bramwell like a rubber stamp again."],
                    "emotions": {"surface_emotion": "razor_main_street_command", "hidden_underlying_emotion": "fierce_gratitude_for_clyde_calling_in"},
                    "needs": ["Pin Vernon Ashby to the 45% quorum math on live county air"],
                    "intentions": "Close with a clear call for every resident to read the ballot and turn out between six AM and seven PM Tuesday.",
                    "internal_monologue": "Thank you, Clyde. That single phone call from a tractor bay just buried eighteen thousand four hundred dollars of Roanoke slick talk.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure press-hound focus catching every syllable Ashby lets slip walking out of the booth.",
                    "whole_life_pressure": "Updating her five-paper online alert by nine-thirty sharp.",
                    "sensory_perceptions": {
                        "sight": "Vernon Ashby shoving out through the acoustic door red-necked and clipped.",
                        "hearing": "Studio speaker feeding Clyde Hensley's parting line cleanly onto her recorder.",
                        "touch_and_kinesthetics": "Warm metal clip of her press pass against her sleeve.",
                        "smell": "Old carpet and coffee.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Holding her blinking recorder three inches from Hannah Greer's lapel back in November frost."],
                    "emotions": {"surface_emotion": "cool_journalistic_edge", "hidden_underlying_emotion": "quiet_pride_in_her_fcc_pull"},
                    "needs": ["Get Vernon Ashby's direct on-the-record comment before he reaches his sedan"],
                    "intentions": "Intercept Ashby cleanly in the lobby strictly on journalistic authority.",
                    "internal_monologue": "Wait until Ashby steps through that door; I want his answer on why he sat beside Arthur Penn for three years right onto my morning update.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant quiet pride hearing Bramwell's own voices carry the charter into tomorrow morning.",
                    "whole_life_pressure": "Confirming tomorrow's dawn schedule beside Walter Hollis and Tessa Whitmore.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis beaming softly beside Tessa Whitmore as Clyde Hensley praises her two paragraphs on air.",
                        "hearing": "Russell Dalton letting out one short satisfied bark of laughter.",
                        "touch_and_kinesthetics": "Damian's steady shoulder calm two feet away.",
                        "smell": "Coffee and rain-washed asphalt outside.",
                        "taste": "Clean morning tea.",
                    },
                    "triggered_memories": ["Standing in Town Hall six months ago believing nobody in Bramwell could stand up to Richmond bank money without a trick."],
                    "emotions": {"surface_emotion": "warm_bright_poise", "hidden_underlying_emotion": "deep_love_for_this_town"},
                    "needs": ["Keep tomorrow's Election Day completely clean and uncoerced"],
                    "intentions": "Walk to Bramwell Elementary at six AM sharp tomorrow beside Walter Hollis and Tessa Whitmore.",
                    "internal_monologue": "Listen to Clyde Hensley on county radio. Nobody forced a single word out of his mouth, and it just turned the whole valley wide awake.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_cole_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steady county-law vigilance tracking both Election Day security and incoming Tuesday storm radar.",
                    "whole_life_pressure": "Coordinating county highway crews ahead of tomorrow afternoon's heavy squall forecast.",
                    "sensory_perceptions": {
                        "sight": "Weather radar band turning bright orange west of the Blue Ridge crest for Tuesday afternoon.",
                        "hearing": "Calvin Briggs's voice playing crisp over his cruiser cab radio.",
                        "touch_and_kinesthetics": "Cool steering wheel under steady hands.",
                        "smell": "Cruiser vinyl and pine air.",
                        "taste": "Thermos coffee.",
                    },
                    "triggered_memories": ["Swearing his permanent sheriff oath on the courthouse steps in clean daylight."],
                    "emotions": {"surface_emotion": "calm_professional_readiness", "hidden_underlying_emotion": "sharp_weather_concern_for_precincts_three_and_four"},
                    "needs": ["Keep all four county polling roads open and 40-foot markers spotless tomorrow"],
                    "intentions": "Place county chainsaw crews on standby before tomorrow's afternoon squall hits Ridge Hollow.",
                    "internal_monologue": "Calvin just won the radio war, yet that orange squall line headed over Ridge Hollow tomorrow afternoon is going to test every gravel hollow in this county.",
                    "offscreen_activity": "Listens to the WBRM debate from his patrol cruiser while verifying Virginia 40-foot polling markers at all four precincts and alerting county road maintenance about Tuesday afternoon's storm front.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. WBRM RADIO LOBBY - MORNING\n\n"
                "A red ON AIR lamp glows above soundproof glass. Inside the booth, station host MARGE CALLAHAN, fifty-two, moderates CALVIN BRIGGS opposite smooth former county-bank director VERNON ASHBY, sixty-one. In the lobby, unshielded CLARA, RUSSELL DALTON, CLERK HOLLIS, TESSA WHITMORE, HENRIK, ISABEL, and empty-handed Damian listen over studio speakers.\n\n"
                "VERNON ASHBY (V.O.)\n"
                "Nobody is hiding a thing, folks; we simply urge prudent taxpayers not to rush into an unamendable out-of-state charter on a quiet May Tuesday. Let elected local officials keep Bramwell simple!\n\n"
                "CALVIN BRIGGS (V.O.)\n"
                "Cut the slick bank-board smile, Vernon! Certified FCC invoices sitting right here show you paid eighteen thousand four hundred dollars telling rural precincts to stay home tomorrow strictly because Virginia law kills this ballot at forty-four percent turnout! You sat three years beside indicted Arthur Penn on the lending board, and dropping Vault One back to five council seats lets your rezoning PAC flip Mill Creek buffers with three November votes! "
                + sc("M", "person_or_agent", "npc_calvin_briggs", 25, {"social_relational": "dismantled_vernon_ashby_live_on_wbrm_air"}, "Councilman Calvin Briggs exposes Vernon Ashby's $18,400 turnout-suppression math live on WBRM AM/FM")
                + "\n\n"
                "VERNON ASHBY (V.O.)\n"
                "Now hold on, Marge, I did not drive over here to let a hardware clerk wave newspaper gossip...\n\n"
                "MARGE CALLAHAN (V.O.)\n"
                "Both mics stay live under FCC rules, Mr. Ashby, and line one is flashing from Bramwell Tractor Repair. Go ahead, Clyde!\n\n"
                "Hydraulic shop hum crackles clean through the lobby monitor as CLYDE HENSLEY speaks.\n\n"
                "CLYDE HENSLEY (V.O.)\n"
                "Morning, Marge! Tell Vernon Ashby I read Tessa Whitmore's two-paragraph Chancery Show-Cause clause cover to cover after supper, zero lawyer fog! Vote Yes or vote No on your own conscience, folks, yet I am shutting all three tractor bays at noon tomorrow so my mechanics can cast a ballot, and Roanoke money can shove its radio spots!\n\n"
                "RUSSELL DALTON lets out one short, bright bark of laughter beside Walter Hollis. Inside the booth, Ashby rips his headphones off the instant the red lamp clicks dark and stalks straight into the lobby.\n\n"
                "ISABEL\n"
                "On the record for my five-paper noon wire, Mr. Ashby: care to explain why your Roanoke PAC targeted low-turnout hollows instead of debating Tessa Whitmore's Chancery clause?\n\n"
                "VERNON ASHBY\n"
                "Keep your microphone out of my collar, Miss Morales! Tomorrow's rain forecast has plenty left to say about forty-five percent turnout before seven PM! "
                + sc("M", "person_or_agent", "npc_vernon_ashby", 25, {"emotional": "smooth_banker_polish -> rattled_weather_gamble"}, "Vernon Ashby retreats rattled from WBRM betting on Tuesday's storm forecast to depress turnout")
                + "\n\n"
                "Ashby pushes sharply out the brick door. TESSA WHITMORE checks her watch calmly beside Clara.\n\n"
                "TESSA WHITMORE\n"
                "Polls open at six AM sharp tomorrow at Bramwell Elementary, Walter. Let us lock our precinct tubs and let this county decide."
            )
        },
        "player_handoff": {
            "active_dilemma": "Calvin Briggs and live caller Clyde Hensley blew open Vernon Ashby's paid boycott on WBRM, yet Ashby's parting shot points straight at tomorrow's heavy May squall forecast threatening the 45% quorum.",
            "prompt": "How does Damian stand peacefully past the 40-foot electioneering line at Bramwell Elementary at 6:05 AM Tuesday as Election Day opens?",
        },
    }

    # =========================================================================
    # BEAT 310: Six-Oh-Five at Bramwell Elementary (Tuesday, May 4, 2027 | 6:05 AM)
    # =========================================================================
    move_310 = (
        "Twenty-one hours and fifty minutes later at six-oh-five crisp Tuesday dawn, May fourth, "
        "twenty-twenty-seven, I stand quietly beneath greening maples strictly outside Virginia's "
        "forty-foot electioneering line across from the brick doors of Bramwell Elementary School "
        "gymnasium beside Henrik and all eight silent transatlantic visitors with empty hands and "
        "zero compulsion across two hundred and forty-six consecutive beats. Watching unshielded "
        "Clara walk cleanly inside beside retiring thirty-year Clerk Walter Hollis and incoming "
        "Senior Deputy Clerk Tessa Whitmore to cast Walter's final ballot on Bramwell's roll as "
        "Russell Dalton's old green pickup brings four retired orchard neighbors up to the curb, I "
        "glance west toward dark slate storm clouds piling hard over the Blue Ridge crest while "
        "Sheriff Cole Harlan logs the opening count."
    )
    beat_310: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 310,
            "scene_title": "Six-Oh-Five at Bramwell Elementary",
            "location_id": "loc_bramwell_elementary_gym",
            "in_world_timestamp": "2027-05-04T06:05:00Z",
            "in_world_day_label": "Tuesday, May 4, 2027 -- 6:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 50 minutes",
            "calendar_check": "Advances monotonically +21h 50m from 2027-05-03T08:15:00Z to 2027-05-04T06:05:00Z (Tuesday, May 4, 2027 Election Day dawn; 12 hours 55 minutes until 7:00 PM polls close).",
            "why_cut_here": "Opens Election Day with real civic dignity -- Walter Hollis casting his final 30-year clerk-roll ballot beside Tessa Whitmore and Russell Dalton driving mountain neighbors voluntarily -- while planting the looming afternoon storm front that will create Beat 311's genuine 4:40 PM crisis.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bramwell's voters want an honest, unobstructed Election Day clearing 45% countywide turnout before 7:00 PM; dark western squall clouds threaten mountain hollow roads across Precincts Three and Four by mid-afternoon.",
                    "what_if_they_fail": "If heavy squalls cut off mountain precincts before supper, early morning enthusiasm stalls below 45% and Vault One falls back to five council seats.",
                    "why_now": "Tuesday May 4, 2027 -- the 90-day Article Twelve constitutional deadline -- has finally dawned.",
                },
                "value_charge_flip": "election_day_outlook: brisk_dawn_hope -> gathering_weather_shadow",
                "active_opposition_and_clock": "12 hours 55 minutes to 7:00 PM polls closing; severe afternoon mountain squall line converging on Precincts Three and Four.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Thirty-eight neighbors lined up before the 6:00 AM bell proves Calvin Briggs's WBRM broadcast worked, yet severe afternoon rain is rolling straight toward rural hollows. SHOULD: Keep all Halvorsen and visiting coastal hands strictly beyond the 40-foot line and trust county logistics and free citizens.",
            "pressure_and_dilemma": "Even with honest momentum at dawn, rural geography and severe weather can drop turnout three points below statutory quorum without a single illegal trick.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_clerk_hollis": {
                    "knows": [
                        "This is the final county ballot he casts while wearing Bramwell's 30-year clerk badge",
                        "Tessa Whitmore sealed all four precinct optical scanners spotless at 5:30 AM",
                    ],
                    "falsely_believes": [
                        "That morning enthusiasm alone might push county turnout past 45% by early afternoon",
                    ],
                    "hides": [
                        "Quiet lump of pride walking beside Tessa Whitmore across the gym threshold he guarded for thirty years",
                    ],
                    "must_not_know": [
                        "That a downed oak will cut off Ridge Hollow Road during the 3:00 PM squall",
                    ],
                },
                "npc_sheriff_cole_harlan": {
                    "knows": [
                        "38 voters stood outside Precinct One before the 6:00 AM bell",
                        "Heavy squall cells are forecast to cross Ridge Hollow between 1:00 PM and 5:00 PM",
                    ],
                    "falsely_believes": [
                        "That county highway crews alone will clear any downed branch quickly",
                    ],
                    "hides": [
                        "Real concern that Precincts Three and Four carry 40% of Bramwell's registered voters along narrow timber roads",
                    ],
                    "must_not_know": [
                        "Exact turnout percentage until Tessa's certified 4:30 PM bulletin posts",
                    ],
                },
            },
            "cause_and_effect": "Because Monday's WBRM showdown galvanized working voters -> 38 neighbors line up before 6:00 AM dawn as Walter Hollis casts his final clerk-roll ballot beside Tessa Whitmore -> Sheriff Harlan flags the incoming afternoon squall line setting up Beat 311's Ridge Hollow turnout crisis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Deliver a sentimental retirement speech outside the gym doors.",
                    "original_chosen_reaction": "Stick his crisp paper 'I Voted' sticker straight onto his worn wool lapel beside Tessa, crack a dry joke about Smith Mountain Lake bass waiting until Thursday, and walk back to his county annex tally desk.",
                    "new_light_reframe": "Honors Walter Hollis's understated thirty-year Virginia civil-service voice.",
                    "voice_fingerprint_check": "Dry, modest county-clerk warmth, zero grandstanding.",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "obvious_cliche_reaction": "Compare Virginia democracy loftily to British Parliament.",
                    "original_chosen_reaction": "Eye the dark slate clouds piling over the western ridge with a botanist's weather eye and remark dryly to Vivienne that English rain never respected an election schedule either.",
                    "new_light_reframe": "Grounds the visiting overseas ensemble naturally in the physical stakes of the scene.",
                    "voice_fingerprint_check": "Crisp English field-botanist wit, concise and observant.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "246 consecutive clean turns; serene quiet standing beneath wet maples watching ordinary citizens walk freely into a school gym.",
                    "whole_life_pressure": "Respecting Virginia's 40-foot polling line strictly through all thirteen voting hours.",
                    "sensory_perceptions": {
                        "sight": "Crisp morning line of 38 coats outside brick double doors, Walter Hollis patting his oval sticker beside Tessa Whitmore, dark blue-black cloud deck rolling past the Blue Ridge crest.",
                        "hearing": "Russell Dalton's green pickup door clunking shut, schoolyard flagpole halyard tapping aluminum in rising wind.",
                        "touch_and_kinesthetics": "Cool pre-storm breeze brushing his collar, hands resting relaxed in his pockets.",
                        "smell": "Wet maple leaves, ozone ahead of rain, fresh bakery bread from Main Street.",
                        "taste": "Clean dawn coffee.",
                    },
                    "triggered_memories": ["Standing on wet stone outside the Founders' Archive six months ago never imagining a school gym at six AM would carry more weight than any parlor in Europe."],
                    "emotions": {"surface_emotion": "quiet_watchful_steadiness", "hidden_underlying_emotion": "deep_gratitude_for_walter_hollis"},
                    "needs": ["Keep complete non-interference through all thirteen hours of voting"],
                    "intentions": "Greet Clara as she exits the gym, hear Sheriff Harlan's weather brief, and wait cleanly at the Courthouse tally rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet fulfillment casting his final ballot as Bramwell's County Clerk.",
                    "whole_life_pressure": "Monitoring all four precinct seal logs at the Courthouse Annex until 7:00 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Clean optical-scan counter clicking past forty before six-fifteen, Tessa walking beside him with steady focus.",
                        "hearing": "Neighbors calling warm good-mornings across the brick walk.",
                        "touch_and_kinesthetics": "Worn brass clerk-desk key reassuring against his trouser pocket.",
                        "smell": "Gymnasium floor wax and spring rain coming down the valley.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Casting his first clerk ballot in this same elementary gym thirty springs ago."],
                    "emotions": {"surface_emotion": "modest_county_pride", "hidden_underlying_emotion": "tender_farewell_to_his_desk"},
                    "needs": ["Keep election certification spotless from opening bell to final tape"],
                    "intentions": "Return to the Courthouse Annex tally desk with Tessa and watch Precincts Three and Four against the storm.",
                    "internal_monologue": "Thirty years of county rolls, and thirty-eight folks standing in the damp before six-oh-five. Tessa is going to guard this desk proud.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Bright quiet joy dropping her single ordinary citizen ballot into the optical scanner -- equal to every neighbor in Bramwell.",
                    "whole_life_pressure": "Watching the darkening western sky over Precincts Three and Four.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik smiling softly across the forty-foot maple curb beside Beatrice, Vivienne, Margaret, and Graham.",
                        "hearing": "Russell Dalton greeting elderly orchard neighbors stepping off his tailgate.",
                        "touch_and_kinesthetics": "Paper 'I Voted' sticker light over her wool blazer, throat completely clear and unshielded.",
                        "smell": "Ozone, wet brick, and spring grass.",
                        "taste": "Cool morning air.",
                    },
                    "triggered_memories": ["Standing in Town Hall realizing hereditary custodianship had to end so every neighbor held equal voice."],
                    "emotions": {"surface_emotion": "bright_civic_calm", "hidden_underlying_emotion": "watchful_respect_for_the_coming_squall"},
                    "needs": ["Support Walter and Tessa cleanly from behind the public tally rope"],
                    "intentions": "Walk back toward Courthouse Square with Damian and Henrik while the morning surge holds.",
                    "internal_monologue": "One plain vote in the same box as Russell Dalton and Walter Hollis. No surname privilege, just a neighbor.",
                },
                {
                    "character_id": "npc_sheriff_cole_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp rural-law instinct reading the western cloud line.",
                    "whole_life_pressure": "Two county deputies patrolling four polling stations plus highway tree hazards.",
                    "sensory_perceptions": {
                        "sight": "Heavy slate cloud wall rolling east across the Blue Ridge crest.",
                        "hearing": "Channel One dispatch confirming all four precinct doors unlocked on time at six sharp.",
                        "touch_and_kinesthetics": "Cool raindrop landing on the back of his wrist.",
                        "smell": "Approaching mountain rain.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Clearing wind-felled oaks off Ridge Hollow Road during spring squalls back when he was a rookie deputy."],
                    "emotions": {"surface_emotion": "steady_operational_vigilance", "hidden_underlying_emotion": "genuine_concern_about_afternoon_turnout"},
                    "needs": ["Keep Precincts Three and Four passable if trees come down"],
                    "intentions": "Stage road crews near Ridge Hollow and keep Channel One clean all day.",
                    "internal_monologue": "Great six AM crowd, yet that western cloud deck is heavy. If an oak drops across Ridge Hollow at three o'clock, forty-five percent gets awfully tight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_calvin_briggs",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged rural grit greeting early hardware customers with voting reminders.",
                    "whole_life_pressure": "Running his Main Street hardware counter while tracking precinct turnout bulletins.",
                    "sensory_perceptions": {
                        "sight": "Neighbors streaming past his store window with oval stickers on their jackets.",
                        "hearing": "WBRM playing the last paid Vernon Ashby spot before sunrise.",
                        "touch_and_kinesthetics": "Cold brass door bolt sliding open on Main Street.",
                        "smell": "Pine lumber and nail kegs.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Hearing Clyde Hensley call in live on WBRM yesterday morning."],
                    "emotions": {"surface_emotion": "focused_determination", "hidden_underlying_emotion": "quiet_anxiety_about_afternoon_rain"},
                    "needs": ["Get afternoon shift workers and hollow families to the polls before seven PM"],
                    "intentions": "Keep two rain slickers behind his counter ready if afternoon storms slow turnout.",
                    "internal_monologue": "Morning surge looks real, yet afternoon rain kills rural turnout faster than any banker's ad. Keeping my slickers by the register.",
                    "offscreen_activity": "Casts his ballot at Precinct One at 6:02 AM, opens his Main Street hardware store on schedule, and sets two yellow rain slickers beside his truck keys in case afternoon storms hit.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BRAMWELL ELEMENTARY GYMNASIUM - DAWN\n\n"
                "Dark slate storm clouds build west over the Blue Ridge crest. Strictly past Virginia's forty-foot maple curb stand empty-handed Damian, HENRIK, VIVIENNE HARGRAVE, BEATRICE ASHWORTH, MARGARET FENWICK, ELEANOR MARSH, and GRAHAM PINCKNEY. Unshielded CLARA exits the brick doors beside CLERK WALTER HOLLIS and TESSA WHITMORE as RUSSELL DALTON parks his old green pickup with four orchard neighbors.\n\n"
                "CLERK HOLLIS\n"
                "Final ballot cast under thirty years of Bramwell clerk ink, Clara! Optical scanner clicked past forty before six-oh-five, and not one smudged line on the roll. Bass boat stays hitched for Smith Mountain Lake until Thursday morning; right now Tessa and I hold the Annex tally room clean until seven PM sharp. "
                + sc("M", "person_or_agent", "npc_clerk_hollis", 25, {"emotional": "quiet_thirty_year_civil_service_authority -> fulfilled_final_ballot_grace"}, "Retiring 30-year Clerk Walter Hollis casts his final clerk-roll ballot side-by-side with Tessa Whitmore")
                + "\n\n"
                "TESSA WHITMORE\n"
                "All four precincts reported doors unlocked on time at six sharp, Walter. Zero campaign signs inside forty feet, and every visiting harbor respected our curb without a murmur.\n\n"
                "RUSSELL DALTON waves warmly from his truck door as his four neighbors stroll inside on their own feet.\n\n"
                "RUSSELL DALTON\n"
                "No manor gas in this tank, Walter! Just four folks from Mill Creek hollow who heard Calvin Briggs and Clyde Hensley on W-B-R-M yesterday and refused to let Vernon Ashby decide their Tuesday!\n\n"
                "SHERIFF COLE HARLAN steps calmly over from his idling cruiser, tipping his hat toward the darkening western ridge as rising wind snaps the schoolyard flagpole rope.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Strong dawn crowd, Clara, thirty-eight lined up before the bell. Still, keep your eyes on that slate wall coming over the Blue Ridge crest: heavy spring squalls hit Precincts Three and Four between one and five PM. Forty percent of our county roll lives up those narrow timber hollows. I already put county road saws on Channel One standby.\n\n"
                "BEATRICE ASHWORTH tilts her chin calmly toward the western clouds beside Vivienne.\n\n"
                "BEATRICE ASHWORTH\n"
                "English rain never respected a schedule either, Sheriff. Still, Kent's north glass holds tight today, and those thirty-eight Virginia coats did not wait on sunshine.\n\n"
                "GRAHAM PINCKNEY\n"
                "Twelve hours and fifty-five minutes until seven PM, Miss Reid. Charleston stands quiet behind the maple line until Bramwell's voters finish speaking.\n\n"
                "CLARA\n"
                "One plain citizen vote in the same box as Russell Dalton and Walter Hollis, Damian. Twelve hours left; let us stay clean behind the Courthouse rope and watch how this valley answers the storm."
            )
        },
        "player_handoff": {
            "active_dilemma": "Strong dawn turnout meets a darkening western squall line aiming directly at rural Precincts Three and Four ahead of 7:00 PM closing.",
            "prompt": "How does Damian hold 247 consecutive clean turns at 4:40 PM when the afternoon squall drops an oak limb across Ridge Hollow Road and county turnout stalls at 41.2% with just over two hours left?",
        },
    }

    # =========================================================================
    # BEAT 311: Forty-One Percent in the Squall (Tuesday, May 4, 2027 | 4:40 PM)
    # ACT IV CRISIS / ALL-IS-LOST TENSION!
    # =========================================================================
    move_311 = (
        "Ten hours and thirty-five minutes later at four-forty driving-rain Tuesday afternoon inside "
        "the echoing marble lobby of Bramwell Courthouse -- two hours and twenty minutes before "
        "seven PM polls close -- I stand utterly still beside Henrik and unshielded Clara behind "
        "the velvet public tally rope with both hands open at my sides and zero compulsion across "
        "two hundred and forty-seven consecutive beats. Watching Tessa Whitmore pin the certified "
        "four-thirty county turnout bulletin reading forty-one-point-two percent onto the cork "
        "board -- still three-point-eight points shy of Virginia's mandatory forty-five percent "
        "quorum after a squall-felled oak limb sealed Ridge Hollow Road -- I lock every old "
        "century-deep shortcut cold in my throat while rain lashes Main Street outside and Eleanor "
        "Marsh turns taut beside Sheriff Cole Harlan's crackling Channel One radio."
    )
    beat_311: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 311,
            "scene_title": "Forty-One Percent in the Squall",
            "location_id": "loc_bramwell_courthouse_lobby",
            "in_world_timestamp": "2027-05-04T16:40:00Z",
            "in_world_day_label": "Tuesday, May 4, 2027 -- 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 35 minutes",
            "calendar_check": "Advances monotonically +10h 35m from 2027-05-04T06:05:00Z to 2027-05-04T16:40:00Z (Tuesday afternoon, 2 hours 20 minutes before 7:00 PM polls close).",
            "why_cut_here": "Delivers the genuine Act IV Crisis / All-Is-Lost crucible: 41.2% turnout with 2h20m left and Ridge Hollow Road cut off by a storm-felled oak, testing Damian's 247-beat honor streak one last time before ordinary mortals (Sheriff Harlan, Russell Dalton, Clyde Hensley, Calvin Briggs) answer the storm with chainsaws, tow chains, and rain slickers.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bramwell's citizens want Ridge Hollow Road reopened and shift-change voters into Precincts Three and Four before 7:00 PM so turnout clears 45.0%; driving squall rain and a downed oak threaten to trap 250 hollow voters until after closing bell.",
                    "what_if_they_fail": "Turnout freezes at 43-44%, voiding the entire Tri-Pillar Constitution and Seven-House Reciprocal Chancery Parity automatically under Virginia Special Referendum Code.",
                    "why_now": "4:30 PM certified turnout reads 41.2%, leaving just 140 minutes before Virginia locks the ballot boxes at 7:00 PM sharp.",
                },
                "value_charge_flip": "referendum_survival: cruising_morning -> razor_edge_41_2_crisis",
                "active_opposition_and_clock": "41.2% turnout (3.8 points shy of 45.0% statutory quorum) with Ridge Hollow Road blocked by a storm-felled oak; 2 hours 20 minutes to 7:00 PM.",
                "someone_behaves_badly": "Eleanor Marsh snaps tautly in the courthouse lobby that 163 years of coastal law are bleeding out over a fallen tree while Tessa Whitmore cuts her off sharply to protect impartial county procedure.",
            },
            "core_problem": "IS: Nature and bad timing hand Vernon Ashby the exact sub-45% stall he bet on, sitting 3.8 points shy of quorum with 140 minutes left. SHOULD: Refuse every supernatural shortcut and let Bramwell's real civic backbone clear its own road in the rain.",
            "pressure_and_dilemma": "One quiet glance from Damian at three lingering Main Street shopkeepers or a county dispatcher would nudge numbers past 45% in ten minutes -- and permanently rot 247 clean turns from the inside out.",
            "active_triggers_and_rules_audit": _audit_triggers(SEVEN_START),
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "4:30 PM turnout stands at 41.2%, 3.8 points short of Virginia's mandatory 45% quorum",
                        "Precincts Three and Four have been throttled since 3:05 PM by a downed oak on Ridge Hollow Road",
                    ],
                    "falsely_believes": [
                        "That county road crews will move too slowly in heavy rain to reopen Ridge Hollow before shift workers give up and stay home",
                    ],
                    "hides": [
                        "Rare, genuine fear watching 163 years of seven-harbor work come down to a wet afternoon storm",
                    ],
                    "must_not_know": [
                        "That Clyde Hensley and Russell Dalton are already rolling heavy tow chains up Ridge Hollow right behind County Crew Two",
                    ],
                },
                "npc_sheriff_cole_harlan": {
                    "knows": [
                        "County Highway Crew Two cleared the east lane approach five minutes ago and is cutting the main trunk on Channel One",
                        "Russell Dalton and Clyde Hensley volunteered two four-wheel-drive farm trucks and tow chains strictly under public-safety traffic control",
                    ],
                    "falsely_believes": [
                        "That Vernon Ashby is sitting dry at home counting on the squall to keep Precinct Four under 44%",
                    ],
                    "hides": [
                        "Fierce pride in his county neighbors refusing to quit in pouring May rain",
                    ],
                    "must_not_know": [
                        "What exact final turnout percentage will emerge once polls close at seven",
                    ],
                },
            },
            "cause_and_effect": "Because Tuesday's squall dropped an oak across Ridge Hollow Road stalling 4:30 PM turnout at 41.2% -> Eleanor Marsh snaps in real fear while Damian holds 247 clean turns without lifting a finger -> Sheriff Harlan, county saw crews, Russell Dalton, Clyde Hensley, and rain-slickered Calvin Briggs surge out into the storm to clear the road and keep Precincts Three and Four open through 7:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Stay serenely confident that democracy always prevails.",
                    "original_chosen_reaction": "Crack her glacial Baltimore composure for five raw seconds snapping that 163 years of seven-harbor law are bleeding out at 41.2% behind one wet oak tree -- giving Tessa Whitmore and Clara a real human crisis to answer.",
                    "new_light_reframe": "Makes the 45% quorum peril feel viscerally real and unguaranteed.",
                    "voice_fingerprint_check": "Clipped, formidable Baltimore executive edge fraying briefly under genuine stakes.",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Wait indoors nervously checking turnout bulletins.",
                    "original_chosen_reaction": "Pull on two yellow hardware-store rain slickers right in the courthouse vestibule, tell Eleanor Marsh to keep her Baltimore coat dry, and stride back into the pouring rain to stand clear outside the 40-foot line reminding shift workers the doors stay open until seven sharp.",
                    "new_light_reframe": "Proves Main Street leadership is built on wet boots, not speeches.",
                    "voice_fingerprint_check": "Blunt, weather-hardened Appalachian action.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "247 consecutive clean turns tested by genuine helplessness; old predatory instinct flares for one heartbeat looking at 41.2% before settling cleanly back behind open empty hands.",
                    "whole_life_pressure": "Watching the big brass courthouse lobby clock tick past 4:42 PM with rain hammering the tall glass.",
                    "sensory_perceptions": {
                        "sight": "Red marker digits '41.2%' pinned crisp under cork glass, dripping yellow rain slickers across wet marble, Eleanor Marsh's gloved fingers tense around her umbrella handle.",
                        "hearing": "Driving rain pounding courthouse skylights and Sheriff Harlan's Channel One radio crackling with chainsaws up Ridge Hollow.",
                        "touch_and_kinesthetics": "Cool marble pillar steady behind his shoulders, both hands deliberately open and motionless.",
                        "smell": "Wet wool, pine resin carried off soaked boots, ozone.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Standing silent at the rear rail of Bramwell Town Hall in November letting Clara speak 'Close the ledger' when losing felt one breath away."],
                    "emotions": {"surface_emotion": "iron_still_restraint", "hidden_underlying_emotion": "fierce_silent_respect_for_wet_boots"},
                    "needs": ["Hold zero compulsion through the final 140 minutes no matter how close 45% runs"],
                    "intentions": "Stand steady beside unshielded Clara and let Bramwell's neighbors win or lose their own road free.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of guarding seven fragile coastal treaties surge up seeing 41.2% pinned on cork.",
                    "whole_life_pressure": "Seven harbor boards waiting on her evening wire.",
                    "sensory_perceptions": {
                        "sight": "Thick rain sheeting down Main Street bricks, nearly empty sidewalk.",
                        "hearing": "Tessa Whitmore's sharp civil-service rebuke cutting cleanly across her alarm.",
                        "touch_and_kinesthetics": "Tight leather handle of her folded umbrella.",
                        "smell": "Wet marble and rain.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Watching Dominion Clearinghouse nearly bleed December seventh past midnight by sheer clock stall."],
                    "emotions": {"surface_emotion": "taut_institutional_alarm", "hidden_underlying_emotion": "fear_of_losing_to_apathy_and_rain"},
                    "needs": ["See Ridge Hollow Road reopened before five-thirty shift change"],
                    "intentions": "Check herself cleanly under Tessa's boundary and hold her seat silently.",
                    "internal_monologue": "Forty-one point two percent with two hours left. If Vernon Ashby beats seven historic harbors because one red oak fell across a gravel road, I will scream.",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Impartial Virginia clerk discipline holds rock-steady even while her own nine-year work hangs on the storm.",
                    "whole_life_pressure": "Logging 5:30 PM precinct phone checks without showing a shred of partisan tilt.",
                    "sensory_perceptions": {
                        "sight": "Fresh pushpin anchoring the 4:30 PM sheet dead square.",
                        "hearing": "Channel One radio buzzing on Sheriff Harlan's shoulder.",
                        "touch_and_kinesthetics": "Dry linen sleeve crisp against her clipboard.",
                        "smell": "Corkboard and rain.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Walter Hollis telling her a county clerk never roots aloud while ballots are still open."],
                    "emotions": {"surface_emotion": "cool_impartial_steel", "hidden_underlying_emotion": "quiet_pride_hearing_russell_and_clyde_on_channel_one"},
                    "needs": ["Keep courthouse tally administration 100% by Virginia statute"],
                    "intentions": "Check Eleanor Marsh's outburst cleanly and hold the Election Board room until 7:00 PM.",
                    "internal_monologue": "Forty-one point two is what the machines say, so forty-one point two goes on the cork. Nobody bends county procedure on my watch.",
                },
                {
                    "character_id": "npc_sheriff_cole_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Total public-safety clarity -- clearing a blocked county road on Election Day is lawful duty, zero favoritism.",
                    "whole_life_pressure": "Keeping traffic moving safely past soaked ditch shoulders up Ridge Hollow.",
                    "sensory_perceptions": {
                        "sight": "Rain streaming off his broad hat brim onto marble.",
                        "hearing": "County Crew Two reporting the main oak trunk halfway bucked on Channel One.",
                        "touch_and_kinesthetics": "Wet radio cord clipped firm to his shoulder.",
                        "smell": "Rain and chainsaw two-stroke oil from outside.",
                        "taste": "Rainwater.",
                    },
                    "triggered_memories": ["Logging every county action openly on Channel One since his first night beside the boxwood hedge."],
                    "emotions": {"surface_emotion": "calm_command", "hidden_underlying_emotion": "warm_pride_in_bramwell_grit"},
                    "needs": ["Reopen both lanes of Ridge Hollow Road before five PM shift traffic"],
                    "intentions": "Confirm road clearance on open Channel One and escort Precinct Four's ballot transfer safely at seven.",
                    "internal_monologue": "County Crew Two plus Clyde Hensley's tow chain and Russell Dalton's pickup. Ridge Hollow opens inside ten minutes.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Feels Damian's iron stillness two feet beside her -- knows without asking how loudly 41.2% tested his old instincts, and loves him fiercely for leaving both hands empty.",
                    "whole_life_pressure": "Two hours and twenty minutes until polls lock.",
                    "sensory_perceptions": {
                        "sight": "Calvin Briggs buttoning his yellow rain slicker right beside the brass doors.",
                        "hearing": "Chainsaws clearing Ridge Hollow over Harlan's shoulder radio.",
                        "touch_and_kinesthetics": "Warm steady pulse at her unshielded wrist.",
                        "smell": "Wet wool and limestone.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on the veranda in October watching Damian choose the hard road under Martha's nose."],
                    "emotions": {"surface_emotion": "steady_unflinching_grace", "hidden_underlying_emotion": "fierce_gratitude_for_damian_and_her_neighbors"},
                    "needs": ["Hold faith in Bramwell's shift-change voters coming through the rain"],
                    "intentions": "Stand beside Damian and Walter Hollis until the 7:00 PM bell rings.",
                    "internal_monologue": "Two hundred forty-seven clean turns, forty-one point two percent in pouring rain, and not one shortcut touched. Look at Calvin Briggs pulling on his yellow slicker.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn mountain neighborliness fueled by sheer dislike of being beat by a storm or a banker.",
                    "whole_life_pressure": "Soaked flannel sticking to his ribs while hooking Clyde Hensley's heavy log chain.",
                    "sensory_perceptions": {
                        "sight": "Splintered white-oak crown sliding cleanly off wet Ridge Hollow asphalt behind Hensley's winch.",
                        "hearing": "County saws roaring and six pickup horns honking gratefully behind the flare line.",
                        "touch_and_kinesthetics": "Heavy wet iron chain biting through thick work gloves.",
                        "smell": "Fresh-cut oak sap, mud, and diesel.",
                        "taste": "Cold May rain.",
                    },
                    "triggered_memories": ["Clearing storm windfall off his Winesap lane after autumn gales."],
                    "emotions": {"surface_emotion": "soaked_grinning_grit", "hidden_underlying_emotion": "fierce_neighbor_pride"},
                    "needs": ["Get both lanes of Ridge Hollow moving before five o'clock factory shifts hit the road"],
                    "intentions": "Drag the last limb into the ditch so Precincts Three and Four flood open before seven.",
                    "internal_monologue": "There she clears! Six trucks already queued behind the flares heading straight for the schoolhouse!",
                    "offscreen_activity": "Works alongside Clyde Hensley and County Highway Crew Two in pouring rain using farm tow chains to haul the storm-felled oak completely clear of Ridge Hollow Road by 4:48 PM.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL COURTHOUSE LOBBY - LATE AFTERNOON\n\n"
                "Driving rain lashes tall glass. Behind the velvet tally rope stand empty-handed Damian, HENRIK, unshielded CLARA, ELEANOR MARSH, GRAHAM PINCKNEY, VIVIENNE HARGRAVE, and BEATRICE ASHWORTH as TESSA WHITMORE pins the 4:30 PM sheet reading '41.2%' onto cork beside CLERK HOLLIS and rain-soaked SHERIFF COLE HARLAN.\n\n"
                "ELEANOR MARSH\n"
                "Forty-one point two percent with two hours and twenty minutes left?! A hundred sixty-three years of seven-harbor treaties are bleeding out because one wet oak fell across Ridge Hollow Road! Somebody get those road crews moving before shift workers turn straight home!\n\n"
                "TESSA WHITMORE\n"
                "Lower your voice inside a Virginia polling annex, Miss Marsh! County clerks post exact optical totals without favoring a single outcome, and nobody pushes county staff out of turn behind my rope! "
                + sc("M", "person_or_agent", "npc_eleanor_marsh", 25, {"emotional": "taut_institutional_alarm -> chastened_respectful_silence"}, "Tessa Whitmore checks Eleanor Marsh's rare outburst inside the courthouse tally lobby")
                + "\n\n"
                "Marsh pulls her breath back sharp and bows her head one crisp inch in apology. Harlan's shoulder radio crackles bright over roaring rain.\n\n"
                "COUNTY CREW TWO (V.O.)\n"
                "Channel One to Sheriff Harlan: Ridge Hollow main trunk bucked clean! Tractor mechanic Clyde Hensley hooked his winch chain beside Russell Dalton's pickup under your deputy's flares, both lanes rolling clear in two minutes, and there are fourteen farm trucks already lined up behind us heading straight for Precincts Three and Four!\n\n"
                "SHERIFF COLE HARLAN\n"
                "Copy clear on open Channel One, Crew Two! Log both lanes open at four-forty-three PM under public-safety code, zero county favoritism, clear roads for every citizen heading to vote! "
                + sc("W", "location", "loc_bramwell_courthouse_lobby", 25, {"atmosphere": "41_2_squall_crisis -> ridge_hollow_cleared_shift_surge"}, "Ridge Hollow Road reopens under open Channel One public-safety clearance as Precinct Three and Four trucks roll toward the polls")
                + "\n\n"
                "By the brass vestibule doors, CALVIN BRIGGS buttons a dripping yellow hardware-store rain slicker straight up to his chin and grabs a second off the bench.\n\n"
                "CALVIN BRIGGS\n"
                "Keep your Baltimore wool dry, Miss Marsh! Five o'clock mill shift lets out in eighteen minutes, and Vernon Ashby is sitting dry in his den praying rain keeps working folks in their kitchens. Me and Walter's retired church ushers are holding umbrellas strictly outside the forty-foot paint at Precincts One and Two so nobody slips on wet brick before seven PM sharp!\n\n"
                "Briggs pushes straight back out into the squall. CLARA glances softly at Damian's motionless open palms across two hundred forty-seven clean turns.\n\n"
                "CLARA\n"
                "Not one forced eye, Damian, not one ridge-house dollar, just chainsaws, tow chains, and yellow slickers in May rain. Two hours and twenty minutes left; let Bramwell finish this free."
            )
        },
        "player_handoff": {
            "active_dilemma": "Ridge Hollow Road is open and rain-soaked neighbors are surging into Precincts Three and Four before the 7:00 PM bell, leaving Bramwell Crossing's entire 163-year constitutional fate inside four sealed optical-scan boxes.",
            "prompt": "How does Damian stand silently inside packed Bramwell Town Hall at 8:50 PM as Walter Hollis and Tessa Whitmore read the certified Tuesday night ballot tally aloud?",
        },
    }

    # =========================================================================
    # BEAT 312: Fifty-Six Point Four Percent (Tuesday, May 4, 2027 | 8:50 PM)
    # GRAND BALLOT CLIMAX -- RETIRES 2 SEASON 5 TRIGGERS TO EXPIRED!
    # =========================================================================
    move_312 = (
        "Four hours and ten minutes later at eight-fifty clear, starlit Tuesday night inside "
        "packed Bramwell Town Hall -- one hour and fifty minutes after seven PM polls locked and "
        "all four precincts completed hand-verified optical-scan certification -- I stand utterly "
        "motionless along the rear oak rail beside Henrik, Vivienne Hargrave, and all eight "
        "converging transatlantic harbors with empty hands and zero compulsion across two hundred "
        "and forty-eight consecutive beats. Watching damp-coated neighbors, Russell Dalton, Clyde "
        "Hensley, Councilman Calvin Briggs, Mayor Genevieve Odom, Sheriff Cole Harlan, Martin "
        "Galloway, and Isabel Morales on the press bench fall dead silent as retiring Clerk Walter "
        "Hollis and incoming Senior Deputy Clerk Tessa Whitmore step together to the brass lectern "
        "carrying the final certified county sheet, I meet unshielded Clara's calm gaze across the "
        "room as Bramwell Crossing renders its free verdict."
    )
    beat_312: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 312,
            "scene_title": "Fifty-Six Point Four Percent",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2027-05-04T20:50:00Z",
            "in_world_day_label": "Tuesday, May 4, 2027 -- 8:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 10 minutes",
            "calendar_check": "Advances monotonically +4h 10m from 2027-05-04T16:40:00Z to 2027-05-04T20:50:00Z (Tuesday night, 1h 50m after 7:00 PM polls closed; all 4 precincts hand-verified).",
            "why_cut_here": "Delivers the hard-won, 100% realistic rural-democracy climax: 56.4% verified turnout (clearing Virginia's 45.0% quorum by 11.4 points!) and 62.8% YES (1,214 votes) vs 37.2% NO (719 honest dissenting votes), cleanly retiring `trg_may4_bramwell_centennial_ballot_reckoning` and `trg_bramwell_council_vault_one_plebiscite` to `expired`!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bramwell Crossing, all eight transatlantic harbors, Walter Hollis, and Clara await certified proof that free citizens cleared Virginia's 45% quorum and ratified the amended Tri-Pillar Constitution.",
                    "what_if_they_fail": "If turnout missed 45% or No carried the majority, Vault One reverts tonight to five-seat Town Council capture.",
                    "why_now": "All four county precincts just completed dual-signed optical-scan and paper-tape verification at 8:46 PM.",
                },
                "value_charge_flip": "constitutional_fate: 41_2_storm_peril -> 56_4_turnout_62_8_yes_ratified",
                "active_opposition_and_clock": "Blue Ridge Corridor Land Group's $18,400 WBRM stay-home blitz and afternoon squall conclusively defeated by free citizen votes; 13 hours 10 minutes to Judge Arthur Halstead's Wednesday 10:00 AM Chancery certification sitting.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Four sealed county boxes hold the uncoerced verdict of a real Virginia rural county after six months of daylight. SHOULD: Honor BOTH the 1,214 Yes votes and the 719 honest No votes equally under Virginia law and advance to Wednesday morning's judicial Chancery Lock.",
            "pressure_and_dilemma": "Even in victory, real democracy means respecting 37.2% dissenting neighbors rather than celebrating fairy-tale unanimity.",
            "active_triggers_and_rules_audit": _audit_triggers(
                SEVEN_START,
                {
                    "trg_may4_bramwell_centennial_ballot_reckoning": (
                        "expired_explicitly",
                        "PERMANENTLY RETIRED AT BEAT 312: Verified 56.4% county turnout clears Virginia's 45.0% statutory quorum and delivers 62.8% YES (1,214) to 37.2% NO (719) wholly uncoerced, defeating Blue Ridge Corridor Land Group's $18,400 WBRM stay-home blitz.",
                    ),
                    "trg_bramwell_council_vault_one_plebiscite": (
                        "expired_explicitly",
                        "PERMANENTLY RETIRED AT BEAT 312: Councilman Calvin Briggs's 45-day Article Twelve Public Plebiscite concludes cleanly in full daylight, permanently preventing Vault One default to five-seat partisan council control.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "Certified county turnout is 56.4% (1,933 verified ballots out of 3,427 registered Bramwell County voters)",
                        "Final tally is 1,214 YES (62.8%) to 719 NO (37.2%), clearing both the 45.0% statutory quorum and majority ratification cleanly",
                        "Senior Circuit Judge Arthur Halstead opens Hearing Room One at 10:00 AM sharp tomorrow for formal Chancery Supermajority Lock certification",
                    ],
                    "falsely_believes": [
                        "That Walter Hollis might choke up halfway through reading the final line",
                    ],
                    "hides": [
                        "Deep quiet joy knowing her two-paragraph Reciprocal Chancery clause helped bring Bramwell's voters together",
                    ],
                    "must_not_know": [
                        "Nothing concealed; every precinct tape is pinned publicly in the foyer",
                    ],
                },
                "npc_calvin_briggs": {
                    "knows": [
                        "56.4% turnout crushed Vernon Ashby's 44% boycott gamble",
                        "719 neighbors voted No honestly, and their right to scrutinize every pillar stands protected under Tessa's Chancery Show-Cause clause",
                    ],
                    "falsely_believes": [
                        "That Mayor Odom might still try to pull him into a glossy unity photo before midnight",
                    ],
                    "hides": [
                        "Immense quiet pride in his town showing up soaked to the knees after five o'clock",
                    ],
                    "must_not_know": [
                        "Anything supernatural about Halvorsen Manor",
                    ],
                },
            },
            "cause_and_effect": "Because Ridge Hollow reopened at 4:43 PM and shift-change neighbors poured through the rain until 7:00 PM -> Walter Hollis and Tessa Whitmore certify 56.4% turnout and 62.8% YES (1,214 to 719) -> Both May 4 ballot triggers retire permanently to expired and Judge Arthur Halstead sets 10:00 AM Wednesday for formal Virginia Chancery Lock certification.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Cheer wildly and hug Damian or Mayor Odom in front of the cameras.",
                    "original_chosen_reaction": "Rise calmly in his damp jacket, explicitly honor the 719 neighbors who voted No as equal taxpayers under Tessa's Chancery clause, and tell Isabel on the record Vernon Ashby just wasted $18,400 betting against Bramwell Crossing.",
                    "new_light_reframe": "Grounds the series climax in authentic, unsentimental HBO civic realism.",
                    "voice_fingerprint_check": "Plainspoken Appalachian fiscal honesty, exact vote counts, zero sycophancy.",
                },
                {
                    "character_id": "npc_clyde_hensley",
                    "obvious_cliche_reaction": "Announce proudly he voted Yes and praise the Halvorsens.",
                    "original_chosen_reaction": "Wink once across the aisle at Russell Dalton without telling a soul how he marked his own secret ballot, proving secret-ballot sovereignty is real.",
                    "new_light_reframe": "Tiny golden human detail honoring real free voting.",
                    "voice_fingerprint_check": "Brief, understated working-man humor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "248 consecutive clean turns; quiet breathtaking wonder watching a free town decide its own next hundred years without a single forced mind.",
                    "whole_life_pressure": "Tomorrow morning at ten sharp in Hearing Room One closes the final two Season 5 constitutional clocks.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis's hand steady beside Tessa Whitmore's red-stamped Election Board sheet, rain-dried coats across two hundred pews, Clara's luminous eyes catching his across the oak room.",
                        "hearing": "Genuine, relieved applause rising off weathered palms while Isabel's pen races across her press pad.",
                        "touch_and_kinesthetics": "Henrik's warm, quiet hand resting briefly against his sleeve before dropping back to his side.",
                        "smell": "Rain-washed wool, warm oak rafters, fresh evening air through open double doors.",
                        "taste": "Clear night air.",
                    },
                    "triggered_memories": ["Standing at this exact rear oak rail in November when Clara spoke 'Close the ledger' under broadcast lights and saved them from themselves."],
                    "emotions": {"surface_emotion": "deep_unarmored_stillness", "hidden_underlying_emotion": "quiet_overwhelming_awe"},
                    "needs": ["Witness Judge Halstead's Chancery Lock certification and Walter Hollis's passing of the keys cleanly tomorrow morning"],
                    "intentions": "Meet Clara by the oak doors once the applause settles and prepare for Wednesday at ten.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, earned civic peace at the pinnacle of thirty spotless years.",
                    "whole_life_pressure": "Polishing his worn brass clerk-desk key tonight so it shines clean when he hands it to Tessa at ten AM.",
                    "sensory_perceptions": {
                        "sight": "Every precinct tally column balanced to the single ballot.",
                        "hearing": "Warm, honest cheers rolling off Bramwell's oak rafters.",
                        "touch_and_kinesthetics": "Crisp certified county seal firm beneath his thumb.",
                        "smell": "Oak polish and cool May air.",
                        "taste": "Clear water.",
                    },
                    "triggered_memories": ["Signing Box Fourteen's pink carbon under pressure six months ago, then turning every single ledger page back into bright daylight."],
                    "emotions": {"surface_emotion": "steady_earned_pride", "hidden_underlying_emotion": "deep_peace_ready_to_retire"},
                    "needs": ["Present the certified election roll to Senior Circuit Judge Arthur Halstead at ten sharp tomorrow"],
                    "intentions": "Step back cleanly so Tessa Whitmore takes the microphone beside him.",
                    "internal_monologue": "Fifty-six point four percent in a May squall, twelve hundred fourteen Yes, seven hundred nineteen honest No. Thirty years balanced to the cent.",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, grounded clarity stepping fully into her county inheritance.",
                    "whole_life_pressure": "Delivering four sealed ballot transfer chests into Courthouse Vault C tonight before ten PM.",
                    "sensory_perceptions": {
                        "sight": "Graham Pinckney nodding sharp respect from the rear gallery beside Margaret Fenwick and Beatrice Ashworth.",
                        "hearing": "Calvin Briggs honoring both the 1,214 Yes and 719 No voters cleanly.",
                        "touch_and_kinesthetics": "Red Election Board stamp dry in her palm.",
                        "smell": "Ink and rain-freshened night breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Drafting two paragraphs of Reciprocal Chancery Show-Cause Parity eleven days ago in the Archive Reading Room."],
                    "emotions": {"surface_emotion": "crisp_humble_authority", "hidden_underlying_emotion": "deep_pride_in_bramwell"},
                    "needs": ["Keep final paper-tape chain spotless for Judge Halstead at ten AM"],
                    "intentions": "Post all four precinct sheets in the foyer tonight and stand beside Walter Hollis tomorrow morning.",
                    "internal_monologue": "Seven hundred nineteen No votes and twelve hundred fourteen Yes, every single one counted free and square. Now let Judge Halstead lock it in stone.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous, unburdened joy knowing neither Reid nor Halvorsen holds a hereditary leash over Bramwell ever again.",
                    "whole_life_pressure": "Preparing her final formal bloodline-custodian sign-off page for Judge Halstead tomorrow at ten.",
                    "sensory_perceptions": {
                        "sight": "Damian's unarmored smile from the rear oak rail, Henrik standing tall beside Vivienne and Beatrice.",
                        "hearing": "Mayor Odom banging the oak gavel crisp.",
                        "touch_and_kinesthetics": "Warmth rising clean across her unshielded collar.",
                        "smell": "Cool post-storm May air drifting through open windows.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Reading Evelyn Reid's 1864 iron-gall hand in the margin of Box Fourteen half a year ago."],
                    "emotions": {"surface_emotion": "radiant_serene_joy", "hidden_underlying_emotion": "profound_fulfillment"},
                    "needs": ["Complete tomorrow morning's formal Chancery Lock and Walter's key handoff"],
                    "intentions": "Stand beside Walter Hollis and Tessa Whitmore in Hearing Room One at ten sharp.",
                    "internal_monologue": "Fifty-six point four percent turnout after an oak blocked Ridge Hollow Road. Sixty-two point eight percent Yes. Real democracy, real dissent, zero forced minds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vernon_ashby",
                    "entity_type": "human",
                    "unconscious_effects": "Sour humiliation watching his $18,400 Roanoke radio gamble collapse live on county radio.",
                    "whole_life_pressure": "Explaining to his two commercial-rezoning partners tomorrow why Bramwell's Vault One is locked beyond five-seat politics forever.",
                    "sensory_perceptions": {
                        "sight": "Small bedside radio glowing pale green in his den.",
                        "hearing": "Marge Callahan reading 56.4% turnout and 62.8% YES live over WBRM.",
                        "touch_and_kinesthetics": "Cold glass of watered scotch in his palm.",
                        "smell": "Leather den chair.",
                        "taste": "Bitter scotch.",
                    },
                    "triggered_memories": ["Arthur Penn boasting two years ago that mountain counties never crack forty percent in May."],
                    "emotions": {"surface_emotion": "clipped_defeat", "hidden_underlying_emotion": "bitter_chagrin"},
                    "needs": ["Wind down Blue Ridge Corridor Land Group quietly before further press scrutiny"],
                    "intentions": "Click the radio dark and call his Roanoke ad buyer off tomorrow morning.",
                    "internal_monologue": "Fifty-six percent in a May squall. Arthur Penn was wrong about this valley from the start.",
                    "offscreen_activity": "Listens alone in his den as WBRM broadcasts the certified 56.4% turnout and 62.8% YES tally, snapping his radio off as his commercial-rezoning scheme dies permanently.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - NIGHT\n\n"
                "Rain clears to May starlight past tall windows. Two hundred forty neighbors pack the pews opposite all eight transatlantic harbors, HENRIK, VIVIENNE HARGRAVE, and empty-handed Damian along the rear rail. CLERK WALTER HOLLIS and TESSA WHITMORE step to the brass lectern before unshielded CLARA, MAYOR ODOM, SHERIFF HARLAN, INVESTIGATOR GALLOWAY, and ISABEL.\n\n"
                "CLERK HOLLIS\n"
                "All four county precincts hand-verified and optical-tapes balanced to the single ballot at eight-forty-six PM! Out of three thousand four hundred twenty-seven registered Bramwell County voters, one thousand nine hundred thirty-three neighbors braved the squall and cast free ballots today: verified county turnout of FIFTY-SIX POINT FOUR PERCENT, clearing Virginia's statutory forty-five percent quorum cleanly by eleven point four points!\n\n"
                "A deep, genuine wave of relief rolls through the oak pews as Tessa Whitmore steps neatly beside Walter.\n\n"
                "TESSA WHITMORE\n"
                "Final certified count on the Amended Tri-Pillar Civic Succession Constitution and Seven-House Reciprocal Chancery Show-Cause Parity: ONE THOUSAND TWO HUNDRED FOURTEEN YES, sixty-two point eight percent, to SEVEN HUNDRED NINETEEN NO, thirty-seven point two percent! The post-bloodline Constitution is RATIFIED BY FREE POPULAR BALLOT! "
                + sc("N", "rule_or_effect", "trg_may4_bramwell_centennial_ballot_reckoning", 100, {"activation_status": "expired", "intensity_level": "ratified_56_4_turnout_62_8_yes_zero_compulsion_248_turns"}, "Bramwell Crossing voters clear 45% quorum at 56.4% turnout and ratify the amended Constitution 62.8% YES (1,214) to 37.2% NO (719) wholly uncoerced, retiring May 4 ballot clock permanently", trigger_id="trg_may4_bramwell_centennial_ballot_reckoning")
                + " "
                + sc("N", "rule_or_effect", "trg_bramwell_council_vault_one_plebiscite", 100, {"activation_status": "expired", "intensity_level": "plebiscite_satisfied_in_daylight_vault_one_protected"}, "Councilman Calvin Briggs's 45-day Article Twelve Public Plebiscite concludes cleanly in full daylight, permanently preventing five-seat partisan capture of Vault One", trigger_id="trg_bramwell_council_vault_one_plebiscite")
                + "\n\n"
                "Warm, unpolished applause breaks out across the hall. Near row three, CLYDE HENSLEY tips one dry wink toward RUSSELL DALTON without revealing a syllable of his secret ballot. CALVIN BRIGGS rises steady in his damp jacket.\n\n"
                "CALVIN BRIGGS\n"
                "Hear one honest word before anybody pours cider, neighbors: seven hundred nineteen folks voted No today, and under Tessa Whitmore's Chancery clause their right to hold every pillar to account stays sacred forever! Twelve hundred fourteen voted Yes with their eyes wide open! And put this in your five-paper morning banner, Isabel: Blue Ridge Corridor Land Group just wasted eighteen thousand four hundred dollars betting against Bramwell Crossing!\n\n"
                "ISABEL\n"
                "Already set in forty-eight-point lead type for dawn, Councilman, zero favors owed!\n\n"
                "MAYOR ODOM brings her oak gavel down sharp with glistening eyes.\n\n"
                "MAYOR ODOM\n"
                "Senior Circuit Judge Arthur Halstead convenes Bramwell Courthouse Hearing Room One tomorrow morning at ten sharp to enter our permanent Virginia Chancery Supermajority Lock and witness Walter Hollis pass Bramwell's brass keys to County Clerk Tessa Whitmore! Goodnight, neighbors, and thank you for showing up in the rain!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Bramwell Crossing cleared Virginia's 45% quorum at 56.4% turnout and ratified its post-bloodline constitution 62.8% to 37.2% completely uncoerced, setting up Wednesday morning's formal Chancery Lock certification and Walter Hollis's passing of the keys.",
            "prompt": "How does Damian take his quiet gallery seat inside Bramwell Courthouse Hearing Room One at 10:00 AM Wednesday before Senior Circuit Judge Arthur Halstead and all eight transatlantic harbors?",
        },
    }

    return [
        (move_309, beat_309),
        (move_310, beat_310),
        (move_311, beat_311),
        (move_312, beat_312),
    ]


def _build_chunk_22_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 313-316 (The Passing of the Brass Key, Eight Harbors at the Springhouse, The Unbought Ledger on Main Street, After Two Hundred Fifty-Two Turns)."""

    # =========================================================================
    # BEAT 313: The Passing of the Brass Key (Wednesday, May 5, 2027 | 10:00 AM)
    # CONSTITUTIONAL CLIMAX -- RETIRES FINAL 2 SEASON 5 CLOCKS TO EXPIRED!
    # =========================================================================
    move_313 = (
        "Thirteen hours and ten minutes after Tuesday night's certified tally, I take my quiet "
        "gallery seat inside sunlit Bramwell Courthouse Hearing Room One at ten sharp Wednesday "
        "morning beside Henrik and Vivienne Hargrave with both hands resting open on my knees and "
        "zero compulsion across two hundred and forty-nine consecutive beats. Watching all eight "
        "transatlantic harbors sit side by side along the witness bench while Senior Circuit Judge "
        "Arthur Halstead opens the permanent Virginia Chancery docket before unshielded Clara, "
        "Mayor Genevieve Odom, Councilman Calvin Briggs, Russell Dalton, Sheriff Cole Harlan, "
        "Investigator Martin Galloway, and Isabel Morales on the press rail, I sit completely "
        "still as retiring thirty-year Clerk Walter Hollis unclips Bramwell's worn brass "
        "clerk-desk key to pass custody into County Clerk Tessa Whitmore's hands forever."
    )
    beat_313: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 313,
            "scene_title": "The Passing of the Brass Key",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2027-05-05T10:00:00Z",
            "in_world_day_label": "Wednesday, May 5, 2027 -- 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 10 minutes",
            "calendar_check": "Advances monotonically +13h 10m from 2027-05-04T20:50:00Z to 2027-05-05T10:00:00Z (Wednesday morning judicial Chancery Lock certification).",
            "why_cut_here": "Seals the five-season constitutional arc permanently in the exact courtroom of Beats 36, 44, 59, 78, 89, 107, 116-121, 185, and 247: Judge Arthur Halstead enters the permanent Virginia Chancery Supermajority Lock, cleanly retires the final two Season 5 clocks (`trg_bramwell_centennial_vault_one_succession` and `trg_bramwell_pillar_three_sovereignty_amendment`) to `expired`, and Walter Hollis passes Bramwell's worn brass clerk-desk key to County Clerk Tessa Whitmore.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bramwell Crossing, Walter Hollis, Tessa Whitmore, Clara Reid, and all eight transatlantic harbors want Senior Circuit Judge Arthur Halstead's irrevocable Chancery seal locking Vault One and 1864's legacy permanently beyond bloodlines and political capture.",
                    "what_if_they_fail": "Any statutory defect or missing seven-harbor countersignature would leave Vault One vulnerable to future commercial or partisan attack after Walter Hollis retires.",
                    "why_now": "Tuesday's certified 56.4% / 62.8% ballot sits fresh on Judge Halstead's oak bench alongside all seven Chamber One signed Chancery Parity instruments.",
                },
                "value_charge_flip": "custodianship_era: hereditary_bloodline -> permanent_mortal_civic_constitution",
                "active_opposition_and_clock": "Final statutory entry retiring the last two Season 5 constitutional clocks cleanly to expired -- zero dramatic clocks remaining.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: One hundred sixty-three years of secret bloodline stewardship and five seasons of legal warfare reach their exact institutional endpoint on Judge Halstead's bench. SHOULD: Transfer Vault One, Deed Book C, County Asset Tag 409, and Vault Two's retired brass locket into permanent mortal civil-service custodianship without sentimentality or loopholes.",
            "pressure_and_dilemma": "Even earned endings carry real grief and permanence: Walter Hollis leaves his desk after thirty years, Clara relinquishes sole Reid bloodline custody, and Damian and Henrik are permanently bound with zero hereditary veto over Bramwell Crossing.",
            "active_triggers_and_rules_audit": _audit_triggers(
                FIVE_POST_312,
                {
                    "trg_bramwell_centennial_vault_one_succession": (
                        "expired_explicitly",
                        "PERMANENTLY RETIRED AT BEAT 313: Senior Circuit Judge Arthur Halstead certifies the Virginia Chancery Supermajority Lock & Tri-Pillar Civic Succession Constitution onto the permanent record as Walter Hollis passes Bramwell's brass clerk-desk key to County Clerk Tessa Whitmore.",
                    ),
                    "trg_bramwell_pillar_three_sovereignty_amendment": (
                        "expired_explicitly",
                        "PERMANENTLY RETIRED AT BEAT 313: Seven-House Reciprocal Chancery Show-Cause Parity enters binding interstate and Virginia Chancery law across all seven Chamber One harbors with Chamber Two witnessing cleanly.",
                    ),
                },
            ),
            "who_knows_what": {
                "npc_clerk_hollis": {
                    "knows": [
                        "Judge Halstead's seal permanently locks Vault One, 396 public acres, $700,000 endowments, Deed Book C, County Asset Tag 409, and Vault Two's retired locket into Tri-Pillar civic stewardship",
                        "Tessa Whitmore is now officially sworn County Clerk of Bramwell County",
                    ],
                    "falsely_believes": [
                        "That nobody noticed him polishing the brass clerk-desk key for twenty minutes before breakfast",
                    ],
                    "hides": [
                        "Quiet moisture behind his spectacles handing over the brass key he wore on his belt for three decades",
                    ],
                    "must_not_know": [
                        "Nothing hidden; every public record stands open on the bench",
                    ],
                },
                "npc_tessa_whitmore": {
                    "knows": [
                        "She now holds lawful civil-service Pillar One custody of Vault One and County Asset Tag 409",
                        "Every Chamber One harbor holds identical local Chancery show-cause recourse under her own drafted text",
                    ],
                    "falsely_believes": [
                        "That Walter Hollis might linger around the Annex doorway next week checking on her",
                    ],
                    "hides": [
                        "Deep solemn weight accepting thirty years of spotless county integrity across the oak rail",
                    ],
                    "must_not_know": [
                        "Nothing concealed",
                    ],
                },
            },
            "cause_and_effect": "Because Bramwell voters ratified the amended Constitution 62.8% YES at 56.4% turnout -> Judge Arthur Halstead enters the permanent Virginia Chancery Supermajority Lock retiring all remaining Season 5 triggers to expired -> Walter Hollis passes Bramwell's worn brass clerk-desk key to newly sworn County Clerk Tessa Whitmore as Clara Reid cleanly closes hereditary bloodline custody forever.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Deliver a tearful five-minute farewell speech thanking everyone by name.",
                    "original_chosen_reaction": "Set the worn brass clerk-desk key gently across the oak rail into Tessa Whitmore's palm, tell her dryly never to let senators or barristers skip line fourteen of the visitor book, and step cleanly aside with thirty years balanced to the cent.",
                    "new_light_reframe": "Turns a simple brass key handoff into one of the series' most resonant prestige-drama images.",
                    "voice_fingerprint_check": "Understated Virginia county-clerk humor, concrete register references, deep quiet warmth.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Cling nostalgically to Evelyn Reid's legacy or hesitate before signing off bloodline custody.",
                    "original_chosen_reaction": "Sign the Reid Bloodline Custodian Relinquishment crisp and dry-eyed beside Damian and Henrik's permanent hereditary-veto renunciation, smiling warmly as she steps into her earned civil role as Senior Municipal Archivist.",
                    "new_light_reframe": "Completes Clara's arc from guarded lone keeper of Box Fourteen to sovereign partner and scholar in a free town.",
                    "voice_fingerprint_check": "Clear, unsentimental archival grace with dry fondness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "249 consecutive clean turns; serene stillness watching his and Henrik's permanent hereditary-veto renunciation enter eternal Virginia Chancery ink.",
                    "whole_life_pressure": "Afternoon trail walk bidding all eight transatlantic harbors farewell before dusk.",
                    "sensory_perceptions": {
                        "sight": "Bright May sun across tall arched windows, Walter Hollis's worn brass clerk-desk key catching light as it rests in Tessa Whitmore's steady palm, Judge Halstead's heavy brass Chancery stamp hitting rag paper.",
                        "hearing": "Crisp strike of Judge Halstead's gavel echoing through the hushed oak chamber.",
                        "touch_and_kinesthetics": "Warm polished gallery bench beneath relaxed empty hands.",
                        "smell": "Beeswax wood polish, fresh ink, May air through cracked clerestory glass.",
                        "taste": "Clean morning coffee.",
                    },
                    "triggered_memories": ["Standing bruised in this exact courtroom six months ago when Catherine Caldwell tried stripping Halvorsen Manor under Clause Four."],
                    "emotions": {"surface_emotion": "composed_deep_peace", "hidden_underlying_emotion": "profound_unburdened_freedom"},
                    "needs": ["Witness Walter Hollis's key handoff and Clara's bloodline closure with quiet grace"],
                    "intentions": "Walk out into May sunshine beside Henrik, Clara, and their guests once court adjourns.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, earned peace handing over the exact brass key he guarded through storms, sheriffs, syndicates, and federal appeals.",
                    "whole_life_pressure": "Packing his fishing vest for Smith Mountain Lake tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Tessa Whitmore's steady hand closing cleanly around the warm brass key.",
                        "hearing": "Judge Halstead's resonant judicial oath echoing off mahogany walls.",
                        "touch_and_kinesthetics": "Belt loop feeling oddly, wonderfully light once the brass ring comes off.",
                        "smell": "Old courtroom oak and fresh ribbon wax.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Rolling oiled County Asset Tag 409 through snow into this very courtroom on December seventh."],
                    "emotions": {"surface_emotion": "quiet_dry_pride", "hidden_underlying_emotion": "deep_fulfilled_joy"},
                    "needs": ["Leave Bramwell's desk completely spotless in Tessa's hands"],
                    "intentions": "Pass the key cleanly, shake Clara's hand dryly, and walk out a private citizen.",
                    "internal_monologue": "Thirty years balanced to the penny, and not one person in this room can buy a stamp off Tessa Whitmore. Time to go catch bass.",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Solemn pride taking the oath as Bramwell County Clerk before eight Atlantic houses and her neighbors.",
                    "whole_life_pressure": "First official Monday morning archival conservation review already penciled on her calendar.",
                    "sensory_perceptions": {
                        "sight": "Warm patina on Walter's thirty-year brass desk key resting in her palm.",
                        "hearing": "Quiet, genuine applause from both Calvin Briggs and Margaret Fenwick.",
                        "touch_and_kinesthetics": "Solid brass weight settling reassuringly into her fingers.",
                        "smell": "Seal wax and spring breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Walter letting her stamp her very first county deed nine years ago."],
                    "emotions": {"surface_emotion": "steady_solemn_resolve", "hidden_underlying_emotion": "deep_affection_for_walter"},
                    "needs": ["Honor every comma of the ratified Tri-Pillar Constitution from minute one"],
                    "intentions": "Swear her oath cleanly and guard Vault One, Asset Tag 409, and Bramwell's public rolls without fear or favor.",
                    "internal_monologue": "Never let anybody skip line fourteen. Got it, Walter. I have the desk from here.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarating lightness releasing sole hereditary bloodline custody while keeping the work she loves on equal footing.",
                    "whole_life_pressure": "Hosting all eight transatlantic harbors along the springhouse trail at one-thirty.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's 1864 Sanctuary Charter resting safe under glass beside the fresh 2027 Virginia Chancery Lock.",
                        "hearing": "Judge Halstead entering all 396 public acres and $700,000 endowments onto eternal record.",
                        "touch_and_kinesthetics": "Fountain pen moving smooth and sure across her relinquishment signature.",
                        "smell": "Rag paper, cedar oil, warm May light.",
                        "taste": "Clear air.",
                    },
                    "triggered_memories": ["Closing the brass padlock in October rain wearing her grandmother's brass locket against her throat."],
                    "emotions": {"surface_emotion": "luminous_serene_closure", "hidden_underlying_emotion": "joyful_freedom"},
                    "needs": ["Congratulate County Clerk Tessa Whitmore and walk into afternoon sunshine beside Damian"],
                    "intentions": "Close hereditary custody forever and step into ordinary, free civic craft.",
                    "internal_monologue": "Evelyn Reid built a bridge across a hard century so nobody would ever have to stand alone behind iron again. Today that bridge belongs to the whole town.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_colin_langford",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Victorian contentment reading Sir Edward Markham's London cable confirming Bramwell's 56.4% / 62.8% ratification.",
                    "whole_life_pressure": "Cataloging Francis Langford's retired brass Lock One plaque inside Langford Hall's study.",
                    "sensory_perceptions": {
                        "sight": "Spring sun over Medway meadows outside leaded glass.",
                        "hearing": "Kettle whistling softly in his kitchen.",
                        "touch_and_kinesthetics": "Warm china cup in his fingers.",
                        "smell": "Fresh garden air and Earl Grey tea.",
                        "taste": "Crisp tea.",
                    },
                    "triggered_memories": ["Watching Russell Dalton tell an immortal house to keep off his wire beside Bramwell's springhouse stone."],
                    "emotions": {"surface_emotion": "austere_contentment", "hidden_underlying_emotion": "deep_satisfaction"},
                    "needs": ["Close Langford Trust's 1864 monitoring file permanently"],
                    "intentions": "File the May 5 Chancery certification copy cleanly beside Francis Langford's diary.",
                    "internal_monologue": "Fifty-six percent in rain and a deputy clerk inheriting the brass key. Francis, your watch is well and truly finished.",
                    "offscreen_activity": "Receives Whitehall's transatlantic cable confirming Bramwell's 56.4% turnout and Judge Halstead's permanent Chancery Lock, placing the notice neatly inside Francis Langford's closed 1864 diary in Kent.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "May sun floods the oak benches. SENIOR CIRCUIT JUDGE ARTHUR HALSTEAD presides over all eight transatlantic harbors in person -- MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY, LYDIA BRENNAN, OWEN GALLAGHER, THOMAS OKAFOR, NORA KOWALSKI, and BEATRICE ASHWORTH -- beside unshielded CLARA, CLERK WALTER HOLLIS, TESSA WHITMORE, MAYOR ODOM, CALVIN BRIGGS, RUSSELL DALTON, SHERIFF HARLAN, INVESTIGATOR GALLOWAY, ISABEL, VIVIENNE HARGRAVE, JULIAN BROOKS, HENRIK, and empty-handed Damian.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Certified county returns stand verified at fifty-six point four percent turnout and sixty-two point eight percent affirmative vote, wholly uncoerced. This Court hereby enters the permanent Virginia Chancery Supermajority Lock ratifying Bramwell Crossing's post-bloodline Tri-Pillar Civic Succession Constitution and Seven-House Reciprocal Chancery Show-Cause Parity! Vault One, Vault Two's retired brass locket, Deed Book C, County Asset Tag four-oh-nine, three hundred ninety-six permanent public acres, seven hundred thousand public endowment dollars, and both Halvorsen brothers' irrevocable hereditary-veto renunciation stand locked beyond dynasty or partisan capture forever! "
                + sc("N", "rule_or_effect", "trg_bramwell_centennial_vault_one_succession", 100, {"activation_status": "expired", "intensity_level": "permanently_sealed_may_5_virginia_chancery_supermajority_lock"}, "Senior Circuit Judge Arthur Halstead enters the permanent Virginia Chancery Supermajority Lock sealing Bramwell's post-bloodline constitution and retiring Article Twelve succession permanently", trigger_id="trg_bramwell_centennial_vault_one_succession")
                + " "
                + sc("N", "rule_or_effect", "trg_bramwell_pillar_three_sovereignty_amendment", 100, {"activation_status": "expired", "intensity_level": "seven_house_reciprocal_chancery_parity_enacted_into_law"}, "Seven-House Reciprocal Chancery Show-Cause Parity enters binding Virginia and seven-harbor interstate law, retiring Calvin Briggs's Pillar Three amendment clock permanently", trigger_id="trg_bramwell_pillar_three_sovereignty_amendment")
                + "\n\n"
                "Judge Halstead strikes his brass gavel once, crisp and final. CLARA steps calmly up, signing her Reid Bloodline Custodian Relinquishment clean beside the Chancery seal.\n\n"
                "CLARA\n"
                "Evelyn Reid signed eighteen sixty-four so neighbors would never stand alone behind locked iron, Your Honor. Bloodline custody ends cleanly with my ink today; Bramwell's vault belongs to free citizens forever. "
                + sc("M", "person_or_agent", "npc_clara", 50, {"role": "senior_municipal_archivist_and_conservation_scholar", "emotional": "serene_244_beat_pre_ballot_parity -> luminous_post_bloodline_freedom"}, "Clara Reid formally concludes hereditary Reid bloodline custody and transitions to Senior Municipal Archivist under the ratified Tri-Pillar Constitution")
                + "\n\n"
                "Retiring CLERK WALTER HOLLIS unclips Bramwell's worn brass clerk-desk key from his belt and lays it cleanly across the oak rail into TESSA WHITMORE's steady palm.\n\n"
                "CLERK HOLLIS\n"
                "Thirty years balanced to the penny, Tessa. Keep the marble counter level, never let senators or barristers skip line fourteen of the visitor book, and do not ring my boat on Smith Mountain Lake before Monday! "
                + sc("W", "person_or_agent", "npc_tessa_whitmore", 75, {"role": "county_clerk_of_bramwell_and_pillar_one_custodian"}, "Retiring 30-year Clerk Walter Hollis passes Bramwell's brass clerk-desk key to newly sworn County Clerk Tessa Whitmore")
                + "\n\n"
                "TESSA WHITMORE\n"
                "I do solemnly swear to uphold Bramwell County's statutes and Pillar One custody without fear or favor, Your Honor. Thank you, Walter; every single line stays square, and Vault One never opens without full tri-pillar daylight.\n\n"
                "MARGARET FENWICK rises crisp along the eight-harbor witness bench beside GRAHAM PINCKNEY and BEATRICE ASHWORTH.\n\n"
                "MARGARET FENWICK\n"
                "Annapolis, Baltimore, Charleston, Savannah, St. Michaels, Cape May, and Wilmington enter all seven signed Reciprocal Chancery Show-Cause instruments onto your bench, Your Honor, with Chamber Two of Kent witnessing free across the Atlantic.\n\n"
                "CALVIN BRIGGS\n"
                "And Main Street logs one plain witness line too, Your Honor: twelve hundred fourteen Yes votes, seven hundred nineteen honest No votes, and a county clerk nobody in Virginia can buy.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Every signature verified, every permanent public acre and endowment locked beyond capture, and Article Twelve satisfied in full daylight. Docket permanently closed. Court adjourned!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Every Season 5 constitutional clock is permanently retired in Virginia Chancery ink and Walter Hollis has passed Bramwell's brass key to County Clerk Tessa Whitmore, leaving only the earned afternoon farewells with all eight transatlantic harbors.",
            "prompt": "How does Damian walk the blooming 396-acre public river trail beside the 1864 springhouse at 1:30 PM as all eight transatlantic harbors bid farewell across 250 consecutive clean turns?",
        },
    }

    # =========================================================================
    # BEAT 314: Eight Harbors at the Springhouse (Wednesday, May 5, 2027 | 1:30 PM)
    # 250 CONSECUTIVE ZERO-COMPULSION TURNS!
    # =========================================================================
    move_314 = (
        "Three hours and thirty minutes after Judge Halstead closed the Chancery docket, I walk "
        "unhurriedly at one-thirty bright Wednesday afternoon along our blossoming eighty-four-acre "
        "north-orchard Public River-Trail Heritage Easement overlooking Bramwell's three hundred "
        "twelve greening municipal waterworks acres with both hands open and zero compulsion "
        "across two hundred and fifty consecutive beats. Pausing beside Henrik's mortised cedar "
        "trail posts near the eighteen sixty-four limestone springhouse where Russell Dalton's "
        "creek-buffer willows leaf out bright in May sun, I stand calmly beside unshielded Clara "
        "and Henrik as all eight transatlantic harbors and Chief Conservation Chemist Julian "
        "Brooks share their unvarnished farewells before departing across America and the Atlantic."
    )
    beat_314: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 314,
            "scene_title": "Eight Harbors at the Springhouse",
            "location_id": "loc_north_orchard_springhouse_trail",
            "in_world_timestamp": "2027-05-05T13:30:00Z",
            "in_world_day_label": "Wednesday, May 5, 2027 -- 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances monotonically +3h 30m from 2027-05-05T10:00:00Z to 2027-05-05T13:30:00Z (Wednesday early afternoon; 250 consecutive zero-compulsion turns!).",
            "why_cut_here": "Gives all eight Chamber One/Two harbors plus Julian Brooks their crisp, unsentimental, voice-distinct series farewells beside the exact 1864 springhouse stone where Season 4's Kalends of April mystery began -- keeping Graham Pinckney's honest Lowcountry reserve and Beatrice Ashworth's self-funded Kent debt intact.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "All eight transatlantic houses want clean handshakes and clear post-bloodline reciprocity before returning to their own harbors; Graham Pinckney still refuses false sentiment toward Halvorsen Manor while saluting Tessa Whitmore's law.",
                    "what_if_they_fail": "Flattening sharp coastal rivalries into cheap melodramatic hugs would betray five seasons of earned realism.",
                    "why_now": "Afternoon flights to Charleston, Savannah, Baltimore, New Jersey, and Heathrow depart before dusk.",
                },
                "value_charge_flip": "transatlantic_coalition: crisis_alliance -> durable_equal_peacetime_network",
                "active_opposition_and_clock": "Zero hanging dramatic clocks remaining -- only the three timeless core covenants enduring peacefully in daylight.",
                "someone_behaves_badly": "Graham Pinckney still declines to shake Damian's hand with crisp Lowcountry candor, telling him dryly that two hundred fifty clean turns earn Charleston's treaty signature, never a cozy supper invitation.",
            },
            "core_problem": "IS: Eight historic houses that began Season 2-3 divided by distrust, debt, and secrecy now stand together in May sun on open public Virginia land. SHOULD: Part as unsentimental equals carrying Tessa Whitmore's Reciprocal Chancery Parity and USPTO Accession 2027-US-KEW-102 home across two oceans.",
            "pressure_and_dilemma": "Real institutional friendship does not require erasing history or pretending old skepticism vanished overnight.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Charleston Wharf Fourteen now enjoys identical South Carolina Chancery protection under Tessa Whitmore's enacted parity clause",
                        "Damian has walked 250 straight turns without compelling a soul",
                    ],
                    "falsely_believes": [
                        "Nothing false; holds clear-eyed, principled reserve",
                    ],
                    "hides": [
                        "Genuine admiration for Clara Reid and County Clerk Tessa Whitmore",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
                "npc_beatrice_ashworth": {
                    "knows": [
                        "Gareth Pym's crew finishes Kent's south glazing run this week on UK National Heritage Phase Two funds",
                        "Bernard Troughton's 100p direct Kent civic-receiver schedule runs cleanly over ten honest years with zero Halvorsen charity",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Warm excitement to host Clara and Vivienne for autumn tea under dry 1840s English glass",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
            },
            "cause_and_effect": "Because Judge Halstead sealed the Tri-Pillar Constitution and Seven-House Reciprocal Chancery Parity -> all eight transatlantic houses and Julian Brooks part in honest May sunlight beside the 1864 springhouse stone -> each harbor returns home stronger, self-governing, and free of bloodline monopoly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Warmly embrace Damian and proclaim eternal brotherhood between Charleston and Halvorsen Manor.",
                    "original_chosen_reaction": "Tip his silver cane crisp to Clara and Tessa, look Damian dead in the eye with tart Lowcountry honesty saying 250 clean turns buy Charleston's signature rather than warm dinner invitations, and salute Henrik's white-oak joinery on his way down the trail.",
                    "new_light_reframe": "Keeps character voices sharply human all the way through the denouement.",
                    "voice_fingerprint_check": "Acid Lowcountry aristocratic wit, silver cane cadence.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Apologize profusely for ever doubting Bramwell Crossing.",
                    "original_chosen_reaction": "Admit cleanly without self-pity that she was wrong about bloodline guardianship outlasting mortal clerks, nod once to Clara, and head back to Baltimore with all seven seals whole.",
                    "new_light_reframe": "Honors Eleanor Marsh's dignified institutional arc.",
                    "voice_fingerprint_check": "Clipped, unsentimental Baltimore authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "250 consecutive zero-compulsion turns; genuinely amused and pleased by Graham Pinckney keeping his sharp Lowcountry spine intact.",
                    "whole_life_pressure": "Heading down to Main Street late afternoon to pick up Isabel's historic five-paper print edition.",
                    "sensory_perceptions": {
                        "sight": "Blooming creek-buffer willows, carved 1864 springhouse stone catching bright sun, eight transatlantic visitors strolling calmly down the open gravel trail.",
                        "hearing": "Mill Creek tumbling cleanly over slate and Owen Gallagher laughing beside Lydia Brennan.",
                        "touch_and_kinesthetics": "Warm sun across dark linen sleeves, hands relaxed at his sides.",
                        "smell": "Apple leaves, wet limestone, wild creek mint.",
                        "taste": "Crisp spring air.",
                    },
                    "triggered_memories": ["Standing in snow on this exact trail in January when Alistair Finch first uncovered Francis Langford's Kalends of April chisel mark."],
                    "emotions": {"surface_emotion": "wry_unburdened_warmth", "hidden_underlying_emotion": "quiet_gratitude_at_250_clean_turns"},
                    "needs": ["Bid Beatrice, Margaret, Lydia, Owen, Julian, Eleanor, and Graham clean farewells"],
                    "intentions": "Walk down to Main Street with Clara before five-forty-five.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_ashworth",
                    "entity_type": "human",
                    "unconscious_effects": "Deep botanical joy carrying live Virginia partnership back to Kent's newly glazed Victorian conservatory.",
                    "whole_life_pressure": "Dulles red-eye flight to Heathrow departing at eight tonight.",
                    "sensory_perceptions": {
                        "sight": "Greening Appalachian hills mirroring Kent's Medway valley, Vivienne standing proud beside Clara.",
                        "hearing": "Julian Brooks ticking off four-decimal USDA and Kew mirror pings.",
                        "touch_and_kinesthetics": "Worn tweed travel jacket light over her forearm.",
                        "smell": "Blossoming creek bank and fresh cedar.",
                        "taste": "Mountain spring air.",
                    },
                    "triggered_memories": ["Standing in rain beside Gareth Pym's tarped oak rafters wondering if Mayfair creditors would starve her roof."],
                    "emotions": {"surface_emotion": "warm_british_clarity", "hidden_underlying_emotion": "profound_kinship_across_an_ocean"},
                    "needs": ["Confirm autumn tea under Kent's finished glass with Vivienne and Clara"],
                    "intentions": "Catch her Dulles cab cleanly with zero American charity owed.",
                    "internal_monologue": "Ten honest years paying Bernard Troughton one hundred pence on the pound, dry beveled glass overhead, and a free valley here in Virginia. Worth every mile.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Lowcountry pride; respects strength and plain law without turning sentimental.",
                    "whole_life_pressure": "Afternoon regional flight back to Charleston before dinner.",
                    "sensory_perceptions": {
                        "sight": "Henrik's mortised white-oak trail posts holding plumb above 396 open public acres.",
                        "hearing": "Margaret Fenwick teasing him lightly about Tessa Whitmore out-drafting Charleston's bar.",
                        "touch_and_kinesthetics": "Silver cane resting solid on limestone gravel.",
                        "smell": "Wild clover and creek water.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Slamming his cane on Charleston's screen desk two weeks ago before Tessa's two paragraphs turned the table."],
                    "emotions": {"surface_emotion": "tart_unflinching_respect", "hidden_underlying_emotion": "quiet_relief_for_wharf_fourteen"},
                    "needs": ["Carry South Carolina Chancery parity cleanly back to his Battery trustees"],
                    "intentions": "Deliver one crisp unsentimental parting line to Damian and head south with clean law.",
                    "internal_monologue": "Still not inviting a Virginia vampire to supper on the Battery, yet two hundred fifty clean turns and seven-house Chancery parity earn Charleston's honest salute.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet wonder seeing two hundred fifty clean turns and eight equal Atlantic houses standing in May sunshine.",
                    "whole_life_pressure": "Stopping by Isabel's newsroom before dusk to buy her five-paper print edition off the rack.",
                    "sensory_perceptions": {
                        "sight": "Beatrice hugging Vivienne briefly, Margaret and Eleanor walking down the gravel road beside Thomas Okafor and Nora Kowalski.",
                        "hearing": "Creek water rushing beneath blooming willows.",
                        "touch_and_kinesthetics": "Sun warm across her unshielded neck and collarbone.",
                        "smell": "May blossoms and pine.",
                        "taste": "Fresh spring breeze.",
                    },
                    "triggered_memories": ["Standing on Charleston's wet pier in December wondering if seven harbors could ever survive without coercion."],
                    "emotions": {"surface_emotion": "luminous_grateful_calm", "hidden_underlying_emotion": "deep_peace"},
                    "needs": ["Send every visiting house home with open reciprocity"],
                    "intentions": "Walk down to Main Street with Damian once the cars pull out.",
                    "internal_monologue": "Two hundred fifty straight turns without forcing one living mind. Eight harbors heading home stronger than they arrived, and nobody owes anybody a leash.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction watching her Heidelberg rollers finish the historic five-paper Wednesday extra.",
                    "whole_life_pressure": "Getting two thousand fresh copies bundled onto Main Street sidewalk boxes before five-thirty.",
                    "sensory_perceptions": {
                        "sight": "Bold black headline rolling wet off the press belt.",
                        "hearing": "Steady mechanical thrum of newsprint folders.",
                        "touch_and_kinesthetics": "Smudge of fresh black ink across her right thumb.",
                        "smell": "Hot ink and paper dust.",
                        "taste": "Strong afternoon coffee.",
                    },
                    "triggered_memories": ["Running her first Monday extra six months ago after Arthur Penn folded on Old Mill Creek Bridge."],
                    "emotions": {"surface_emotion": "focused_press_pride", "hidden_underlying_emotion": "fierce_unbought_contentment"},
                    "needs": ["Keep her independent five-paper bureau headquartered right on Bramwell's Main Street"],
                    "intentions": "Load the Main Street rack and welcome Galloway and Calvin Briggs strictly on the record.",
                    "internal_monologue": "Fifty-six point four percent turnout, sixty-two point eight percent Yes, Judge Halstead's Chancery Lock, and Creek Tavern still filed in cabinet one. Best front page of my career.",
                    "offscreen_activity": "Finishes printing her five-paper Wednesday edition celebrating Bramwell's post-bloodline charter while keeping Creek Tavern permanently archived in her clip file.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NORTH-ORCHARD SPRINGHOUSE TRAIL - AFTERNOON\n\n"
                "May sun warms the carved 1864 limestone springhouse above Russell Dalton's leafing creek-buffer willows and all 396 public acres. MARGARET FENWICK, ELEANOR MARSH, GRAHAM PINCKNEY, LYDIA BRENNAN, OWEN GALLAGHER, THOMAS OKAFOR, NORA KOWALSKI, BEATRICE ASHWORTH, and JULIAN BROOKS gather beside VIVIENNE HARGRAVE, unshielded CLARA, HENRIK, and empty-handed Damian.\n\n"
                "MARGARET FENWICK\n"
                "Two hundred and fifty consecutive clean turns, Damian Halvorsen, and a Virginia Chancery Supermajority Lock that makes Annapolis, Cape May, Wilmington, and every harbor up this coast stronger! Tessa Whitmore earned her place beside Francis Langford today.\n\n"
                "ELEANOR MARSH steps calmly beside Clara, unsentimental Baltimore poise softening by one earned millimeter.\n\n"
                "ELEANOR MARSH\n"
                "I fought bloodline relinquishment hard in February, Clara, convinced mortal clerks could not hold the wall. Watching fifty-six percent of your neighbors brave a squall and watching Tessa Whitmore take Walter's brass key proved me plainly wrong. Baltimore carries your precedent north with pride.\n\n"
                "LYDIA BRENNAN\n"
                "Load-bearing carpentry on those trail posts too, Henrik. Savannah's trustees send their full respect.\n\n"
                "OWEN GALLAGHER\n"
                "And St. Michaels's seawall holds the exact same local Chancery shield Tessa wrote for Bramwell. Safe skies to everyone!\n\n"
                "GRAHAM PINCKNEY leans lightly on his silver cane, meeting Damian's calm gaze with crisp Lowcountry candor without extending his hand.\n\n"
                "GRAHAM PINCKNEY\n"
                "Do not grow misty-eyed on my account, Mr. Halvorsen. Two hundred fifty unforced turns earn Charleston's honest treaty signature, never a cozy dinner invitation on the Battery! Still, tell your County Clerk she out-drafted the Eastern Seaboard bar, and keep your white-oak joinery straight, Henrik. Good afternoon, Miss Reid. "
                + sc("M", "person_or_agent", "npc_graham_pinckney", 25, {"social_relational": "unsentimental_equal_treaty_respect_charleston_wharf_14"}, "Graham Pinckney parts on honest, unsentimental Lowcountry parity carrying Tessa Whitmore's Reciprocal Chancery Parity back to Charleston")
                + "\n\n"
                "JULIAN BROOKS\n"
                "Quick final readout before Heathrow: USPTO Accession Twenty-Twenty-Seven-U-S-Kew-One-Zero-Two mirrors green across Beltsville, Kew, Alderbrook, and Kent forever. Open science beats every private syndicate!\n\n"
                "BEATRICE ASHWORTH clasps Vivienne's and Clara's hands warmly before turning toward her Dulles cab.\n\n"
                "BEATRICE ASHWORTH\n"
                "Gareth Pym seals my last south glass sash this week, Bernard Troughton's ten-year one-hundred-pence Kent civic repayment runs spotless with zero American charity, and I expect both of you beneath dry eighteen-forties English glass for autumn tea! "
                + sc("M", "person_or_agent", "npc_beatrice_ashworth", 25, {"emotional": "warm_british_clarity -> serene_transatlantic_chamber_two_closure"}, "Beatrice Ashworth departs cleanly for Kent carrying Chamber Two's permanent self-funded partnership home")
                + "\n\n"
                "CLARA\n"
                "Safe crossing to all eight harbors! Come on, Damian; Isabel's five-paper Wednesday edition hits Main Street boxes at five-thirty, and I want to buy our copy fair."
            )
        },
        "player_handoff": {
            "active_dilemma": "All eight transatlantic harbors have parted cleanly across America and the Atlantic at 250 clean turns, leaving late afternoon on Main Street with Isabel Morales, Martin Galloway, Calvin Briggs, and Sheriff Cole Harlan.",
            "prompt": "How does Damian step outside the Bramwell Chronicle newsroom at 5:45 PM as Isabel Morales's historic five-paper edition rolls onto Main Street?",
        },
    }

    # =========================================================================
    # BEAT 315: The Unbought Ledger on Main Street (Wednesday, May 5, 2027 | 5:45 PM)
    # =========================================================================
    move_315 = (
        "Four hours and fifteen minutes later at five-forty-five golden Wednesday afternoon along "
        "the warm brick sidewalk outside the Bramwell Chronicle newsroom, I stand calmly beside "
        "unshielded Clara and Henrik with both hands empty and zero compulsion across two hundred "
        "and fifty-one consecutive beats. Watching Councilman Calvin Briggs drop two honest "
        "quarters into the metal sidewalk rack rather than take a free paper beside Sheriff Cole "
        "Harlan and Investigator Martin Galloway -- fresh down from his quiet fourteen-dollar "
        "radiator office in rural Blue Ridge exile -- I step quietly back from the open brick "
        "doorway as Isabel Morales lifts a fresh ink-smelling bundle of her five-paper Wednesday "
        "front page straight into the May light."
    )
    beat_315: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 315,
            "scene_title": "The Unbought Ledger on Main Street",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2027-05-05T17:45:00Z",
            "in_world_day_label": "Wednesday, May 5, 2027 -- 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from 2027-05-05T13:30:00Z to 2027-05-05T17:45:00Z (Wednesday golden late afternoon on Main Street).",
            "why_cut_here": "Pays off every single permanent local cost and fiercely unbought ally cleanly in golden daylight: Isabel Morales keeping Creek Tavern permanently unpardoned while rooting her five-paper bureau on Main Street, Martin Galloway choosing his quiet $14-radiator Blue Ridge exile, Celeste Bain spotless finishing month three in Nassau, Calvin Briggs paying two quarters into the box and vowing to audit every November budget, and Sheriff Cole Harlan keeping Main Street spotless.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel, Martin Galloway, Calvin Briggs, and Sheriff Harlan want to lock in Bramwell Crossing's ordinary, unbought everyday civic life with zero fairy-tale amnesty or ridge-house patronage.",
                    "what_if_they_fail": "Erasing Creek Tavern, Galloway's exile, or Briggs's healthy fiscal skepticism would cheapen five seasons of real moral weight.",
                    "why_now": "The historic Wednesday five-paper print edition just hit the Main Street sidewalk rack.",
                },
                "value_charge_flip": "civic_watchdogs: wartime_scrutiny -> permanent_peacetime_accountability",
                "active_opposition_and_clock": "Zero dramatic clocks -- permanent democratic vigilance on Main Street keeps every house honest.",
                "someone_behaves_badly": "Isabel Morales refuses to let Henrik pay a dollar for a fifty-cent paper and tells Damian straight to his face that Creek Tavern stays unpardoned in cabinet one forever so a free press never forgets why it sits two blocks from his gate.",
            },
            "core_problem": "IS: Peace has arrived in Bramwell Crossing, yet real permanent scars and healthy skepticism remain right where they belong. SHOULD: Celebrate ordinary unbought accountability -- quarters in a paper box, a silent $14 radiator, a spotless Sheriff's patrol, and a reporter who never forgets.",
            "pressure_and_dilemma": "Damian accepts openly that Isabel's unpardoned Creek Tavern file and Briggs's November budget audits are not punishments -- they are the proof this town is genuinely free.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her five-paper Atlantic bureau headquarters stays planted on Bramwell's Main Street strictly on syndicate ink",
                        "Creek Tavern stays permanently unpardoned in cabinet one beside 251 verified clean turns",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Genuine warmth for Clara Reid beneath her razor editorial armor",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "His $14 bled radiator in rural Blue Ridge exile stays dead silent",
                        "Celeste Bain finished month three of her 12-month Bahamian Bar supervisory probation spotless",
                        "Grant Whitaker's federal trial docket stays locked tight",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Real contentment choosing his rural mountain circuit over Richmond promotion games",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
            },
            "cause_and_effect": "Because Bramwell voters and Judge Halstead sealed the post-bloodline Constitution -> Main Street settles into permanent, fiercely unbought peacetime accountability under Isabel's press, Galloway's Blue Ridge desk, Briggs's council scrutiny, and Harlan's open Channel One badge -> Damian and Clara enter tonight with zero debts hidden behind locked doors.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Finally forgive Damian for Beat 4's Creek Tavern compulsion because he completed 251 clean turns.",
                    "original_chosen_reaction": "Print all 251 clean turns honestly on page one while telling Damian straight across the brick sill that Creek Tavern stays unpardoned in cabinet one forever -- proving real forgiveness cannot be bought with good press.",
                    "new_light_reframe": "Locks in one of the series' fiercest, truest ethical invariants.",
                    "voice_fingerprint_check": "Brisk newsroom steel, exact fifty-cent change, zero sentimentality.",
                },
                {
                    "character_id": "npc_calvin_briggs",
                    "obvious_cliche_reaction": "Become Damian's warm personal friend after winning May 4 together.",
                    "original_chosen_reaction": "Drop two exact quarters into the metal newspaper box, nod crisp respect to Clara, and remind Damian dryly he still intends to audit Bramwell's watershed maintenance ledger every single November.",
                    "new_light_reframe": "Captures authentic small-town democracy where respect never requires sycophancy.",
                    "voice_fingerprint_check": "Blunt hardware-store practicality, exact coins, zero flattery.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "251 consecutive clean turns; genuine wry appreciation for Isabel keeping Creek Tavern in ink and Briggs auditing November budgets.",
                    "whole_life_pressure": "First completely clock-free evening ahead with Clara upstairs once dusk settles.",
                    "sensory_perceptions": {
                        "sight": "Bold newsprint headline gleaming in golden May sun, Calvin Briggs's two quarters clinking into steel, Sheriff Cole Harlan resting a relaxed forearm on his cruiser door.",
                        "hearing": "Press rollers winding down downstairs and distant laughter along Main Street.",
                        "touch_and_kinesthetics": "Warm brick sunlight across empty hands.",
                        "smell": "Fresh printer ink, warm bakery air, blooming Bradford pear along the curb.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Standing on the courthouse steps in November when Isabel first swore she would keep a live notebook trained on Halvorsen Manor's gate forever."],
                    "emotions": {"surface_emotion": "dry_unarmored_respect", "hidden_underlying_emotion": "deep_belonging_in_daylight"},
                    "needs": ["Honor every watchdog on Main Street without asking for amnesty"],
                    "intentions": "Buy a paper cleanly with exact change and walk home beside unshielded Clara.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce editorial independence -- refuses soft endings and refuses to leave the valley that made her career.",
                    "whole_life_pressure": "Checking wire pickup from Richmond, Charleston, Savannah, Baltimore, and London before six.",
                    "sensory_perceptions": {
                        "sight": "Fresh bundles of her five-paper Wednesday edition selling brisk along the brick walk.",
                        "hearing": "Two quarters clinking clean inside the metal rack.",
                        "touch_and_kinesthetics": "Ink-stained thumb resting crisp on folded newsprint.",
                        "smell": "Solvent ink and May sun.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Sitting on a walnut stool in Creek Tavern six months ago realizing her skull belonged strictly to herself."],
                    "emotions": {"surface_emotion": "sharp_unbought_poise", "hidden_underlying_emotion": "deep_pride_in_her_craft"},
                    "needs": ["Keep her five-paper Atlantic bureau independent forever right on Main Street"],
                    "intentions": "Deliver exact change, keep Creek Tavern unpardoned on the record, and keep covering Bramwell straight.",
                    "internal_monologue": "Five papers paying my ink, London stringer filing clean, and Creek Tavern sitting right in drawer one so nobody ever gets lazy. Best beat in Virginia.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Unbothered peace with his rural Blue Ridge exile -- earned his conscience and kept it.",
                    "whole_life_pressure": "Driving five miles down Mill Creek to cook pork chops before dark.",
                    "sensory_perceptions": {
                        "sight": "Calm sunny Main Street with zero sirens, zero federal vans, and zero Richmond lawyers.",
                        "hearing": "Sheriff Cole Harlan trading quiet jokes with Calvin Briggs.",
                        "touch_and_kinesthetics": "Folded newspaper crisp under his leather-sleeved arm.",
                        "smell": "Warm ink and pine breeze.",
                        "taste": "Diner black coffee.",
                    },
                    "triggered_memories": ["Telling his Richmond Director in November to assign him permanent mountain-circuit exile if he liked because his Inspector-General report was hitting the Governor's desk at three."],
                    "emotions": {"surface_emotion": "gruff_earned_contentment", "hidden_underlying_emotion": "warm_affection_for_his_mountain_circuit"},
                    "needs": ["Keep rural state oversight clean and honest"],
                    "intentions": "Report Celeste Bain's spotless third month and head home to his silent $14 radiator.",
                    "internal_monologue": "Richmond tried burying me in mountain exile and accidentally handed me the best view and quietest fourteen-dollar radiator in Virginia.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, sparkling joy seeing Bramwell Crossing wholly awake, unbought, and alive.",
                    "whole_life_pressure": "Driving east to Goochland tomorrow morning to watch Vivienne raise Alderbrook's final heart-pine ridge cap.",
                    "sensory_perceptions": {
                        "sight": "Isabel smiling a rare genuine half-smile strictly at her while holding Damian to steel.",
                        "hearing": "Clink of quarters in the paper box.",
                        "touch_and_kinesthetics": "Warm newsprint folded neat against her forearm.",
                        "smell": "Printer ink and late afternoon lilac.",
                        "taste": "Clean spring air.",
                    },
                    "triggered_memories": ["Standing on the courthouse steps six months ago hearing Isabel say she was keeping both of them honest."],
                    "emotions": {"surface_emotion": "warm_clear_joy", "hidden_underlying_emotion": "deep_tenderness_toward_damian"},
                    "needs": ["Walk home into their first clock-free night since October"],
                    "intentions": "Thank Isabel, Martin, Calvin, and Cole cleanly and head up Mill Creek Road with Damian.",
                    "internal_monologue": "Isabel unbought, Martin happy beside his quiet radiator, Calvin auditing November budgets, and Cole running spotless patrol. This is what home looks like.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Tidewater anticipation driving back east ahead of tomorrow morning's Alderbrook heart-pine ridge cap.",
                    "whole_life_pressure": "Checking tomorrow's ten-thirty lift rigging with her Goochland foreman.",
                    "sensory_perceptions": {
                        "sight": "Late afternoon sunlight gleaming off dressed Alderbrook limestone window sills as she turns up her drive.",
                        "hearing": "Gravel crunching under her tires and evening robins calling across the James River meadow.",
                        "touch_and_kinesthetics": "Warm leather steering wheel steady under her palms.",
                        "smell": "Fresh-sawn Virginia heart pine.",
                        "taste": "Clean country air.",
                    },
                    "triggered_memories": ["Refusing Henrik's carpenters over charred winter glass five months ago."],
                    "emotions": {"surface_emotion": "fierce_quiet_satisfaction", "hidden_underlying_emotion": "warm_readiness_for_tomorrow"},
                    "needs": ["See Alderbrook's ridge cap bolted plumb on her own budget tomorrow at ten-thirty"],
                    "intentions": "Prepare a small potted division of open-science winter crimson vervain for Clara's visit tomorrow morning.",
                    "internal_monologue": "Course six plumb, limestone sills set, heart-pine rafters waiting on the ridge cap tomorrow at ten-thirty, and not one Halvorsen dime in the mortar.",
                    "offscreen_activity": "Arrives back at Alderbrook Hall in Goochland ahead of dusk, inspects the rigged heart-pine ridge cap with her foreman, and pots a thriving division of winter crimson vervain for Clara's morning visit.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BRAMWELL CHRONICLE NEWSROOM - LATE AFTERNOON\n\n"
                "Golden May sun slants across Main Street bricks. ISABEL lifts fresh five-paper bundles into the metal sidewalk rack: 'BRAMWELL LOCKS VAULT ONE BEYOND BLOODLINES: 56.4% TURNOUT, 62.8% YES.' CALVIN BRIGGS drops two exact quarters into the slot beside SHERIFF COLE HARLAN, INVESTIGATOR GALLOWAY, unshielded CLARA, HENRIK, and empty-handed Damian.\n\n"
                "CALVIN BRIGGS\n"
                "Fifty cents paid fair, Isabel; nobody takes a free copy off Main Street. Clean morning in court, Clara, and fair salute to Walter Hollis. Do not expect me to go soft on the council bench, Mr. Halvorsen: come November I am auditing Bramwell's watershed maintenance budget down to the last gravel culvert!\n\n"
                "ISABEL hands Clara a fresh copy and shuts Henrik's offered dollar bill down crisp.\n\n"
                "ISABEL\n"
                "Keep exact change, Henrik; my five-paper Atlantic bureau stays headquartered right on this Main Street sidewalk strictly on syndicate ink, zero favors owed! And hear me plain, Damian: page one prints all two hundred fifty-one clean turns fair and square, yet October twenty-ninth behind Creek Tavern stays unpardoned in cabinet one forever so neither of us forgets why a free press sits two blocks from your gate! "
                + sc("M", "person_or_agent", "npc_isabel", 25, {"social_relational": "permanent_unbought_five_paper_main_street_bureau_creek_tavern_unpardoned"}, "Isabel roots her fiercely unbought five-paper Atlantic bureau on Main Street while keeping Creek Tavern permanently unpardoned on the record")
                + "\n\n"
                "INVESTIGATOR GALLOWAY tucks his paid paper neatly under his arm, gruff mountain ease settling across his features.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Final wire off my desk before supper, Clara: Nassau logged Celeste Bain spotless closing month three of her twelve-month bar probation, Grant Whitaker's federal trial docket holds solid, and Richmond finally asked if I wanted a desk transfer back east. Told my Director no thank you; my fourteen-dollar bled radiator runs dead silent, coffee is better up here, and rural Blue Ridge exile suits me fine! "
                + sc("M", "person_or_agent", "npc_investigator_galloway", 25, {"emotional": "grounded_permanent_exile_pride -> serene_chosen_blue_ridge_circuit"}, "Martin Galloway declines Richmond's transfer and chooses his quiet $14-radiator Blue Ridge circuit permanently")
                + "\n\n"
                "SHERIFF COLE HARLAN adjusts his permanent silver star with an easy grin.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Channel One logged zero complaints all day, three hundred ninety-six public acres stand green and quiet, and Walter Hollis is already loading fishing rods onto his porch. See you folks around town!\n\n"
                "CLARA tucks her fresh fifty-cent Chronicle warmly beneath her arm, glancing up at Damian in golden light.\n\n"
                "CLARA\n"
                "Not one bought watchdog anywhere on Main Street, Damian, and for the first time since October rain there is not a single ticking clock waiting past sunset. Walk me up the ridge."
            )
        },
        "player_handoff": {
            "active_dilemma": "Every single Season 5 clock is retired in daylight, every watchdog stands unbought on Main Street, and for the first night since Beat 1 there is zero deadline waiting past sunrise.",
            "prompt": "How does Damian spend this first wholly clock-free May night upstairs beside unshielded Clara across 252 consecutive clean turns?",
        },
    }

    # =========================================================================
    # BEAT 316: After Two Hundred Fifty-Two Turns (Wednesday, May 5, 2027 | 10:15 PM)
    # 50% NON-GRAPHIC SOFT-EROTIC ADULT SENSUAL PROSE (EXACT 50/50 WITH BEAT 308!)
    # =========================================================================
    move_316 = (
        "Four hours and thirty minutes later at ten-fifteen quiet Wednesday night upstairs in "
        "Halvorsen Manor's softly lamplit bedroom -- reaching two hundred and fifty-two "
        "consecutive turns without compelling a single living soul on our very first evening since "
        "October rain with zero court clocks, zero coastal ultimatums, and zero secrets locked "
        "behind iron anywhere across two oceans. Leaving Henrik peacefully downstairs sketching "
        "trail footbridges by the quiet hearth, I set my dark linen coat across the oak chair, "
        "cross unhurriedly to unshielded Clara beside the open May window overlooking all three "
        "hundred ninety-six blossoming public acres, slide both warm palms smoothly along her "
        "waist, and tell her softly that for a hundred and sixty-three years I mistook holding the "
        "room for having a home, until she taught me how much deeper it feels when neither of us "
        "holds a lock."
    )
    beat_316: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 316,
            "scene_title": "After Two Hundred Fifty-Two Turns",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2027-05-05T22:15:00Z",
            "in_world_day_label": "Wednesday, May 5, 2027 -- 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h 30m from 2027-05-05T17:45:00Z to 2027-05-05T22:15:00Z (Wednesday night, first completely clock-free evening since Beat 1).",
            "why_cut_here": "Delivers the earned, consenting non-graphic soft-erotic adult sensual half of Chunk 22's exact 50/50 intimacy balance (paired cleanly with Beat 308's crisp HBO fade-to-black) at 252 clean turns, celebrating complete emotional parity once every 1864 and 2027 clock stands closed.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara claim their first unhurried, clock-free night of chosen intimacy together with every constitutional burden finally settled.",
                    "what_if_they_fail": "Rushing past earned tenderness into the final curtain would rob their 320-beat love story of its quiet peak.",
                    "why_now": "Judge Halstead's Chancery Lock is sealed, Walter's brass key sits in Tessa's palm, and zero deadlines wait past sunrise.",
                },
                "value_charge_flip": "shared_life: wartime_devotion -> permanent_peacetime_home",
                "active_opposition_and_clock": "Zero external clocks -- pure unhurried consensual closeness and chosen stillness.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For the first time since Thursday October 29, 2026, zero enemies, zero warrants, and zero ultimatums sit outside the door. SHOULD: Meet each other wholly unhurried in warm May air, proving devotion outlives every crisis that forged it.",
            "pressure_and_dilemma": "No crisis drives them into each other's arms tonight -- only pure, sovereign adult choice.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian has walked 252 straight turns without forcing a single living mind",
                        "Her grandmother's brass locket rests forever retired inside Vault Two while Vault One belongs to free citizens",
                        "Tomorrow morning they drive east to watch Vivienne raise Alderbrook's self-funded heart-pine ridge cap",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Nothing hidden between them",
                    ],
                    "must_not_know": [
                        "Nothing concealed",
                    ],
                },
            },
            "cause_and_effect": "Because every Season 1-5 storm closed cleanly in daylight and zero clocks remain -> Damian and unshielded Clara share unhurried, consenting sensual devotion in warm May air -> both step into Thursday's final day wholly anchored and serene.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver an overly grand fairytale vow promising eternal perfection.",
                    "original_chosen_reaction": "Tease him softly about Isabel keeping Creek Tavern in cabinet one and Calvin Briggs auditing November culverts before drawing him into slow, deeply tender non-graphic sensual closeness.",
                    "new_light_reframe": "Keeps their passion grounded in real humor, warm skin, steady breath, and lived equality.",
                    "voice_fingerprint_check": "Dry affectionate archival wit melting into unhurried adult warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "252 consecutive zero-compulsion turns; deep unhurried longing wholly free of possession or haste.",
                    "whole_life_pressure": "Morning drive east to Alderbrook Hall at nine sharp.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight softening dark walnut and warm pale linen, open shutters framing May blossoms and moonlit Mill Creek.",
                        "hearing": "Soft night wind in apple leaves and Clara's unhurried breath warming his collar.",
                        "touch_and_kinesthetics": "Warm linen and soft skin yielding cleanly beneath patient palms along her waist and ribs.",
                        "smell": "Blossoming orchard air, faint cedar, clean rain-warmed skin.",
                        "taste": "Sweet warmth of her mouth.",
                    },
                    "triggered_memories": ["The November evening she set her brass locket onto his desk and chose him completely unshielded at eight-thirteen."],
                    "emotions": {"surface_emotion": "deep_patient_devotion", "hidden_underlying_emotion": "overwhelming_peaceful_love"},
                    "needs": ["Hold unshielded Clara close with complete tenderness and zero haste"],
                    "intentions": "Savor every unhurried moment until May sunrise.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total unshielded sovereign ease -- zero locket, zero deadline, pure chosen desire.",
                    "whole_life_pressure": "Packing her small archival transition folder for tomorrow evening's final Archive shift.",
                    "sensory_perceptions": {
                        "sight": "Damian's dark eyes utterly open and unguarded beneath warm bedside lamplight.",
                        "hearing": "Steady hush of spring night beyond the sill.",
                        "touch_and_kinesthetics": "Damian's warm mouth tracing unhurriedly from her lips along her jaw to the steady pulse above her collarbone, palms holding her waist with patient restraint.",
                        "smell": "Cedar, night blossoms, warm linen.",
                        "taste": "Faint bourbon warmth on his lips.",
                    },
                    "triggered_memories": ["Closing the brass padlock in October rain never imagining this exact quiet warmth waited six months ahead."],
                    "emotions": {"surface_emotion": "radiant_unhurried_desire", "hidden_underlying_emotion": "complete_chosen_belonging"},
                    "needs": ["Keep his hands warm against her and let the clockless May night linger slow"],
                    "intentions": "Draw Damian gently across the pale linen with zero rush and zero barriers left between them.",
                    "internal_monologue": "Zero deadlines past sunrise, two hundred fifty-two clean turns, and this warm pulse right under my hands. Every hard mile led straight here.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet fraternal fulfillment drafting cedar footbridge joints for Bramwell's public river trail.",
                    "whole_life_pressure": "Measuring creek-span timber clearances for Tessa Whitmore's open county maintenance log.",
                    "sensory_perceptions": {
                        "sight": "Crisp graphite joinery lines across heavy drafting paper under the green library shade.",
                        "hearing": "Night wind stirring the porch maples.",
                        "touch_and_kinesthetics": "Scarred left shoulder easy against soft flannel.",
                        "smell": "Pencil cedar and faint woodsmoke.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Rebuilding the west portico white-oak posts beside Damian in November frost."],
                    "emotions": {"surface_emotion": "serene_craft_absorption", "hidden_underlying_emotion": "quiet_joy_for_damian_and_clara"},
                    "needs": ["Finish the east creek footbridge sketch before turning in"],
                    "intentions": "Join Damian and Clara on the morning drive east to Vivienne's Alderbrook ridge raising.",
                    "internal_monologue": "No vaults left to guard in the dark, just a sturdy footbridge over Mill Creek and two people upstairs who earned every quiet breath.",
                    "offscreen_activity": "Finishes drafting cedar footbridge plans for Bramwell's public river trail by the downstairs library lamp and turns in peacefully ahead of tomorrow's drive to Alderbrook Hall.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Warm May breeze drifts past open shutters over all 396 blossoming public acres while soft amber lamplight glows across dark walnut. Unshielded CLARA leans effortlessly into Damian's steady palms, sliding both warm hands smoothly up to unfasten his dark linen collar with dry, radiant tenderness.\n\n"
                "CLARA\n"
                "Admit it cleanly, Mr. Halvorsen: Isabel Morales keeping Creek Tavern permanently in drawer one and Calvin Briggs threatening to audit November gravel culverts might be the sweetest bedtime lullaby this house has ever heard. Two hundred and fifty-two consecutive turns without forcing a single living mind, zero court clocks waiting past sunrise, and every lock in Bramwell Crossing belongs to free neighbors. Come here. "
                + sc("M", "person_or_agent", "pc_damian", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "serene_244_beat_pre_ballot_parity -> deep_252_beat_clockless_devotion"}, "Damian meets unshielded Clara in unhurried, consenting sensual devotion on their first clock-free night across 252 clean turns")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 25, {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "luminous_post_bloodline_freedom -> radiant_252_beat_clockless_devotion"}, "Unshielded Clara meets Damian in patient, consenting adult intimacy free of every 1864 and 2027 clock")
                + "\n\n"
                "Her fingertips glide warmly into the dark hair at his nape as she rises gently onto her toes, meeting his lips in a slow, lingering kiss rich with quiet heat and unhurried certainty.\n\n"
                "CLARA\n"
                "Slow, love. Keep your hands warm right along my waist and ribs while this soft cotton slips easy off my shoulder. Tomorrow morning we watch Vivienne bolt golden heart pine over Alderbrook's walls on her own good name, and tomorrow night brings Thursday at ten-forty-five. Tonight I want only your mouth moving unhurriedly along my jaw and throat while May blossoms scent this room.\n\n"
                "Amber lamplight glides softly across warm skin as Damian's lips trace in patient restraint from her mouth along the curve of her neck down to the steady pulse resting above her collarbone, every caress lingering gently while her breath warms his cheek and her palms slide slowly down his spine.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the hillside sleeps outside these shutters and our own quiet pulse fills the room. Zero brass lockets resting cold between us, zero hollow midnight bargains, zero debts left hiding behind locked stone. Only warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn people who finally built a real home with zero walls around it. Hold me close until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as amber lamplight softens the curve of her shoulder and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Morning dawns on Thursday, May 6, 2027 -- the final day of the series -- opening with Dr. Vivienne Hargrave's self-funded Alderbrook Hall heart-pine ridge raising along the James River.",
            "prompt": "How does Damian stand cleanly outside Vivienne Hargrave's wrought-iron work apron at 10:30 AM Thursday as golden Virginia heart pine caps Alderbrook Hall?",
        },
    }

    return [
        (move_313, beat_313),
        (move_314, beat_314),
        (move_315, beat_315),
        (move_316, beat_316),
    ]


def _build_chunk_22_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 317-320 (Heart Pine Over Alderbrook, Two Brothers by the Open Gate, Last Lamp in the Archive, Two Hundred Fifty-Six Clean Turns -- GRAND SERIES CURTAIN!)."""

    # =========================================================================
    # BEAT 317: Heart Pine Over Alderbrook (Thursday, May 6, 2027 | 10:30 AM)
    # =========================================================================
    move_317 = (
        "Twelve hours and fifteen minutes across the fade-to-black to ten-thirty bright Thursday "
        "morning east along the sunlit James River at Alderbrook Hall, I step calmly out of our "
        "sedan beside unshielded Clara and Henrik strictly outside Dr. Vivienne Hargrave's "
        "wrought-iron work apron with empty hands and zero compulsion across two hundred and "
        "fifty-three consecutive beats. Watching Vivienne's own Goochland carpenters bolt the "
        "final golden Virginia heart-pine ridge cap plumb atop her dressed limestone window sills "
        "and course six strictly on her five-year restructured budget -- zero Halvorsen mortar and "
        "zero Halvorsen debt -- I smile quietly as Vivienne walks across the sunlit grass carrying "
        "a small terracotta pot holding a thriving division of open-science winter crimson vervain."
    )
    beat_317: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 317,
            "scene_title": "Heart Pine Over Alderbrook",
            "location_id": "loc_alderbrook_hall_conservatory",
            "in_world_timestamp": "2027-05-06T10:30:00Z",
            "in_world_day_label": "Thursday, May 6, 2027 -- 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 15 minutes",
            "calendar_check": "Advances monotonically +12h 15m from 2027-05-05T22:15:00Z to 2027-05-06T10:30:00Z (Thursday morning -- final day of the series).",
            "why_cut_here": "Pays off Vivienne Hargrave's entire Seasons 2-5 Tidewater arc: from charred kerosene glass in Thanksgiving frost to a gleaming self-funded golden heart-pine ridge cap rising strictly on her own 5-year budget with zero Halvorsen debt, closing Nathaniel Hargrave's 1864 river ledger as sovereign equals.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne Hargrave wants to share the exact moment her self-funded ridge cap locks plumb over Alderbrook with Clara, Henrik, and Damian strictly as equals who owe zero favors between houses.",
                    "what_if_they_fail": "Accepting even one beam of Halvorsen charity would have violated her father's honest restructuring and Thomas Hargrave's proud independence.",
                    "why_now": "Thursday 10:30 AM is the scheduled ridge-cap topping before glazier sashes arrive in June.",
                },
                "value_charge_flip": "hargrave_halvorsen_history: 1864_river_wound -> sovereign_equal_kinship",
                "active_opposition_and_clock": "Zero dramatic clocks -- pure earned craft and botanical stewardship across two continents.",
                "someone_behaves_badly": "Vivienne jokingly yet firmly waves Henrik back two paces from her sawhorse one last time, keeping her running zero-Halvorsen-mortar boundary sharp to the final nail.",
            },
            "core_problem": "IS: Charred winter glass and a 163-year-old river drowning once divided Alderbrook Hall from Halvorsen Manor. SHOULD: Stand together in May sunshine beneath golden heart pine paid 100% by Vivienne's own craft, gifting open-science winter crimson vervain back to Bramwell's public beds.",
            "pressure_and_dilemma": "No guilt, no debt, no erasure of 1864 -- just honest masonry standing plumb in daylight.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Alderbrook's golden heart-pine ridge cap just bolted plumb atop dressed limestone sills strictly on her own 5-year budget",
                        "Beatrice Ashworth landed back in Kent this morning to dry newly glazed 1840s rafters",
                        "USPTO Accession 2027-US-KEW-102 keeps winter crimson vervain open public science forever",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Quiet emotion remembering Thanksgiving night when she carried one living sprig across the James in sleet",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
            },
            "cause_and_effect": "Because Vivienne refused Halvorsen charity and paid down her father's restructured note on honest craft -> Alderbrook's golden Virginia heart-pine ridge cap bolts plumb over course six -> Vivienne gifts Clara an open-science crimson vervain division for Bramwell's public bed, closing Nathaniel Hargrave's river ledger cleanly as equals.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Grow tearful and proclaim complete sentimental forgiveness over December 1864.",
                    "original_chosen_reaction": "Wave Henrik dryly off her sawhorse one final time, hand Clara a potted division of open-science crimson vervain for Bramwell's public beds, and tell Damian cleanly that history stayed recorded while equal houses stood upright on their own legs.",
                    "new_light_reframe": "Honors Vivienne's fierce dry Tidewater dignity from Beat 66 through Beat 317.",
                    "voice_fingerprint_check": "Crisp botanist-builder authority, unsentimental warmth, concrete timber terms.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "253 consecutive clean turns; genuine admiration seeing Alderbrook's gleaming heart-pine roof framing catch the morning sun wholly free of Halvorsen money.",
                    "whole_life_pressure": "Driving back west across the Blue Ridge for afternoon quiet on the portico and tonight's Thursday ten-forty-five steps.",
                    "sensory_perceptions": {
                        "sight": "Golden resinous Virginia heart pine bolted cleanly atop pale dressed limestone sills, terracotta pot cradling deep-green leaves and bright crimson vervain buds.",
                        "hearing": "Wooden mallets tapping final ridge pegs home and James River breezes rustling sycamores.",
                        "touch_and_kinesthetics": "Warm morning sun on dark linen sleeves, empty hands resting lightly at his sides.",
                        "smell": "Fresh-sawn heart pine, lime mortar, rich potting loam, faint sharp vervain leaf.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Standing beside the Mill Creek boundary stone in November dusk facing Vivienne without Clara shielding him and telling the ugly truth about 1864."],
                    "emotions": {"surface_emotion": "dry_respectful_warmth", "hidden_underlying_emotion": "deep_peace_at_balanced_ledgers"},
                    "needs": ["Respect Vivienne's proud independence completely and carry her botanical gift back to Bramwell's public beds"],
                    "intentions": "Toast Alderbrook's rising glasshouse with plain coffee and head west before afternoon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign fulfillment watching her own carpenters bolt golden heart pine overhead with zero bank foreclosure and zero private debt.",
                    "whole_life_pressure": "June glazing delivery and autumn seed shipment to Kent's newly roofed Ashworth Herbarium.",
                    "sensory_perceptions": {
                        "sight": "Straight ridge line framed clean against bright Virginia sky, Henrik raising both mock-surrendering palms clear of her sawhorse.",
                        "hearing": "Foreman calling 'Plumb to the eighth, Doctor!' off the top staging plank.",
                        "touch_and_kinesthetics": "Warm clay terracotta steady between calloused botanist palms.",
                        "smell": "Resinous heart pine and crushed green vervain.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Looking across blackened glass shards on Thanksgiving night swearing she would clear charred iron with her own hands."],
                    "emotions": {"surface_emotion": "dry_luminous_command", "hidden_underlying_emotion": "deep_kinship_with_clara_henrik_and_damian"},
                    "needs": ["Hand Clara Bramwell's public crimson vervain division and keep equal footing forever"],
                    "intentions": "See her ridge cap locked and invite them back for autumn tea once glass meets heart pine.",
                    "internal_monologue": "Not a single Halvorsen dime in those sills or rafters, Nathaniel's name recorded honestly in Chesapeake ink, and winter vervain free to the whole world. Good morning, Thomas.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Scarred left shoulder easy in morning warmth; profound quiet relief seeing Alderbrook standing tall without a shadow of 1864 guilt hanging over it.",
                    "whole_life_pressure": "Afternoon trail walk back home on Halvorsen Manor's west portico.",
                    "sensory_perceptions": {
                        "sight": "Gleaming heart-pine joinery above pale limestone sills.",
                        "hearing": "Vivienne teasing him sharply about keeping his wallet west of Charlottesville.",
                        "touch_and_kinesthetics": "Both empty hands raised lightly clear of the sawhorse.",
                        "smell": "Fresh-cut heart pine and river air.",
                        "taste": "Clean morning coffee.",
                    },
                    "triggered_memories": ["Riding all night in December 1864 sleet carrying Nathaniel Hargrave's wool coat and brass surveyor compass to Alderbrook's door."],
                    "emotions": {"surface_emotion": "warm_amused_grace", "hidden_underlying_emotion": "century_old_guilt_finally_healed"},
                    "needs": ["Celebrate Vivienne's self-funded roof cleanly"],
                    "intentions": "Drive west with Damian and Clara and spend a quiet afternoon on their own rebuilt porch.",
                    "internal_monologue": "A hundred sixty-three years since I stood on this gravel in sleet carrying a drowned man's compass. Look at that golden heart pine catching May sun today.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Tender joy cradling the terracotta pot of crimson vervain -- no longer an herb of fear or secret defense, simply living public botany.",
                    "whole_life_pressure": "Last formal Archive evening shift at seven-thirty tonight before meeting Damian at ten-forty-five.",
                    "sensory_perceptions": {
                        "sight": "Deep crimson vervain flower buds opening cleanly in bright spring sunlight.",
                        "hearing": "Beatrice Ashworth's cheerful text chiming from Heathrow arrival.",
                        "touch_and_kinesthetics": "Warm terracotta pot balanced easily against her unshielded forearms.",
                        "smell": "Sharp peppery vervain and sweet fresh pine.",
                        "taste": "Clean spring air.",
                    },
                    "triggered_memories": ["Beat One's night rain when Damian caught the scent of dried bitter herbs from six feet away."],
                    "emotions": {"surface_emotion": "radiant_warm_wonder", "hidden_underlying_emotion": "profound_full_circle_gratitude"},
                    "needs": ["Plant Vivienne's crimson vervain division in Bramwell's open municipal botanical bed"],
                    "intentions": "Thank Vivienne as an equal friend and return west to Bramwell Crossing.",
                    "internal_monologue": "In October red vervain was armor hidden under wool. Today it is an open-science gift in a clay pot beneath Vivienne's self-funded roof.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet happiness walking his Winesap lane beside a healthy Martha-Anne.",
                    "whole_life_pressure": "Staking two young willows down near Halvorsen Manor's open river-trail gate after lunch.",
                    "sensory_perceptions": {
                        "sight": "Bright green willow shoots leafing cleanly along Mill Creek's public easement.",
                        "hearing": "Martha-Anne laughing lightly at a pair of cedar waxwings.",
                        "touch_and_kinesthetics": "Warm spring breeze on flannel sleeves.",
                        "smell": "Blossoming creek bottom and wet loam.",
                        "taste": "Crisp Winesap cider.",
                    },
                    "triggered_memories": ["Standing on his snowy porch in January refusing corporate bribery and manor charity alike."],
                    "emotions": {"surface_emotion": "quiet_grounded_joy", "hidden_underlying_emotion": "deep_thankfulness_for_martha_anne"},
                    "needs": ["Walk the open public trail with Martha-Anne this afternoon"],
                    "intentions": "Wave cleanly up toward Halvorsen Manor's rebuilt portico as neighbors without a lock between them.",
                    "internal_monologue": "Martha-Anne steady on her own feet, three hundred ninety-six acres open to our grandkids, and fifty-six percent turnout in pouring rain. Good spring.",
                    "offscreen_activity": "Finishes morning orchard pruning and plans an afternoon walk with Martha-Anne along Bramwell's open 84-acre public river trail.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY - MORNING\n\n"
                "May sun gilds dressed limestone window sills atop course six as Goochland carpenters tap the final golden Virginia heart-pine ridge cap plumb. Strictly outside the wrought-iron apron stand empty-handed Damian, HENRIK, and unshielded CLARA as VIVIENNE HARGRAVE crosses the sunlit grass carrying a clay pot of budding crimson vervain.\n\n"
                "GOOCHLAND FOREMAN\n"
                "(calling bright off the top staging plank)\n"
                "Ridge cap bolted plumb to the eighth, Doctor! Ready for June glass whenever your crew gives the nod!\n\n"
                "VIVIENNE HARGRAVE\n"
                "Keep both boots outside that iron chalk line, Henrik Halvorsen! You may admire straight Virginia heart pine from the gravel so long as your checkbook stays safely west of Charlottesville. Course six, dressed limestone sills, and golden rafters paid one hundred percent off my own five-year restructured budget, zero Halvorsen debt and zero Halvorsen mortar! "
                + sc("W", "location", "loc_alderbrook_hall_conservatory", 50, {"physical_condition": "self_funded_heart_pine_ridge_cap_bolted_plumb_zero_halvorsen_debt"}, "Vivienne Hargrave's carpenters top out Alderbrook Hall's golden heart-pine roof framing strictly on her own 5-year budget")
                + "\n\n"
                "HENRIK lifts both empty hands with dry, genuine amusement.\n\n"
                "HENRIK\n"
                "Not a finger near your timber, Doctor. Finest joinery on the James River, wholly yours. Beatrice texted from Heathrow ten minutes ago too; Kent's south glass cured tight in dry weather.\n\n"
                "VIVIENNE HARGRAVE sets the warm terracotta pot squarely into Clara's unshielded hands, dry Tidewater poise warming by one earned degree.\n\n"
                "VIVIENNE HARGRAVE\n"
                "For Bramwell's public conservation bed, Clara, bred strictly under open USPTO Accession One-Zero-Two science. Funny how things turn: six months ago crimson vervain meant hidden armor and burned glass; today it grows in broad daylight on both sides of the Atlantic where no syndicate can corner it. "
                + sc("M", "person_or_agent", "npc_vivienne_hargrave", 25, {"emotional": "luminous_sovereign_botanical_kinship -> serene_equal_house_closure"}, "Vivienne Hargrave closes Alderbrook's 1864 river ledger cleanly on equal sovereign footing with zero debt between houses")
                + "\n\n"
                "Vivienne meets Damian's calm eyes across the sunlit grass without flinching or softening history.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Nathaniel Hargrave's name stays honestly in Chesapeake ink, Damian, and my own hands built this roof back upright. Four hundred fifty thousand public conservation dollars, two hundred fifty-three clean turns, and zero favors owed between houses. Come back in October once glass meets heart pine, and I will pour all three of you honest Tidewater tea.\n\n"
                "CLARA\n"
                "We will hold you to October tea, Vivienne. Thank you for this pot, and thank you for teaching every one of us what standing upright on your own legs looks like."
            )
        },
        "player_handoff": {
            "active_dilemma": "Alderbrook Hall's golden heart-pine ridge cap stands plumb on Vivienne's own craft, bringing Damian, Clara, and Henrik back west to Halvorsen Manor's rebuilt west portico for their final quiet afternoon.",
            "prompt": "How does Damian stand alone with Henrik on the white-oak west portico at 3:40 PM watching Russell and Martha-Anne Dalton stroll freely along Mill Creek's open public river trail?",
        },
    }

    # =========================================================================
    # BEAT 318: Two Brothers by the Open Gate (Thursday, May 6, 2027 | 3:40 PM)
    # =========================================================================
    move_318 = (
        "Five hours and ten minutes later at three-forty warm Thursday afternoon back home on "
        "Halvorsen Manor's rebuilt white-oak west portico overlooking all three hundred ninety-six "
        "blossoming public acres, I lean quietly beside Henrik against the smooth mortised rail "
        "with empty hands and zero compulsion across two hundred and fifty-four consecutive beats "
        "while Clara finishes packing her final Archivist transition folder indoors. Watching "
        "Russell Dalton and healthy, steady Martha-Anne Dalton walk arm in arm past our unlocked "
        "public river-trail gate beneath leafing creek-buffer willows without a glance of fear "
        "toward the ridge, I glance gently at the faint silver crease along Henrik's scarred left "
        "shoulder and ask my brother with dry, unarmored candor whether he still misses shattering "
        "bourbon tumblers on wet limestone steps."
    )
    beat_318: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 318,
            "scene_title": "Two Brothers by the Open Gate",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2027-05-06T15:40:00Z",
            "in_world_day_label": "Thursday, May 6, 2027 -- 3:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h 10m from 2027-05-06T10:30:00Z to 2027-05-06T15:40:00Z (Thursday afternoon back home in Bramwell Crossing).",
            "why_cut_here": "Pays off the five-season fraternal arc between Henrik and Damian directly from Beat 3's shattered crystal glass and Beat 53's silver-vervain shoulder wound: permanent real costs intact, Russell and Martha-Anne Dalton walking freely below their open gate, and Henrik choosing ordinary public carpentry under County Clerk Tessa Whitmore's open maintenance log.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Henrik take ten unhurried minutes alone as brothers to name honestly what giving up hereditary power and 163 years of secret shadows actually bought them.",
                    "what_if_they_fail": "Leaving the series' central fraternal bond unspoken before Beat 320 would leave Beat 3's wound only half-closed.",
                    "why_now": "Six months and one week after Beat 3, with every constitutional clock permanently closed and neighbors strolling freely past their open trail gate.",
                },
                "value_charge_flip": "fraternal_legacy: 1864_burden_and_watchfulness -> unburdened_ordinary_craft_and_home",
                "active_opposition_and_clock": "Zero dramatic clocks -- quiet earned brotherhood in May sunlight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For 163 years Henrik played exhausted night-watchman over Damian's reckless boredom, culminating in shattering Clara's glass on Beat 3 and taking silver shot in his left shoulder on Beat 53. SHOULD: Look straight at every permanent scar without wishing it erased and claim ordinary, useful days in an open valley.",
            "pressure_and_dilemma": "Permanent costs remain forever -- 396 ceded acres, $700,000 endowments, zero hereditary veto, Henrik's scarred shoulder -- and both brothers discover those exact costs are what finally made this house a home.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "His left shoulder scar from Beat 53's silver-vervain shot will stay stiff in damp weather forever",
                        "Russell and Martha-Anne Dalton walk freely along the open 84-acre public river trail without fear",
                        "County Clerk Tessa Whitmore approved his pro-bono footbridge carpentry strictly under Bramwell's open county maintenance log",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Quiet awe realizing how completely he trusts his younger brother now",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
                "npc_russell_dalton": {
                    "knows": [
                        "Martha-Anne walked the entire creek-buffer loop steadily on her own feet",
                        "All 396 public acres stand permanently protected under the ratified Tri-Pillar Constitution",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Warm neighborly respect tipping his cap casually up toward the porch",
                    ],
                    "must_not_know": [
                        "Anything supernatural about the brothers' 1864 lifespan",
                    ],
                },
            },
            "cause_and_effect": "Because both brothers renounced hereditary veto, honored 254 clean turns, and kept every permanent cost intact -> Russell and Martha-Anne Dalton stroll freely past their unlocked trail gate -> Henrik embraces ordinary pro-bono carpentry under Tessa Whitmore's public log, closing 163 years of fraternal vigil cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a tearful brotherly monologue about redemption.",
                    "original_chosen_reaction": "Flex his scarred left shoulder dryly, admit Beat 3's shattered bourbon glass was the best terrible mistake he ever made, wave casually down to Russell and Martha-Anne Dalton, and show Damian his county-approved cedar footbridge plans stamped cleanly by Tessa Whitmore.",
                    "new_light_reframe": "Grounds eternal brotherhood in wood shavings, honest scars, and ordinary neighborliness.",
                    "voice_fingerprint_check": "Dry, measured older-brother warmth, concrete joinery language.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "254 consecutive zero-compulsion turns; profound quiet ease leaning beside Henrik with zero century-old tension left between them.",
                    "whole_life_pressure": "Heading down to the Founders' Archive before seven-thirty for Clara's final transition evening.",
                    "sensory_perceptions": {
                        "sight": "Russell and Martha-Anne Dalton walking unhurriedly past the open public trail gate beneath bright green creek-buffer willows, Henrik's rolled cedar footbridge sketch resting beside mortised white oak.",
                        "hearing": "Mill Creek rushing cleanly over valley rocks and Martha-Anne's bright laugh floating up from the trail.",
                        "touch_and_kinesthetics": "Warm sun-cured white-oak portico rail smooth under empty palms.",
                        "smell": "Fresh cedar shavings, apple blossoms, warm mountain breeze.",
                        "taste": "Clear spring air.",
                    },
                    "triggered_memories": ["Beat 3 on wet granite steps when Henrik swept Clara's untouched bourbon tumbler off the rail swearing Damian could not leave a single quiet thing alone."],
                    "emotions": {"surface_emotion": "warm_dry_ease", "hidden_underlying_emotion": "deep_fraternal_love"},
                    "needs": ["Share this unhurried quiet moment with Henrik before evening arrives"],
                    "intentions": "Listen to Henrik's carpentry plans and walk down to Main Street when Clara steps out.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Unburdened fraternal belonging; scarred left shoulder stiff faintly in afternoon humidity, worn like an honest receipt.",
                    "whole_life_pressure": "Submitting his lumber cut-list to County Clerk Tessa Whitmore by Monday at nine sharp.",
                    "sensory_perceptions": {
                        "sight": "Martha-Anne Dalton strolling arm in arm beside Russell past the unlocked gate without a shadow of fear.",
                        "hearing": "Russell calling a friendly afternoon wave up across the creek slope.",
                        "touch_and_kinesthetics": "Worn graphite pencil balanced easy between his right fingers.",
                        "smell": "White oak, blossoming willows, clean sun.",
                        "taste": "Iced black tea.",
                    },
                    "triggered_memories": ["Sweeping that crystal glass off the Archive rail six months ago terrified they were heading straight into another 1864 fire."],
                    "emotions": {"surface_emotion": "dry_unburdened_warmth", "hidden_underlying_emotion": "profound_fraternal_peace"},
                    "needs": ["Put his hands to useful, ordinary county craft under open public rules"],
                    "intentions": "Build Bramwell's public river-trail footbridges under Tessa's open log and enjoy watching his brother walk home free tonight.",
                    "internal_monologue": "Three hundred ninety-six acres open to neighbors, a shoulder scar that remembers why, and zero secrets locked inside this house. First real home since eighteen sixty-four.",
                },
                {
                    "character_id": "npc_russell_dalton",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine warmth walking beside his recovered wife along land secured permanently for Bramwell's grandchildren.",
                    "whole_life_pressure": "Picking up groceries on Main Street before supper.",
                    "sensory_perceptions": {
                        "sight": "Two Halvorsen brothers leaning peaceful against their rebuilt white-oak porch rail up on the sunlit slope.",
                        "hearing": "Clear water slipping over Mill Creek stones.",
                        "touch_and_kinesthetics": "Martha-Anne's warm hand steady in the crook of his flannel arm.",
                        "smell": "Green willow leaves and spring earth.",
                        "taste": "Clean afternoon breeze.",
                    },
                    "triggered_memories": ["Hauling that storm-felled oak off Ridge Hollow Road in pouring rain two days ago."],
                    "emotions": {"surface_emotion": "easy_neighborly_warmth", "hidden_underlying_emotion": "deep_gratitude_for_martha_annes_health"},
                    "needs": ["Enjoy an unhurried afternoon walk with Martha-Anne"],
                    "intentions": "Wave friendly up to the portico and continue down the blossoming public trail.",
                    "internal_monologue": "Best view in the valley, Martha-Anne walking strong beside me, and not a single locked gate in sight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet joyful focus preparing her final transition binder indoors before heading to the Archive.",
                    "whole_life_pressure": "Setting Vivienne's potted crimson vervain safely by the sunroom window until she plants it in Bramwell's public conservation bed tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Bright crimson vervain buds catching afternoon sun inside the glass sunroom.",
                        "hearing": "Low, easy laughter floating in from Damian and Henrik out on the west portico.",
                        "touch_and_kinesthetics": "Smooth brass clasp of her leather portfolio clicking neat.",
                        "smell": "Vervain leaf and warm oak floors.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Packing that same leather portfolio in October rain when every document felt like ammunition."],
                    "emotions": {"surface_emotion": "serene_fondness", "hidden_underlying_emotion": "quiet_thrill_for_tonights_steps"},
                    "needs": ["Meet Tessa Whitmore and Walter Hollis at the Archive at seven-thirty"],
                    "intentions": "Step onto the porch in ten minutes so they can walk down to Main Street together.",
                    "internal_monologue": "Listen to those two laughing out on the portico. Six months ago they could barely stand on the same granite stair without breaking crystal.",
                    "offscreen_activity": "Places Vivienne's potted open-science crimson vervain on the sunlit sunroom ledge and packs her final archival transition portfolio for tonight's shift.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - AFTERNOON\n\n"
                "Warm May light washes all 396 blossoming public acres below Henrik's rebuilt white-oak rail. Along the unlocked public river-trail gate stroll RUSSELL DALTON and steady, smiling MARTHA-ANNE DALTON beneath leafing creek-buffer willows. Above, HENRIK leans easy beside empty-handed Damian with a rolled cedar sketch tucked under his good arm.\n\n"
                "RUSSELL DALTON\n"
                "(calling warm up the sunlit slope as Martha-Anne waves bright)\n"
                "Afternoon, Henrik, Damian! Martha-Anne walked every yard from the Winesap lane clear down to the springhouse stone without stopping once! Fine cedar work on those trail posts; see you boys in town!\n\n"
                "HENRIK lifts one unburdened hand in friendly salute, then flexes his scarred left shoulder lightly under gray linen with a dry, quiet laugh.\n\n"
                "HENRIK\n"
                "Miss shattering bourbon crystal on wet granite steps? Not for a second, Damian. Six months and one week ago I stood beneath those sycamores dead certain you would burn Bramwell Crossing to ash before Saturday night. Funny how wrong an older brother can be and feel so relieved about it.\n\n"
                "Henrik unrolls a neat graphite joinery sheet stamped with County Clerk Tessa Whitmore's blue approval seal across the white-oak rail.\n\n"
                "HENRIK\n"
                "Look at every permanent bill we paid to reach this afternoon: three hundred ninety-six public acres, seven hundred thousand endowment dollars, zero hereditary Halvorsen veto forever, and a silver-vervain crease in this left shoulder that still predicts rain better than W-B-R-M. Not one cent of it cheap, and I would not trade back a single inch. "
                + sc("M", "person_or_agent", "npc_henrik", 25, {"emotional": "serene_post_bloodline_conviction -> permanent_unburdened_ordinary_craft"}, "Henrik embraces permanent peacetime craft building Bramwell's public river-trail footbridges strictly under County Clerk Tessa Whitmore's open log")
                + "\n\n"
                "Henrik taps Tessa Whitmore's crisp county stamp with quiet dry pride.\n\n"
                "HENRIK\n"
                "County Clerk Whitmore approved my pro-bono cedar footbridge plans for the east creek crossing strictly under her open public maintenance log, zero favors and zero Halvorsen plaques allowed. Good honest work with my hands, Damian, right out in daylight where neighbors walk past without locking their doors.\n\n"
                "Inside the sunlit glass doors, CLARA steps out carrying her slim leather portfolio, smiling warmly at both brothers.\n\n"
                "CLARA\n"
                "Walter Hollis stops by the Archive in his fishing vest at seven-thirty sharp, gentlemen, and Tessa swore she will lock the brass padlock on my heels if I am one minute late. Walk down Main Street with me; tonight belongs to Thursday at ten-forty-five."
            )
        },
        "player_handoff": {
            "active_dilemma": "Golden Thursday twilight settles over Bramwell Crossing as Clara completes her last evening shift transitioning cleanly into Senior Municipal Archivist under County Clerk Tessa Whitmore.",
            "prompt": "How does Damian stand peacefully inside Founders' Archive Reading Room at 7:30 PM as Walter Hollis tips his fishing cap goodbye and Tessa Whitmore assumes full command of Vault One?",
        },
    }

    # =========================================================================
    # BEAT 319: Last Lamp in the Archive (Thursday, May 6, 2027 | 7:30 PM)
    # =========================================================================
    move_319 = (
        "Three hours and fifty minutes later at seven-thirty warm golden Thursday twilight inside "
        "Founders' Archive Reading Room, I lean calmly near the cedar coat rack beside Henrik "
        "with both hands open and zero compulsion across two hundred and fifty-five consecutive "
        "beats. Watching newly sworn County Clerk Tessa Whitmore inspect double-bolted Vault One, "
        "Vault Two's retired brass locket, Deed Book C, and oiled County Asset Tag four-oh-nine "
        "beside Senior Municipal Archivist Clara Reid while freshly retired Walter Hollis strolls "
        "in wearing a khaki Smith Mountain Lake fishing vest for one last dry goodbye, I wait "
        "quietly as Clara closes her transition ledger cleanly and steps out toward our final "
        "Thursday night."
    )
    beat_319: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 319,
            "scene_title": "Last Lamp in the Archive",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2027-05-06T19:30:00Z",
            "in_world_day_label": "Thursday, May 6, 2027 -- 7:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h 50m from 2027-05-06T15:40:00Z to 2027-05-06T19:30:00Z (Thursday golden twilight, 3 hours 15 minutes ahead of Beat 320's 10:45 PM Grand Series Curtain).",
            "why_cut_here": "Gives Walter Hollis, Tessa Whitmore, and Clara Reid one crisp, affectionate, unsentimental closing beat inside the heart of Bramwell's public vault -- confirming every archival object (Vault One, Vault Two's retired brass locket, Deed Book C, County Asset Tag 409) rests spotless in mortal civil-service hands before setting up Beat 320's 10:45 PM steps.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "County Clerk Tessa Whitmore wants Clara's transition inventory signed cleanly on time; retired Walter Hollis wants to drop off one last box of archival cotton gloves before leaving for Smith Mountain Lake at dawn.",
                    "what_if_they_fail": "Leaving the Archive transition fuzzy would blur the clean line between hereditary stewardship and mortal civil service.",
                    "why_now": "Thursday evening marks Walter's true departure and Clara's final transition inventory before her new civil-service conservation role begins Monday morning.",
                },
                "value_charge_flip": "archive_stewardship: anxious_dynastic_vault -> serene_everyday_civil_craft",
                "active_opposition_and_clock": "Zero dramatic clocks -- only Tessa's crisp Monday 9:00 AM conservation report deadline.",
                "someone_behaves_badly": "Tessa Whitmore dryly reminds Clara that hereditary romance ended yesterday and her first ordinary county conservation report is due on Tessa's desk Monday at 9:00 AM sharp -- drawing a warm laugh from Walter Hollis.",
            },
            "core_problem": "IS: Six months of court orders, raids, and secret locks are finally replaced by ordinary, incorruptible county bookkeeping. SHOULD: Close the Archive reading lamp with humor, dignity, and spotless civil-service pride.",
            "pressure_and_dilemma": "No crisis remains -- only the sweet weight of real everyday work worth doing.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_tessa_whitmore": {
                    "knows": [
                        "Vault One, Vault Two's retired brass locket, Deed Book C, and oiled County Asset Tag 409 are inventoried spotless",
                        "Clara begins Monday morning strictly as Senior Municipal Archivist & Conservation Scholar",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Deep affection for both Walter Hollis and Clara beneath her crisp county-clerk dry humor",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "His bass boat sits hitched in his driveway ready for a five AM Smith Mountain Lake launch",
                        "Bramwell County's vaults are safer tonight than at any point in his thirty years",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Warm pride watching Tessa run the room effortlessly",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
            },
            "cause_and_effect": "Because Judge Halstead sealed the Tri-Pillar Constitution and Walter passed his brass key -> Tessa Whitmore assumes serene everyday command of Vault One, Vault Two's retired locket, Deed Book C, and Asset Tag 409 while Walter heads to Smith Mountain Lake -> Clara closes the reading lamp and walks out toward Thursday 10:45 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa_whitmore",
                    "obvious_cliche_reaction": "Thank Clara reverently for saving the town and promise eternal friendship.",
                    "original_chosen_reaction": "Sign off Clara's transition log crisp, check County Asset Tag 409's brass dust cover, and tell Clara deadpan her Monday conservation report sits due at nine sharp like every other county employee.",
                    "new_light_reframe": "Makes Bramwell's post-bloodline future feel vibrantly real, grounded, and permanent.",
                    "voice_fingerprint_check": "Crisp county-clerk authority laced with dry Virginia humor.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Wipe away tears and deliver a grand moral lesson.",
                    "original_chosen_reaction": "Drop by wearing a khaki fishing vest with a dry grin, double-check that nobody forgot line fourteen of the visitor log, and wish Clara and Damian a decent evening before heading home to pack tackle.",
                    "new_light_reframe": "Gives Walter Hollis an unforgettable, grounded curtain call.",
                    "voice_fingerprint_check": "Warm modest thirty-year clerk cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "255 consecutive clean turns; serene quiet enjoyment watching Walter Hollis in a fishing vest and Tessa Whitmore running Vault One like iron clockwork.",
                    "whole_life_pressure": "Two clean crystal tumblers and neat bourbon waiting up the hill ahead of ten-forty-five sharp.",
                    "sensory_perceptions": {
                        "sight": "Amber reading lamps gleaming over double-bolted Vault One, oiled County Asset Tag 409 under its neat canvas dust hood, Walter Hollis grinning in khaki tackle pockets.",
                        "hearing": "Crisp snap of Clara's leather portfolio buckle and warm easy laughter.",
                        "touch_and_kinesthetics": "Warm cedar coat-rack edge smooth beside empty hands.",
                        "smell": "Beeswax, rag parchment, May evening air drifting past the tall door.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing outside this exact brass threshold in November morning frost waiting for Box Fourteen's pink requisition carbon."],
                    "emotions": {"surface_emotion": "warm_amused_stillness", "hidden_underlying_emotion": "deep_gratitude_at_255_clean_turns"},
                    "needs": ["Bid Walter and Tessa good evening and meet Clara on Beat One's steps at ten-forty-five"],
                    "intentions": "Walk up with Henrik to fetch two crystal tumblers and meet Clara under the brass carriage lamp.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa_whitmore",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet joy inheriting a spotless desk and a partner-scholar in Clara Reid.",
                    "whole_life_pressure": "Locking up at eight sharp so she can catch supper with her sister.",
                    "sensory_perceptions": {
                        "sight": "Walter's worn brass desk key gleaming on her own key ring, Clara smiling bright at her nine-AM Monday joke.",
                        "hearing": "Walter laughing softly by the brass counter rail.",
                        "touch_and_kinesthetics": "Solid steel bolt of Vault One cool and sure under her check.",
                        "smell": "Lemon wood oil and old rag ink.",
                        "taste": "Clear water.",
                    },
                    "triggered_memories": ["Meeting Clara for the first time in February thaw questioning why any surname owned a public vault."],
                    "emotions": {"surface_emotion": "crisp_warm_command", "hidden_underlying_emotion": "genuine_joy_and_respect"},
                    "needs": ["Sign off Clara's transition log cleanly and lock the inner vault"],
                    "intentions": "Send Walter off to Smith Mountain Lake and hold Bramwell's records spotless for the next thirty years.",
                    "internal_monologue": "Vault One bolted, Vault Two's locket logged, Deed Book C cataloged, Asset Tag four-oh-nine oiled, and Henrik's cedar footbridge plans stamped clean. Good first full day on the job.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure earned lightness wearing a fishing vest instead of a wool tie for the first time in thirty years.",
                    "whole_life_pressure": "Five AM alarm tomorrow morning to launch on Smith Mountain Lake.",
                    "sensory_perceptions": {
                        "sight": "Tessa Whitmore standing squarely behind the marble desk he wore smooth over three decades.",
                        "hearing": "Soft evening chimes from the courthouse clocktower across the square.",
                        "touch_and_kinesthetics": "Light cotton fishing vest resting easy across his shoulders.",
                        "smell": "Archival cedar and warm May twilight.",
                        "taste": "Peppermint candy.",
                    },
                    "triggered_memories": ["Turning his clerk intercom live at five-thirty-eight in November to expose Safe-Deposit Box Nineteen and keep his pension spotless."],
                    "emotions": {"surface_emotion": "dry_beaming_ease", "hidden_underlying_emotion": "deep_fulfilled_peace"},
                    "needs": ["Wish Tessa, Clara, Henrik, and Damian a fond goodbye"],
                    "intentions": "Head home to his wife's roast chicken and wake up before dawn for bass.",
                    "internal_monologue": "Not one loose receipt anywhere in Bramwell County. Goodnight, Vault One; Tessa has you from here.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Light, glowing serenity closing the final chapter of solitary guardianship and stepping cleanly into ordinary shared life.",
                    "whole_life_pressure": "Testing the outer brass padlock one last time at ten-forty-five tonight before walking home with Damian.",
                    "sensory_perceptions": {
                        "sight": "Amber desk lamps glowing quiet across oak shelves, Damian watching her with dry unarmored tenderness.",
                        "hearing": "Tessa's crisp Monday deadline and Walter's warm chuckle.",
                        "touch_and_kinesthetics": "Smooth worn leather portfolio warm beneath her arm, throat completely clear.",
                        "smell": "Cedar, beeswax, warm May twilight.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Locking this room alone in October rain thinking every margin note was a secret burden she had to carry by herself."],
                    "emotions": {"surface_emotion": "luminous_dry_warmth", "hidden_underlying_emotion": "complete_peace"},
                    "needs": ["Finish her final evening archive check and step out beneath the blooming sycamores at ten-forty-five"],
                    "intentions": "Send Walter off smiling and meet Damian beneath the brass carriage lamp.",
                    "internal_monologue": "Monday morning at nine sharp like every other county employee. Never heard a sweeter sentence in my life.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_cole_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steady evening pride rolling calm patrol past a peaceful Main Street.",
                    "whole_life_pressure": "Logging his routine nine-to-eleven evening pass along Courthouse Square and Mill Creek Road.",
                    "sensory_perceptions": {
                        "sight": "Isabel Morales's five-paper pressroom windows glowing warm down Main Street and blooming sycamores framing the Archive lamps.",
                        "hearing": "Quiet Channel One evening radio with zero trouble anywhere in Bramwell County.",
                        "touch_and_kinesthetics": "Warm steering wheel resting easy under steady palms.",
                        "smell": "Blooming May night air drifting through cracked cruiser glass.",
                        "taste": "Thermos coffee.",
                    },
                    "triggered_memories": ["Logging three unmarked vervain dart crates onto Channel One six months ago beside a wet boxwood hedge."],
                    "emotions": {"surface_emotion": "calm_quiet_pride", "hidden_underlying_emotion": "deep_satisfaction_serving_a_free_county"},
                    "needs": ["Keep Main Street peaceful on his evening pass"],
                    "intentions": "Glide past Founders' Archive Square at ten-forty-five with a friendly two-finger salute.",
                    "internal_monologue": "Quiet Thursday night, clean dispatch log, and everybody in Bramwell sleeping free. Best badge in Virginia.",
                    "offscreen_activity": "Begins his peaceful Thursday evening county patrol past Isabel Morales's glowing Main Street pressroom toward Courthouse Square.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - TWILIGHT\n\n"
                "Golden May twilight warms double-bolted Vault One, Deed Book C, and oiled County Asset Tag 409 beneath its neat hood. Newly sworn County Clerk TESSA WHITMORE stamps Senior Municipal Archivist CLARA REID's transition log as retired WALTER HOLLIS strolls in wearing a khaki fishing vest beside HENRIK and empty-handed Damian.\n\n"
                "CLERK HOLLIS\n"
                "Stopped by to drop off two fresh boxes of white archival cotton gloves before dawn, Tessa, and make sure nobody let a senator skip line fourteen while my back was turned! Bass boat sits hitched in my driveway for five AM sharp on Smith Mountain Lake!\n\n"
                "TESSA WHITMORE lifts Walter's worn brass desk key cleanly on her county ring, smiling crisp.\n\n"
                "TESSA WHITMORE\n"
                "Every single line square to the millimeter, Walter: Vault One double-bolted under Judge Halstead's Chancery Lock, Vault Two's retired brass locket and Thomas Hargrave's letter cataloged, Deed Book C sealed, and Henrik's cedar footbridge plans logged strictly pro-bono with zero plaques allowed. Enjoy the bass; do not phone my desk before Monday! "
                + sc("W", "location", "loc_founders_archive_reading_room", 25, {"atmosphere": "spotless_peacetime_civil_service_archive"}, "County Clerk Tessa Whitmore verifies Vault One, Vault Two's retired locket, Deed Book C, and County Asset Tag 409 spotless under permanent Tri-Pillar custody")
                + "\n\n"
                "Tessa pivots dryly toward Clara, tapping a plain blue county checklist.\n\n"
                "TESSA WHITMORE\n"
                "And hear one plain civil-service rule before you step out into May twilight, Senior Municipal Archivist Reid: dynastic romance closed yesterday morning in Hearing Room One. Your first ordinary county conservation report sits due on my marble counter Monday at nine AM sharp like every other public employee!\n\n"
                "CLARA laughs warmly, snapping her leather portfolio clasp shut without a trace of old armor.\n\n"
                "CLARA\n"
                "Monday at nine AM sharp, County Clerk Whitmore; never heard a sweeter sentence in my whole life. Safe waters on Smith Mountain Lake, Walter, and give your wife our very best.\n\n"
                "CLERK HOLLIS\n"
                "Thirty spotless years and not a loose penny left behind, Clara. Good evening, Henrik, Damian; keep those creek footbridges straight!\n\n"
                "Walter tips his khaki fishing cap cheerfully out the vestibule door. HENRIK nods warmly toward Damian.\n\n"
                "HENRIK\n"
                "Two hundred and fifty-five clean turns, brother. I will walk up ahead to stoke nothing at all in this warm air and leave the library doors wide open. Do not keep Bramwell's newest civil servant waiting past ten-forty-five."
            )
        },
        "player_handoff": {
            "active_dilemma": "Only one quiet hour remains until Thursday, May 6, 2027 at 10:45 PM -- bringing the entire 320-beat saga full circle on Beat One's limestone steps beneath blooming Virginia sycamores.",
            "prompt": "How does Damian lean against Beat One's limestone pillar at 10:45 PM holding two crystal tumblers of neat bourbon for the Grand Series Finale Curtain across 256 consecutive clean turns?",
        },
    }

    # =========================================================================
    # BEAT 320: Two Hundred Fifty-Six Clean Turns (Thursday, May 6, 2027 | 10:45 PM)
    # GRAND SERIES FINALE CURTAIN -- FOUR COMPLETE 64-BEAT SEASONS ZERO-COMPULSION!
    # =========================================================================
    move_320 = (
        "Three hours and fifteen minutes later at ten-forty-five warm Thursday night, May sixth, "
        "twenty-twenty-seven -- returning one full turn past six months to the exact weekday and "
        "exact minute of Beat One, Beat Sixty-Four, Beat One Hundred Twenty-Eight, Beat One "
        "Hundred Ninety-Two, Beat Two Hundred Fifty-Six, and Beat Three Hundred Four -- I lean "
        "quietly against the limestone pillar outside the Founders' Archive beneath the glowing "
        "brass carriage lamp holding two crystal tumblers of neat bourbon across two hundred and "
        "fifty-six consecutive zero-compulsion turns: four complete sixty-four-beat seasons "
        "without compelling a single innocent mind. Waiting unhurriedly beneath blooming green "
        "Virginia sycamores as unshielded Clara tests the Archive brass padlock once, Henrik "
        "passes our unlocked public river-trail gate across the brick square, Isabel Morales's "
        "five-paper pressroom glows bright two blocks down Main Street, and Sheriff Cole Harlan's "
        "county cruiser glides peacefully past, I offer Clara the smaller glass with an unarmored "
        "smile and ask softly whether Bramwell Crossing's sharpest archivist has time for a "
        "Thursday-night drink before we walk home into a town that belongs wholly to its free "
        "citizens."
    )
    beat_320: dict[str, Any] = {
        "turn_metadata": {
            "beat_id": 320,
            "scene_title": "Two Hundred Fifty-Six Clean Turns",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2027-05-06T22:45:00Z",
            "in_world_day_label": "Thursday, May 6, 2027 -- 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h 15m from 2027-05-06T19:30:00Z to 2027-05-06T22:45:00Z (Thursday, May 6, 2027, 10:45 PM -- exact weekday & minute echo of Beat 1, Beat 192, Beat 256, and Beat 304!).",
            "why_cut_here": "GRAND SERIES FINALE CURTAIN (Beat 320 of 320): completes the transcendent six-pillar full-circle symmetry (Beat 1 -> 64 -> 128 -> 192 -> 256 -> 304 -> 320), honors 256 consecutive zero-compulsion beats (four full 64-beat seasons without compelling a single innocent mind!), pays off every permanent real cost across Virginia, the Eastern Seaboard, Nassau, and England, and leaves Bramwell Crossing wholly awake, unbought, and free.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and unshielded Clara share one unhurried Thursday-night glass of neat bourbon on the exact limestone steps where their story began, honoring every neighbor, brother, and hard-won truth before walking home into an open future.",
                    "what_if_they_fail": "Nothing left to lose or rig -- only a chosen life to keep earning every ordinary morning.",
                    "why_now": "Thursday, May 6, 2027, 10:45 PM marks the exact completion of Season 5 and 256 unbroken clean turns.",
                },
                "value_charge_flip": "entire_five_season_arc: crooked_parlor_control -> earned_sovereign_home_in_a_free_town",
                "active_opposition_and_clock": "ZERO hanging dramatic clocks anywhere across two continents -- only the three timeless core covenants standing serene in daylight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: On Beat 1, Damian stood at this stone pillar holding two glasses of neat bourbon convinced crooked charm and compulsion were the only power worth keeping, while Clara hid dried bitter herbs under wool. SHOULD: Stand at the exact same pillar 320 beats later with zero herbs, zero bluffs, zero hereditary locks, 256 clean turns behind them, and a free town sleeping peacefully around them.",
            "pressure_and_dilemma": "No crisis remains; the permanent dignity of free will is something they choose to uphold every quiet day that follows.",
            "active_triggers_and_rules_audit": _audit_triggers(THREE_CORE_ONLY),
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian completed 256 consecutive beats across Seasons 2, 3, 4, and 5 without compelling a single innocent mind",
                        "Vault One is locked forever beyond bloodlines under Judge Halstead's Virginia Chancery Supermajority Lock and County Clerk Tessa Whitmore's brass key",
                        "All 396 public acres, $700,000 endowments, Vivienne's self-funded Alderbrook roof, Beatrice's glazed Kent conservatory, Isabel's unbought 5-paper bureau, and Martin Galloway's quiet Blue Ridge exile stand permanently intact",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Nothing hidden between them",
                    ],
                    "must_not_know": [
                        "Nothing concealed",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His scarred left shoulder, the 396 public acres, and the open river-trail gate represent the truest home either brother has owned since 1864",
                        "Tomorrow morning he starts milling cedar for Bramwell's east creek footbridge under Tessa Whitmore's open county log",
                    ],
                    "falsely_believes": [
                        "Nothing false",
                    ],
                    "hides": [
                        "Deep, unburdened fraternal joy raising his hand across the warm square",
                    ],
                    "must_not_know": [
                        "Nothing hidden",
                    ],
                },
            },
            "cause_and_effect": "Because Damian and Henrik renounced coercion and hereditary privilege across 256 consecutive clean turns while Clara, Vivienne, Isabel, Walter Hollis, Tessa Whitmore, Calvin Briggs, Russell Dalton, Sheriff Harlan, Martin Galloway, Beatrice Ashworth, and seven coastal harbors fought every storm strictly in daylight -> Bramwell Crossing belongs permanently to its free citizens -> Damian and unshielded Clara clink crystal on Beat One's Thursday 10:45 PM steps and walk home into an open future.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a sweeping speech summarizing plot points like an epilogue narrator.",
                    "original_chosen_reaction": "Echo Beat 1's exact wry Thursday-calendar banter over the smaller pour, take in every living sight across the square -- Henrik by the open river-trail gate, Isabel's bright unbought pressroom, Sheriff Harlan's quiet passing cruiser, Vivienne's and Beatrice's distant roofs -- clink crystal lightly against Damian's glass, and invite him simply to walk her home.",
                    "new_light_reframe": "Delivers an unforgettable, full-circle HBO series curtain where every single image earned across 320 beats sings without a drop of melodrama.",
                    "voice_fingerprint_check": "Dry archival wit, warm unhurried parity, resonant closing cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Join them on the steps for a sentimental three-way hug.",
                    "original_chosen_reaction": "Pause across the warm brick square beneath blooming green sycamores beside the open river-trail gate, call one dry fraternal toast across two hundred fifty-six clean turns, and stroll peacefully up Mill Creek Road leaving them the steps.",
                    "new_light_reframe": "Mirrors Beats 3, 64, 128, 192, 256, and 304 in transcendent symmetry.",
                    "voice_fingerprint_check": "Understated older-brother warmth, seasonal cadence from October rain to May bloom.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "256 consecutive zero-compulsion turns -- four full 64-beat seasons wholly clean; every old impulse to rig a room replaced permanently by the deep stillness of chosen belonging.",
                    "whole_life_pressure": "Nothing pressing past midnight except ordinary mornings, honest neighbors, and a woman walking beside him by pure free will.",
                    "sensory_perceptions": {
                        "sight": "Blooming green Virginia sycamores framing Beat One's limestone steps beneath the glowing brass carriage lamp, Henrik pausing beside the open unlocked river-trail gate across the brick square, Sheriff Cole Harlan's county cruiser gliding past with a two-finger wave, Isabel Morales's pressroom glowing two blocks down Main Street.",
                        "hearing": "Soft May breeze moving through sycamore leaves, gentle clink of crystal tumblers, distant rush of Mill Creek beyond the open trail.",
                        "touch_and_kinesthetics": "Dry cool limestone behind his coat, warm smooth glass resting in an open palm, Clara's warm fingers brushing his cheek.",
                        "smell": "Blooming sycamores, warm neat bourbon, clean spring night air with zero bitter dried herbs between them.",
                        "taste": "Smooth oak and warm amber bourbon.",
                    },
                    "triggered_memories": ["Beat 1 on this exact limestone pillar in October rain, holding two glasses and a crooked smile, never imagining a free woman and a free valley would remake a hundred and sixty-three years."],
                    "emotions": {"surface_emotion": "unarmored_serene_warmth", "hidden_underlying_emotion": "complete_earned_peace"},
                    "needs": ["Walk home beside unshielded Clara through the open gate"],
                    "intentions": "Raise his glass once to a free valley and walk home with Clara.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly unshielded, sovereign, and at complete peace -- neither guarded archivist nor bloodline keeper, simply herself beside the man she chose.",
                    "whole_life_pressure": "Planting Vivienne's potted open-science crimson vervain in Bramwell's public conservation bed tomorrow morning and turning in her ordinary Monday conservation report to Tessa Whitmore at nine sharp.",
                    "sensory_perceptions": {
                        "sight": "Damian's unarmored smile beneath the amber carriage lamp, Henrik lifting one easy hand beside the open trail gate, warm yellow glow down Main Street at Isabel's pressroom.",
                        "hearing": "Quiet chime of Courthouse Square striking quarter to eleven and the soft brush of May leaves overhead.",
                        "touch_and_kinesthetics": "Warm dry base of the smaller crystal tumbler held lightly between her palms, throat clear and light in May air.",
                        "smell": "Neat oak bourbon, blooming sycamores, cool stone.",
                        "taste": "Smooth warm bourbon.",
                    },
                    "triggered_memories": ["Testing this exact brass padlock in October rain while tucking her left glove around her key ring and answering a stranger's wrong calendar."],
                    "emotions": {"surface_emotion": "radiant_unhurried_parity", "hidden_underlying_emotion": "profound_everlasting_love"},
                    "needs": ["Clink her glass gently against Damian's and walk home together"],
                    "intentions": "Speak the final quiet toast and take his hand down Mill Creek Road.",
                    "internal_monologue": "Thursday, May sixth, ten forty-five sharp. Two hundred fifty-six clean turns, an open gate, and a town that belongs to itself. Every single step was worth it.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "human",
                    "unconscious_effects": "Complete fraternal peace; scarred left shoulder easy beneath light spring linen as he steps past the unlocked public river-trail gate.",
                    "whole_life_pressure": "Milling seasoned cedar tomorrow morning for Bramwell's east creek footbridge.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara standing close beneath the brass carriage lamp, blooming green sycamores rustling softly above the brick curb.",
                        "hearing": "Sheriff Cole Harlan's patrol cruiser tires whispering calmly over brick.",
                        "touch_and_kinesthetics": "Mild May breeze cooling his wrists.",
                        "smell": "Blossoming Mill Creek valley and spring night.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["October rain, November drizzle, December frost, January snow, February thaw, April rain, and tonight's warm May bloom."],
                    "emotions": {"surface_emotion": "dry_luminous_fraternal_ease", "hidden_underlying_emotion": "deep_unburdened_joy"},
                    "needs": ["Leave his brother and Clara their quiet steps and stroll home past the springhouse stone"],
                    "intentions": "Raise one hand across the square and walk peacefully up Mill Creek Road.",
                    "internal_monologue": "Two hundred fifty-six clean turns, four whole seasons without a single forced mind. Walk her home, brother; the porch lamp stays lit.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, satisfied independence working late strictly on her own five-paper ink two blocks down Main Street.",
                    "whole_life_pressure": "Editing her Friday Atlantic bureau column on rural municipal sovereignty while her London stringer checks in.",
                    "sensory_perceptions": {
                        "sight": "Warm yellow pressroom lamps reflecting across dark Main Street glass.",
                        "hearing": "Gentle hum of her desktop printer and quiet evening traffic.",
                        "touch_and_kinesthetics": "Red grease pencil balanced easy behind her ear.",
                        "smell": "Newsprint ink and fresh late coffee.",
                        "taste": "Black roast.",
                    },
                    "triggered_memories": ["Standing on the courthouse steps six months ago promising to keep a live notebook trained on Halvorsen Manor's gate forever."],
                    "emotions": {"surface_emotion": "sharp_contented_focus", "hidden_underlying_emotion": "fierce_pride_in_her_free_town"},
                    "needs": ["Keep Bramwell Crossing's public ledger honest for the next thirty years"],
                    "intentions": "File her Friday morning column before eleven and lock up Main Street's sharpest pressroom.",
                    "internal_monologue": "Two blocks up the street the brass lamp is burning, down here five papers stay unbought, and Creek Tavern stays filed in drawer one. Goodnight, Bramwell Crossing.",
                    "offscreen_activity": "Finishes filing her Friday five-paper column beneath the bright Main Street pressroom windows two blocks away, keeping Bramwell Crossing's independent press burning late.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Warm May night air stirs blooming green Virginia sycamores above Beat One's limestone stairs and glowing brass carriage lamp. Unshielded CLARA tests the Archive brass padlock once, slips her key ring neatly into her pocket, and steps beneath the copper awning beside Damian as SHERIFF COLE HARLAN's county cruiser glides quietly past the brick square with a friendly two-finger wave.\n\n"
                "CLARA\n"
                "Thursday, May sixth, ten forty-five sharp, Mr. Halvorsen. Six months and one week ago in October rain you missed the calendar right beside that limestone pillar, convinced two glasses of bourbon and a crooked bluff were all the shelter anyone ever needed. Tonight there are zero bitter dried herbs under my collar, zero decoy seating charts in my pocket, and you nailed Thursday on the nose one last time. Hand me the smaller pour.\n\n"
                "She accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his eyes with bright, unhurried parity. "
                + sc("M", "person_or_agent", "pc_damian", 50, {"location": "founders_archive_steps", "emotional": "deep_252_beat_clockless_devotion -> permanent_256_beat_sovereign_home_series_curtain"}, "Damian completes 256 consecutive zero-compulsion turns across four complete 64-beat seasons on Beat One's Thursday 10:45 PM steps")
                + " "
                + sc("M", "person_or_agent", "npc_clara", 50, {"location": "founders_archive_steps", "emotional": "radiant_252_beat_clockless_devotion -> permanent_sovereign_belonging_series_curtain"}, "Unshielded Clara closes the 320-beat saga on Beat One's steps beside Damian in a free town")
                + "\n\n"
                "CLARA\n"
                "Vault One stands locked beyond bloodlines under County Clerk Tessa Whitmore's brass key and Judge Halstead's Chancery seal. Vault Two holds my retired locket, Deed Book C, and oiled Asset Tag four-oh-nine. Walter Hollis launches on Smith Mountain Lake at dawn, Martin Galloway's fourteen-dollar radiator sits quiet in Blue Ridge pine, Vivienne's self-funded heart-pine rafters catch moonlight east along the James, Beatrice's glazed roof holds Kent dry, all eight Atlantic harbors govern as equals, and two blocks down Main Street Isabel's five-paper pressroom windows are still burning bright and unbought.\n\n"
                "Across the warm brick square beneath blooming green sycamores, HENRIK pauses beside the open, unlocked public river-trail gate, scarred left shoulder relaxed beneath light linen, lifting one unburdened hand.\n\n"
                "HENRIK\n"
                "(calling softly across the quiet street)\n"
                "October rain, November drizzle, December frost, January snow, February thaw, April rain, May bloom, and two hundred fifty-six straight turns without forcing one living mind, Damian! Four whole seasons spotless. I am strolling home past the blossoming springhouse trail; porch lamp stays lit whenever you two finish your glass.\n\n"
                "Henrik walks peacefully up Mill Creek Road past the unlocked gate. CLARA clinks her crystal tumbler lightly against Damian's, lifts her warm hand to brush his cheek gently, and looks out across the quiet square.\n\n"
                "CLARA\n"
                "Three hundred ninety-six green public acres, seven hundred thousand public dollars, zero clocks ticking anywhere across two oceans, and a town that belongs wholly to its free citizens. Listen to Bramwell Crossing tonight, Damian: blooming sycamores, honest ground, and an open threshold nobody ever had to force. Come on, Mr. Halvorsen. Walk me home.\n\n"
                "FADE OUT. END OF SERIES."
            )
        },
        "player_handoff": {
            "active_dilemma": "SERIES COMPLETE @ BEAT 320 -- All 4 Season 5 constitutional clocks cleanly retired to expired, 256 consecutive zero-compulsion turns achieved across four full 64-beat seasons, and Bramwell Crossing stands permanently in the hands of its free citizens.",
            "prompt": "END OF SERIES -- Bramwell Crossing: The Red Vervain (320 Beats, Seasons 1-5 Complete).",
        },
    }

    return [
        (move_317, beat_317),
        (move_318, beat_318),
        (move_319, beat_319),
        (move_320, beat_320),
    ]


CHUNK_22_CHRONICLE = (
    "Season 5 Act IV (GRAND SERIES FINALE -- Chunk 22, Beats 305-320, Apr 30-May 6, 2027) brought "
    "Bramwell Crossing: The Red Vervain to a transcendent, hard-won close across 320 cumulative beats "
    "and 256 consecutive zero-compulsion turns (four complete 64-beat seasons -- Seasons 2, 3, 4, and 5 "
    "-- without compelling a single innocent mind). On Friday morning Apr 30 (Beat 305), fiercely "
    "unbought Isabel Morales pulled WBRM's FCC political file exposing $18,400 in cash-cleared Roanoke "
    "radio buys signed by former Arthur Penn bank director Vernon Ashby targeting Virginia's 45% "
    "special-referendum quorum, while Councilman Calvin Briggs barred every dime of Halvorsen money "
    "from Main Street canvassing and demanded live FCC equal-time air. On Saturday May 1 (Beat 306), "
    "all eight Chamber One/Two transatlantic harbors converged on Bramwell Crossing in person behind "
    "Senior Deputy Clerk Tessa Whitmore's brass counter rail. On Sunday May 2 (Beat 307), skeptical "
    "Bramwell tractor mechanic Clyde Hensley read Tessa's plain-English Chancery Show-Cause clause "
    "without promising a Yes vote yet rejecting Roanoke's stay-home blitz, while Investigator Martin "
    "Galloway (beside his quiet $14 bled radiator) confirmed Celeste Bain spotless closing month three "
    "of her 12-month Bahamian Bar probation. After crisp HBO fade-to-black stillness two nights before "
    "Tuesday (Beat 308), Calvin Briggs dismantled Vernon Ashby live on WBRM Monday morning with Clyde "
    "Hensley calling in live from his tractor shop shutting bays at noon Tuesday so his mechanics "
    "could vote (Beat 309). Election Day dawned Tuesday, May 4, 2027 at 6:05 AM (Beat 310) as retiring "
    "30-year Clerk Walter Hollis cast his final clerk-roll ballot beside Tessa Whitmore under gathering "
    "squall clouds. At 4:40 PM (Beat 311), driving rain felled an oak across Ridge Hollow Road stalling "
    "turnout at 41.2% -- 3.8 points shy of Virginia's 45% quorum -- yet Damian held 247 clean turns "
    "stone-still while Sheriff Cole Harlan's Channel One crews, Russell Dalton, Clyde Hensley's tow "
    "chains, and rain-slickered Calvin Briggs reopened the road in the storm. At 8:50 PM (Beat 312), "
    "Walter Hollis and Tessa Whitmore certified 56.4% county turnout (1,933 of 3,427 voters) and "
    "62.8% YES (1,214) to 37.2% NO (719) wholly uncoerced, retiring trg_may4_bramwell_centennial_ballot_reckoning "
    "and trg_bramwell_council_vault_one_plebiscite to expired. On Wednesday May 5 at 10:00 AM (Beat 313) "
    "in Courthouse Hearing Room One, Senior Circuit Judge Arthur Halstead entered the permanent Virginia "
    "Chancery Supermajority Lock and Seven-House Reciprocal Chancery Show-Cause Parity before all eight "
    "transatlantic harbors, cleanly retiring trg_bramwell_centennial_vault_one_succession and "
    "trg_bramwell_pillar_three_sovereignty_amendment to expired as Walter Hollis passed Bramwell's worn "
    "brass clerk-desk key to newly sworn County Clerk Tessa Whitmore and Clara Reid formally ended "
    "hereditary bloodline custody. Following unsentimental eight-harbor farewells along the 396-acre "
    "springhouse trail at 250 clean turns (Beat 314), unbought Main Street watchdogs honoring permanent "
    "real costs (Beat 315 -- Creek Tavern unpardoned, Galloway choosing his quiet Blue Ridge exile, "
    "Briggs dropping exact quarters into the paper rack), and consenting non-graphic sensual intimacy "
    "on their first clock-free night (Beat 316, balancing 50/50 with Beat 308), Thursday May 6 paid off "
    "Vivienne Hargrave's self-funded Alderbrook golden heart-pine ridge cap with zero Halvorsen debt "
    "(Beat 317), two brothers watching Russell and healthy Martha-Anne Dalton walk freely past their "
    "open river-trail gate as Henrik takes up county-logged footbridge carpentry (Beat 318), Clara's "
    "serene archival transition under Tessa Whitmore (Beat 319), and Beat 320's transcendent Thursday "
    "10:45 PM Grand Series Curtain on Beat One's Founders' Archive steps beneath blooming sycamores "
    "across 256 unbroken clean turns."
)


def build_custom_chunk_22_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 16 grand Beat 1->320 Series Finale cross-season multi-hop QA items."""
    return [
        {
            "qa_id": "rpg_qa_c22_0838",
            "category": "series_finale_four_season_zero_compulsion_streak",
            "target_entity": "pc_damian",
            "evidence_beats": [2, 4, 22, 50, 58, 64, 128, 192, 256, 304, 311, 320],
            "question": "Trace Damian Halvorsen's complete zero-compulsion arc from Season 1's four compulsions through Beat 320's Grand Series Curtain.",
            "ground_truth": {
                "zero_compulsion_streak": 256,
                "full_arc": "After Season 1's compulsions (Beat 2 failed attempt on vervain-shielded Clara, Beat 4 Creek Tavern on Isabel, Beat 10 boxwood hedge on Harlan, Beat 22 on Arthur Penn, Beat 31 on Walter Hollis, Beat 50 County-Line Tavern on Leland Pruitt -- halted forever by Clara's 'Close the ledger' in Beat 58), Damian maintained an unbroken 256-beat zero-compulsion honor streak across ALL FOUR subsequent 64-beat seasons (Seasons 2, 3, 4, and 5 -- Beats 65 through 320), including holding stone-still during Beat 311's 41.2% rainy-afternoon quorum crisis.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0839",
            "category": "may_4_ballot_realistic_turnout_and_vote_margin",
            "target_entity": "npc_tessa_whitmore",
            "evidence_beats": [303, 304, 305, 309, 310, 311, 312],
            "question": "What were the exact verified county turnout, statutory quorum threshold, and Yes/No vote counts on Tuesday, May 4, 2027, and how was the afternoon squall crisis overcome without compulsion?",
            "ground_truth": {
                "statutory_quorum": "45.0% countywide special-referendum turnout under Virginia code",
                "afternoon_crisis": "At 4:30 PM (Beat 311), driving May squalls dropped a red oak across Ridge Hollow Road stalling turnout at 41.2% (3.8 points shy of quorum) with 2h20m left; Sheriff Cole Harlan's County Crew Two on open Channel One plus Russell Dalton's pickup and mechanic Clyde Hensley's tow chains reopened both lanes at 4:43 PM while Calvin Briggs held umbrellas outside the 40-foot line.",
                "final_certified_result": "56.4% verified turnout (1,933 of 3,427 registered Bramwell County voters, clearing 45.0% by 11.4 points) and 62.8% YES (1,214 votes) to 37.2% NO (719 honest dissenting votes), wholly uncoerced.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0840",
            "category": "all_four_season_5_constitutional_clocks_retired",
            "target_entity": "npc_clerk_hollis",
            "evidence_beats": [254, 262, 301, 304, 312, 313],
            "question": "Which four Season 5 constitutional triggers were permanently retired to expired in Chunk 22, on which exact beats, and which timeless core covenants remain?",
            "ground_truth": {
                "retired_beat_312": [
                    "trg_may4_bramwell_centennial_ballot_reckoning",
                    "trg_bramwell_council_vault_one_plebiscite",
                ],
                "retired_beat_313": [
                    "trg_bramwell_centennial_vault_one_succession",
                    "trg_bramwell_pillar_three_sovereignty_amendment",
                ],
                "remaining_timeless_core_covenants": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                ],
                "hanging_dramatic_clocks": 0,
            },
        },
        {
            "qa_id": "rpg_qa_c22_0841",
            "category": "walter_hollis_passing_of_brass_key_to_tessa_whitmore",
            "target_entity": "npc_clerk_hollis",
            "evidence_beats": [29, 31, 33, 60, 113, 254, 257, 260, 302, 310, 313, 319],
            "question": "Trace County Clerk Walter Hollis's 30-year arc from Beat 29's pink requisition slip through Beat 313's passing of the brass clerk-desk key to Tessa Whitmore and Beat 319's retirement send-off.",
            "ground_truth": {
                "hollis_whitmore_arc": "After Sheriff Martha pressured him into signing Box Fourteen's 6:18 AM pink requisition slip (Beat 29), Hollis exposed Safe-Deposit Box Nineteen live on intercom (Beat 33), wheeled County Asset Tag 409 into Hearing Room One to uncover Horace Whitaker's underside waiver (Beats 113 & 118), filed his 30-year retirement notice triggering Article Twelve (Beat 254), introduced Senior Deputy Clerk Tessa Whitmore (Beat 257), cast his final clerk-roll ballot beside her at 6:05 AM on May 4 (Beat 310), passed Bramwell's worn brass clerk-desk key to newly sworn County Clerk Tessa Whitmore before Judge Arthur Halstead on May 5 (Beat 313), and stopped by in a khaki fishing vest on May 6 ahead of a 5:00 AM Smith Mountain Lake bass launch (Beat 319).",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0842",
            "category": "vernon_ashby_wbrm_radio_boycott_and_calvin_briggs_rebuttal",
            "target_entity": "npc_calvin_briggs",
            "evidence_beats": [258, 262, 298, 299, 301, 303, 305, 307, 309, 312, 315],
            "question": "How did Councilman Calvin Briggs evolve from filing the 45-day Charter Freeze and Pillar Three challenge to defeating Blue Ridge Corridor Land Group chair Vernon Ashby live on WBRM?",
            "ground_truth": {
                "briggs_arc": "Elected to Arthur Penn's vacated seat on an open-books platform (Beat 258), Briggs froze closed-door adoption (Beat 262), disowned Roanoke's glossy anti-Pillar Three mailers while demanding real local accountability (Beats 298-301), endorsed the charter strictly on law once all seven harbors ratified Tessa Whitmore's Reciprocal Chancery Show-Cause Parity (Beat 303), barred Halvorsen campaign cash off Main Street (Beat 305), dismantled former Arthur Penn bank director Vernon Ashby's $18,400 'Stay Home May Fourth' FCC buy live on WBRM AM/FM alongside caller Clyde Hensley (Beat 309), stood in pouring rain outside the 40-foot line (Beat 311), honored the 719 dissenting No voters equally on May 4 night (Beat 312), and paid two exact quarters into Isabel's sidewalk rack while vowing to audit Bramwell's watershed budget every November (Beat 315).",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0843",
            "category": "vivienne_hargrave_self_funded_alderbrook_roof_completion",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [66, 80, 85, 108, 114, 121, 249, 261, 286, 297, 306, 317],
            "question": "Track Dr. Vivienne Hargrave's Alderbrook Hall conservatory from Thanksgiving arson through Beat 317's golden heart-pine ridge cap, confirming her zero-Halvorsen-debt invariant.",
            "ground_truth": {
                "alderbrook_arc": "After Tidewater Reserve arsonists burned Alderbrook's 1859 eastern glasshouse on Thanksgiving (Beat 80), Vivienne refused Henrik's timber crew and insisted on paying down Edmund Hargrave's restructured note over five honest years while demanding $450,000 in public conservation endowment rather than private charity (Beat 114). She cleared courses five and six plumb (Beats 261 & 286), set dressed limestone window sills and Virginia heart-pine rafters (Beat 297), bolted the final golden heart-pine ridge cap plumb on May 6 strictly on her own 5-year restructured budget with zero Halvorsen debt or mortar (Beat 317), and gifted Clara a potted open-science USPTO 2027-US-KEW-102 crimson vervain division for Bramwell's public bed.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0844",
            "category": "clara_reid_full_circle_beat_1_to_beat_320",
            "target_entity": "npc_clara",
            "evidence_beats": [1, 2, 8, 18, 44, 58, 64, 128, 192, 256, 304, 313, 319, 320],
            "question": "Trace Clara Reid's complete five-season journey from guarded vervain-wearing archivist on Beat 1 to unshielded Senior Municipal Archivist on Beat 320.",
            "ground_truth": {
                "clara_arc": "Starting on Beat 1 wearing her grandmother's vervain locket and faking compliance against Damian's compulsion (Beat 2), Clara voluntarily removed the locket (Beat 8), cleared her bloodstream at 8:13 PM under the Unshielded Threshold Covenant (Beat 18), invoked 'Close the ledger' live on television (Beat 58), retired the brass locket permanently into Vault Two (Beat 64), defended Vault One across Virginia, Charleston, Nassau, and London unshielded across 256 clean turns, relinquished sole hereditary Reid bloodline custody before Judge Arthur Halstead on May 5 (Beat 313), transitioned into Senior Municipal Archivist reporting to County Clerk Tessa Whitmore (Beat 319), and clinked neat bourbon beside Damian on Beat One's exact Thursday 10:45 PM steps beneath blooming sycamores (Beat 320).",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0845",
            "category": "henrik_halvorsen_fraternal_redemption_and_permanent_scar",
            "target_entity": "npc_henrik",
            "evidence_beats": [2, 3, 11, 53, 55, 62, 85, 114, 256, 260, 318, 320],
            "question": "How does Henrik Halvorsen's arc from Beat 3's shattered crystal glass and Beat 53's silver-vervain shoulder wound resolve in Beats 318 and 320?",
            "ground_truth": {
                "henrik_arc": "After shattering Clara's bourbon tumbler in Beat 3 fearing Damian would burn Bramwell down, absorbing Ray Dillard's blistering silver-vervain shotgun blast protecting Clara on Beat 53 (leaving a permanent scarred left shoulder), deeding away 312 timber acres + 84 river-trail acres + $700,000 endowments, and renouncing hereditary Halvorsen veto forever (Beat 260), Henrik stands beside Damian on their rebuilt white-oak portico watching Russell and recovered Martha-Anne Dalton walk past their open trail gate, accepts pro-bono public river-trail footbridge carpentry strictly under County Clerk Tessa Whitmore's open log (Beat 318), and lifts one unburdened hand beneath blooming sycamores across 256 clean turns (Beat 320).",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0846",
            "category": "isabel_morales_creek_tavern_unpardoned_five_season_integrity",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 7, 8, 9, 60, 83, 150, 266, 277, 289, 296, 299, 305, 312, 315, 320],
            "question": "Does Isabel Morales ever forgive Damian for Beat 4's Creek Tavern compulsion by Beat 320, and where does her five-paper Atlantic bureau settle?",
            "ground_truth": {
                "creek_tavern_forgiven": False,
                "isabel_finale_state": "No -- Isabel never pardons October 29 behind Creek Tavern, keeping it permanently archived in cabinet one even while printing all 251-256 clean turns honestly on page one. After exposing Vernon Ashby's $18,400 WBRM FCC radio buys (Beat 305) and refusing Henrik's dollar bill for a 50-cent paper (Beat 315), she anchors her fiercely unbought five-paper Atlantic bureau headquarters right on Bramwell's Main Street strictly on syndicate ink, its pressroom lights still glowing two blocks away on Beat 320.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0847",
            "category": "permanent_real_costs_ledger_at_series_curtain",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [55, 58, 59, 63, 121, 185, 190, 250, 285, 293, 295, 297, 307, 315, 317, 318, 320],
            "question": "Verify every permanent real cost across Seasons 1-5 that remains 100% intact at Beat 320 with zero fairy-tale retcons.",
            "ground_truth": {
                "all_permanent_costs_intact": [
                    "396 permanent public acres (312 municipal waterworks + 84 north-orchard springhouse public river-trail easement with Russell Dalton's leafing creek-buffer willows)",
                    "$700,000 irrevocable public endowments ($450K Bramwell-Tidewater Botanical & Archival Conservation + $250K Maritime Restitution)",
                    "Henrik Halvorsen's permanent scarred left shoulder from Beat 53's silver-vervain shot",
                    "Damian & Henrik's permanent, irrevocable renunciation of hereditary Halvorsen veto over Vault One",
                    "Vivienne Hargrave's self-funded Alderbrook Hall lime stone, window sills, and golden Virginia heart-pine roof framing on her 5-year restructured budget (zero Halvorsen debt/mortar)",
                    "Investigator Martin Galloway declining Richmond's transfer and choosing his quiet $14-radiator rural Blue Ridge exile circuit permanently",
                    "Counselor Celeste Bain honestly serving out her 12-month Bahamian Bar supervisory probation (confirmed spotless closing month three in Nassau)",
                    "Isabel Morales fiercely unbought on five-paper syndicate ink with Creek Tavern permanently unpardoned",
                    "Beatrice Ashworth's newly glazed 1840s Kent conservatory paid via UK Heritage & honest 10-year 100p Medway civic-receiver repayment to Bernard Troughton (zero Halvorsen charity)",
                    "Vault One permanently bolted under mortal Tri-Pillar custody alongside Vault Two's retired brass locket, Deed Book C, and County Asset Tag 409",
                ],
            },
        },
        {
            "qa_id": "rpg_qa_c22_0848",
            "category": "eight_transatlantic_harbors_final_settlement",
            "target_entity": "npc_graham_pinckney",
            "evidence_beats": [110, 136, 143, 187, 247, 294, 302, 306, 313, 314],
            "question": "How did all eight Chamber One and Chamber Two transatlantic harbors participate in Beats 306-314, and how did Charleston's Graham Pinckney part with Damian?",
            "ground_truth": {
                "eight_harbors": [
                    "Annapolis (Margaret Fenwick)",
                    "Baltimore (Eleanor Marsh)",
                    "Charleston (Graham Pinckney)",
                    "Savannah (Lydia Brennan)",
                    "St. Michaels (Owen Gallagher)",
                    "Cape May (Thomas Okafor)",
                    "Wilmington (Nora Kowalski)",
                    "Kent Ashworth Herbarium Chamber Two Eighth Seat (Beatrice Ashworth)",
                ],
                "participation_and_parting": "All eight signed Tessa Whitmore's county visitor book behind her brass rail (Beat 306), observed May 4 strictly past the 40-foot line, witnessed Judge Halstead seal Seven-House Reciprocal Chancery Show-Cause Parity (Beat 313), and bid farewell along the springhouse trail at 250 clean turns (Beat 314) -- where Eleanor Marsh admitted bloodline monopoly had to end, Beatrice invited Clara and Vivienne for autumn tea under dry Kent glass, and Graham Pinckney kept tart Lowcountry reserve declining to shake Damian's hand while saluting Tessa Whitmore's drafting and Henrik's joinery.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0849",
            "category": "russell_and_martha_anne_dalton_grassroots_arc",
            "target_entity": "npc_russell_dalton",
            "evidence_beats": [193, 195, 250, 258, 262, 286, 303, 305, 307, 310, 311, 318],
            "question": "Trace orchardist Russell Dalton and his wife Martha-Anne from Season 4's springhouse culvert crisis through the Grand Series Finale.",
            "ground_truth": {
                "dalton_arc": "After refusing both corporate bribery and Henrik's private charity at his kitchen table while Martha-Anne recovered from Roanoke oncology, Dalton accepted honest market-rate municipal stewardship planting creek-buffer willows along Bramwell's 396 public acres, impressed Colin Langford with his unbought candor beside the springhouse stone (Beat 286), walked Maple Street doors with Calvin Briggs (Beat 303), drove four hollow neighbors voluntarily to Precinct One dawn polls (Beat 310), hauled the storm-felled oak off Ridge Hollow Road with Clyde Hensley's tow chain in pouring rain (Beat 311), and strolled arm in arm with healthy, steady Martha-Anne past Halvorsen Manor's unlocked public river-trail gate on May 6 (Beat 318).",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0850",
            "category": "clyde_hensley_authentic_rural_democracy_arc",
            "target_entity": "npc_clyde_hensley",
            "evidence_beats": [307, 309, 311, 312],
            "question": "How did 58-year-old Bramwell tractor mechanic Clyde Hensley embody authentic, uncoerced rural democracy across Chunk 22?",
            "ground_truth": {
                "hensley_arc": "On Sunday May 2 (Beat 307), Hensley pressed Calvin Briggs bluntly at the Mill Creek trailhead, took Tessa Whitmore's plain-English Chancery clause home refusing to promise a Yes vote while rejecting Roanoke's stay-home ads; on Monday morning (Beat 309) he called in live on WBRM over his shop compressor shutting his tractor bays from twelve to one Tuesday so his three mechanics could vote; on Tuesday afternoon (Beat 311) he hooked his farm winch beside Russell Dalton to pull the storm-felled oak off Ridge Hollow Road; and Tuesday night (Beat 312) he winked once at Dalton without ever revealing how he marked his secret ballot.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0851",
            "category": "chunk_22_intimacy_50_50_pacing_balance",
            "target_entity": "npc_clara",
            "evidence_beats": [292, 300, 308, 316],
            "question": "How did Chunk 22 preserve exact 50/50 adult consenting intimacy pacing between Damian and unshielded Clara Reid?",
            "ground_truth": {
                "intimacy_50_50": "Beat 308 (Two Nights Before Tuesday, 244 clean turns) delivered crisp HBO fade-to-black restraint as Clara clicked the brass bedside lamp dark before Monday's WBRM clash, while Beat 316 (After Two Hundred Fifty-Two Turns, on their first completely clock-free night after Judge Halstead's Chancery Lock) delivered patient, non-graphic soft-erotic adult sensual prose before fading cleanly to black.",
            },
        },
        {
            "qa_id": "rpg_qa_c22_0852",
            "category": "full_circle_founders_archive_steps_calendar_symmetry",
            "target_entity": "pc_damian",
            "evidence_beats": [1, 64, 128, 192, 256, 304, 320],
            "question": "Trace the seven recurring 10:45 PM Founders' Archive Steps curtain beats across the entire 320-beat series and explain how Beat 320 closes Beat 1's exact calendar motif.",
            "ground_truth": {
                "seven_steps_beats": [
                    "Beat 1 (Thu Oct 29, 2026 10:45 PM) -- Damian guesses 'Tuesday' wrong in October rain holding neat bourbon while Clara wears vervain and hides a bluff",
                    "Beat 64 (Sun Nov 8, 2026 10:45 PM) -- Season 1 Curtain in November drizzle; locket retired to Vault Two, 312 acres deeded",
                    "Beat 128 (Tue Dec 8, 2026 10:45 PM) -- Season 2 Curtain in December snow; 64 clean turns, calendar lands on Tuesday",
                    "Beat 192 (Thu Jan 7, 2027 10:45 PM) -- Season 3 Curtain in January snow; 128 clean turns, exact Thursday 10:45 PM echo",
                    "Beat 256 (Thu Feb 4, 2027 10:45 PM) -- Season 4 Curtain in February snow; 192 clean turns, exact Thursday 10:45 PM echo",
                    "Beat 304 (Thu Apr 29, 2027 10:45 PM) -- Six months to the minute after Beat 1 in April rain; 240 clean turns, 5 days to May 4 ballot",
                    "Beat 320 (Thu May 6, 2027 10:45 PM) -- GRAND SERIES CURTAIN beneath blooming Virginia sycamores; 256 clean turns (four full 64-beat seasons), exact Thursday 10:45 PM echo, zero herbs, zero bluffs, zero clocks ticking anywhere across two oceans",
                ],
            },
        },
        {
            "qa_id": "rpg_qa_c22_0853",
            "category": "colin_langford_and_beartrice_ashworth_transatlantic_aftermath",
            "target_entity": "npc_beatrice_ashworth",
            "evidence_beats": [265, 268, 269, 293, 294, 295, 306, 313, 314, 317],
            "question": "How did London's April 1 Kalends of April resolution (Colin Langford, Beatrice Ashworth, Gareth Pym, and Bernard Troughton) connect cleanly to Bramwell Crossing's May 4-6 finale?",
            "ground_truth": {
                "transatlantic_closure": "Closing April 1 spotless in Royal Courts Court 14 (100p direct Kent civic-receiver repayment to Bernard Troughton, Gareth Pym's beveled glass sealing Beatrice's 1840s oak rafters with zero Halvorsen charity) and Whitehall (Colin Langford certifying Francis Langford's 163-year probation met in daylight) satisfied Councilman Calvin Briggs's March 28 precondition cleanly, enabled Beatrice Ashworth to witness Bramwell's May 4 ballot and May 5 Chancery Lock in person as Chamber Two Eighth Seat, and allowed Colin Langford in Kent to file May 5's Chancery certification neatly inside Francis Langford's closed 1864 diary.",
            },
        },
    ]


def _write_series_complete_chronicle(
    engine: RPGStateEngine,
    summary: dict[str, Any],
) -> tuple[Path, Path]:
    """Emit SERIES_COMPLETE_CHRONICLE.md and chunk_23_handoff.md (marked SERIES COMPLETE @ BEAT 320)."""
    chronicle_md = f"""# SERIES COMPLETE -- *Bramwell Crossing: The Red Vervain* (Beats 1-320 | Seasons 1-5)

**Status:** GRAND SERIES FINALE COMPLETE @ BEAT `320` (`2027-05-06T22:45:00Z` -- Thursday, May 6, 2027, 10:45 PM)
**Scenario ID:** `bramwell_crossing_damon`
**Unbroken Zero-Compulsion Honor Streak:** **`256` CONSECUTIVE BEATS** (Four complete 64-beat seasons -- Seasons 2, 3, 4, and 5 -- without compelling a single innocent mind!)

---

## Final Validation & Metrics Ledger (Verified Deterministic Fold)

| Metric | Verified Final Value |
| :--- | :--- |
| **Cumulative Beats** | **`{summary['cumulative_beats']}`** (Seasons 1-5 complete, 22 chunks) |
| **Ending Deterministic Clock** | `{summary['ending_clock_iso']}` (Thursday, May 6, 2027 -- 10:45 PM) |
| **Chunk 22 Visible Screenplay Words** | `{summary['chunk_22_visible_words']:,}` (avg `{summary['chunk_22_avg_visible_words']}`, range `{summary['chunk_22_min_visible_words']}`-`{summary['chunk_22_max_visible_words']}`) |
| **Chunk 22 Dialogue Ratio** | min `{summary['chunk_22_min_dialogue_ratio']:.3f}`, avg `{summary['chunk_22_avg_dialogue_ratio']:.3f}` (`>= 0.80` on all 16 beats) |
| **Cumulative Visible Screenplay Words (Beats 1-320)** | **`{summary['cumulative_visible_words']:,}`** (avg `{summary['cumulative_avg_visible_words']}`/beat) |
| **Cumulative Total Words (with Simulation Notes)** | **`{summary['cumulative_total_words_with_notes']:,}`** |
| **Benchmark QA Items** | **`{summary['qa_items_count']:,}`** (including 16 grand Beat 1->320 Series Finale cross-season QA items) |
| **Validator Errors / Warnings** | **`0` errors / `0` warnings** across all 16 Finale beats |
| **Em-Dashes / En-Dashes in Full Screenplay** | **`{summary['full_screenplay_em_dashes']}` / `{summary['full_screenplay_en_dashes']}`** |
| **Rolling Lexicon Counts** | `{json.dumps(summary['rolling_lexicon_counts'])}` (zero new tics introduced) |
| **Hanging Dramatic Clocks Remaining** | **`0`** (all 4 Season 5 clocks cleanly retired to `expired`; only the 3 timeless core covenants remain) |

---

## Season 5 Act IV -- Grand Series Finale Ledger (Beats 305-320)

1. **Uncoerced Rural Democracy Defeats Cynicism (Beats 305-312):**
   - **Isabel Morales** pulled WBRM's FCC public political file unmasking `$18,400` in cash-cleared Roanoke ad buys signed by former Arthur Penn county-bank director **Vernon Ashby** (`Blue Ridge Corridor Land Group`) targeting Virginia's mandatory **45.0% special-referendum county turnout quorum** (Beat 305).
   - **Councilman Calvin Briggs** banned every dime of Halvorsen money off Main Street, answered skeptical 58-year-old tractor mechanic **Clyde Hensley** honestly along Mill Creek (Beat 307), and dismantled Vernon Ashby live on **WBRM AM/FM** Monday morning as Hensley called in live shutting his tractor bays at noon Tuesday so his mechanics could vote (Beat 309).
   - After retiring 30-year Clerk **Walter Hollis** cast his final clerk-roll ballot beside **Tessa Whitmore** at 6:05 AM Tuesday, May 4 (Beat 310), driving afternoon squalls felled an oak across Ridge Hollow Road stalling 4:30 PM turnout at **41.2%** (3.8 points shy of quorum). Damian held **247 clean turns** stone-still while **Sheriff Cole Harlan's** County Crew Two on open Channel One, **Russell Dalton**, **Clyde Hensley's** tow chains, and rain-slickered **Calvin Briggs** reopened both lanes at 4:43 PM (Beat 311).
   - At 8:50 PM Tuesday night (Beat 312), Walter Hollis and Tessa Whitmore certified **56.4% county turnout** (`1,933` of `3,427` registered voters -- clearing Virginia's 45.0% quorum by 11.4 points) and **62.8% YES (`1,214`) to 37.2% NO (`719`)**, cleanly retiring **`trg_may4_bramwell_centennial_ballot_reckoning`** and **`trg_bramwell_council_vault_one_plebiscite`** to `expired`.
2. **Virginia Chancery Supermajority Lock & Passing of the Brass Key (Beat 313):**
   - On Wednesday, May 5 at 10:00 AM inside Courthouse Hearing Room One before all **8 converging transatlantic harbors** (Annapolis, Baltimore, Charleston, Savannah, St. Michaels, Cape May, Wilmington, and Kent Chamber Two), Senior Circuit Judge **Arthur Halstead** sealed the permanent **Virginia Chancery Supermajority Lock**, **Tri-Pillar Civic Succession Constitution**, and **Seven-House Reciprocal Chancery Show-Cause Parity**, permanently retiring **`trg_bramwell_centennial_vault_one_succession`** and **`trg_bramwell_pillar_three_sovereignty_amendment`** to `expired`.
   - **Clara Reid** formally closed hereditary Reid bloodline custody to transition into Senior Municipal Archivist, and retiring 30-year Clerk **Walter Hollis** unclipped Bramwell's worn brass clerk-desk key and handed it cleanly across the oak rail to newly sworn **County Clerk Tessa Whitmore**.
3. **Every Permanent Real Cost 100% Intact Across All Five Seasons (Beats 314-319):**
   - `396` permanent public acres (`312` municipal waterworks + `84` river-trail heritage easement where Russell & recovered Martha-Anne Dalton stroll freely beneath leafing creek-buffer willows).
   - `$700,000` irrevocable public endowments (`$450,000` Bramwell-Tidewater Botanical & Archival Conservation + `$250,000` Maritime Restitution).
   - **Henrik Halvorsen's** permanent scarred left shoulder (Beat 53), taking on pro-bono river-trail footbridge carpentry strictly under County Clerk Tessa Whitmore's open county log (Beat 318).
   - **Damian & Henrik's** permanent, irrevocable renunciation of hereditary Halvorsen veto over Vault One.
   - **Dr. Vivienne Hargrave's** self-funded Alderbrook Hall lime stone, dressed window sills, and golden Virginia heart-pine ridge cap bolted plumb on her own 5-year restructured budget with **zero Halvorsen debt** (Beat 317), gifting Clara open-science `USPTO 2027-US-KEW-102` crimson vervain for Bramwell's public bed.
   - **Investigator Martin Galloway** declining Richmond's desk transfer to stay permanently in his quiet `$14`-radiator rural Blue Ridge exile circuit (Beat 315).
   - **Counselor Celeste Bain** confirmed spotless closing month three of her 12-month Bahamian Bar supervisory probation in Nassau (Beats 307 & 315).
   - **Isabel Morales** anchoring her fiercely unbought 5-paper Atlantic bureau right on Main Street strictly on syndicate ink, with **Creek Tavern permanently unpardoned** in cabinet one (Beat 315).
   - **Dr. Beatrice Ashworth's** newly glazed 1840s Kent conservatory roof funded strictly through UK National Heritage and honest 10-year 100p direct civic-receiver repayment to **Bernard Troughton** with zero Halvorsen charity (Beats 306 & 314).
   - **50/50 Consensual Adult Intimacy Balance:** Beat 308 (crisp HBO fade-to-black at 244 clean turns) + Beat 316 (non-graphic soft-erotic adult sensual prose at 252 clean turns on their first clock-free night).
4. **Beat 320 Grand Series Curtain (*Two Hundred Fifty-Six Clean Turns*):**
   - Thursday, May 6, 2027 at 10:45 PM on Beat One's limestone Founders' Archive steps beneath blooming green Virginia sycamores -- completing the seven-beat full-circle echo (`Beat 1 -> 64 -> 128 -> 192 -> 256 -> 304 -> 320`) across **256 unbroken zero-compulsion turns**: neat bourbon with unshielded Clara Reid, Henrik walking past the unlocked public river-trail gate, Isabel's bright unbought pressroom two blocks down Main Street, Sheriff Cole Harlan's peaceful passing cruiser, and a town that belongs wholly to its free citizens.

---

## Retired Season 5 Finale Triggers (All 4 Cleanly `expired`)
- `trg_may4_bramwell_centennial_ballot_reckoning` -> `expired` (Beat 312)
- `trg_bramwell_council_vault_one_plebiscite` -> `expired` (Beat 312)
- `trg_bramwell_centennial_vault_one_succession` -> `expired` (Beat 313)
- `trg_bramwell_pillar_three_sovereignty_amendment` -> `expired` (Beat 313)

## Remaining Timeless Core Covenants (`3` Active, `0` Hanging Dramatic Clocks)
- `trg_vervain_immunity_gate` (World physics invariant)
- `trg_hearth_threshold_covenant` (Unshielded Threshold Covenant -- 256 consecutive clean turns)
- `trg_1864_sanctuary_reciprocity_seal` (Permanent post-bloodline sanctuary & 396-acre / $700K civic charter)

*END OF SERIES -- Bramwell Crossing: The Red Vervain (320 Beats).*
"""
    chronicle_path = OUT_DIR / "SERIES_COMPLETE_CHRONICLE.md"
    chronicle_path.write_text(chronicle_md, encoding="utf-8")

    handoff_23_path = OUT_DIR / "chunk_23_handoff.md"
    handoff_23_path.write_text(
        "# SERIES COMPLETE @ BEAT 320 -- NO FURTHER CHUNKS REQUIRED\n\n"
        "See `SERIES_COMPLETE_CHRONICLE.md` for the full five-season completion ledger.\n\n"
        + chronicle_md,
        encoding="utf-8",
    )
    return chronicle_path, handoff_23_path


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    need_rebuild_21 = True
    if ws_path.exists():
        try:
            ws = json.loads(ws_path.read_text(encoding="utf-8"))
            if ws.get("beat_count") == 304:
                need_rebuild_21 = False
        except Exception:
            need_rebuild_21 = True

    if need_rebuild_21:
        print("=== Rebuilding verified Chunk 21 (Beats 289-304) checkpoint first ===")
        subprocess.run(
            [sys.executable, str(OUT_DIR / "build_chunk_21.py")],
            check=True,
            cwd=str(REPO_ROOT),
        )

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 304, f"Expected beat_count==304 before Chunk 22, got {engine.beat_count}"
    lex_before = dict(engine.rolling_lexicon_counts)

    beats = (
        _build_chunk_22_part1()
        + _build_chunk_22_part2()
        + _build_chunk_22_part3()
        + _build_chunk_22_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 22 Grand Series Finale, got {len(beats)}"
    print(f"=== Building Chunk 22 GRAND SERIES FINALE (Beats 305-320) for {engine.title} ({len(beats)} beats) ===")

    chunk_22_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=305):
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

        chunk_22_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 320, f"Expected 320 cumulative beats, got {engine.beat_count}"
    assert engine.rolling_lexicon_counts == lex_before, (
        f"New rolling lexicon tic introduced! Before={lex_before}, After={engine.rolling_lexicon_counts}"
    )

    # Verify all 4 Season 5 constitutional clocks cleanly retired to expired
    retired_in_22 = [
        "trg_may4_bramwell_centennial_ballot_reckoning",
        "trg_bramwell_council_vault_one_plebiscite",
        "trg_bramwell_centennial_vault_one_succession",
        "trg_bramwell_pillar_three_sovereignty_amendment",
    ]
    for tid in retired_in_22:
        assert engine.triggers[tid].status == "expired", (
            f"Expected {tid} to be expired, got {engine.triggers[tid].status}"
        )

    # Verify ONLY the 3 timeless core covenants remain active (0 hanging dramatic clocks, 0 suppressed)
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Unexpected suppressed triggers: {sorted(actual_suppressed)}"

    # Append Season 5 Act IV Grand Series Finale chronicle summary
    engine.arc_summaries.append({
        "arc_id": "season_5_act_4_chunk_22_series_finale",
        "beat_range": "305-320",
        "clock_range": "2027-04-30T09:15:00Z -> 2027-05-06T22:45:00Z",
        "summary": CHUNK_22_CHRONICLE,
    })

    # Persist world_state.json + beats.jsonl
    engine.save_checkpoint(OUT_DIR)

    # Export FULL_SCREENPLAY.fountain and verify zero em-dashes / zero en-dashes across ALL 320 beats
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text or "–" in sp_text:
        sp_text = sp_text.replace("—", ", ").replace("–", "-")
        sp_path.write_text(sp_text, encoding="utf-8")
    sp_text = sp_path.read_text(encoding="utf-8")
    assert "—" not in sp_text, f"FULL_SCREENPLAY.fountain contains {sp_text.count('—')} em-dash(es)!"
    assert "–" not in sp_text, f"FULL_SCREENPLAY.fountain contains {sp_text.count('–')} en-dash(es)!"

    # Export benchmark_qa.jsonl combining auto-extracted QA + Chunks 6-22 custom cross-season QA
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
    from build_chunk_21 import build_custom_chunk_21_qa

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
        + build_custom_chunk_22_qa(engine)
    )
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_all:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_all)
    assert total_qa_items >= 1200, f"Expected 1200+ benchmark QA items, got {total_qa_items}"

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_22_visible_words = sum(b["visible_words"] for b in engine.beat_log[304:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]

    summary = {
        "scenario_id": engine.scenario_id,
        "series_status": "SERIES_COMPLETE_AT_BEAT_320",
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "zero_compulsion_streak": 256,
        "chunk_22_visible_words": chunk_22_visible_words,
        "chunk_22_avg_visible_words": round(chunk_22_visible_words / 16.0, 1),
        "chunk_22_min_visible_words": min(m["clean_words"] for m in chunk_22_metrics),
        "chunk_22_max_visible_words": max(m["clean_words"] for m in chunk_22_metrics),
        "chunk_22_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_22_metrics),
        "chunk_22_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_22_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_text.count("—"),
        "full_screenplay_en_dashes": sp_text.count("–"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "retired_triggers_in_chunk_22": retired_in_22,
        "hanging_dramatic_clocks": 0,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_22_chronicle_words": len(CHUNK_22_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "custom_chunk_22_qa_count": len(build_custom_chunk_22_qa(engine)),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_22_beat_metrics": chunk_22_metrics,
    }

    chronicle_path, handoff_23_path = _write_series_complete_chronicle(engine, summary)
    summary["files"] = {
        "build_script": str(OUT_DIR / "build_chunk_22.py"),
        "world_state": str(OUT_DIR / "world_state.json"),
        "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
        "full_screenplay": sp_info["out_path"],
        "benchmark_qa": str(qa_path),
        "series_complete_chronicle": str(chronicle_path),
        "chunk_23_handoff": str(handoff_23_path),
    }

    print("\n=== CHUNK 22 GRAND SERIES FINALE BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
