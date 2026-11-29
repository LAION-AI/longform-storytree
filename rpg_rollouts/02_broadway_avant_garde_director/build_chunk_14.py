#!/usr/bin/env python3
"""Build Chunk 14 (Beats 177-192, Season 3 Finale: The June Fifteenth Cutoff & Edinburgh Opening Night)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 13 checkpoint (beat_count == 176,
running build_chunk_13.py first if needed), advances 16 sequential HBO-grade beats
(Beats 177-192) with monotonic ISO timestamps (2027-06-14T21:20:00Z ->
2027-08-29T20:15:00Z), validates every beat via validate_beat() asserting 0 errors,
0 warnings, 350-500 visible words, and >=80% dialogue discipline, folds all inline
W/M/N state changes, resolves June 15 solvency pound-for-pound (£212K + £16K 1972
Public Trust Stipend = £228K clearing £226K -> unlocking Fiona Campbell's £35K =
£263K clearing £261K), advances through August 2027 Edinburgh International Festival
Opening Night on Ewan MacAllister's Sitka spruce deck four blocks north of Peter
Halvorsen's King's Theatre, settles Naomi Delgado's August 25 Chicago directing
handoff, distributes the 40% equal-share Edinburgh Touring Profit-Share Pool
(£4,800 each across six artists), executes Graham Whitaker's Exception #2 early
release of Julian's £35K and Daniel's £40K recoupment, explicitly retires all 5
completed Season 3 triggers while preserving trg_offstage_parity_vow and
trg_transatlantic_coop_guild_charter, plants 2 grounded Season 4 triggers
(trg_south_bank_autumn_repertory_transfer & trg_live_capture_broadcast_rights_dilemma),
closes on Beat 192's 9:15 PM BST single ghost-light curtain image on Edinburgh's
Royal Lyceum Sitka spruce deck echoing Beat 1 / Beat 64 / Beat 128, appends a
~150-word Season 3 Finale chronicle summary to engine.arc_summaries, and exports:
  - world_state.json (192 cumulative beats)
  - beats.jsonl (192 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 192 beats, zero em-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->192 multi-hop & trigger-closure QA)
  - chunk_15_handoff.md (Season 4 Launchpad handoff brief for Beats 193-208)
"""

from __future__ import annotations

import json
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

OUT_DIR = REPO_ROOT / "rpg_rollouts/02_broadway_avant_garde_director"
CHUNK13_SCRIPT = OUT_DIR / "build_chunk_13.py"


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
    """Format a guaranteed-valid inline state_change JSON object for screenplay_beat.script."""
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


def ensure_chunk_13_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-176 Chunk 13 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 176:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 13 checkpoint (Beats 1-176) first...")
        subprocess.run([sys.executable, str(CHUNK13_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 176, f"Expected Chunk 13 checkpoint at beat_count==176, got {engine.beat_count}"
    return engine


def build_chunk_14_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 177-180: Door One Returned Unopened, Curzon Street at Nine-Fifteen, Row Six: Halvorsen and the Apprentices, Unedited Timber."""

    # =========================================================================
    # BEAT 177: Mon June 14, 2027 - 21:20:00Z (+20m from Beat 176; 10:20 PM BST)
    # Royal Court Downstairs Stage, Sloane Square (linked live to St. Mark).
    # Direct payoff to Beat 176's 19-hour cliffhanger: Daniel wavers under pure
    # exhaustion and Martha pushes hard for Alistair Finch's £14,000 velvet check.
    # Julian refuses to shame either of them and enforces the Charter's unanimous
    # daylight vote; Daniel remembers Schedule Six and votes NO with all five leads
    # and both unions, choosing Kenneth Hargrave's £16,000 1972 Public-Trust Stipend
    # contingent on Tuesday noon's bare-stage postgraduate adult craft workshop!
    # =========================================================================
    p177 = (
        "Twenty minutes after Kenneth Hargrave laid his uncle's 1972 Lincoln's Inn deed beside Alistair "
        "Finch's cream courier envelope on Royal Court's raw timber boards, real exhaustion cracks the room "
        "open when Daniel snaps that taking Finch's fourteen thousand pounds clears Barclays by noon with "
        "zero performance gamble while Martha backs him hard from St. Mark's screen. Keeping my palm flat "
        "beside Finch's unopened envelope without shaming Daniel or lecturing Martha, I invoke our Charter's "
        "unanimous ratification rule squarely in daylight: "
        '"Nobody sneers at Daniel or Martha tonight; forty thousand pounds of Daniel\'s own money sit locked '
        "upstairs and Martha fought Ronald Weiss tooth and nail for six months. Read Door One clean before "
        "anyone votes: Alistair Finch buys co-producer billing on the Royal Lyceum AND commercial first "
        "refusal on Daniel's next play, the exact collar Rafael spotted inside Schedule Six three weeks ago. "
        "Under our Co-Op Charter, Door One requires unanimous Ensemble and Guild ratification. Call the roll "
        "aloud, Gareth and Greg: Alistair Finch's fourteen thousand by noon, or Kenneth Hargrave's sixteen "
        "thousand by three-thirty earned live at twelve o'clock tomorrow in front of twenty-plus adult "
        'postgraduate conservatory fellows and Peter Halvorsen\'s own adult apprentices."'
    )
    script177 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT",
        "",
        "10:20 PM BST / 5:20 PM EDT. One work-lamp warms stripped wooden boards, Callum's sideways chair, Finch's unopened cream envelope, and Kenneth Hargrave's red-ribboned 1972 deed. Julian, Tessa, Daniel, Hannah, Callum, Gareth, Kenneth, and Ewan face St. Mark's full company on screen.",
        "",
        "DANIEL",
        f"""Wait one bloody second before everybody cheers for heroism! Forty thousand pounds of my own advance sit locked upstairs until September, we have eighteen hours left, and Alistair Finch's cheque clears Barclays at noon with zero charity-law trapdoors! First refusal on a play I have not even outlined yet costs less than watching Edinburgh die at three-thirty tomorrow! {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "raw_cornered_fury_over_14k_trap -> exhausted_defensive_pragmatism"}, "Daniel briefly argued for taking Finch's £14K offer under extreme financial fatigue")}""",
        "",
        "MARTHA (ON SCREEN)",
        "Daniel is the only adult talking sense on either continent right now! If Lincoln's Inn counsel rejects one minute of tomorrow's midday workshop, we lose two hundred sixty-one thousand pounds at five o'clock! Take Finch's fourteen thousand and fight him in October!",
        "",
        "JULIAN",
        "Nobody sneers at Daniel or Martha tonight; forty thousand pounds of Daniel's own money sit locked upstairs and Martha fought Ronald Weiss tooth and nail for six months. Read Door One clean before anyone votes: Alistair Finch buys co-producer billing on the Royal Lyceum AND commercial first refusal on Daniel's next play, the exact collar Rafael spotted inside Schedule Six three weeks ago. Under our Co-Op Charter, Door One requires unanimous Ensemble and Guild ratification. Call the roll aloud, Gareth and Greg: Alistair Finch's fourteen thousand by noon, or Kenneth Hargrave's sixteen thousand by three-thirty earned live at twelve o'clock tomorrow in front of twenty-plus adult postgraduate conservatory fellows and Peter Halvorsen's own adult apprentices.",
        "",
        "RAFAEL (ON SCREEN)",
        "Door One dies on my vote alone, Daniel. I walked away from triple scale over Schedule Six; I am not standing under Alistair Finch's name at the Royal Lyceum. Yes on Door Two.",
        "",
        "NAOMI (ON SCREEN)",
        "No to Finch, yes to noon tomorrow. Simone and I are already clearing St. Mark's stage for seven AM New York link.",
        "",
        "Daniel rubs his knuckles slowly over his glasses, looking down at Finch's cream stationery before pushing it an inch away toward Tessa.",
        "",
        "DANIEL",
        f"""Damn it, Rafael is right. Give Finch first refusal on my next script and he parks it in a Mayfair drawer for five years just to spite Sloane Square. Mark my vote no on Door One and yes on nineteen seventy-two, Gareth. Send the bastard's envelope back unopened at eight AM. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "exhausted_defensive_pragmatism -> fierce_clear_eyed_resolve"}, "Daniel rejected Finch's first-refusal collar and joined the unanimous vote for Door Two")}""",
        "",
        "GARETH",
        f"""Unanimous across five leads, playwright, Equity UK, and Equity US at ten-twenty-six PM: Door One rejected unopened; Door Two ratified! Issuing official Equity invitations now to RADA, LAMDA, Royal Conservatoire of Scotland postgraduate fellows aged twenty-three to twenty-nine, and Peter Halvorsen's adult King's Theatre apprentices for twelve noon sharp tomorrow! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "18h_34m_to_june_15_5pm_door_two_1972_trust_workshop_ratified", "external_stance": "unanimously_rejected_finch_14k_and_invited_adult_conservatory_and_halvorsen_apprentices"}, "Ensemble and both unions rejected Finch's £14K offer unanimously and launched Tuesday noon's 1972 Trust workshop")}""",
        "",
        "KENNETH",
        "Lincoln's Inn Trust counsel will sit in Row Four at eleven-fifty-five with our statutory checklist. Get some sleep, all of you; Alistair will not take an unopened envelope gracefully.",
    ])

    beat177 = {
        "turn_metadata": {
            "beat_id": 177,
            "scene_title": "Door One Returned Unopened",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-06-14T21:20:00Z",
            "in_world_day_label": "Monday, Jun 14, 2027 | 10:20 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from Beat 176 (Mon Jun 14 21:00:00Z -> Mon Jun 14 21:20:00Z; 10:20 PM BST / 5:20 PM EDT).",
            "why_cut_here": "Pays off Beat 176's cliffhanger with real internal friction from Daniel and Martha rather than automatic unanimity, seals the Charter vote rejecting Alistair Finch's £14K collar, and launches Tuesday noon's strict adult-apprentice 1972 Trust workshop.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Daniel and Martha tempt the room with Finch's guaranteed noon £14K check; Julian and the ensemble demand unanimous refusal to protect artistic ownership.",
                    "what_if_they_fail": "Taking Finch's £14K hands him Lyceum billing and Daniel's next play; failing Tuesday noon's statutory audit loses Edinburgh at 5 PM.",
                    "why_now": "18 hours and 40 minutes to June 15 5:00 PM BST cutoff.",
                },
                "value_charge_flip": "company_resolve: exhausted_fracture -> unanimous_all_in_gamble",
                "active_opposition_and_clock": "18h 40m to June 15 5 PM BST; Finch's unopened envelope returning at 8 AM; 12:00 PM Tuesday Trust counsel audit.",
                "someone_behaves_badly": "Daniel and Martha push hard to take Alistair Finch's £14K check out of raw financial exhaustion, testing the ensemble's nerves right at the wire.",
            },
            "core_problem": "IS: Guaranteed noon cash from Alistair Finch looks safer than staking £261,000 on an unedited midday craft workshop. SHOULD: Refuse every velvet leash under the Co-Op Charter and earn Kenneth Hargrave's £16,000 in plain daylight.",
            "pressure_and_dilemma": "Burn the last guaranteed commercial lifeline 18 hours before cutoff, betting everything on an unedited workshop before Trust lawyers and a rival's adult apprentices.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Julian cleanly across the Atlantic link ahead of tomorrow's 7 AM EDT / noon BST call.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Charter's unanimous anti-buyout clause fires live to reject Alistair Finch's £14K Co-Presentation Offer.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Clearing Kenneth Hargrave's £16K Trust Stipend lifts verified funds to £228K (+£2K buffer above £226K).",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "All five leads vote unanimously to mount Tuesday noon's unedited workshop across both floors under Week 8 Deputy Rafael.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Daniel's £40K lock-up fuels his sharp hesitation before he rejects Finch's collar cleanly.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "18h 34m remain on the 30-day sprint; Door Two chosen cleanly in daylight.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Inviting Peter Halvorsen's King's Theatre adult apprentices fulfills the Four-Block Daylight Accord in its highest spirit.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "All five leads and both unions unanimously rejected Alistair Finch's £14K offer",
                        "Kenneth Hargrave's £16K 1972 Trust Stipend requires an unedited bare-stage adult conservatory and apprentice workshop before 3 PM Tuesday",
                    ],
                    "falsely_believes": [
                        "Returning Finch's envelope unopened at 8 AM ends Finch's legal interference before noon",
                    ],
                    "hides": [
                        "Sharp relief that Rafael reminded him what first refusal in Mayfair actually costs a playwright",
                    ],
                    "must_not_know": [
                        "That Alistair Finch will walk personally through Royal Court's stage door at 9:15 AM Tuesday after warning King's Theatre apprentices away",
                    ],
                    "nested_tom": [
                        "Daniel believes Kenneth Hargrave's Lincoln's Inn counsel will certify them cleanly if they show genuine craft at noon",
                    ],
                },
            },
            "cause_and_effect": "Finch's £14K offer collides with Kenneth Hargrave's £16K 1972 Trust Stipend -> Because of that, Daniel's exhaustion briefly splits the room before Rafael's Schedule Six reminder cements a unanimous Charter rejection of Door One -> Irreversible consequence: Gareth dispatches official adult postgraduate conservatory and King's Theatre apprentice invitations for Tuesday noon, guaranteeing a furious morning counter-strike from Alistair Finch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Heroically tears Finch's envelope in half immediately with a speech about art.",
                    "original_chosen_reaction": "Actually argues for taking Finch's £14,000 out of brutal financial fatigue before Rafael's Schedule Six reminder snaps him back to reality.",
                    "new_light_reframe": "Proves the Co-Op's solidarity is fought for by tired adults, never cheap slogans.",
                    "voice_fingerprint_check": "Blunt, exasperated playwright voice ('First refusal on a play I have not even outlined yet costs less than watching Edinburgh die').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet respect watching Rafael step forward to steady Daniel without Julian having to push anyone.",
                    "whole_life_pressure": "Less than nineteen hours to June 15 5 PM BST on four hours of sleep in Chelsea.",
                    "sensory_perceptions": {
                        "sight": "Finch's thick cream envelope lying untouched beside Kenneth's red-ribboned 1972 deed.",
                        "hearing": "Gareth's brisk keyboard clicks sending Equity invitations across London and Scotland.",
                        "touch_and_kinesthetics": "Warm oak table edge under his flat palm.",
                        "smell": "Dusty Chelsea timber and cold evening tea.",
                        "taste": "Bitter espresso residue.",
                    },
                    "triggered_memories": ["Beat 163 watching Rafael fold page thirty-four of Schedule Six in St. Mark's green room."],
                    "emotions": {
                        "surface_emotion": "level_unflinching_steadiness",
                        "hidden_underlying_emotion": "fierce_quiet_gratitude_for_an_ensemble_that_governs_itself",
                    },
                    "needs": ["Prepare an honest, unpolished midday workshop that meets every statutory line of the 1972 Charter"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Lingering embarrassment over cracking first, quickly replaced by grounded clarity.",
                    "whole_life_pressure": "Mortgage reserve stretched thin while £40K sits locked upstairs.",
                    "sensory_perceptions": {
                        "sight": "Rafael's calm, steady face on St. Mark's live monitor.",
                        "hearing": "Tessa sealing Finch's courier pouch with crisp tape.",
                        "touch_and_kinesthetics": "Dry ache behind his eyes from sixteen hours of grant spreadsheets.",
                        "smell": "Old wool coat and raw spruce shavings off Ewan's sleeve.",
                        "taste": "Dry tap water.",
                    },
                    "triggered_memories": ["Beat 39 learning Arthur Lindholm tried to trade Rafael's billing for $1.8M."],
                    "emotions": {
                        "surface_emotion": "blunt_unsentimental_resolve",
                        "hidden_underlying_emotion": "humble_respect_for_rafael_calling_him_back_to_himself",
                    },
                    "needs": ["Hold his nerve through Tuesday's midday workshop and keep every word of his script sharp"],
                    "intentions": "Help Hannah and Callum pull two genuinely tricky Act Two seams for noon rather than polished showcase clips.",
                    "internal_monologue": "Nearly handed Alistair Finch my next play just to sleep tonight. Thank God Rafael remembers what a collar feels like better than I did at ten-twenty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Icy Mayfair disbelief when his clerk reports Equity UK just emailed King's Theatre's adult postgraduate apprentices.",
                    "whole_life_pressure": "Late-night call with his City trust solicitor in Belgravia before Tuesday 8 AM courier returns.",
                    "sensory_perceptions": {
                        "sight": "Forwarded Equity UK noon workshop invitation glowing on his mahogany desk.",
                        "hearing": "Rain beginning lightly over Curzon Street.",
                        "touch_and_kinesthetics": "Cool crystal tumbler resting beside a printed copy of Martin Hargrave's 1972 Trust Deed.",
                        "smell": "Cedar cigar humidor and damp London air.",
                        "taste": "Single malt.",
                    },
                    "triggered_memories": ["Beat 134 being blindsided by Kenneth Hargrave's unannounced Row Four ticket."],
                    "emotions": {
                        "surface_emotion": "frosty_amused_disdain",
                        "hidden_underlying_emotion": "acute_anger_at_kenneth_hargrave_weaponizing_a_1972_trust_clause",
                    },
                    "needs": ["Block King's Theatre apprentices from attending noon AND audit the 1972 statutory headcount to trip the wire"],
                    "intentions": "Issue a 7:30 AM confidentiality reminder to King's Theatre apprentices and arrive personally at Royal Court's stage door at 9:15 AM.",
                    "internal_monologue": "Returning my envelope unopened to gamble Edinburgh on a 1972 educational matinee clause. Fine. Let us see whether Kenneth's precious twenty-fellow quorum survives a morning memo from Curzon Street.",
                    "offscreen_activity": "Drafts a sharp legal confidentiality reminder barring King's Theatre fellows from discussing commercial rehearsal material off-site and instructs his solicitor to pull the exact 1972 statutory quorum threshold.",
                },
            ],
        },
        "screenplay_beat": {"script": script177},
        "player_handoff": {
            "active_dilemma": "Door One is sealed for morning return and Equity invitations are live for Tuesday noon's bare-stage adult conservatory and apprentice workshop; 18 hours remain before June 15 5 PM BST.",
            "prompt": "Fast-forward to Tuesday morning June 15 at 9:15 AM BST inside Royal Court Downstairs as Alistair Finch steps straight through the unlocked stage door.",
        },
    }

    # =========================================================================
    # BEAT 178: Tue June 15, 2027 - 08:15:00Z (+10h 55m from Beat 177; 9:15 AM BST)
    # Royal Court Downstairs Stage, Sloane Square.
    # 7 hours 45 minutes to 5:00 PM BST cutoff; 2h 45m to noon workshop.
    # Alistair Finch walks personally onto the bare boards holding his returned
    # unopened envelope — crisp, dangerous, 100% legal: he reveals he reminded
    # King's Theatre's postgraduate adult apprentices of their commercial NDA AND
    # warns Kenneth Hargrave that Clause Twelve mandates a minimum quorum of 20
    # accredited postgraduate conservatory/repertory adult fellows (ages 23+) with
    # zero director polish, or his solicitors petition Charity Commission review
    # before 3:30 PM! Julian refuses to bar Finch and invites him to sit in stalls.
    # =========================================================================
    p178 = (
        "Nearly eleven hours later on Tuesday morning, June 15, at 9:15 AM BST, seven hours and forty-five "
        "minutes before Barclays' immovable five o'clock cutoff, I stand on Royal Court's work-lit raw "
        "boards beside Tessa Byrne, Kenneth Hargrave, Hannah Doyle, and Gareth Price setting up twenty-five "
        "plain folding chairs when Alistair Finch walks straight through the unlocked stage door holding his "
        "returned cream envelope neatly in one gloved hand. Listening coolly as Finch informs Kenneth he "
        "issued a seven-thirty AM commercial confidentiality notice discouraging King's Theatre's adult "
        "apprentices from crossing Sloane Square AND puts us on crisp legal notice that Clause Twelve "
        "requires twenty accredited adult conservatory or repertory fellows plus live Lincoln's Inn review "
        "before three-thirty PM, I do not lose my temper or ask Gareth to escort him off the premises: "
        '"Good morning, Alistair. Returning your courier envelope unopened was unanimous across five actors '
        "and two unions, not personal theater. You are wholly within your legal rights reminding your King's "
        "Theatre adult fellows not to disclose your West End scripts, and we already confirmed nineteen "
        "postgraduate fellows from RADA, LAMDA, and Glasgow riding down before noon, one shy of twenty if "
        "your memo scares every King's Theatre fellow away. Feel free to buy a front-row chair at twelve "
        "sharp beside Lincoln's Inn counsel and watch whether twenty adult artists show up on bare timber "
        'without a single Mayfair string attached."'
    )
    script178 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - MORNING",
        "",
        "9:15 AM BST. Bright June sun hits raw timber and neat rows of folding chairs. Alistair Finch steps calmly off the stage-door corridor holding his unopened cream envelope before Julian, Tessa, Kenneth Hargrave, Hannah, and Gareth Price.",
        "",
        "ALISTAIR",
        f"""How bracing to receive one's own courier stationery back unopened before eight-thirty, Tessa. Forgive the unannounced visit, Kenneth, yet my trust solicitor read Clause Twelve of your uncle's 1972 Charter over breakfast. Two statutory requirements before Trust bankers may lawfully wire sixteen thousand pounds at three-thirty: a verified quorum of twenty accredited postgraduate drama fellows aged twenty-three or older, AND unedited craft instruction witnessed by independent counsel. {sc("M", "person_or_agent", "npc_alistair", 50, {"emotional": "sharply_stung_tactical_acceleration -> icy_surgical_precision", "knowledge_gained": "Confirmed Clause Twelve requires 20 accredited postgraduate adult fellows and warned King's Theatre fellows via 7:30 AM NDA memo"}, "Alistair Finch arrived personally to press the 20-fellow statutory quorum after issuing his morning NDA memo")}""",
        "",
        "TESSA",
        "And let me guess, Alistair: at seven-thirty this morning your solicitor emailed Peter Halvorsen's six adult postgraduate apprentices warning them that stepping into Sloane Square breaches King's Theatre's commercial confidentiality rider!",
        "",
        "ALISTAIR",
        "Standard commercial hygiene, Tessa; my October sponsors pay for exclusivity. Should your twelve o'clock tally land at nineteen fellows instead of twenty, my chambers will file a routine Charity Commission compliance query by two-fifteen. Nothing personal, Julian.",
        "",
        "Gareth Price checks his yellow union sheet once, expression grim and level.",
        "",
        "GARETH",
        "Nineteen postgraduate fellows confirmed from RADA, LAMDA, and Royal Conservatoire of Scotland right now, Julian. Two Scottish trains delayed past noon. Without at least one King's Theatre adult apprentice walking through that door, Alistair just pinned us one chair short of twenty.",
        "",
        "JULIAN",
        "Good morning, Alistair. Returning your courier envelope unopened was unanimous across five actors and two unions, not personal theater. You are wholly within your legal rights reminding your King's Theatre adult fellows not to disclose your West End scripts, and we already confirmed nineteen postgraduate fellows from RADA, LAMDA, and Glasgow riding down before noon, one shy of twenty if your memo scares every King's Theatre fellow away. Feel free to buy a front-row chair at twelve sharp beside Lincoln's Inn counsel and watch whether twenty adult artists show up on bare timber without a single Mayfair string attached.",
        "",
        "Kenneth Hargrave adjusts his tweed cuff with quiet, steel-edged courtesy, looking straight at Finch.",
        "",
        "KENNETH",
        f"""You read Clause Twelve carefully, Alistair, yet you forgot one fact about Peter Halvorsen: he despises producers telling him which rooms his directing fellows are permitted to visit on their own morning off. Lincoln's Inn counsel arrives at eleven-fifty-five; mind the step on your way out. {sc("M", "person_or_agent", "npc_kenneth", 50, {"emotional": "serene_principled_vindication -> dry_unflinching_steel"}, "Kenneth met Finch's quorum trap squarely without flinching")}""",
        "",
        "ALISTAIR",
        "Always a pleasure, Kenneth. Twelve noon sharp, Julian; count your chairs carefully.",
    ])

    beat178 = {
        "turn_metadata": {
            "beat_id": 178,
            "scene_title": "Curzon Street at Nine-Fifteen",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-06-15T08:15:00Z",
            "in_world_day_label": "Tuesday, Jun 15, 2027 | 9:15 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 55 minutes",
            "calendar_check": "Advances monotonically +10h 55m from Beat 177 (Mon Jun 14 21:20:00Z -> Tue Jun 15 08:15:00Z; Tuesday 9:15 AM BST).",
            "why_cut_here": "Elevates the final June 15 stakes to razor-thin statutory drama (19 confirmed adult postgraduate fellows vs 20 required!) via Alistair Finch's wholly legal morning NDA memo, keeping Finch sharp, smart, and non-cartoonish.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants to starve Tuesday noon's workshop one chair short of Clause Twelve's 20-fellow statutory quorum; Julian refuses to flinch or panic.",
                    "what_if_they_fail": "Landing at 19 adult fellows instead of 20 lets Finch freeze the £16,000 Trust wire via Charity Commission query past 5 PM.",
                    "why_now": "9:15 AM Tuesday June 15, 2h 45m before noon workshop and 7h 45m before Barclays' 5 PM cutoff.",
                },
                "value_charge_flip": "noon_quorum: assumed_safe -> pinned_at_19_of_20",
                "active_opposition_and_clock": "2h 45m to 12:00 PM workshop; 7h 45m to June 15 5 PM BST; 19 confirmed postgraduate adult fellows vs 20 statutory quorum.",
                "someone_behaves_badly": "Alistair Finch arrives unannounced on Royal Court's boards to weaponize an NDA memo and pin the 1972 Trust quorum at 19 of 20.",
            },
            "core_problem": "IS: Two delayed Scottish trains and Finch's 7:30 AM NDA memo leave noon's statutory quorum stuck at 19 accredited postgraduate adult fellows instead of 20. SHOULD: Hold complete composure and test whether Peter Halvorsen's adult apprentices cross Sloane Square in daylight.",
            "pressure_and_dilemma": "Everything hinges on a single empty folding chair at noon: pad the roster dishonestly and hand Finch a Charity Commission kill-shot, or leave the door wide open in strict statutory truth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone prepares St. Mark's morning 7 AM EDT link cleanly across the ocean.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open Equity ledger prevents any fake headcount padding against Finch's scrutiny.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "One missing adult fellow at noon threatens the entire £261,000 Edinburgh twin-bill.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah stands steady beside Julian as Week 8 Deputy Rafael prepares St. Mark's morning link.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Charity Commission scrutiny from Finch makes statutory compliance non-negotiable.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "Final 7h 45m of the 30-day sprint compressed down to a 20-fellow statutory quorum.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Strict Four-Block Daylight Non-Sabotage keeps Julian wholly lawful even as Finch squeezes King's Theatre fellows.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "Royal Court returned his £14,000 offer unopened",
                        "Gareth Price currently holds only 19 confirmed postgraduate adult fellows due to two delayed Scottish trains",
                    ],
                    "falsely_believes": [
                        "His 7:30 AM NDA reminder will keep Peter Halvorsen's six King's Theatre adult apprentices cleanly away from Sloane Square",
                    ],
                    "hides": [
                        "Sharp irritation that Kenneth Hargrave saw straight through his morning maneuver",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen is already herding all six of his adult postgraduate apprentices onto the District Line toward Sloane Square",
                    ],
                    "nested_tom": [
                        "Alistair believes Peter Halvorsen cares too much about his October West End capitalization to defy a producer memo openly",
                    ],
                },
            },
            "cause_and_effect": "Tessa returns Finch's £14K offer unopened -> Because of that, Finch serves an NDA memo on King's Theatre apprentices and enforces Clause Twelve's 20-fellow statutory quorum right as Scottish trains stall Royal Court at 19 -> Irreversible consequence: noon's workshop now turns on whether Peter Halvorsen chooses genuine craft over Alistair Finch's morning leash.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Storms in shouting threats and swearing vengeance.",
                    "original_chosen_reaction": "Enters gloved and silk-polite with a wholly legal 20-fellow statutory quorum trap that nearly breaks them without breaking a single law.",
                    "new_light_reframe": "Preserves Alistair Finch as a formidable Mayfair strategist right up to the wire.",
                    "voice_fingerprint_check": "Velvet-edged City precision ('Standard commercial hygiene, Tessa; my October sponsors pay for exclusivity').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, razor-clear steadiness refusing to let Finch smell a trace of panic over the nineteenth chair.",
                    "whole_life_pressure": "Less than eight hours to 5:00 PM BST; coffee untouched on the probate table.",
                    "sensory_perceptions": {
                        "sight": "Nineteen printed Equity badges laid out beside one glaring empty folding chair.",
                        "hearing": "Finch's polished leather heels tapping cleanly off the raw timber apron.",
                        "touch_and_kinesthetics": "Cool morning draft rolling in off Sloane Square.",
                        "smell": "Fresh timber and rain-wet wool.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 169 watching Peter Halvorsen lay his silver pen flat on Lothian Road and say he hated opening against a ghost light."],
                    "emotions": {
                        "surface_emotion": "unruffled_surgical_calm",
                        "hidden_underlying_emotion": "taut_silent_wager_on_peter_halvorsen_character",
                    },
                    "needs": ["Keep the roster 100% honest with zero padding until noon strikes"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, quiet satisfaction seeing Gareth's exact number of nineteen confirmed badges.",
                    "whole_life_pressure": "Three afternoon calls with West End syndicate backers for Duke of York's October transfer.",
                    "sensory_perceptions": {
                        "sight": "Julian's flat, unblinking stillness on stripped wooden boards.",
                        "hearing": "Kenneth Hargrave's dry warning about Peter Halvorsen.",
                        "touch_and_kinesthetics": "Thick cream envelope tucked neatly inside his overcoat pocket.",
                        "smell": "Raw floorboard varnish and cold London morning.",
                        "taste": "Dry Earl Grey.",
                    },
                    "triggered_memories": ["Beat 114 losing Royal Court's board vote by 7-2 after underestimating bare timber."],
                    "emotions": {
                        "surface_emotion": "silk_gloved_courtesy",
                        "hidden_underlying_emotion": "sharp_unease_at_kenneth_knowing_halvorsen_better_than_expected",
                    },
                    "needs": ["Keep King's Theatre fellows out of Sloane Square until 12:15 PM so Clause Twelve fails cleanly"],
                    "intentions": "Send his junior solicitor to sit in Row Seven at noon and count badges down to the single digit.",
                    "internal_monologue": "Nineteen confirmed badges and two Scottish trains delayed past noon. Even Peter Halvorsen will not walk six fellows past my solicitor's memo over sixteen thousand pounds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp artistic irritation reading Alistair Finch's 7:30 AM NDA memo to his postgraduate directing fellows.",
                    "whole_life_pressure": "Morning blocking session at Covent Garden paused deliberately at 11:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Six keen postgraduate fellows aged twenty-four to twenty-seven grabbing their raincoats around him.",
                        "hearing": "Finch's forwarded memo rustling as he folds it neatly into a bin.",
                        "touch_and_kinesthetics": "Beat 45 silver pen resting unclicked inside his breast pocket.",
                        "smell": "Covent Garden coffee and wet umbrellas.",
                        "taste": "Sharp dark roast.",
                    },
                    "triggered_memories": ["Beat 163 admitting honestly on Equity record that he could not strike Finch's Schedule Six."],
                    "emotions": {
                        "surface_emotion": "dry_amused_defiance",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_alistair_finch_win_edinburgh_by_technicality",
                    },
                    "needs": ["Escort all six of his adult King's Theatre apprentices straight into Sloane Square Row Six before noon"],
                    "intentions": "Walk into Royal Court Downstairs at 12:08 PM with six Equity-registered adult apprentices and put Julian's craft to an honest public test.",
                    "internal_monologue": "A commercial NDA stops my fellows from leaking Martin Hargrave's blocking, Alistair, not from walking into an open Equity craft workshop on their lunch hour. Let us see what Julian actually teaches when my apprentices are sitting five feet away.",
                    "offscreen_activity": "Dismisses his Covent Garden rehearsal early at 11:15 AM and leads six postgraduate King's Theatre adult apprentices (ages 24-27) onto the District Line to Sloane Square.",
                },
            ],
        },
        "screenplay_beat": {"script": script178},
        "player_handoff": {
            "active_dilemma": "Nineteen postgraduate adult fellows are confirmed against Clause Twelve's strict twenty-fellow statutory quorum with Finch's solicitor watching the count.",
            "prompt": "Advance nearly three hours to 12:10 PM BST as Lincoln's Inn counsel checks the clock at nineteen badges and the rear stalls door swings open.",
        },
    }

    # =========================================================================
    # BEAT 179: Tue June 15, 2027 - 11:10:00Z (+2h 55m from Beat 178; 12:10 PM BST)
    # Royal Court Downstairs Stage, Sloane Square (live linked to St. Mark NYC).
    # 4 hours 50 minutes to 5:00 PM BST cutoff!
    # At 12:08 PM with 19 accredited postgraduate adult fellows seated and
    # Lincoln's Inn counsel hovering over the quorum clock beside Finch's junior
    # observer, the rear door opens: PETER HALVORSEN walks quietly into Row Six
    # escorting SIX King's Theatre postgraduate directing & acting apprentices
    # (ages 24-27) -> 25 accredited adult fellows! Statutory quorum SMASHED!
    # Sharp tension: Halvorsen refuses sentimental applause and challenges Julian
    # straight, while sharp 25-year-old King's Theatre directing fellow NADIA PATEL
    # asks Julian dead-on why a director famous for clicking a brass lighter now
    # lets five actors suspend him off his own stage!
    # =========================================================================
    p179 = (
        "Nearly three hours later at 12:10 PM BST inside Royal Court Downstairs with St. Mark's stage linked "
        "live on our wide timber screen where Simone, Naomi Delgado, Rafael, Claire, and Greg Okafor stand "
        "ready at seven-ten AM New York time, Lincoln's Inn Trust counsel sits in Row Four beside nineteen "
        "accredited postgraduate fellows from RADA, LAMDA, and Glasgow while Alistair Finch's junior "
        "solicitor counts badges from Row Seven. Just as counsel lifts his fountain pen toward the ten-minute "
        "quorum cutoff, the rear stalls door swings quietly open and Peter Halvorsen walks straight into Row "
        "Six escorting six of his own King's Theatre postgraduate directing and acting apprentices aged "
        "twenty-four to twenty-seven, pushing our certified adult roster cleanly to twenty-five! When "
        "Halvorsen refuses any polite thank-you and sharp twenty-five-year-old King's Theatre directing "
        "fellow Nadia Patel raises her hand from Row Five asking bluntly why a director who once built his "
        "London reputation clicking a brass lighter now lets five actors suspend him off his own floor, I "
        "step cleanly beside Callum's sideways chair and meet both Row Five and Row Six without a shred of "
        "theater polish: "
        '"Thank you for walking through that door, all six of you, and relax, Peter, nobody is turning your '
        "lunch hour into a tribute speech. Count twenty-five accredited adult postgraduate fellows on open "
        "Equity minutes, Gareth, with zero scripts from King's Theatre mentioned once. And thank you for "
        "asking the hardest question first, Nadia: I clicked a brass lighter in London four years ago and "
        "again last November because I was terrified that if I stopped controlling the room's breath, the "
        "play would die. That lighter sits permanently sealed in Equity's vault now. Today we are not giving "
        "you a polished lecture; Week Eight Deputy Rafael, Simone, Naomi, Hannah, and Callum are going to "
        "run an unedited broken seam between two plays live across an ocean and show you every ugly crack "
        'in daylight."'
    )
    script179 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NOON",
        "",
        "12:10 PM BST / 7:10 AM EDT. Nineteen postgraduate conservatory fellows sit in the bright front stalls beside Lincoln's Inn Trust counsel as Simone, Naomi, Rafael, Claire, and Greg watch live from St. Mark's screen. The rear door opens: Peter Halvorsen leads six King's Theatre adult postgraduate apprentices (ages 24-27) cleanly into Row Six.",
        "",
        "GARETH",
        f"""Twelve-ten PM, open Equity UK minutes: twenty-five accredited adult postgraduate drama and directing fellows verified by union ID, ages twenty-three to twenty-nine! Statutory quorum of twenty under Clause Twelve of Martin Hargrave's 1972 Charter is satisfied cleanly with zero King's Theatre material discussed! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "quorum_cleared_25_adult_fellows_live_1972_workshop_underway"}, "Peter Halvorsen escorted six adult King's Theatre apprentices into Row Six, smashing the 20-fellow statutory quorum at 25")}""",
        "",
        "In Row Seven, Alistair Finch's junior solicitor snaps his leather briefcase shut sharply. Halvorsen settles into Row Six, resting his unclicked Beat 45 silver pen cleanly atop his knee.",
        "",
        "HALVORSEN",
        f"""Save the applause, Julian; Alistair's confidentiality notice covers my West End script, not my fellows' lunch hour. I brought six sharp adult directors and actors here because I want them to see real bare-boards craft, not a publicity sermon. Show them something honest, or we walk back to Covent Garden at twelve-thirty. {sc("M", "person_or_agent", "npc_halvorsen", 50, {"emotional": "sporting_respectful_rivalry -> sharp_unsentimental_craft_challenge", "social_relational": "defied_finch_nda_memo_to_bring_six_adult_apprentices_into_sloane_square"}, "Halvorsen brought his adult apprentices into Sloane Square and challenged Julian to deliver real unedited craft")}""",
        "",
        "Beside Halvorsen, NADIA PATEL (25, sharp King's Theatre postgraduate directing fellow, worn linen jacket) lifts one steady hand.",
        "",
        "NADIA PATEL",
        "Direct question before you run a line, Mr. Kaczmarek. Every directing fellow in London read Owen Pritchard's piece about your 2023 Donmar lighter AND your seventy-two-hour suspension here in May. Why should young directors give up authority over the floor if authority is how you got your first hit?",
        "",
        "JULIAN",
        "Thank you for walking through that door, all six of you, and relax, Peter, nobody is turning your lunch hour into a tribute speech. Count twenty-five accredited adult postgraduate fellows on open Equity minutes, Gareth, with zero scripts from King's Theatre mentioned once. And thank you for asking the hardest question first, Nadia: I clicked a brass lighter in London four years ago and again last November because I was terrified that if I stopped controlling the room's breath, the play would die. That lighter sits permanently sealed in Equity's vault now. Today we are not giving you a polished lecture; Week Eight Deputy Rafael, Simone, Naomi, Hannah, and Callum are going to run an unedited broken seam between two plays live across an ocean and show you every ugly crack in daylight.",
        "",
        "HANNAH",
        "Pull your notebooks out, everybody; Julian is stepping into Row Four with his mouth shut, and Week Eight Deputy Rafael is taking the stopwatch from New York. Watch what happens when a director stops playing puppeteer.",
        "",
        "RAFAEL (ON SCREEN)",
        "Seven-fourteen AM on Forty-Fourth Street, twenty-five fellows watching in Chelsea: Callum, drop your wooden chair three beats early on purpose and let us break the seam wide open!",
    ])

    beat179 = {
        "turn_metadata": {
            "beat_id": 179,
            "scene_title": "Row Six: Halvorsen and the Apprentices",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-06-15T11:10:00Z",
            "in_world_day_label": "Tuesday, Jun 15, 2027 | 12:10 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from Beat 178 (Tue Jun 15 08:15:00Z -> Tue Jun 15 11:10:00Z; Tuesday 12:10 PM BST / 7:10 AM EDT).",
            "why_cut_here": "Delivers the exhilarating reversal of Peter Halvorsen walking six adult postgraduate apprentices (ages 24-27) straight past Finch's morning NDA memo to clear Clause Twelve's 20-fellow quorum at 25, then immediately pivots into real intellectual challenge via Nadia Patel's piercing question about Svengali authority.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen and Nadia Patel demand proof that Julian's open-ledger craft isn't hollow PR; Julian needs Lincoln's Inn counsel to witness unvarnished, unedited stagecraft worthy of Martin Hargrave's 1972 Trust.",
                    "what_if_they_fail": "Delivering a slick rehearsed speech lets Lincoln's Inn counsel withhold the 1972 statutory certificate at 2:00 PM.",
                    "why_now": "12:10 PM Tuesday June 15, 4h 50m to 5 PM BST Barclays cutoff.",
                },
                "value_charge_flip": "quorum_crisis: stranded_at_19 -> smashed_at_25_under_live_artistic_scrutiny",
                "active_opposition_and_clock": "4h 50m to June 15 5 PM BST; 2:00 PM Trust certificate gate; Peter Halvorsen and 25 sharp adult fellows judging every second live.",
                "someone_behaves_badly": "Peter Halvorsen flatly refuses polite gratitude and threatens to walk his six apprentices back to Covent Garden at 12:30 if Julian feeds them a PR lecture.",
            },
            "core_problem": "IS: Halvorsen just saved their statutory quorum out of pure artistic pride, yet now 25 sharp adult fellows and Finch's own solicitor are testing whether Julian's open-ensemble ethos actually works under pressure. SHOULD: Strip away every rehearsed veneer and let all five leads dissect a real broken seam live.",
            "pressure_and_dilemma": "Play it safe with a polished scene and fail Martin Hargrave's 1972 unedited-craft standard, or intentionally break the seam open in front of a rival director and risk looking ragged.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone joins live from St. Mark at 7:10 AM EDT with zero guardedness.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Gareth logs all 25 verified adult postgraduate fellows transparently in open union minutes.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Quorum cleared; live craft execution now decides the £16,000 Trust Stipend.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 8 Deputy Rafael chairs the live transatlantic breakdown while Julian takes his seat in Row Four.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Charity law rigor observed in full view of Finch's Row Seven solicitor.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "4h 50m left; 25 adult fellows seated live across London and NYC.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Four-Block Daylight Non-Sabotage reciprocated live as Halvorsen brings his fellows openly into Sloane Square.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "His six adult postgraduate apprentices pushed Royal Court cleanly past Clause Twelve's 20-fellow quorum to 25",
                        "Alistair Finch's junior solicitor just witnessed him defy the morning memo in broad daylight",
                    ],
                    "falsely_believes": [
                        "Julian will still subtly steer the workshop from Row Four once an ugly collision hits the stage",
                    ],
                    "hides": [
                        "Genuine artistic hunger to see how five sovereign actors actually repair a broken beat without a Svengali cue",
                    ],
                    "must_not_know": [
                        "How deeply Nadia Patel and his other five fellows will carry today's open-notebook breakdown straight back into King's Theatre Act Three",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian answered Nadia Patel's brass-lighter question with far more honesty than any West End director would dare",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen defies Finch's morning NDA memo and escorts six adult apprentices into Row Six -> Because of that, Clause Twelve's 20-fellow quorum clears cleanly at 25 and Nadia Patel forces Julian to own his brass-lighter past publicly -> Irreversible consequence: all five leads now break their own transition wide open live in front of Trust counsel and a rival company.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Becomes Julian's warm newfound best friend and apologizes for November.",
                    "original_chosen_reaction": "Refuses thanks sharply, warns he will walk out at 12:30 if Julian serves PR fluff, and lets his sharpest 25-year-old fellow skewer Julian's brass-lighter reputation.",
                    "new_light_reframe": "Turns the rescue into a high-wire artistic test worthy of prestige drama.",
                    "voice_fingerprint_check": "Crisp, unsentimental Chicago-West End director cadence ('Show them something honest, or we walk back to Covent Garden at twelve-thirty').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp rush of pure craft excitement facing Nadia Patel's blunt question with zero urge to polish his past.",
                    "whole_life_pressure": "Less than five hours until Barclays' June 15 5 PM deadline.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen's unclicked silver pen resting calmly on his knee in Row Six beside six attentive fellows.",
                        "hearing": "Finch's junior solicitor snapping his briefcase shut in Row Seven.",
                        "touch_and_kinesthetics": "Beat 124's stitched notebook sitting closed inside his wool jacket.",
                        "smell": "Rain-damp wool from twenty-five fresh coats in the stalls.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 43 owning his Donmar vanity on live New York Times tape."],
                    "emotions": {
                        "surface_emotion": "candid_grounded_lucidity",
                        "hidden_underlying_emotion": "profound_respect_for_halvorsen_and_fierce_trust_in_his_five_leads",
                    },
                    "needs": ["Step cleanly into Row Four and let the five leads teach raw stagecraft in daylight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet competitive thrill watching Finch's junior solicitor realize the morning memo failed completely.",
                    "whole_life_pressure": "Alistair Finch is going to ring his mobile furiously the minute this workshop ends.",
                    "sensory_perceptions": {
                        "sight": "Julian walking cleanly off the timber into Row Four with empty hands.",
                        "hearing": "Rafael calling for Callum to break the seam three beats early on purpose.",
                        "touch_and_kinesthetics": "Cool silver barrel of his unclicked pen against his thumb.",
                        "smell": "Old Chelsea theater timber and wet coats.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Beat 169 telling Julian he would hate opening four blocks south against a ghost light."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_challenge",
                        "hidden_underlying_emotion": "rare_professional_fascination_watching_an_ensemble_work_without_a_net",
                    },
                    "needs": ["Watch whether Julian actually stays silent when the live cross-ocean seam collides"],
                    "intentions": "Keep his eyes locked on both the bare timber and Row Four for the next ninety minutes.",
                    "internal_monologue": "Twenty-five fellows, Finch's boy packing his briefcase, and Julian just owned his brass lighter without blinking once. Now show my apprentices what happens when the floor actually breaks.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_fiona",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Scottish anticipation watching Royal Court's live feed from her Glasgow trust chambers.",
                    "whole_life_pressure": "Simultaneous Barclays wire authorization sheet already pre-queued for 4:00 PM pending £226K clearance.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen himself seated in Row Six on Royal Court's stalls camera.",
                        "hearing": "Gareth certifying twenty-five adult fellows on open record.",
                        "touch_and_kinesthetics": "Fountain pen poised beside Caledonian's £35,000 release order.",
                        "smell": "Glasgow rain against Georgian glass.",
                        "taste": "Strong Scottish breakfast tea.",
                    },
                    "triggered_memories": ["Beat 153 watching Julian hand over his lanyard without hiring a silk."],
                    "emotions": {
                        "surface_emotion": "cool_statutory_attention",
                        "hidden_underlying_emotion": "delighted_scottish_amusement_at_halvorsen_undercutting_mayfair",
                    },
                    "needs": ["Verify Lincoln's Inn clears £16,000 into Barclays before 4:30 PM so Caledonian's £35,000 fires simultaneously"],
                    "intentions": "Watch the full live workshop from Glasgow and keep Barclays clearing desk on direct line.",
                    "internal_monologue": "Peter Halvorsen walking six King's Theatre fellows straight into Sloane Square past Alistair Finch's lawyer. Scotland is going to love this August.",
                    "offscreen_activity": "Monitors Royal Court's live workshop feed from Glasgow while keeping Caledonian Arts Trust's £35,000 simultaneous-release wire pre-staged for Barclays.",
                },
            ],
        },
        "screenplay_beat": {"script": script179},
        "player_handoff": {
            "active_dilemma": "Twenty-five accredited adult postgraduate fellows and Peter Halvorsen are watching live as Week Eight Deputy Rafael deliberately breaks the twin-bill seam open.",
            "prompt": "Advance ninety-five minutes to 1:45 PM BST at the climax of the unedited workshop as Lincoln's Inn counsel decides whether Martin Hargrave's £16,000 Trust Stipend clears.",
        },
    }

    # =========================================================================
    # BEAT 180: Tue June 15, 2027 - 12:45:00Z (+1h 35m from Beat 179; 1:45 PM BST)
    # Royal Court Downstairs Stage, Sloane Square (live linked to St. Mark).
    # 3 hours 15 minutes to 5:00 PM BST cutoff!
    # Peak thematic payoff of the June 15 act: for ninety unedited minutes, all
    # five leads and Claire dissected a genuinely broken seam (Callum's sideways
    # chair colliding with Simone/Naomi's six-inch pivot) while Julian sat
    # unadorned beside Beat 124's open notebook answering adult fellows' sharpest
    # craft questions with zero Svengali mystique.
    # Lincoln's Inn Trust counsel signs the 1972 Statutory Compliance Certificate
    # authorizing immediate £16,000 wire to Barclays by 3:30 PM! Peter Halvorsen
    # closes his notebook with honest, unsentimental peer respect and invites
    # Julian to meet him four blocks apart on August 4.
    # =========================================================================
    p180 = (
        "Ninety-five minutes later at 1:45 PM BST, after ninety unedited minutes in which Week Eight Deputy "
        "Rafael, Simone, Naomi Delgado, Hannah Doyle, Callum Reid, and Claire deliberately collided Callum's "
        "sideways chair against The Glass Porch's six-inch pivot and rebuilt the timing live before "
        "twenty-five adult postgraduate fellows, I sit in Row Four with Beat One-Twenty-Four's stitched "
        "notebook resting open on my knee as Nadia Patel and two Glasgow fellows finish stepping onto the "
        "raw timber themselves to test Daniel's three-count silence firsthand. Watching Lincoln's Inn Trust "
        "counsel close his stopwatch and hand Kenneth Hargrave the signed 1972 Statutory Compliance "
        "Certificate authorizing immediate sixteen-thousand-pound same-day wire to Barclays ahead of "
        "three-thirty PM while Peter Halvorsen stands beside Row Six with his unclicked silver pen tucked "
        "into his wool coat, I rise cleanly without gloating and answer both Halvorsen and the twenty-five "
        "fellows straight: "
        '"Take everything you just wrote down straight back to your own rehearsal rooms, Nadia, including '
        "King's Theatre. Nobody owns three seconds of honest silence, and you never need a brass lighter "
        "or a locked door to find it when five actors hold the ledger in daylight. Kenneth, thank you for "
        "trusting your uncle's nineteen seventy-two ink to twenty-five grown artists on bare boards. Peter, "
        "I will not insult you with a cheap speech; you walked past a producer's memo to let your fellows "
        'learn real work today. Meet us four blocks down Lothian Road on August fourth."'
    )
    script180 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - EARLY AFTERNOON",
        "",
        "1:45 PM BST / 8:45 AM EDT. Twenty-five adult postgraduate fellows lean forward around raw timber where Nadia Patel just tested Daniel's three-count pause beside Hannah and Callum as Simone, Naomi, Rafael, and Claire watch from St. Mark's screen. Lincoln's Inn counsel stamps a heavy cream certificate and passes it cleanly to Kenneth Hargrave.",
        "",
        "KENNETH",
        f"""One-forty-six PM, witnessed on open Equity UK and US record: Lincoln's Inn Trust counsel certifies Clause Twelve of Martin Hargrave's 1972 Edinburgh Charter fulfilled in full! Same-day CHAPS transfer of sixteen thousand conflict-free pounds leaves our Trust bankers for Royal Court's Barclays escrow desk right now, clearing before three-thirty PM! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "16k_1972_trust_wire_dispatched_heading_to_228k_before_5pm_cutoff", "resources": "212000_verified_plus_16000_chaps_in_transit_to_228000_unlocking_fiona_35000"}, "Lincoln's Inn counsel certified the unedited 25-fellow adult workshop and wired £16,000 CHAPS toward Barclays")}""",
        "",
        "NADIA PATEL",
        "Wait, Mr. Kaczmarek: watching Hannah and Callum rebuild a jammed chair pivot live with New York while you stayed quiet in Row Four taught me more in ninety minutes than two terms of directing seminars. I am carrying that three-count pause straight back to Covent Garden.",
        "",
        "JULIAN",
        "Take everything you just wrote down straight back to your own rehearsal rooms, Nadia, including King's Theatre. Nobody owns three seconds of honest silence, and you never need a brass lighter or a locked door to find it when five actors hold the ledger in daylight. Kenneth, thank you for trusting your uncle's nineteen seventy-two ink to twenty-five grown artists on bare boards. Peter, I will not insult you with a cheap speech; you walked past a producer's memo to let your fellows learn real work today. Meet us four blocks down Lothian Road on August fourth.",
        "",
        "Peter Halvorsen buttons his dark wool coat cleanly beside Row Six, dry amusement warming his cool Chicago gaze.",
        "",
        "HALVORSEN",
        f"""Careful, Julian; Nadia is going to shred my Act Three blocking before dinner because of you. Still, that was the cleanest ninety minutes of real craft I have watched in five years, and Alistair's solicitor just sprinted up the stairs to tell Curzon Street you beat his quorum by five chairs. Clear Barclays by five o'clock, and I will meet you four blocks south on August fourth. {sc("M", "person_or_agent", "npc_halvorsen", 50, {"emotional": "sharp_unsentimental_craft_challenge -> earned_unsentimental_peer_respect", "knowledge_gained": "Witnessed 90 unedited minutes of director-free ensemble repair and watched Lincoln's Inn certify the £16,000 wire"}, "Halvorsen conceded genuine craft respect after witnessing 90 unedited minutes on bare timber")}""",
        "",
        "SIMONE (ON SCREEN)",
        "Two hours and forty-five minutes until Barclays stamps two hundred sixty-three thousand, Julian! Put Graham Whitaker in front of the clearing screen upstairs at four-forty-five!",
        "",
        "HANNAH",
        "Wait until Barclays stamps black ink, everybody. Then Ewan MacAllister builds us a Scottish floor.",
    ])

    beat180 = {
        "turn_metadata": {
            "beat_id": 180,
            "scene_title": "Unedited Timber: Teaching the Rival's Room",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-06-15T12:45:00Z",
            "in_world_day_label": "Tuesday, Jun 15, 2027 | 1:45 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 179 (Tue Jun 15 11:10:00Z -> Tue Jun 15 12:45:00Z; Tuesday 1:45 PM BST / 8:45 AM EDT).",
            "why_cut_here": "Pays off Season 3's thematic core: teaching craft openly even to a rival's adult apprentices beats Svengali secrecy, earns Lincoln's Inn's 1972 Statutory Compliance Certificate (£16,000 CHAPS dispatched!), and locks an unforgettable sporting rivalry with Peter Halvorsen heading into August.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The ensemble wants Lincoln's Inn certification without faking polish; Halvorsen and 25 adult fellows want unvarnished theatrical truth.",
                    "what_if_they_fail": "Any fake choreography voids Martin Hargrave's 1972 Trust mandate before 3:30 PM.",
                    "why_now": "1:45 PM Tuesday June 15, final CHAPS clearing window ahead of 5:00 PM BST.",
                },
                "value_charge_flip": "craft_legitimacy: tested_publicly -> certified_in_daylight_and_16k_wired",
                "active_opposition_and_clock": "3h 15m to June 15 5:00 PM BST; CHAPS £16K wire in transit to unlock Fiona's £35K.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Giving away your deepest ensemble craft openly to a rival's directing fellows looks mad by commercial West End rules. SHOULD: Prove open stagecraft multiplies when shared in daylight and clears £16,000 without one velvet collar.",
            "pressure_and_dilemma": "Even with CHAPS dispatched, Graham Whitaker will not celebrate a single penny until Barclays stamps £228,000 and Dr. Fiona Campbell's £35,000 clears before 5:00 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone anchors New York's morning screen cleanly beside Julian across the ocean.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-ledger workshop audited by both Equity unions with zero secret deals.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "£16,000 CHAPS dispatched toward Barclays (£212K + £16K = £228K).",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "All five leads proved director-free ensemble sovereignty live before 25 adult fellows and Peter Halvorsen.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Charity indemnity holds completely untouched as £16K public trust stipend clears externally.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "3h 15m left on the 30-day sprint; CHAPS wire now racing the 5:00 PM bank clock.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Dr. Fiona Campbell stands ready in Glasgow to fire £35,000 the instant Barclays confirms £228,000 >= £226,000.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth": {
                    "knows": [
                        "Lincoln's Inn Trust counsel signed the 1972 Statutory Compliance Certificate cleanly at 1:46 PM",
                        "£16,000 CHAPS is in transit straight to Royal Court's Barclays escrow desk",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will accept defeat gracefully until October's West End opening",
                    ],
                    "hides": [
                        "Deep quiet emotion honoring his late uncle Martin's bare-boards spirit after fifty-five years",
                    ],
                    "must_not_know": [
                        "That Alistair Finch will still out-gross the Lyceum in raw August King's Theatre box office and press an October South Bank clash",
                    ],
                    "nested_tom": [
                        "Kenneth believes Peter Halvorsen just earned himself a much sharper Act Three by letting Nadia Patel into Sloane Square",
                    ],
                },
            },
            "cause_and_effect": "All five leads dissect a real broken seam live before 25 adult fellows and Peter Halvorsen -> Because of that, Lincoln's Inn certifies Clause Twelve and dispatches £16,000 CHAPS straight to Barclays -> Irreversible consequence: Barclays stands minutes away from clearing £228,000 and firing Dr. Fiona Campbell's simultaneous £35,000 release before June 15 5:00 PM BST.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Quits Alistair Finch's production on the spot in tears.",
                    "original_chosen_reaction": "Jokes wryly that Nadia Patel is about to tear up his Act Three blocking, acknowledges Finch's solicitor just bolted upstairs, and sets a clean August 4 artistic duel four blocks south.",
                    "new_light_reframe": "Preserves Halvorsen as an honorable, dangerous artistic rival all the way to Edinburgh.",
                    "voice_fingerprint_check": "Sharp, unsentimental craftsman wit ('Nadia is going to shred my Act Three blocking before dinner because of you').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, deep stillness recognizing that Beat 1's brass lighter truly belongs to another lifetime now.",
                    "whole_life_pressure": "Three hours until Graham Whitaker calls Barclays' final clearing stamp upstairs.",
                    "sensory_perceptions": {
                        "sight": "Red wax seal on Lincoln's Inn's 1972 certificate glowing under Chelsea work-lights.",
                        "hearing": "Twenty-five postgraduate fellows murmuring excitedly as they pack notebooks.",
                        "touch_and_kinesthetics": "Warmth of Beat 124's open stitched notebook resting against his fingertips.",
                        "smell": "Timber dust and warm afternoon air.",
                        "taste": "Clean mint tea.",
                    },
                    "triggered_memories": ["Beat 128 setting twin ghost lights across two oceans three months ago."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_clarity",
                        "hidden_underlying_emotion": "fierce_quiet_pride_watching_open_craft_outlast_secrecy",
                    },
                    "needs": ["Witness Barclays stamp £228K + £35K = £263K upstairs before 5:00 PM BST"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Gentle, proud certainty watching twenty-five young adults leave energized by his uncle's 1972 trust.",
                    "whole_life_pressure": "Bank confirmation call due from his Lincoln's Inn clerk at 3:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen nodding once courteously to him before stepping into Sloane Square.",
                        "hearing": "Tessa thanking the Glasgow fellows by name.",
                        "touch_and_kinesthetics": "Crisp vellum edge of the signed compliance certificate.",
                        "smell": "Old tweed and Chelsea timber.",
                        "taste": "Dry biscuit.",
                    },
                    "triggered_memories": ["His uncle Martin laughing over tea in 1972 about giving every young actor raw boards and zero velvet."],
                    "emotions": {
                        "surface_emotion": "serene_principled_vindication",
                        "hidden_underlying_emotion": "deep_affection_for_his_late_uncles_legacy",
                    },
                    "needs": ["Verify CHAPS settlement at Barclays before 4:45 PM"],
                    "intentions": "Walk upstairs to Royal Court's boardroom beside Tessa and Graham Whitaker to witness the final stamp.",
                    "internal_monologue": "Sixteen thousand pounds in Martin's own name, earned by twenty-five young artists watching real craft without a single commercial string. Alistair cannot touch a word of it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Restless Scottish anticipation waiting by the timber planer in Leith for Barclays' 4:50 PM green light.",
                    "whole_life_pressure": "Six BECTU union riggers lined up to sign August Royal Lyceum load-in contracts the second funds clear.",
                    "sensory_perceptions": {
                        "sight": "Stacked kiln-dried Sitka spruce beams and machined brass bushings gleaming in his Leith workshop.",
                        "hearing": "Sawdust extractor humming low down by the docks.",
                        "touch_and_kinesthetics": "Smooth planed edge of the center pivot mortise.",
                        "smell": "Fresh resinous Scottish Sitka spruce.",
                        "taste": "Strong mug of builders' tea.",
                    },
                    "triggered_memories": ["Beat 167 promising Daniel his Clydeside mortise would glide smooth in an Edinburgh gale."],
                    "emotions": {
                        "surface_emotion": "gruff_ready_impatience",
                        "hidden_underlying_emotion": "deep_clydeside_pride_building_a_festival_stage_on_union_terms",
                    },
                    "needs": ["Receive Tessa's 4:50 PM Barclays clearing confirmation so his six riggers lock August load-in"],
                    "intentions": "Dial straight into Royal Court's boardroom at 4:45 PM BST.",
                    "internal_monologue": "Sixteen grand from a 1972 trust clearing Barclays, Fiona's thirty-five firing right behind it, and six BECTU lads ready to cut Sitka spruce. Ring me at quarter to five, Tessa.",
                    "offscreen_activity": "Checks final brass bushing tolerances on Daniel's modular spruce deck in Leith while standing by for Royal Court's 4:50 PM clearing call.",
                },
            ],
        },
        "screenplay_beat": {"script": script180},
        "player_handoff": {
            "active_dilemma": "Lincoln's Inn dispatched £16,000 CHAPS toward Barclays; 3 hours and 15 minutes remain until June 15 5:00 PM BST to certify £228,000 + Fiona's £35,000 = £263,000.",
            "prompt": "Advance three hours and five minutes to 4:50 PM BST inside Royal Court's oak boardroom as Barclays refreshes the final June 15 ledger.",
        },
    }

    return [(p177, beat177), (p178, beat178), (p179, beat179), (p180, beat180)]


def build_chunk_14_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 181-184: Two Hundred Sixty-Three Thousand in Black Ink, Sitka Spruce on Grindlay Street, Eve of the Twin-Bill (Adult Intimacy #1), Opening Morning."""

    # =========================================================================
    # BEAT 181: Tue June 15, 2027 - 15:50:00Z (+3h 05m from Beat 180; 4:50 PM BST)
    # Royal Court Oak Boardroom, London (linked live to NYC, Edinburgh, Glasgow, South Bank).
    # TEN MINUTES BEFORE JUNE 15 5:00 PM BST CUTOFF!
    # EXACT POUND-FOR-POUND MATH:
    #   £212,000 verified + £16,000 1972 Trust CHAPS = £228,000 CLEARED (+£2K over £226K!)
    #   -> Automatically fires Dr. Fiona Campbell's £35,000 Caledonian Second Tranche!
    #   -> £228,000 + £35,000 = £263,000 VERIFIED CONFLICT-FREE (+£2K over £261K ceiling!)
    #   -> Locks Harriet Benton's £60K NT co-commission & Moira's Royal Lyceum permanently!
    #   -> RETIRES TRIGGER #1: trg_june_15_dual_stage_solvency_covenant -> expired!
    # Real costs preserved: Whitaker reminds Julian & Daniel their £75K stays
    # locked until Sept 15 (or clean closing release), and St. Mark holds summer!
    # =========================================================================
    p181 = (
        "Three hours and five minutes later at 4:50 PM BST inside Royal Court's sunlit oak boardroom, ten "
        "minutes ahead of our immovable June fifteenth five o'clock cutoff, sitting beside Tessa Byrne, "
        "Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm Aldridge, Kenneth Hargrave, and "
        "Graham Whitaker while St. Mark, Dr. Fiona Campbell in Glasgow, Moira MacLeod in Edinburgh, "
        "Harriet Benton at South Bank, and Ewan MacAllister in Leith watch live on screen, I watch Graham "
        "Whitaker refresh Barclays' settlement ledger to two hundred twenty-eight thousand pounds cleared "
        "AND Dr. Fiona Campbell fire Caledonian Arts Trust's thirty-five-thousand-pound simultaneous "
        "release straight behind it, stamping two hundred sixty-three thousand conflict-free pounds in "
        "black ink against our two-hundred-sixty-one-thousand ceiling! Hearing Whitaker remind Daniel and "
        "me dryly that our seventy-five thousand stays legally locked until September fifteenth or clean "
        "closing discharge, I stand steady across every screen and close our thirty-day solvency covenant "
        "in daylight: "
        '"Ten minutes to five on June fifteenth, Graham and Sir Malcolm: count every single pound in black '
        "ink. Two hundred twelve thousand verified, plus sixteen thousand from Kenneth Hargrave's nineteen "
        "seventy-two public trust cleared at three-twenty-five equals two hundred twenty-eight thousand, "
        "clearing Dr. Fiona Campbell's two-hundred-twenty-six-thousand gate by two thousand pounds. Add "
        "Caledonian's simultaneous thirty-five thousand and Barclays stamps two hundred sixty-three thousand "
        "conflict-free pounds against two hundred sixty-one thousand required! Stamp the June Fifteenth "
        "Dual-Stage Solvency Covenant fulfilled in full and retired permanently on both union books, Greg "
        "and Gareth! Harriet's sixty thousand and Moira's Royal Lyceum stand ironclad; Ewan, mill every "
        "Sitka spruce beam at full union scale; and Graham is right, our seventy-five thousand stays locked "
        'until August proves itself in Scotland. See you all on Grindlay Street!"'
    )
    script181 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON",
        "",
        "4:50 PM BST / 11:50 AM EDT. Bright June light hits Barclays' live screen reading £263,000.00 VERIFIED CLEARED. Julian, Tessa, Daniel, Hannah, Callum, Gareth, Sir Malcolm, Kenneth, and Graham Whitaker face St. Mark, Glasgow, Edinburgh, South Bank, and Leith live.",
        "",
        "WHITAKER",
        f"""Four-fifty PM bank audit: sixteen thousand sterling from the 1972 Hargrave Educational Matinee Trust cleared Barclays at three-twenty-five, lifting conflict-free funds from two hundred twelve thousand to two hundred twenty-eight thousand pounds. Two thousand clear of Dr. Campbell's gate! {sc("W", "group_or_faction", "grp_production_equity", 100, {"alert_level": "june_15_solvency_cleared_263k_verified_against_261k_ceiling", "resources": "263000_verified_conflict_free_clearing_261000_ceiling_with_2000_buffer"}, "Barclays certified £228,000 plus Fiona Campbell's £35,000 totaling £263,000 ten minutes before June 15 5 PM BST")}""",
        "",
        "FIONA (ON SCREEN)",
        f"""And Caledonian Arts Trust executed simultaneous statutory release of thirty-five thousand pounds at four-forty-two PM! Two hundred sixty-three thousand conflict-free pounds cleared ahead of five o'clock, every Scottish BECTU rigger funded! Well fought, Royal Court and Broadway. {sc("M", "person_or_agent", "npc_fiona", 50, {"emotional": "crisp_statutory_partnership -> deeply_satisfied_scottish_respect", "knowledge_gained": "Released Caledonian's £35,000 Second Tranche lifting Barclays to £263,000 ahead of cutoff"}, "Dr. Fiona Campbell fired the simultaneous £35,000 release cleanly")}""",
        "",
        "WHITAKER",
        "Hold the champagne one second, Julian and Daniel: seventy-five thousand pounds of your subordinated recoupment remain strictly locked under our September fifteenth charity deed until Edinburgh closes solvent. Zero premature celebration on my watch.",
        "",
        "JULIAN",
        f"""Ten minutes to five on June fifteenth, Graham and Sir Malcolm: count every single pound in black ink. Two hundred twelve thousand verified, plus sixteen thousand from Kenneth Hargrave's nineteen seventy-two public trust cleared at three-twenty-five equals two hundred twenty-eight thousand, clearing Dr. Fiona Campbell's two-hundred-twenty-six-thousand gate by two thousand pounds. Add Caledonian's simultaneous thirty-five thousand and Barclays stamps two hundred sixty-three thousand conflict-free pounds against two hundred sixty-one thousand required! Stamp the June Fifteenth Dual-Stage Solvency Covenant fulfilled in full and retired permanently on both union books, Greg and Gareth! Harriet's sixty thousand and Moira's Royal Lyceum stand ironclad; Ewan, mill every Sitka spruce beam at full union scale; and Graham is right, our seventy-five thousand stays locked until August proves itself in Scotland. See you all on Grindlay Street! {sc("N", "rule_or_effect", "trg_june_15_dual_stage_solvency_covenant", 100, {"activation_status": "active -> expired"}, "Barclays verified £263,000 conflict-free ahead of June 15 5 PM BST with zero concealed offers, retiring trg_june_15_dual_stage_solvency_covenant permanently", trigger_id="trg_june_15_dual_stage_solvency_covenant")}""",
        "",
        "HARRIET (ON SCREEN)",
        "National Theatre's sixty thousand technical co-commission locks permanently into August load-in! Four blocks north of King's Theatre on honest timber.",
        "",
        "EWAN (ON SCREEN)",
        "Six Scottish BECTU riggers signed five minutes ago, Julian! Come August second, Grindlay Street gets the finest Sitka spruce floor in Britain!",
        "",
        "MOIRA (ON SCREEN)",
        "Royal Lyceum August fourth Opening Night is officially sealed! Pack wool sweaters, New York; Scottish summer never promises dry shoes.",
    ])

    beat181 = {
        "turn_metadata": {
            "beat_id": 181,
            "scene_title": "Two Hundred Sixty-Three Thousand in Black Ink",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-06-15T15:50:00Z",
            "in_world_day_label": "Tuesday, Jun 15, 2027 | 4:50 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 5 minutes",
            "calendar_check": "Advances monotonically +3h 05m from Beat 180 (Tue Jun 15 12:45:00Z -> Tue Jun 15 15:50:00Z; Tuesday 4:50 PM BST / 11:50 AM EDT).",
            "why_cut_here": "Delivers the exact pound-for-pound June 15 solvency climax (£212K + £16K = £228K >= £226K -> unlocks Fiona's £35K = £263K >= £261K), retires trg_june_15_dual_stage_solvency_covenant cleanly, locks Harriet's £60K and Moira's Royal Lyceum, and launches the grounded time-skip into August Edinburgh.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire transatlantic Co-Op wants Barclays' final 4:50 PM clearing stamp unlocking Fiona's £35K and sealing August Edinburgh.",
                    "what_if_they_fail": "One bank clearing snag past 5:00 PM forfeits £35K, NT's £60K, and the Royal Lyceum.",
                    "why_now": "4:50 PM Tuesday June 15, ten minutes before the hard 5:00 PM BST wall.",
                },
                "value_charge_flip": "june_15_solvency: 14k_short_crisis -> 263k_verified_cleared_with_2k_surplus",
                "active_opposition_and_clock": "June 15 5:00 PM BST wall cleared! Remaining real pressure: Sept 15 £75K lock-up, St. Mark summer run, and August 4 four-block duel vs King's Theatre.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clearing £263,000 feels like victory, yet Graham Whitaker rightly notes their own £75,000 remains locked until Edinburgh actually closes solvent. SHOULD: Retire the June 15 sprint cleanly and carry that unsentimental rigor north to Scotland.",
            "pressure_and_dilemma": "Funding is won without a single billionaire string, leaving zero excuses left when August 4 puts bare Sitka spruce four blocks from Peter Halvorsen.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone celebrates cleanly across the Atlantic ahead of July rehearsals and August Edinburgh.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-ledger Co-Op model cleared £263,000 with zero billionaire buyouts.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "June 15 £261K gate cleared at £263K; crucible now advances squarely to August 4-29 Royal Lyceum performance.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "All five leads lock into July-August Edinburgh twin-bill rotation including Naomi's Aug 25 bridge.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Whitaker explicitly enforces that Julian's £35K and Daniel's £40K stay locked until Edinburgh closes solvent.",
                },
                {
                    "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"],
                    "interaction_or_collision": "FULFILLED IN FULL & EXPIRED EXPLICITLY: £263,000 verified conflict-free before June 15 5:00 PM BST with zero concealed outside offers.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Fiona's £35,000 fired simultaneously upon £228K clearance; Four-Block Non-Sabotage & Scottish build remain active through August Opening Night.",
                },
            ],
            "who_knows_what": {
                "npc_whitaker": {
                    "knows": [
                        "Barclays verified £228,000 + £35,000 = £263,000 conflict-free ahead of June 15 5:00 PM BST",
                        "Julian's £35K and Daniel's £40K remain subordinated until Edinburgh closes solvent",
                    ],
                    "falsely_believes": [
                        "Keeping £75,000 locked through September 15 will still be necessary even if August Edinburgh sells strong",
                    ],
                    "hides": [
                        "Rare, genuine admiration for an arts company that never once asked him to smudge a single charity statute",
                    ],
                    "must_not_know": [
                        "That Edinburgh's 98.7% four-week sellout will generate £72,000 net surplus allowing him to execute Exception #2 early on August 29",
                    ],
                    "nested_tom": [
                        "Whitaker believes Sir Malcolm now views this Co-Op as Royal Court's cleanest fiscal precedent in twenty years",
                    ],
                },
            },
            "cause_and_effect": "Kenneth Hargrave's £16K CHAPS clears Barclays at 3:25 PM lifting escrow to £228K -> Because of that, Dr. Fiona Campbell's £35K fires simultaneously to £263K, retiring trg_june_15_dual_stage_solvency_covenant and locking Harriet's £60K + Royal Lyceum -> Irreversible consequence: Ewan MacAllister's Scottish crew builds the Sitka spruce deck and both companies converge physically in Edinburgh for August.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Pops champagne and tears up the September recoupment deed immediately.",
                    "original_chosen_reaction": "Certifies £228,000 with surgical precision and immediately reminds Julian and Daniel their £75,000 stays locked until Scotland closes in black ink.",
                    "new_light_reframe": "Grounds the massive victory in strict fiscal realism so Season 3 never loses weight.",
                    "voice_fingerprint_check": "Dry Threadneedle Street rigor ('Zero premature celebration on my watch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Vast, quiet exhale settling down his spine as £263,000 stamps cleared without a single compromised signature.",
                    "whole_life_pressure": "Seven intensive weeks ahead coordinating St. Mark's summer handover and Edinburgh's August load-in.",
                    "sensory_perceptions": {
                        "sight": "£263,000.00 VERIFIED CLEARED glowing clean across Barclays' boardroom monitor.",
                        "hearing": "Ewan MacAllister's thick Glasgow grin echoing over the speaker.",
                        "touch_and_kinesthetics": "Warm late-afternoon sun across the dark Chelsea oak.",
                        "smell": "Polished wood and warm tea.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 114 watching Royal Court clear £380K two minutes before 4:45 PM in January."],
                    "emotions": {
                        "surface_emotion": "grounded_luminous_command",
                        "hidden_underlying_emotion": "deep_unvarnished_relief_ready_to_build_in_scotland",
                    },
                    "needs": ["Carry both companies cleanly into Edinburgh load-in on August 2"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Unstoppable rush of fierce Chelsea pride after ninety days of Mayfair ambushes.",
                    "whole_life_pressure": "Drafting August rail freight, Edinburgh housing leases, and Royal Lyceum technical schedules starting tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm nodding silently beside Graham Whitaker's clean ledger.",
                        "hearing": "Moira MacLeod confirming August fourth Opening Night.",
                        "touch_and_kinesthetics": "Fingers resting lightly on Kenneth Hargrave's stamped Trust receipt.",
                        "smell": "Summer air through cracked Chelsea sash windows.",
                        "taste": "Dry lemon water.",
                    },
                    "triggered_memories": ["Beat 114 cutting £13,000 of velvet scenery to raw timber boards to save Royal Court."],
                    "emotions": {
                        "surface_emotion": "radiant_disciplined_triumph",
                        "hidden_underlying_emotion": "quiet_gratitude_that_independent_theater_still_has_teeth",
                    },
                    "needs": ["Get Ewan's Sitka spruce deck built and all five actors standing on one physical Scottish floor by August 2"],
                    "intentions": "Send Ewan his signed purchase order the minute the boardroom adjourns.",
                    "internal_monologue": "Two hundred sixty-three thousand conflict-free pounds, zero billionaire equity, and Alistair Finch gets to stare four blocks north at raw Scottish spruce on August fourth.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, electric thrill watching Barclays stamp £263,000 across the Atlantic screen.",
                    "whole_life_pressure": "Six more weeks of St. Mark four-and-four co-lead parity with Naomi before flying together to Edinburgh late July.",
                    "sensory_perceptions": {
                        "sight": "Naomi, Rafael, and Claire high-fiving cleanly beside Beat 1's worn white spike tape.",
                        "hearing": "Martha Rosen laughing for the first time in a month.",
                        "touch_and_kinesthetics": "Grove Street spare key tucked warm inside her coat.",
                        "smell": "Manhattan noon air through the mezzanine windows.",
                        "taste": "Iced coffee.",
                    },
                    "triggered_memories": ["Beat 127 closing the laptop in Montreal snow to commit to Scotland."],
                    "emotions": {
                        "surface_emotion": "incandescent_shared_joy",
                        "hidden_underlying_emotion": "keen_longing_to_stand_on_one_real_scottish_stage_with_all_five_leads",
                    },
                    "needs": ["Hold St. Mark cleanly above 90% through July while preparing for August 4 Opening Night"],
                    "intentions": "Book a small Old Town stone flat off Victoria Street for Julian and herself in August.",
                    "internal_monologue": "Two hundred sixty-three thousand pounds, zero cages, and no more screens between London and New York. August fourth on Sitka spruce is real.",
                    "offscreen_activity": "Coordinates St. Mark's summer handover schedule with Naomi, Rafael, and Claire while reserving a quiet Edinburgh Old Town flat for August.",
                },
            ],
        },
        "screenplay_beat": {"script": script181},
        "player_handoff": {
            "active_dilemma": "June 15 solvency is cleared at £263,000 and trg_june_15_dual_stage_solvency_covenant is retired cleanly; seven weeks lie ahead before physical load-in on Edinburgh's Royal Lyceum.",
            "prompt": "Time-skip seven weeks to Monday afternoon, August 2, 2027 inside Edinburgh's Royal Lyceum Theatre as Ewan MacAllister drops the Sitka spruce deck in place and all five leads stand together on one physical Scottish stage for the first time.",
        },
    }

    # =========================================================================
    # BEAT 182: Mon Aug 2, 2027 - 13:30:00Z (+47d 21h 40m from Beat 181; 2:30 PM BST)
    # Royal Lyceum Theatre Mainstage, Grindlay Street, Edinburgh.
    # Grounded 7-week time-skip into August 2027 Edinburgh!
    # Ewan MacAllister & his 6 Scottish BECTU riggers lock the kiln-dried Sitka
    # spruce modular deck cleanly with brass bushings; Edinburgh City Council's
    # rigging inspector signs off the compliance bond with zero defects!
    # All five leads (Simone, Naomi, Rafael, Hannah, Callum) stand on one real
    # stage together for the first time! Genuine artistic friction: Hannah and
    # Naomi clash sharply over the 650-seat Victorian horseshoe's live acoustic
    # echo! Julian keeps his boots firmly in Row Four, letting Opening Week
    # Deputy Simone chair the live acoustic fix with Claire and Ewan!
    # =========================================================================
    p182 = (
        "Seven weeks later on Monday afternoon, August 2, at 2:30 PM BST inside Edinburgh's six-hundred-fifty-"
        "seat Royal Lyceum Theatre on Grindlay Street, four blocks north of Alistair Finch's King's Theatre, "
        "Ewan MacAllister and his six Scottish BECTU union riggers drop the final kiln-dried Sitka spruce "
        "panel cleanly onto machined brass bushings as Edinburgh's City Council inspector stamps our "
        "municipal rigging compliance bond passed with zero defects. For the first time across nine months "
        "and two oceans, Simone, Naomi Delgado, Rafael, Hannah Doyle, Callum Reid, Claire, Daniel, Tessa, "
        "and Martha stand on one real physical wooden floor together, yet friction ignites inside ten minutes "
        "when the Victorian horseshoe's lively echo makes Hannah snap that Naomi's crisp Chicago cadence is "
        "clipping her exit breath and Naomi fires back that Chelsea's slow whisper vanishes before the upper "
        "circle. Keeping my boots firmly off the Sitka spruce in Row Four beside Beat One-Twenty-Four's closed "
        "notebook, I refuse to play schoolmaster and hand the live acoustic clash straight to Festival "
        "Opening Week Deputy Simone: "
        '"Nobody looks at Row Four for a referee; my stitched notebook stays shut on my knee. Welcome to one '
        "real room at last, all five of you, and thank God for Ewan MacAllister's brass bushings because "
        "that Sitka spruce did not stick half a millimeter. Both of you just heard the real ghost inside "
        "this Victorian horseshoe: six hundred fifty seats carry twice Royal Court's acoustic tail. Festival "
        "Opening Week belongs to Deputy Simone Baptiste; Ewan has wool felt pads under the deck risers and "
        'Claire owns the house rail. Solve the echo together before six o\'clock tech."'
    )
    script182 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - AFTERNOON",
        "",
        "2:30 PM BST. Warm amber work-lights illuminate red-and-gold Victorian tiers and Ewan MacAllister's gleaming Sitka spruce modular deck. Six Scottish BECTU riggers clear the wings as Edinburgh's city inspector hands Tessa a stamped compliance pass. All five leads stand physically together on one floor for the first time.",
        "",
        "EWAN",
        f"""City Council rigging compliance stamped clean, zero defects, and every brass bushing glides smooth as butter! Now step back, New York and London, and listen to real Scottish spruce sing! {sc("W", "loc_rehearsal_stage", "loc_royal_lyceum_stage", 75, {"physical_condition": "clydebank_sitka_spruce_modular_deck_installed_and_city_council_certified", "atmosphere": "electric_five_lead_physical_convergence_in_edinburgh"}, "Ewan MacAllister's BECTU crew installed the Sitka spruce deck and cleared City Council rigging inspection cleanly")}""",
        "",
        "Minutes into the first live twin-bill crossover, Callum angles his sideways chair as Naomi crosses onto the porch sill. Sharp acoustic echo rings back off the upper circle. Hannah halts cold.",
        "",
        "HANNAH",
        f"""Stop, Claire! Naomi, your Chicago attack is slicing straight across the tail of my final Winter Quarters vowel! In this horseshoe every crisp consonant bounces twice off the gallery rail! {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "taut_strategic_readiness -> bristling_acoustic_perfectionism"}, "Hannah snapped sharply at Naomi over the Lyceum's Victorian horseshoe echo")}""",
        "",
        "NAOMI",
        f"""Oh, forgive me for projecting past Row Six, Hannah! If you drop Chelsea's whisper down to bedroom volume in a six-hundred-fifty-seat Victorian house, the upper circle buys ear trumpets! {sc("M", "person_or_agent", "npc_naomi", 50, {"emotional": "razor_focused_deputy_command -> sharp_territorial_heat"}, "Naomi fired back sharply defending upper-circle projection on live spruce")}""",
        "",
        "Both actresses glance sharply toward Row Four. Julian keeps his stitched notebook closed flat across his knee.",
        "",
        "JULIAN",
        "Nobody looks at Row Four for a referee; my stitched notebook stays shut on my knee. Welcome to one real room at last, all five of you, and thank God for Ewan MacAllister's brass bushings because that Sitka spruce did not stick half a millimeter. Both of you just heard the real ghost inside this Victorian horseshoe: six hundred fifty seats carry twice Royal Court's acoustic tail. Festival Opening Week belongs to Deputy Simone Baptiste; Ewan has wool felt pads under the deck risers and Claire owns the house rail. Solve the echo together before six o'clock tech.",
        "",
        "Simone steps cleanly onto the center brass seam between Hannah and Naomi, calm, dry, and utterly unbothered.",
        "",
        "SIMONE",
        "Both of you are half-right, which is why we are running two tests right now instead of arguing. Ewan, slip two inches of wool felt beneath the downstage spruce joist to kill the metallic slap; Hannah, add ten percent chest support on your exit vowel; Naomi, hold one extra half-beat before stepping onto white spike tape. Claire, walk up to the upper gallery and tell us what lands.",
        "",
        "CLAIRE",
        "Heading to the top rail right now, Deputy Baptiste. And Rafael, stop grinning; your knees are next on the eighty-two-second turn.",
        "",
        "DANIEL",
        "Two days until Opening Night, Alistair Finch's sleeper train rolls out of Euston tomorrow evening, and my five leads are already fighting over real wood acoustics. God, it feels good to be off Zoom.",
    ])

    beat182 = {
        "turn_metadata": {
            "beat_id": 182,
            "scene_title": "Sitka Spruce on Grindlay Street",
            "location_id": "loc_royal_lyceum_stage",
            "in_world_timestamp": "2027-08-02T13:30:00Z",
            "in_world_day_label": "Monday, Aug 2, 2027 | 2:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "47 days 21 hours 40 minutes",
            "calendar_check": "Advances monotonically +47d 21h 40m from Beat 181 (Tue Jun 15 15:50:00Z -> Mon Aug 2 13:30:00Z; Monday 2:30 PM BST Edinburgh).",
            "why_cut_here": "Executes the grounded 7-week time-skip straight into Edinburgh's Royal Lyceum load-in, certifies Ewan MacAllister's Sitka spruce deck & City Council rigging bond, brings all five leads onto one physical stage for the first time, and delivers real artistic friction between Hannah and Naomi solved cleanly under Deputy Simone.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah and Naomi clash over Victorian horseshoe acoustics; Deputy Simone must fuse two distinct stage traditions cleanly before August 4 Opening Night.",
                    "what_if_they_fail": "Clashing vocal registers turn the twin-bill crossover jagged in front of Robert Gallagher and Edinburgh's press on Wednesday.",
                    "why_now": "48 hours to August 4 Opening Night; Alistair Finch's Euston Sleeper Train rolls north tomorrow.",
                },
                "value_charge_flip": "physical_convergence: triumphant_arrival -> sharp_acoustic_friction_turned_shared_craft",
                "active_opposition_and_clock": "48 hours to Wednesday Aug 4 Opening Night opposite Peter Halvorsen four blocks south.",
                "someone_behaves_badly": "Hannah Doyle and Naomi Delgado snap sharply at each other's acting registers within ten minutes of sharing real timber.",
            },
            "core_problem": "IS: Video monitors masked how fiercely Chelsea's quiet stillness and Chicago's crisp attack collide inside a live 650-seat Victorian horseshoe. SHOULD: Honor Deputy Simone's gavel and Ewan's craft to fuse both voices cleanly before Wednesday night.",
            "pressure_and_dilemma": "Julian feels the old director itch to adjust both actors himself 48 hours before opening, yet staying quiet in Row Four is what makes the ensemble own this Scottish room.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian respects Simone's Opening Week Deputy leadership onstage cleanly without stepping over her.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark held steady through July while both houses converged on Edinburgh under open union ledgers.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "All five leads physically share Ewan's rotating Sitka spruce deck 48 hours before August 4 Opening Night.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Opening Week Deputy Simone solves the Hannah-Naomi acoustic clash hands-off while Julian holds Row Four.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "£75,000 remains cleanly locked pending August box-office performance.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Ewan's Sitka spruce deck & six BECTU riggers passed City Council inspection with zero defects; Four-Block Non-Sabotage stays active through Opening Night.",
                },
            ],
            "who_knows_what": {
                "npc_ewan": {
                    "knows": [
                        "His kiln-dried Sitka spruce deck and six BECTU riggers passed Edinburgh City Council's rigging inspection with zero defects",
                        "Wool felt beneath the downstage joist will warm the Victorian horseshoe echo immediately",
                    ],
                    "falsely_believes": [
                        "All five leads will breeze smoothly through Tuesday's final dress with zero health surprises",
                    ],
                    "hides": [
                        "Quiet fatherly pride hearing both London and New York actors argue passionately over the sound of his timber",
                    ],
                    "must_not_know": [
                        "That Callum Reid will wake up Wednesday Opening Morning with a rough summer fever and vocal rasp",
                    ],
                    "nested_tom": [
                        "Ewan believes Simone Baptiste runs a technical floor with twice the crisp calm of most London directors",
                    ],
                },
            },
            "cause_and_effect": "June 15's £263K clearance funds Ewan MacAllister's Scottish build -> Because of that, all five leads finally share real Sitka spruce on Grindlay Street and hit immediate live acoustic friction between Chelsea and Chicago -> Irreversible consequence: Deputy Simone and Ewan damp the spruce risers and tune both registers cleanly ahead of Tuesday final dress and Wednesday Opening Night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Hugs Naomi tearfully upon finally meeting in person.",
                    "original_chosen_reaction": "Calls stop ten minutes in over consonant echo off the upper circle, sparking a real craft clash that makes both plays sharper.",
                    "new_light_reframe": "Grounds the five-lead reunion in working-actor pride rather than sentimental montage.",
                    "voice_fingerprint_check": "Sharp technical London cadence ('every crisp consonant bounces twice off the gallery rail').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, keen joy watching real craft friction spark live on Scottish wood instead of glowing video glass.",
                    "whole_life_pressure": "Forty-eight hours to Edinburgh Opening Night four blocks north of Peter Halvorsen.",
                    "sensory_perceptions": {
                        "sight": "Red-and-gold Victorian balconies curving around Ewan's pale Sitka spruce deck.",
                        "hearing": "The crisp resonance of Hannah's and Naomi's voices testing the gallery rail.",
                        "touch_and_kinesthetics": "Worn crimson velvet armrest in Row Four.",
                        "smell": "Fresh resinous Sitka spruce and Edinburgh summer rain outside Grindlay Street.",
                        "taste": "Plain Scottish spring water.",
                    },
                    "triggered_memories": ["Beat 66 watching Naomi Delgado jolt Rafael awake on St. Mark's white spike tape."],
                    "emotions": {
                        "surface_emotion": "warm_disciplined_restraint",
                        "hidden_underlying_emotion": "exhilarated_pride_watching_simone_lead_the_real_room",
                    },
                    "needs": ["Hold Row Four cleanly through Tuesday final dress and let the five leads lock their Scottish rhythm"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, steady authority stepping between two formidable peers without playing favorite.",
                    "whole_life_pressure": "Full technical run until 10 PM tonight, then final dress tomorrow before Opening Night.",
                    "sensory_perceptions": {
                        "sight": "Machined brass bushings flush inside pale Sitka spruce beneath Beat 1's fresh white spike tape.",
                        "hearing": "Ewan chuckling low as he grabs thick wool felt strips from his crate.",
                        "touch_and_kinesthetics": "Solid resonance of Scottish timber beneath her rehearsal boots.",
                        "smell": "Fresh cut spruce and stage lamp warmth.",
                        "taste": "Warm honey-lemon water.",
                    },
                    "triggered_memories": ["Beat 162 engineering Naomi's August 25 Chicago bridge on Forty-Fourth Street."],
                    "emotions": {
                        "surface_emotion": "luminous_commanding_ease",
                        "hidden_underlying_emotion": "thrilled_anticipation_for_wednesday_night_in_edinburgh",
                    },
                    "needs": ["Lock the acoustic seam cleanly before dinner so Hannah and Naomi feel equal ownership of the horseshoe"],
                    "intentions": "Run the damped transition twice with Claire listening from the top circle rail.",
                    "internal_monologue": "Two brilliant actresses colliding on real wood instead of screens. Ten minutes of wool felt and half a beat of breath, and this horseshoe is going to sing.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Focused technical intensity four blocks south at the 1,300-seat King's Theatre.",
                    "whole_life_pressure": "Alistair Finch's Euston Critics Sleeper Train arrives tomorrow evening bringing forty London journalists.",
                    "sensory_perceptions": {
                        "sight": "Deep crimson velvet drapes framing his Martin Hargrave set while Nadia Patel sharpens Act Three's silent exit.",
                        "hearing": "Flymen locking heavy counterweight bars above Leven Street.",
                        "touch_and_kinesthetics": "Beat 45 silver pen clipped cleanly inside his jacket pocket.",
                        "smell": "Fresh paint, velvet dust, and strong espresso.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Beat 180 watching Nadia Patel test Daniel's three-count pause on Royal Court's raw timber."],
                    "emotions": {
                        "surface_emotion": "razor_focused_command",
                        "hidden_underlying_emotion": "quiet_amusement_that_julians_june_workshop_made_his_own_act_three_sharper",
                    },
                    "needs": ["Trim Finch's excessive lighting polish during tomorrow's dress so his actors can breathe on Wednesday night"],
                    "intentions": "Run King's Theatre final dress Tuesday night and meet Julian honestly in the Thursday morning reviews.",
                    "internal_monologue": "Nadia rebuilt Act Three's pause off what she saw in Sloane Square, and Alistair hates how stark it looks beside his velvet drapes. Good. Four blocks north, Julian is sharpening spruce.",
                    "offscreen_activity": "Runs technical dress four blocks south at King's Theatre, backing Nadia Patel's stark Act Three pause against Alistair Finch's glossy lighting notes.",
                },
            ],
        },
        "screenplay_beat": {"script": script182},
        "player_handoff": {
            "active_dilemma": "Ewan's Sitka spruce deck is certified and Deputy Simone solved the Victorian horseshoe echo cleanly; tomorrow night is the eve of August 4 Opening Night.",
            "prompt": "Advance thirty-two hours past a crisp Tuesday final dress to Tuesday night, August 3, at 10:45 PM BST inside Julian and Simone's quiet Old Town stone flat off Victoria Street for Consensual Adult Intimacy Sequence #1.",
        },
    }

    # =========================================================================
    # BEAT 183: Tue Aug 3, 2027 - 21:45:00Z (+1d 8h 15m from Beat 182; 10:45 PM BST)
    # Julian & Simone's Old Town Stone Flat, Victoria Street, Edinburgh.
    # CONSENSUAL ADULT INTIMACY SEQUENCE #1 (50% Soft-Erotic Literary Prose / 50% Fade-to-Black)
    #   - Honors trg_offstage_parity_vow on the eve of Edinburgh Opening Night!
    #   - Outside: black cars rolling Finch's Euston Sleeper Train guests toward
    #     the Balmoral. Inside: phone powered dark beside Beat 64's spare brass
    #     key on the pine sill; unguarded emotional truth, warm kissing, palms
    #     gliding along silk/waist, breath on jawline/neck/collarbone, fade to black!
    #   - ZERO banned clichés, ZERO "bare [body part]", >=80% dialogue ratio!
    # =========================================================================
    p183 = (
        "Thirty-two hours later on Tuesday night, August 3, at 10:45 PM BST, after Tuesday's final dress "
        "locked our eighty-two-second Amber Nine crossfade clean across Ewan's felt-damped Sitka spruce, "
        "I close the heavy wooden door of our quiet Old Town stone flat off Victoria Street while distant "
        "rain mists slate roofs four blocks north of King's Theatre. Switching my phone completely dark "
        "inside my wool coat and laying Simone's Beat Sixty-Four spare brass key neatly beside one warm "
        "bedside lamp on the narrow pine sill, I cross toward the stone window alcove where Simone stands "
        "in a soft sage silk slip dress with her dark hair pinned loosely off her neck. Leaving Alistair "
        "Finch's Euston sleeper train and tomorrow's six hundred fifty seats completely outside the latch "
        "under our Offstage Parity Rule, I meet her steady dark eyes without a scrap of armor left: "
        '"Phone powered off, your spare brass key on the pine sill, and zero Edinburgh schedules crossing '
        "this room until eight-thirty tomorrow morning. Take one unvarnished truth before I kiss you, Simone: "
        "nine months of ledgers, boardrooms, and union logs got us onto that spruce floor, and yet standing "
        "four blocks from Peter Halvorsen the night before opening still makes me feel stripped clean down "
        "to nerve. Not scared of losing, just amazed we built something real enough to care this deeply "
        'about. Step out of that rainlight and let me hold you slow tonight."'
    )
    script183 = "\n".join([
        "INT. EDINBURGH OLD TOWN FLAT - VICTORIA STREET - NIGHT",
        "",
        "10:45 PM BST. Scottish rain mists dark slate roofs outside tall stone casements. One warm lamp glows beside Beat 64's brass key on the pine sill. Julian powers his phone dark inside his coat as Simone turns from the window in a soft sage silk slip dress.",
        "",
        "JULIAN",
        f"""Phone powered off, your spare brass key on the pine sill, and zero Edinburgh schedules crossing this room until eight-thirty tomorrow morning. Take one unvarnished truth before I kiss you, Simone: nine months of ledgers, boardrooms, and union logs got us onto that spruce floor, and yet standing four blocks from Peter Halvorsen the night before opening still makes me feel stripped clean down to nerve. Not scared of losing, just amazed we built something real enough to care this deeply about. Step out of that rainlight and let me hold you slow tonight. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "edinburgh_old_town_flat", "emotional": "radiant_unarmored_belonging -> deeply_unguarded_eve_of_opening_trust"}, "Julian honored Offstage Parity completely in Edinburgh on the eve of Opening Night")}""",
        "",
        "Simone smiles warmly, crossing the creaking pine boards straight into his arms as her fingers slide gently along the nape of his neck.",
        "",
        "SIMONE",
        f"""Alistair Finch can pour champagne at the Balmoral all night long, Julian; nobody down Princes Street gets to walk home to this quiet. Nine months ago on white spike tape you thought armor kept a play alive. Look at you tonight: completely unadorned, steady to the bone, and still looking at me like every morning matters. Leave King's Theatre and six hundred fifty seats outside on the cobblestones. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "edinburgh_old_town_flat", "emotional": "luminous_commanding_ease -> deeply_unguarded_sensual_closeness", "social_relational": "shared_eve_of_edinburgh_opening_night_in_total_adult_parity"}, "Simone met Julian in unhurried consensual adult parity on Opening Eve in Edinburgh")}""",
        "",
        "She tilts her face slowly to his, lips parting warm beneath his deep, unhurried kiss as his palms glide down smooth sage silk along her waist and back.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your hands warm against me and your breath quiet on my skin while the rain falls outside.",
        "",
        "His lips trace gently from the corner of her mouth along her heated jawline to the soft hollow beneath her ear and down across her smooth collarbone. Her fingertips unfasten the top buttons of his dark cotton shirt, gliding warm across his chest as unhurried breath mingles close in the amber quiet.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm along my throat and forget every review in Britain until sunrise wakes up. Come to bed with me.",
        "",
        "Warm fingers ease the slender sage strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the bedside lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat183 = {
        "turn_metadata": {
            "beat_id": 183,
            "scene_title": "Eve of the Twin-Bill: Old Town Rain",
            "location_id": "edinburgh_old_town_flat",
            "in_world_timestamp": "2027-08-03T21:45:00Z",
            "in_world_day_label": "Tuesday, Aug 3, 2027 | 10:45 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 8 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d 8h 15m from Beat 182 (Mon Aug 2 13:30:00Z -> Tue Aug 3 21:45:00Z; Tuesday 10:45 PM BST Edinburgh).",
            "why_cut_here": "Delivers Chunk 14's first earned consensual adult intimacy sequence (50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black) under trg_offstage_parity_vow on Opening Eve in Edinburgh before cutting sharply to Wednesday morning's twin press-and-fever reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unarmored, unhurried night together before August 4 Opening Night tests everything they built.",
                    "what_if_they_fail": "Bringing Finch's sleeper train or review anxiety across their threshold breaks Offstage Parity right when they need grounding most.",
                    "why_now": "10:45 PM Tuesday August 3, less than 21 hours before Edinburgh Opening Night curtain.",
                },
                "value_charge_flip": "pre_opening_nerve: taut_vulnerability -> deeply_grounded_intimate_parity",
                "active_opposition_and_clock": "Less than 21 hours to August 4 Opening Night; Alistair Finch's Euston Sleeper Train Gala guests already arriving down Princes Street.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow night's four-block Edinburgh premiere holds nine months of financial and artistic weight. SHOULD: Honor Offstage Parity cleanly and let unmasked human closeness quiet the night.",
            "pressure_and_dilemma": "Switch every clock off completely tonight knowing dawn will bring Finch's front-page press wave and real live-theater fragility.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires cleanly in its fullest mature form: phone powered dark beside Beat 64's key, unguarded vulnerability spoken plainly, zero director armor.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Suppressed cleanly off company property overnight until morning call.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Opening Night curtain rises in less than 21 hours on Grindlay Street.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Tuesday final dress closed 82 seconds clean under Opening Week Deputy Simone.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Locked cleanly upstairs at Royal Court pending August box-office performance.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Ewan's felt-damped Sitka spruce deck stands ready; Four-Block Non-Sabotage holds unbroken.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Tuesday final dress locked Ewan's felt-damped Sitka spruce transition cleanly at 82 seconds",
                        "Julian powered his phone completely dark beside Beat 64's spare brass key",
                    ],
                    "falsely_believes": [
                        "All five leads will walk into Wednesday morning's vocal warm-up in peak physical health",
                    ],
                    "hides": [
                        "Quiet awe realizing how completely she trusts Julian without needing to guard a single corner of her heart",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's Euston Sleeper Train Gala just swept every Wednesday morning glossy front page while Callum Reid is waking up with a rough Scottish summer fever",
                    ],
                    "nested_tom": [
                        "Simone believes Julian's admission of raw pre-opening nerve is the truest proof his old Svengali armor is gone for good",
                    ],
                },
            },
            "cause_and_effect": "Tuesday final dress locks Sitka spruce cleanly -> Because of that, Julian and Simone honor Offstage Parity completely inside their Old Town flat on Opening Eve -> Irreversible consequence: grounded unarmored closeness fortifies both of them right before Wednesday dawn's press-and-fever ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Reassures him nervously about tomorrow's critics.",
                    "original_chosen_reaction": "Contrasts Finch's noisy Balmoral champagne with their quiet rain-lit stone flat and draws him cleanly out of performance into slow, unhurried physical closeness.",
                    "new_light_reframe": "Anchors the season's emotional heart directly inside adult parity rather than professional validation.",
                    "voice_fingerprint_check": "Luminous, grounded, unadorned Simone Baptiste cadence ('nobody down Princes Street gets to walk home to this quiet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total easing of nine months of defensive armor inside Simone's unhurried warmth.",
                    "whole_life_pressure": "Phone powered off until 8:30 AM BST Opening Morning.",
                    "sensory_perceptions": {
                        "sight": "Warm amber lamp light catching smooth sage silk and Beat 64's dull brass key on pine.",
                        "hearing": "Soft Scottish rain against stone casements and quiet shared breath.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms sliding along his neck and smooth silk beneath his hands.",
                        "smell": "Rain-damp stone, cedar, and warm skin.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Beat 64 receiving her ordinary Grove Street spare key beneath St. Mark's ghost light."],
                    "emotions": {
                        "surface_emotion": "deeply_unguarded_eve_of_opening_trust",
                        "hidden_underlying_emotion": "radiant_quiet_belonging_with_zero_distance_left",
                    },
                    "needs": ["Hold Simone close through the quiet night before Opening Day begins"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Unhurried sensual ease born of complete emotional trust and zero scorekeeping.",
                    "whole_life_pressure": "Opening Night vocal rest and warm-up call at 5:30 PM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady eyes completely free of rehearsal armor in the low bedside glow.",
                        "hearing": "Steady hush of Old Town rain outside.",
                        "touch_and_kinesthetics": "Warm lips moving gently along her jawline and smooth collarbone, steady palms at her waist.",
                        "smell": "Warm cotton, rain mist, and soap.",
                        "taste": "Warm skin and quiet breath.",
                    },
                    "triggered_memories": ["Beat 173 locking the Grove Street deadbolt before Julian caught Heathrow east."],
                    "emotions": {
                        "surface_emotion": "deeply_unguarded_sensual_closeness",
                        "hidden_underlying_emotion": "serene_unshakeable_love_for_the_man_beside_her",
                    },
                    "needs": ["Keep every clock outside the door until morning sunlight hits Victoria Street"],
                    "intentions": "Guide Julian unhurriedly into the dark bedroom and click the amber lamp off.",
                    "internal_monologue": "Four blocks from King's Theatre, rain on old slate, and not one performance left between us. Tomorrow belongs to the spruce deck; tonight belongs to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn Scottish irritation feeling a dry summer chill tightening across his chest at 11 PM.",
                    "whole_life_pressure": "Opening Night of Winter Quarters at the Royal Lyceum in twenty hours with Robert Gallagher in Row Four.",
                    "sensory_perceptions": {
                        "sight": "Steaming kettle and lemon slices on his rented Leith kitchen counter.",
                        "hearing": "Rain drumming hard against tenement glass.",
                        "touch_and_kinesthetics": "Warm flush across his forehead and scratchy throat.",
                        "smell": "Sharp ginger, honey, and steam.",
                        "taste": "Hot lemon and salt gargle.",
                    },
                    "triggered_memories": ["Beat 56 hearing Simone turn a winter rasp into an unforgettable Critics' Preview triumph on Broadway."],
                    "emotions": {
                        "surface_emotion": "stoic_gritty_annoyance",
                        "hidden_underlying_emotion": "fierce_refusal_to_miss_opening_night_in_his_home_country",
                    },
                    "needs": ["Pass Equity UK's morning vocal check cleanly and protect his voice until 7:30 PM curtain"],
                    "intentions": "Alert Claire and Gareth honestly at 8:00 AM so zero secrets enter the callboard.",
                    "internal_monologue": "Opening Night in Edinburgh and I catch a summer chill off the Forth. Still, Gareth clears me at eight, I stay mute till seven-thirty, and Hannah gets every raw ounce I have.",
                    "offscreen_activity": "Steams his voice through the night in Leith and prepares to notify Claire and Gareth transparently at 8:00 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": script183},
        "player_handoff": {
            "active_dilemma": "Opening Eve fades to black in quiet Old Town parity; morning light brings Alistair Finch's front-page sleeper-train blitz and Callum Reid's Opening Day vocal scare.",
            "prompt": "Cut nine hours and forty-five minutes past the fade-to-black into Wednesday morning, August 4, at 8:30 AM BST inside the rain-lit Old Town kitchen.",
        },
    }

    # =========================================================================
    # BEAT 184: Wed Aug 4, 2027 - 07:30:00Z (+9h 45m from Beat 183; 8:30 AM BST)
    # Julian & Simone's Old Town Flat Kitchen, Edinburgh (FADE IN).
    # CRISP MORNING RECKONING AFTER FADE-TO-BLACK!
    # Opening Morning reality hits hard:
    # 1. Owen Pritchard & Nadia Osei send the morning press sweep: Alistair Finch's
    #    Euston Sleeper Train Gala swept EVERY glossy front page with champagne
    #    photos while Royal Lyceum's bare-boards twin-bill sits buried on page 4!
    # 2. Claire calls on speaker: Callum Reid woke up with a mild Scottish summer
    #    fever and ragged rasp — medically cleared by Equity UK/Gareth to perform
    #    tonight, zero replacement needed, yet his voice is raw right as Robert
    #    Gallagher, Fiona Campbell, Kenneth Hargrave, Harriet Benton, and Sir
    #    Malcolm sit dead center in Row Four tonight!
    # =========================================================================
    p184 = (
        "Cutting nine hours and forty-five minutes past the fade-to-black into gray Scottish Opening Morning "
        "light, Wednesday August 4, at 8:30 AM BST inside our Old Town stone kitchen beside two steaming mugs "
        "of dark coffee, I power my phone back on straight into real live-theater fragility: Owen Pritchard's "
        "morning press roundup shows Alistair Finch's Euston Sleeper Train Gala swept every glossy British "
        "front page with champagne photographs while our Royal Lyceum twin-bill sits tucked on page four, "
        "and seconds later Claire rings on speaker reporting that Callum Reid woke up with a mild summer "
        "fever and rough vocal rasp, medically cleared by Gareth Price and our Equity doctor to play tonight "
        "yet ragged at the edges right as Robert Gallagher, Dr. Fiona Campbell, Kenneth Hargrave, Harriet "
        "Benton, and Sir Malcolm take Row Four at seven-thirty. Setting the coffee pot quietly beside "
        "Simone's steady hand without panicking or reaching for a directorial fix, I answer Claire and "
        "Simone clean: "
        '"Let Alistair Finch own the morning champagne photographs on page one, Claire; nobody ever won '
        "Edinburgh at eight-thirty AM. Hear the only thing that matters right now: thank Callum for logging "
        "his fever cleanly at eight o'clock instead of hiding it, put him on complete vocal rest with steam "
        "until six-thirty PM, and remind him what happened last November at St. Mark when Simone walked into "
        "Critics' Preview carrying a winter rasp and stopped Robert Gallagher cold in Row Four. Zero "
        "reblocking, zero panic notes: tell Hannah and Callum to let the rawness stay inside the wood "
        'tonight, and we meet on Grindlay Street at five."'
    )
    script184 = "\n".join([
        "INT. EDINBURGH OLD TOWN FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:30 AM BST. Gray August rain beads on stone casements above two steaming stoneware mugs. Simone sits on a pine stool in a soft charcoal sweater scrolling Owen Pritchard's morning press digest as Claire crackles crisp on speaker.",
        "",
        "SIMONE",
        f"""Morning papers are out across London and Edinburgh, Julian: Alistair Finch's Euston Sleeper Train Gala swept every glossy front page from Mayfair to Princes Street with tuxedo flashbulbs, while our bare-boards Royal Lyceum twin-bill sits tucked politely at the bottom of page four. {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "opening_morning_finch_gala_press_blitz_and_callum_vocal_rasp"}, "Finch's Euston Sleeper Train Gala dominated Opening Morning headlines while Callum woke with a vocal rasp")}""",
        "",
        "CLAIRE (V.O.)",
        f"""And add one live-theater weather report before nine AM, Julian and Simone: Callum Reid called Gareth and me honestly at eight o'clock with a mild summer fever and rough vocal rasp. Our Equity UK doctor just examined him cleanly: ninety-nine-point-four, zero vocal cord injury, medically cleared to play tonight, yet his voice carries a distinct gravel edge! Meanwhile Moira confirmed Robert Gallagher, Fiona Campbell, Kenneth Hargrave, Harriet Benton, and Sir Malcolm sit dead center in Row Four at seven-thirty! {sc("M", "person_or_agent", "npc_callum", 50, {"physiological": "healthy -> mild_summer_fever_and_raw_vocal_rasp_medically_cleared"}, "Callum Reid transparently disclosed a mild Opening Day fever and vocal rasp while medically cleared to perform")}""",
        "",
        "JULIAN",
        "Let Alistair Finch own the morning champagne photographs on page one, Claire; nobody ever won Edinburgh at eight-thirty AM. Hear the only thing that matters right now: thank Callum for logging his fever cleanly at eight o'clock instead of hiding it, put him on complete vocal rest with steam until six-thirty PM, and remind him what happened last November at St. Mark when Simone walked into Critics' Preview carrying a winter rasp and stopped Robert Gallagher cold in Row Four. Zero reblocking, zero panic notes: tell Hannah and Callum to let the rawness stay inside the wood tonight, and we meet on Grindlay Street at five.",
        "",
        "CLAIRE (V.O.)",
        "Logged clean, Julian: Callum stays silent with honey steam until six-thirty, Ewan's felt-damped Sitka spruce is swept spotless, and Rafael already texted asking if we need extra lemons for Leith.",
        "",
        "Simone sets her phone gently beside her warm mug, her dark eyes bright with dry, fearless amusement.",
        "",
        "SIMONE",
        "Remember Critics' Preview when Dimmer Four hummed and my voice cracked before Act Two, Julian? Tonight Alistair Finch has thirteen hundred velvet seats, forty champagne photographers, and Peter Halvorsen four blocks south. We have raw Scottish spruce, five actors who own the floor, and Callum Reid sounding like a man who walked through winter rain. Drink your coffee; let us go open Scotland.",
    ])

    beat184 = {
        "turn_metadata": {
            "beat_id": 184,
            "scene_title": "Opening Morning: Four Blocks of Rain",
            "location_id": "edinburgh_old_town_flat",
            "in_world_timestamp": "2027-08-04T07:30:00Z",
            "in_world_day_label": "Wednesday, Aug 4, 2027 | 8:30 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m from Beat 183 (Tue Aug 3 21:45:00Z -> Wed Aug 4 07:30:00Z; Wednesday 8:30 AM BST Edinburgh).",
            "why_cut_here": "Delivers the crisp morning reckoning immediately after Beat 183's fade-to-black, confronting them with Alistair Finch's front-page press dominance AND Callum Reid's realistic Opening Day vocal rasp while echoing Beat 56's Critics' Preview callback cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "The company needs to hold total nerve through Finch's morning press wave and Callum's vocal fragility right before Opening Night.",
                    "what_if_they_fail": "Panicking or over-coaching Callum wrecks Winter Quarters' stillness in front of Robert Gallagher and Fiona Campbell.",
                    "why_now": "8:30 AM Opening Morning, eleven hours before the 7:30 PM Royal Lyceum twin-bill curtain.",
                },
                "value_charge_flip": "opening_morning_calm: warm_quiet -> tested_by_press_shadow_and_vocal_fragility",
                "active_opposition_and_clock": "11 hours to 7:30 PM Opening Night curtain; Finch's Euston Gala sweeping front pages; Callum's vocal rasp.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alistair Finch owns the morning front pages and Callum's voice is frayed eleven hours before Robert Gallagher sits in Row Four. SHOULD: Trust honest Equity transparency and raw live fragility over glossy perfection.",
            "pressure_and_dilemma": "No safety net left: let Callum walk onto Scottish spruce carrying real gravel in his throat, trusting Beat 56's hard-won lesson that honest live imperfection beats velvet spectacle.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Clean morning parity between Julian and Simone over black coffee after last night's closeness.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Callum's medical disclosure goes straight through Equity UK physician protocol cleanly.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Opening Day of the August 2027 Edinburgh International Festival Twin-Bill arrives.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone chairs Opening Day quietly with zero director over-coaching.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "August box-office momentum begins tonight.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Final day of the Four-Block Daylight Non-Sabotage test ahead of tonight's twin openings.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Finch's Euston Sleeper Train Gala took morning front pages while Lyceum sits on page four",
                        "Callum Reid has a mild 99.4 fever and gravel rasp, medically cleared by Equity UK",
                        "Robert Gallagher, Fiona Campbell, Kenneth Hargrave, Harriet Benton, and Sir Malcolm sit in Row Four tonight",
                    ],
                    "falsely_believes": [
                        "Morning press gloss means Edinburgh crowds might arrive lukewarm tonight",
                    ],
                    "hides": [
                        "Electric stage-blood surge remembering how her own Beat 56 rasp turned Critics' Preview unforgettable",
                    ],
                    "must_not_know": [
                        "That tonight's 650-seat Royal Lyceum audience is going to hold eight full seconds of dead silence before erupting",
                    ],
                    "nested_tom": [
                        "Simone believes Julian's instant refusal to reblock Callum proves he trusts live imperfection completely",
                    ],
                },
            },
            "cause_and_effect": "Opening Morning hits with Finch's front-page press dominance and Callum's 99.4 vocal rasp -> Because of that, Julian refuses panic notes and recalls Simone's Beat 56 Critics' Preview rasp -> Irreversible consequence: Callum rests silent until 6:30 PM and walks onto Scottish spruce carrying raw, unvarnished fire into Opening Night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Worries tearfully that Finch's headlines have already buried them.",
                    "original_chosen_reaction": "Laughs dryly recalling Beat 56's buzzing Dimmer Four and cracks that Callum sounds like a man who walked through winter rain.",
                    "new_light_reframe": "Turns Opening Day vulnerability straight into fierce artistic pride.",
                    "voice_fingerprint_check": "Dry, radiant Simone cadence ('Callum Reid sounding like a man who walked through winter rain').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled calm knowing live theater always shows its teeth on Opening Morning.",
                    "whole_life_pressure": "Eleven hours to 7:30 PM curtain on Grindlay Street.",
                    "sensory_perceptions": {
                        "sight": "Finch's tuxedo gala flashbulbs on Simone's screen beside steaming stoneware mugs.",
                        "hearing": "Claire's crisp, calm voice over speaker.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting steady in his palm.",
                        "smell": "Dark Scottish roast and wet slate air.",
                        "taste": "Sharp hot black coffee.",
                    },
                    "triggered_memories": ["Beat 56 sitting hands-off at St. Mark's back rail while Simone turned her winter rasp into gold."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_steadiness",
                        "hidden_underlying_emotion": "fierce_quiet_belief_in_raw_spruce_over_velvet_glamour",
                    },
                    "needs": ["Keep the morning unhurried and stand silent at the back rail tonight while the five leads own Edinburgh"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, joyous readiness awakening inside her chest eleven hours before curtain.",
                    "whole_life_pressure": "Five-thirty PM call on Grindlay Street; guarding her own vocal warmth in Scottish damp.",
                    "sensory_perceptions": {
                        "sight": "Gray Edinburgh clouds breaking thin over Old Town chimneys.",
                        "hearing": "Claire mentioning Rafael's lemon run for Callum.",
                        "touch_and_kinesthetics": "Soft wool sleeves warming her forearms over her coffee mug.",
                        "smell": "Toast, coffee, and rain mist.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 56 standing on St. Mark's porch with a winter throat turning silence into thunder."],
                    "emotions": {
                        "surface_emotion": "dry_fearless_amusement",
                        "hidden_underlying_emotion": "incandescent_hunger_to_step_onto_scottish_spruce_tonight",
                    },
                    "needs": ["Protect Callum's rest and lead all five actors cleanly into 7:30 PM curtain"],
                    "intentions": "Finish breakfast unhurried with Julian, pack her warm scarf, and walk down Victoria Street toward Grindlay Street at five.",
                    "internal_monologue": "Page four in the morning papers and Callum carrying winter gravel in his voice. Let Alistair keep his flashbulbs; tonight six hundred fifty people hear real wood.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp critical neutrality refusing to let Finch's Euston sleeper train sway one adjective.",
                    "whole_life_pressure": "Writing twin comparative Edinburgh reviews for Thursday morning deadlines: King's Theatre matinee dress/opening vs Royal Lyceum tonight.",
                    "sensory_perceptions": {
                        "sight": "Two plain linen notebooks laid side by side on his Princes Street hotel desk.",
                        "hearing": "Edinburgh trams humming smoothly down the wet street.",
                        "touch_and_kinesthetics": "Heavy black fountain pen balanced between his fingers.",
                        "smell": "Fresh newsprint and rain.",
                        "taste": "Strong Scottish tea.",
                    },
                    "triggered_memories": ["Beat 154 rising in Row Four at Sloane Square watching an ensemble run 82 seconds without their suspended director."],
                    "emotions": {
                        "surface_emotion": "cool_veteran_skepticism",
                        "hidden_underlying_emotion": "electric_critical_anticipation_for_the_four_block_contrast",
                    },
                    "needs": ["Judge both King's Theatre and Royal Lyceum on pure stage truth with zero favoritism"],
                    "intentions": "Take Row Four Seat One at the Royal Lyceum at 7:20 PM sharp beside Fiona Campbell and Kenneth Hargrave.",
                    "internal_monologue": "Alistair bought forty photographers on a sleeper train, yet Peter Halvorsen looked razor-sharp at King's yesterday afternoon. Now let us see whether Julian's bare Scottish spruce earns its silence tonight.",
                    "offscreen_activity": "Prepares his comparative Edinburgh review notes after attending King's Theatre's press preview and heads toward Grindlay Street for the Royal Lyceum's 7:30 PM Opening Night.",
                },
            ],
        },
        "screenplay_beat": {"script": script184},
        "player_handoff": {
            "active_dilemma": "Opening Night arrives on Grindlay Street with Alistair Finch owning the morning press and Callum carrying a gritty vocal rasp in front of Row Four's heavyweights.",
            "prompt": "Advance thirteen hours and twenty-five minutes to 9:55 PM BST at the climax of August 4 Edinburgh International Festival Opening Night inside the sold-out Royal Lyceum.",
        },
    }

    return [(p181, beat181), (p182, beat182), (p183, beat183), (p184, beat184)]


def build_chunk_14_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 185-188: Sitka Spruce and Silence (Opening Night), Two Reviews Four Blocks Apart, Alistair Finch in the Lyceum Stalls, Naomi Delgado's Final Lyceum Bow."""

    # =========================================================================
    # BEAT 185: Wed Aug 4, 2027 - 20:55:00Z (+13h 25m from Beat 184; 9:55 PM BST)
    # Royal Lyceum Theatre Mainstage & Rear Sound Rail, Edinburgh.
    # EDINBURGH INTERNATIONAL FESTIVAL OPENING NIGHT CLIMAX!
    # Julian stands completely hands-off at the rear rail with his stitched
    # notebook shut inside his coat. Part One (Winter Quarters) closed with
    # Callum's gritty rasp turning his exchange with Hannah devastating; Claire
    # nails the 82-second Amber Nine crossfade as Ewan's BECTU crew glides
    # Sitka spruce on brass bushings; Part Two (The Glass Porch) lands the
    # porch silence with Callum's sideways chair visible in upstage amber shadow,
    # holding 650 people in 8 full seconds of absolute stillness before erupting!
    # =========================================================================
    p185 = (
        "Thirteen hours and twenty-five minutes later at 9:55 PM BST inside the sold-out six-hundred-fifty-"
        "seat Royal Lyceum Theatre, I stand completely silent beside the rear sound rail with Beat One-"
        "Twenty-Four's stitched notebook tucked shut in my coat pocket and zero headset anywhere near my ear. "
        "Part One just closed to stunned hush as Callum Reid's rough fever rasp turned his final Winter "
        "Quarters exchange with Hannah Doyle into raw winter stone; Claire executed our eighty-two-second "
        "Amber Nine crossfade seamlessly as Ewan MacAllister's six BECTU riggers glided Sitka spruce across "
        "brass bushings; and now in Part Two's closing breath on white spike tape beside Callum's shadowed "
        "sideways chair upstage, Simone, Naomi Delgado, and Rafael hold all six hundred fifty people inside "
        "eight unbroken seconds of living silence before the entire Victorian horseshoe rises roaring around "
        "Robert Gallagher, Dr. Fiona Campbell, Kenneth Hargrave, Harriet Benton, and Sir Malcolm in Row Four. "
        "When Tessa, Daniel, and Ewan step quietly beside me at the rear rail as the five leads take one "
        "linked bow without a single solo curtain call, I keep my voice low under the ovation: "
        '"Listen to six hundred fifty people standing up for raw Scottish spruce and eight seconds of '
        "silence, Daniel and Ewan. Callum never hid his rasp once, Claire hit Amber Nine to the half-second, "
        "and not one of those five actors glanced toward this rear rail all evening. Four blocks south "
        "Alistair Finch poured champagne for forty photographers; right here, nobody owns a single heartbeat "
        'on that deck. Go get changed, everybody; tomorrow morning we read whatever Gallagher prints."'
    )
    script185 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE & REAR RAIL - NIGHT",
        "",
        "9:55 PM BST. Amber Nine dims slow across Ewan's Sitka spruce deck. Upstage in warm shadow rests Callum's sideways chair; downstage on white spike tape stand Simone, Rafael, and Naomi. Six hundred fifty seats hold eight full seconds of hushed stillness before erupting into a roaring standing ovation. Julian stands silent at the rear rail beside Daniel, Tessa, and Ewan.",
        "",
        "SIMONE",
        "Keep your coat on. Stay out of the hallway. You knew I would.",
        "",
        "RAFAEL",
        "Then stop making me comfortable. Tell me whose house this is when the door shuts.",
        "",
        "House lights rise gently across red-and-gold tiers. In Row Four, Robert Gallagher stands first clapping hard beside Fiona Campbell, Kenneth Hargrave, Harriet Benton, and Sir Malcolm as Hannah and Callum join Simone, Naomi, and Rafael in one flat five-person bow.",
        "",
        "EWAN",
        f"""Did you hear that brass bushing click silent during Amber Nine, Julian? Eight full seconds where nobody in Edinburgh dared cough on my spruce! Six BECTU riggers just earned their salt! {sc("M", "person_or_agent", "npc_ewan", 50, {"emotional": "bristling_craft_authority -> radiant_clydeside_triumph"}, "Ewan MacAllister witnessed his Sitka spruce deck hold 650 people in breathless Opening Night silence")}""",
        "",
        "DANIEL",
        f"""And did you hear Callum's rough gravel voice on the closing stanza of Winter Quarters? He sounded like a man freezing on a Scottish pier. Four years writing plays, Julian, and I never heard silence hit a balcony like that. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "fierce_clear_eyed_resolve -> deeply_moved_artistic_vindication"}, "Daniel watched both plays fuse into one unforgettable Opening Night triumph")}""",
        "",
        "JULIAN",
        f"""Listen to six hundred fifty people standing up for raw Scottish spruce and eight seconds of silence, Daniel and Ewan. Callum never hid his rasp once, Claire hit Amber Nine to the half-second, and not one of those five actors glanced toward this rear rail all evening. Four blocks south Alistair Finch poured champagne for forty photographers; right here, nobody owns a single heartbeat on that deck. Go get changed, everybody; tomorrow morning we read whatever Gallagher prints. {sc("W", "group_or_faction", "grp_production_equity", 100, {"alert_level": "edinburgh_opening_night_standing_ovation_650_seats_complete", "external_stance": "triumphant_bare_boards_twin_bill_opening_four_blocks_north_of_kings_theatre"}, "Royal Lyceum Opening Night closed to an eight-second hush and roaring standing ovation")}""",
        "",
        "TESSA",
        "Look at Row Four, Julian: Robert Gallagher already bolted for the lobby with his fountain pen uncorked, and Harriet Benton just whispered straight into Moira MacLeod's ear! Whatever King's Theatre delivered four blocks south, Edinburgh just woke up.",
        "",
        "CLAIRE (OVER HEADSET)",
        "House lights full at nine-fifty-eight PM, zero technical faults, zero director mic cues logged on Opening Night. First pint on Lothian Road is mine, everybody.",
    ])

    beat185 = {
        "turn_metadata": {
            "beat_id": 185,
            "scene_title": "Sitka Spruce and Silence: Opening Night",
            "location_id": "loc_royal_lyceum_stage",
            "in_world_timestamp": "2027-08-04T20:55:00Z",
            "in_world_day_label": "Wednesday, Aug 4, 2027 | 9:55 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 25 minutes",
            "calendar_check": "Advances monotonically +13h 25m from Beat 184 (Wed Aug 4 07:30:00Z -> Wed Aug 4 20:55:00Z; Wednesday 9:55 PM BST Edinburgh).",
            "why_cut_here": "Delivers the soaring artistic climax of Season 3 on Edinburgh International Festival Opening Night: Callum's gritty rasp, Ewan's silent brass bushings, Claire's 82-second Amber Nine crossfade, and Beat 11/12's iconic porch lines fusing both plays into eight seconds of absolute stillness before 650 people rise roaring.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The five leads and crew want to prove raw bare-boards ensemble ownership commands 650 festival seats four blocks north of a commercial spectacle.",
                    "what_if_they_fail": "A flat crossing or strained voice confirms Finch's press narrative that austere co-ops cannot hold a major festival house.",
                    "why_now": "9:55 PM Wednesday August 4, Opening Night climax with Robert Gallagher and Fiona Campbell in Row Four.",
                },
                "value_charge_flip": "opening_night_verdict: page_four_underdog -> roaring_eight_second_stillness_triumph",
                "active_opposition_and_clock": "Thursday morning comparative reviews by Robert Gallagher and Owen Pritchard judging Royal Lyceum directly against Peter Halvorsen's King's Theatre.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: All the financial battles are over; tonight only live stagecraft on Sitka spruce can speak. SHOULD: Stand completely silent at the back rail and let five sovereign actors take the room.",
            "pressure_and_dilemma": "Even a roaring ovation still faces Thursday morning's unsentimental four-block critical verdict against Peter Halvorsen's massive King's Theatre production.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone owns the stage wholly sovereign with zero director strings from the rear rail.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "All five leads take one flat equal curtain call reflecting open-ledger guild parity.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Edinburgh International Festival twin-bill opens triumphantly on Sitka spruce.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Zero director mic cues logged on Opening Night; all five leads hold complete onstage authority.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Strong Opening Night reception builds momentum toward full August sellout.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "Ewan's Sitka spruce & six BECTU riggers deliver a flawless Opening Night with zero sabotage on either block.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Callum's vocal rasp deepened Winter Quarters' closing stanza into raw power",
                        "All 650 Royal Lyceum seats held eight seconds of dead stillness before rising for a five-lead flat bow",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning's reviews will crush Alistair Finch's King's Theatre opening outright",
                    ],
                    "hides": [
                        "Quiet awe watching Beat 11 and Beat 12's exact four words stop a Scottish auditorium cold",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen's King's Theatre actually earns a strong, respectful 4-star notice tomorrow morning while Finch still outsells them in raw gross on 1,300 seats",
                    ],
                    "nested_tom": [
                        "Daniel believes Robert Gallagher's brisk exit toward the lobby means a five-star print lead is already forming",
                    ],
                },
            },
            "cause_and_effect": "Callum leans into his raw rasp and Ewan's spruce glides silent under Amber Nine -> Because of that, 650 people hold eight seconds of pure silence before erupting -> Irreversible consequence: Robert Gallagher bolts to file his landmark comparative Edinburgh review directly pitting bare spruce against Finch's gilded King's Theatre.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Gives a tearful speech about the magic of theater.",
                    "original_chosen_reaction": "Boasts gruffly about his silent brass bushings holding 650 people from coughing on his Scottish spruce.",
                    "new_light_reframe": "Keeps the triumph rooted in working-class craft and tangible wood.",
                    "voice_fingerprint_check": "Unmistakable Clydeside carpenter pride ('Eight full seconds where nobody in Edinburgh dared cough on my spruce!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet fulfillment watching an entire auditorium rise without him speaking a single word into a mic.",
                    "whole_life_pressure": "Morning papers hit Princes Street newsstands in ten hours.",
                    "sensory_perceptions": {
                        "sight": "Five linked silhouettes bowing flat across pale Scottish Sitka spruce under warm house gold.",
                        "hearing": "Thunderous Scottish applause echoing down from the upper circle.",
                        "touch_and_kinesthetics": "Cool painted rail beneath his open hands.",
                        "smell": "Warm amber bulbs and resinous spruce.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1 clicking brass on white spike tape nine months ago, wondering if control was the only way to wake a room."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_triumph",
                        "hidden_underlying_emotion": "profound_humility_watching_five_equals_claim_the_stage",
                    },
                    "needs": ["Celebrate cleanly with the cast tonight and face Thursday morning's reviews with zero arrogance"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming rush of artistic gratitude seeing both of his plays breathe as one living organism.",
                    "whole_life_pressure": "His £40,000 advance still sits locked in London until Edinburgh finishes solvent.",
                    "sensory_perceptions": {
                        "sight": "Robert Gallagher hurrying out of Row Four with his black notebook already open.",
                        "hearing": "Callum's hoarse laugh onstage as Hannah grips his hand during the second curtain call.",
                        "touch_and_kinesthetics": "Hands warm from clapping against his own wool coat.",
                        "smell": "Dusty Victorian velvet and fresh spruce.",
                        "taste": "Dry relief.",
                    },
                    "triggered_memories": ["Beat 12 penciling four words ('You knew I would.') onto Claire's yellow master sheet."],
                    "emotions": {
                        "surface_emotion": "deeply_moved_artistic_vindication",
                        "hidden_underlying_emotion": "fierce_gratitude_he_rejected_alistair_finchs_first_refusal_collar",
                    },
                    "needs": ["Buy Callum and Ewan a real Edinburgh drink tonight"],
                    "intentions": "Meet the five leads backstage on Grindlay Street the second the curtain drops.",
                    "internal_monologue": "Thank God I voted no on Door One. Four words, raw Scottish wood, and six hundred fifty strangers held their breath for eight seconds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp professional pride after King's Theatre's 1,300-seat opening earned loud, genuine applause—mixed with dry irritation at Alistair Finch's over-lit velvet gala.",
                    "whole_life_pressure": "Waiting out midnight champagne toasts at the Balmoral so he can read Gallagher's morning review in peace.",
                    "sensory_perceptions": {
                        "sight": "Nadia Patel grinning quietly near the wings after her stark Act Three pause landed clean.",
                        "hearing": "Popping corks and loud London laughter rolling out of King's Theatre's VIP reception.",
                        "touch_and_kinesthetics": "Beat 45 silver pen resting unclicked inside his tuxedo jacket.",
                        "smell": "Champagne, perfume, and warm spotlight dust.",
                        "taste": "Dry brut champagne.",
                    },
                    "triggered_memories": ["Beat 180 promising Julian to meet him honestly four blocks apart on August 4."],
                    "emotions": {
                        "surface_emotion": "urbane_composed_satisfaction",
                        "hidden_underlying_emotion": "keen_curiosity_to_walk_four_blocks_north_tomorrow_morning_and_compare_notes",
                    },
                    "needs": ["Read Gallagher's comparative review at dawn and buy Julian and Hannah black coffee on Lothian Road"],
                    "intentions": "Walk up Lothian Road to the stone corner cafe at 11:15 AM tomorrow morning alone.",
                    "internal_monologue": "Thirteen hundred seats on their feet, and Nadia's Act Three silence cut right through Alistair's velvet drapes. Tomorrow morning I walk up Lothian Road and look Julian Kaczmarek in the eye.",
                    "offscreen_activity": "Wraps King's Theatre's strong 1,300-seat opening four blocks south, quietly congratulates Nadia Patel on Act Three, and plans to meet Julian on Lothian Road once Thursday reviews print.",
                },
            ],
        },
        "screenplay_beat": {"script": script185},
        "player_handoff": {
            "active_dilemma": "Royal Lyceum Opening Night closed to eight seconds of stillness and a roaring ovation; Thursday morning brings Robert Gallagher's twin comparative verdict and Peter Halvorsen's arrival on Lothian Road.",
            "prompt": "Advance thirteen hours and twenty minutes to Thursday morning, August 5, at 11:15 AM BST in the Lothian Road corner cafe halfway between both theaters.",
        },
    }

    # =========================================================================
    # BEAT 186: Thu Aug 5, 2027 - 10:15:00Z (+13h 20m from Beat 185; 11:15 AM BST)
    # Lothian Road Corner Cafe, Edinburgh (exact Beat 169 cafe halfway between both theaters!).
    # MORNING-AFTER ARTISTIC RECKONING & PETER HALVORSEN'S HONEST DUEL!
    # No cartoon villain collapse:
    # - Robert Gallagher & Owen Pritchard award King's Theatre a strong 4 stars
    #   ("razor-directed, commercially muscular, occasionally crowded by Finch's velvet")
    #   AND Royal Lyceum a blistering 5 stars ("five sovereign actors on Scottish spruce").
    # - Peter Halvorsen walks in alone, lays his Beat 45 silver pen flat unclicked
    #   beside Julian and Hannah, congratulates them straight, admits Nadia Patel's
    #   June 15 Sloane Square lesson sharpened his Act Three, and warns honestly that
    #   King's Theatre is already 85% sold for October Duke of York's!
    # - INLINE STATE CHANGE RETIREMENT #2: With Ewan's Sitka spruce certified,
    #   Fiona's £35K funding BECTU Scottish crew through opening, AND Four-Block
    #   Non-Sabotage fulfilled unbroken through August 4, Fiona Campbell certifies
    #   trg_clydebank_scottish_timber_escrow_pact EXPIRED cleanly!
    # =========================================================================
    p186 = (
        "Thirteen hours and twenty minutes later on Thursday morning, August 5, at 11:15 AM BST inside the "
        "exact stone corner cafe halfway down Lothian Road where Peter Halvorsen warned us in May, I sit "
        "opposite Hannah Doyle beside Beat One-Twenty-Four's stitched notebook and both morning print "
        "reviews: Robert Gallagher and Owen Pritchard gave King's Theatre a strong, respectful four stars "
        "while calling our Royal Lyceum twin-bill a five-star landmark for raw Scottish spruce and five "
        "sovereign leads. Just as Dr. Fiona Campbell texts Tessa confirming her Caledonian Scottish-crew "
        "and Four-Block Non-Sabotage audit closed spotless after Opening Night, Peter Halvorsen walks "
        "calmly through the glass door alone, lays his unclicked Beat Forty-Five silver pen flat beside "
        "his porcelain cup, congratulates us without a trace of fake humility, and admits Nadia Patel's "
        "Act Three pause came straight from our June fifteenth workshop while reminding us cleanly that "
        "Alistair Finch's October Duke of York's run already sits eighty-five percent sold. Answering his "
        "unsentimental candor peer to peer without gloating for one second, I meet his steady gaze across "
        "the oak: "
        '"Four stars against forty photographers and heavy velvet drapes is nothing to apologize for, Peter; '
        "Gallagher wrote that your Act Three silence cut right through Alistair's chandeliers, and knowing "
        "Nadia Patel carried a piece of June fifteenth straight into King's Theatre makes Martin Hargrave's "
        "nineteen seventy-two trust worth every penny. Log the Clydebank Local Timber and Four-Block Daylight "
        "Accord fulfilled in full and retired cleanly with Dr. Fiona Campbell, Hannah: Ewan's Scottish spruce "
        "and six BECTU riggers held Opening Night spotless, and zero dirty tricks crossed four blocks on "
        "either side. Enjoy your four weeks on Leven Street, Peter; if Harriet Benton puts us across the "
        'Thames in October, leave that silver pen unclicked there too."'
    )
    script186 = "\n".join([
        "INT. LOTHIAN ROAD CORNER CAFE, EDINBURGH - LATE MORNING",
        "",
        "11:15 AM BST. Bright August light cuts past wet stone onto two folded newspapers beside Beat 124's stitched notebook. Hannah Doyle checks Dr. Fiona Campbell's verified text opposite Julian as Peter Halvorsen steps cleanly to their oak table, laying his Beat 45 silver pen flat without clicking.",
        "",
        "HALVORSEN",
        f"""Five stars on Scottish spruce, Julian and Hannah; well earned. Read Gallagher's four-star notice on us too before you celebrate too fast: he called King's Theatre razor-directed and commercially muscular, while pinning Alistair's heavy velvet framing straight to his lapel. Alistair nearly threw his breakfast tray at the Balmoral, yet his October Duke of York's advance already sits at eighty-five percent. {sc("M", "person_or_agent", "npc_halvorsen", 50, {"emotional": "earned_unsentimental_peer_respect -> candid_equal_craftsman_peace", "knowledge_gained": "Saw Gallagher's twin 4-star and 5-star comparative notices and noted Finch's furious reaction"}, "Halvorsen met Julian and Hannah halfway down Lothian Road in honest four-block artistic reckoning")}""",
        "",
        "HANNAH",
        f"""And tell us straight, Peter: Gallagher singled out one stark three-count pause in your Act Three that stopped thirteen hundred people cold. Was that you, or was that your twenty-five-year-old fellow Nadia Patel? {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "bristling_acoustic_perfectionism -> warm_unsentimental_peer_wit"}, "Hannah spotted Nadia Patel's June 15 craft fingerprint inside Gallagher's King's Theatre review")}""",
        "",
        "Halvorsen lets out a crisp, genuine laugh, raising his black coffee cup half an inch toward Hannah.",
        "",
        "HALVORSEN",
        "Sharp eyes, Hannah. Nadia walked back from your June fifteenth Sloane Square workshop, tore my Act Three exit apart in daylight, and forced me to let two actors breathe without a single spotlight cue. You cost me an easy night and gave me a better play.",
        "",
        "JULIAN",
        f"""Four stars against forty photographers and heavy velvet drapes is nothing to apologize for, Peter; Gallagher wrote that your Act Three silence cut right through Alistair's chandeliers, and knowing Nadia Patel carried a piece of June fifteenth straight into King's Theatre makes Martin Hargrave's nineteen seventy-two trust worth every penny. Log the Clydebank Local Timber and Four-Block Daylight Accord fulfilled in full and retired cleanly with Dr. Fiona Campbell, Hannah: Ewan's Scottish spruce and six BECTU riggers held Opening Night spotless, and zero dirty tricks crossed four blocks on either side. Enjoy your four weeks on Leven Street, Peter; if Harriet Benton puts us across the Thames in October, leave that silver pen unclicked there too. {sc("N", "rule_or_effect", "trg_clydebank_scottish_timber_escrow_pact", 100, {"activation_status": "active -> expired"}, "Ewan's Sitka spruce deck passed inspection, Fiona Campbell's £35K funded Scottish BECTU crew through Opening Night, and Four-Block Daylight Non-Sabotage held unbroken, retiring trg_clydebank_scottish_timber_escrow_pact permanently", trigger_id="trg_clydebank_scottish_timber_escrow_pact")}""",
        "",
        "HANNAH",
        "Fiona Campbell's audit sign-off logged clean at eleven-twenty-two AM, Julian; Clydebank Accord retired permanently. And Peter, fair warning: Alistair Finch just bought a single walk-up ticket for our two o'clock Lyceum matinee today.",
        "",
        "HALVORSEN",
        "Really? Alistair sitting in Row Four on bare spruce without a press photographer? Pay close attention at four o'clock, Julian; Alistair never buys a matinee ticket unless he is measuring October's battlefield.",
    ])

    beat186 = {
        "turn_metadata": {
            "beat_id": 186,
            "scene_title": "Two Reviews, Four Blocks Apart",
            "location_id": "lothian_road_cafe_edinburgh",
            "in_world_timestamp": "2027-08-05T10:15:00Z",
            "in_world_day_label": "Thursday, Aug 5, 2027 | 11:15 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 20 minutes",
            "calendar_check": "Advances monotonically +13h 20m from Beat 185 (Wed Aug 4 20:55:00Z -> Thu Aug 5 10:15:00Z; Thursday 11:15 AM BST Edinburgh).",
            "why_cut_here": "Pays off Peter Halvorsen's four-block artistic reckoning with unsentimental HBO nuance (4 stars vs 5 stars, Nadia Patel's June 15 craft ripple improving Halvorsen's own Act Three!), retires trg_clydebank_scottish_timber_escrow_pact cleanly, and sets up Alistair Finch's realistic walk-up matinee visit.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen wants an honest craftsman's reckoning after Opening Night; Julian and Hannah measure both the 5-star triumph and Finch's 85% October West End advance.",
                    "what_if_they_fail": "Gloating turns their artistic breakthrough hollow and blinds them to Alistair Finch's autumn strategy.",
                    "why_now": "11:15 AM Thursday morning after comparative reviews print across Britain.",
                },
                "value_charge_flip": "four_block_rivalry: tense_duel -> earned_unsentimental_craftsman_peace",
                "active_opposition_and_clock": "Alistair Finch buying a walk-up ticket for today's 2 PM Royal Lyceum matinee; 85% Duke of York's October advance.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning 5 stars against Halvorsen's 4 stars does not erase commercial West End gravity or Alistair Finch's October stronghold. SHOULD: Retire the Clydebank Accord cleanly, honor real craft shared across four blocks, and meet Finch clear-eyed at 4 PM.",
            "pressure_and_dilemma": "Realize that beating Finch artistically in Edinburgh has sharpened him for an autumn Thames showdown rather than removing him from the board.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone rests cleanly ahead of Thursday matinee while Julian meets Halvorsen openly beside Hannah.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Five-star rave drives Royal Lyceum remaining seats straight to 100% sellout.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Gallagher's 5-star notice crowns the Edinburgh twin-bill while 3.5 weeks of live August run remain.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Opening Week Deputy Simone carries Thursday's matinee smoothly.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Sellout demand starts building real net Edinburgh surplus toward early recoupment.",
                },
                {
                    "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_ewan", "npc_fiona", "npc_moira", "npc_tessa", "npc_daniel", "npc_hannah", "npc_callum", "npc_harriet", "npc_halvorsen"],
                    "interaction_or_collision": "FULFILLED IN FULL & EXPIRED EXPLICITLY: Sitka spruce deck certified, Fiona's £35K funded Scottish BECTU crew cleanly through Opening Night, and Four-Block Daylight Non-Sabotage held unbroken.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Royal Lyceum won 5 stars and King's Theatre won a strong 4 stars with Gallagher praising Act Three's stark pause",
                        "Alistair Finch bought a walk-up ticket for Royal Lyceum's 2 PM Thursday matinee",
                    ],
                    "falsely_believes": [
                        "Alistair Finch is coming purely to scout a South Bank October clash",
                    ],
                    "hides": [
                        "Genuine artistic gratitude that Julian never once acted petty over Beat 45 or November Broadway",
                    ],
                    "must_not_know": [
                        "That Harriet Benton is also preparing a £450,000 international live-capture streaming offer for Season 4",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian and Hannah know full well Alistair Finch is far from finished in London",
                    ],
                },
            },
            "cause_and_effect": "Gallagher prints twin 4-star and 5-star reviews praising Nadia Patel's June 15 pause inside King's Theatre -> Because of that, Halvorsen meets Julian and Hannah in honest peer peace, trg_clydebank_scottish_timber_escrow_pact retires cleanly, and Hannah flags Alistair Finch's 2 PM walk-up ticket -> Irreversible consequence: Julian prepares to face Alistair Finch in the Lyceum stalls at 4:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Sulks bitterly or quits working for Finch on the spot.",
                    "original_chosen_reaction": "Credits Nadia Patel cleanly for improving his Act Three off Julian's June 15 workshop while giving Julian an honest heads-up about Finch's 85% October advance and 2 PM matinee ticket.",
                    "new_light_reframe": "Elevates the rival relationship into genuine adult artistic brotherhood without losing competitive edge.",
                    "voice_fingerprint_check": "Crisp, unsentimental craftsman voice ('You cost me an easy night and gave me a better play').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, unexpected peace watching Peter Halvorsen's unclicked silver pen sit calmly between them like a buried hatchet.",
                    "whole_life_pressure": "Alistair Finch sitting in Royal Lyceum's stalls in less than three hours.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's five-star headline folded neatly beside Halvorsen's quiet silver pen.",
                        "hearing": "Edinburgh trams humming past Lothian Road stone.",
                        "touch_and_kinesthetics": "Warm ceramic coffee cup resting beneath his fingertips.",
                        "smell": "Fresh roasted coffee and morning newsprint.",
                        "taste": "Rich dark espresso.",
                    },
                    "triggered_memories": ["Beat 45 hearing Halvorsen click that exact silver pen twice in Row Six to rattle Rafael."],
                    "emotions": {
                        "surface_emotion": "steady_generous_clarity",
                        "hidden_underlying_emotion": "quiet_awe_that_teaching_craft_openly_healed_even_an_old_rivalry",
                    },
                    "needs": ["Meet Alistair Finch cleanly after the 2 PM matinee without gloating or lowering his guard"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, bright satisfaction logging Fiona Campbell's final Clydebank sign-off beside Beat 124's notebook.",
                    "whole_life_pressure": "Thursday two o'clock matinee call in ninety minutes; Callum's fever finally broke overnight.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen laughing easily for the first time since London.",
                        "hearing": "Spoon clinking lightly against porcelain.",
                        "touch_and_kinesthetics": "Worn linen corner of Julian's stitched notebook beside her teacup.",
                        "smell": "Earl Grey bergamot and warm buttered scone.",
                        "taste": "Crisp hot tea.",
                    },
                    "triggered_memories": ["Beat 169 sitting two tables away keeping watch while Halvorsen issued his May warning."],
                    "emotions": {
                        "surface_emotion": "warm_unsentimental_peer_wit",
                        "hidden_underlying_emotion": "fierce_alertness_over_alistair_finch_buying_a_matinee_seat",
                    },
                    "needs": ["Walk back up to Grindlay Street, warm up with Callum, and watch what Finch says at four o'clock"],
                    "intentions": "Deliver a razor-clean Thursday matinee knowing Finch sits in Row Four.",
                    "internal_monologue": "Clydebank Accord retired clean, Halvorsen thanking Nadia Patel out loud, and Alistair Finch buying a walk-up ticket like Kenneth Hargrave did in April. This afternoon is going to be delicious.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Smarting Mayfair pride carefully folded behind cool, analytical realism.",
                    "whole_life_pressure": "Three London syndicate investors texted him Gallagher's 'heavy velvet framing' quote before ten AM.",
                    "sensory_perceptions": {
                        "sight": "Plain thirty-five-pound Royal Lyceum Thursday matinee stub resting inside his leather cardholder.",
                        "hearing": "Rain drying off Princes Street pavements.",
                        "touch_and_kinesthetics": "Crisp wool lapel brushed clean.",
                        "smell": "Fresh Scottish wind and cologne.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Beat 131 learning Kenneth Hargrave bought an unannounced Row Four seat in Sloane Square."],
                    "emotions": {
                        "surface_emotion": "polished_mayfair_cool",
                        "hidden_underlying_emotion": "sharp_grudging_curiosity_to_see_what_beat_his_velvet_frames",
                    },
                    "needs": ["Watch the bare-boards twin-bill with his own eyes and put Julian cleanly on notice for October West End"],
                    "intentions": "Sit quietly in Row Four through the 2 PM matinee and linger on Grindlay Street at 4 PM to speak directly with Julian, Tessa, and Daniel.",
                    "internal_monologue": "King's Theatre still outsold them two to one on thirteen hundred seats, yet Gallagher handed them the crown over raw Scottish spruce. Time to buy my own ticket and measure what Harriet Benton plans to move south in October.",
                    "offscreen_activity": "Walks up Lothian Road with a paid walk-up matinee ticket to inspect the Royal Lyceum twin-bill firsthand.",
                },
            ],
        },
        "screenplay_beat": {"script": script186},
        "player_handoff": {
            "active_dilemma": "trg_clydebank_scottish_timber_escrow_pact is retired cleanly and Peter Halvorsen parted in honest peer peace; Alistair Finch just bought a walk-up seat to Thursday's 2 PM matinee.",
            "prompt": "Advance four hours and forty-five minutes to 4:00 PM BST as the Thursday matinee clears and Alistair Finch lingers alone by Row Four on Grindlay Street.",
        },
    }

    # =========================================================================
    # BEAT 187: Thu Aug 5, 2027 - 15:00:00Z (+4h 45m from Beat 186; 4:00 PM BST)
    # Royal Lyceum Theatre Mainstage, Edinburgh (right after Thursday matinee).
    # REALISM WITHOUT CARTOON VILLAIN DESTRUCTION!
    # Alistair Finch lingers by Row Four holding his paid £35 matinee stub
    # (mirroring Kenneth Hargrave in Beat 131!), facing Julian, Tessa, and Daniel.
    # Finch does NOT grovel or vanish: he concedes June 15's 1972 Trust workshop
    # was surgical, reminds them King's Theatre still grossed twice the Lyceum's
    # take on 1,300 seats last night, and puts them cleanly on notice that October's
    # Duke of York's West End run is booked solid with Halvorsen—if Harriet Benton
    # brings bare timber to South Bank this autumn, they meet again across the Thames!
    # =========================================================================
    p187 = (
        "Four hours and forty-five minutes later at 4:00 PM BST inside the emptying Royal Lyceum stalls right "
        "after Thursday's sold-out matinee bows, standing beside Tessa Byrne and Daniel on Ewan's warm Sitka "
        "spruce apron as house ushers gather Playbills, I watch Alistair Finch remain calmly seated in Row "
        "Four Seat One holding his paid thirty-five-pound walk-up stub before rising to step cleanly to the "
        "apron edge. Refusing both cartoonish triumph and fake warmth as Finch concedes June fifteenth's "
        "nineteen seventy-two workshop was brilliantly played, notes dryly that King's Theatre still grossed "
        "twice our box office last night on thirteen hundred seats, and puts us on razor-polite notice that "
        "his Duke of York's October West End run already holds eighty-five percent advance across the Thames "
        "from Harriet Benton's National Theatre, I answer him flat and level across the raw wood: "
        '"Thank you for buying your own Row Four ticket, Alistair, just like Kenneth Hargrave did at Sloane '
        "Square in April. Nobody up here pretends six hundred fifty seats out-gross thirteen hundred velvet "
        "stalls overnight, and nobody underestimates your October Duke of York's advance for one second. "
        "Still, you just sat through two hours on Scottish spruce without checking your watch once, and your "
        "own director told us over coffee that our June fifteenth room made your Act Three sharper. Keep "
        "your velvet drapes in Mayfair, Alistair; if our Co-Op crosses the Thames to South Bank this autumn, "
        'we will meet you in daylight again."'
    )
    script187 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - LATE AFTERNOON",
        "",
        "4:00 PM BST. Ushers clear crimson rows past warm work-lamps. Alistair Finch stands calmly at Row Four Seat One holding a plain thirty-five-pound matinee stub, facing Julian, Tessa Byrne, and Daniel on Ewan's raw Sitka spruce apron.",
        "",
        "ALISTAIR",
        f"""Credit where credit is due, Julian and Tessa. Outmaneuvering my seven-thirty morning memo via Martin Hargrave's 1972 Trust and Peter Halvorsen's own apprentices was genuinely elegant. Watching five actors hold six hundred fifty seats on raw spruce with one wooden chair explains why Robert Gallagher lost his temper over my chandeliers. {sc("M", "person_or_agent", "npc_alistair", 50, {"emotional": "icy_surgical_precision -> cool_grudging_respect_with_undimmed_ambition", "knowledge_gained": "Watched the Royal Lyceum twin-bill firsthand on a paid £35 matinee ticket"}, "Alistair Finch acknowledged the craft behind the Royal Lyceum twin-bill without surrendering an inch of West End ambition")}""",
        "",
        "Finch slips his matinee stub neatly into his tailored breast pocket, a thin, razor-dry Mayfair smile returning.",
        "",
        "ALISTAIR",
        "Do not mistake a paid ticket for surrender, Daniel. King's Theatre grossed double your box office last night on thirteen hundred seats, my London syndicate remains wholly intact, and Duke of York's opens October already eighty-five percent sold. Should Harriet Benton actually move your bare-boards republic onto South Bank this autumn, remember the river is narrow and commercial gravity never sleeps.",
        "",
        "TESSA",
        "Spoken like a man who still has not forgiven raw timber for beating velvet, Alistair. Mind you do not lean too heavily on Peter Halvorsen before October; he looks awfully fond of bare pauses lately.",
        "",
        "DANIEL",
        "And just for the record, Alistair, thank you for couriering that fourteen-thousand-pound first-refusal trap in June. Nothing wakes a tired playwright up faster than seeing Mayfair stationery.",
        "",
        "JULIAN",
        "Thank you for buying your own Row Four ticket, Alistair, just like Kenneth Hargrave did at Sloane Square in April. Nobody up here pretends six hundred fifty seats out-gross thirteen hundred velvet stalls overnight, and nobody underestimates your October Duke of York's advance for one second. Still, you just sat through two hours on Scottish spruce without checking your watch once, and your own director told us over coffee that our June fifteenth room made your Act Three sharper. Keep your velvet drapes in Mayfair, Alistair; if our Co-Op crosses the Thames to South Bank this autumn, we will meet you in daylight again.",
        "",
        "Alistair Finch inclines his head one crisp inch, genuinely sharp and wholly unbroken.",
        "",
        "ALISTAIR",
        "Fair enough, Julian. Enjoy your August run; let us see how your open-ledger republic handles autumn in London without Naomi Delgado carrying half your calendar. Good afternoon, Tessa.",
    ])

    beat187 = {
        "turn_metadata": {
            "beat_id": 187,
            "scene_title": "Alistair Finch in the Lyceum Stalls",
            "location_id": "loc_royal_lyceum_stage",
            "in_world_timestamp": "2027-08-05T15:00:00Z",
            "in_world_day_label": "Thursday, Aug 5, 2027 | 4:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from Beat 186 (Thu Aug 5 10:15:00Z -> Thu Aug 5 15:00:00Z; Thursday 4:00 PM BST Edinburgh).",
            "why_cut_here": "Preserves HBO-grade realism by refusing cartoonish villain destruction: Alistair Finch buys a Row Four ticket (echoing Beat 131), gives grudging craft credit, reminds them King's Theatre still outsold Lyceum in raw gross, and drops a razor-sharp parting shot about losing Naomi Delgado to Chicago before October South Bank.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch wants to measure his rivals directly and remind them commercial West End scale remains unbroken; Julian holds cool parity without arrogance.",
                    "what_if_they_fail": "Assuming Finch is beaten leaves them exposed when October opens across the Thames without Naomi Delgado.",
                    "why_now": "4:00 PM Thursday August 5 right after Finch inspects the twin-bill firsthand.",
                },
                "value_charge_flip": "antagonist_horizon: edinburgh_checkmate -> enduring_autumn_thames_rivalry",
                "active_opposition_and_clock": "Naomi Delgado's August 25 Chicago departure in 20 days; October Duke of York's 85% advance looming across the Thames.",
                "someone_behaves_badly": "Alistair Finch calmly punctures post-opening glow by pointing straight at King's Theatre's double box-office gross and the coming void of Naomi Delgado leaving for Chicago.",
            },
            "core_problem": "IS: Winning critical hearts on 650 seats does not abolish commercial scale or replace an irreplaceable co-lead leaving for Chicago in twenty days. SHOULD: Accept reality without gloating and honor Naomi's final August weeks cleanly.",
            "pressure_and_dilemma": "Finch's parting jab hits an undeniable truth: Naomi Delgado's August 25 Chicago departure is a genuine loss that autumn London must face honestly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian meets Finch cool and unbothered with zero Svengali ego.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Finch flags the real autumn challenge of keeping both Co-Op houses upright after Naomi moves to Chicago.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Edinburgh twin-bill settles into sold-out festival momentum through August 29.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Twenty days left until Naomi Delgado's clean August 25 Chicago handoff.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Sold-out Royal Lyceum run pushes Edinburgh receipts swiftly into net profit.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "The bare-boards Royal Lyceum twin-bill genuinely earns every word of Robert Gallagher's five stars",
                        "King's Theatre still grossed double Lyceum's Opening Night take and holds 85% October advance at Duke of York's",
                        "Naomi Delgado leaves the Co-Op on August 25 to open her Chicago residency",
                    ],
                    "falsely_believes": [
                        "Losing Naomi Delgado will force Julian and Tessa back into desperate star-casting in October",
                    ],
                    "hides": [
                        "Uncomfortable awareness that Peter Halvorsen enjoyed the June 15 workshop far more than his own Balmoral dinners",
                    ],
                    "must_not_know": [
                        "That Harriet Benton is bringing a £450,000 international live-capture offer to the Co-Op on Closing Day",
                    ],
                    "nested_tom": [
                        "Alistair believes Julian Kaczmarek understood every syllable of his October warning",
                    ],
                },
            },
            "cause_and_effect": "Finch buys a paid matinee ticket to measure his rivals -> Because of that, he concedes genuine craft respect while reminding them commercial scale survives and Naomi's August 25 exit leaves an autumn gap -> Irreversible consequence: the company treasures Naomi Delgado's final three Edinburgh weeks knowing her handoff carries real weight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Vows melodramatic ruin or exits humiliated forever.",
                    "original_chosen_reaction": "Gives poised, grudging praise for the Sitka spruce craft, cites King's Theatre's double gross, and surgically names Naomi Delgado's August 25 departure as their next real vulnerability.",
                    "new_light_reframe": "Keeps the world realistic and sets up Season 4's South Bank transfer stakes organically.",
                    "voice_fingerprint_check": "Silk-gloved Mayfair precision ('remember the river is narrow and commercial gravity never sleeps').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp respect for how clean Alistair Finch's exit shot was—he put his finger straight on Naomi's departure.",
                    "whole_life_pressure": "Three intense festival weeks ahead before Naomi flies to Chicago on August 25.",
                    "sensory_perceptions": {
                        "sight": "Finch's crisp dark wool coat disappearing up the crimson center aisle.",
                        "hearing": "House ushers stacking unclaimed Playbills at the rear doors.",
                        "touch_and_kinesthetics": "Solid Scottish spruce steady under his heels.",
                        "smell": "Warm timber and afternoon tea drifting from backstage.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 131 standing on Royal Court's raw boards opposite Kenneth Hargrave holding a £35 return."],
                    "emotions": {
                        "surface_emotion": "cool_clear_eyed_realism",
                        "hidden_underlying_emotion": "quiet_gratitude_that_their_rival_keeps_them_honest",
                    },
                    "needs": ["Carry three sold-out August weeks cleanly and give Naomi Delgado the send-off she earned on August 24"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp London fighter's grin watching Finch pay thirty-five pounds just to stare down their bare boards.",
                    "whole_life_pressure": "Harriet Benton already requested a Sunday August 29 closing meeting about South Bank.",
                    "sensory_perceptions": {
                        "sight": "Daniel smiling grimly as Finch exits the foyer doors.",
                        "hearing": "Stagehands resetting Callum's sideways chair for tonight's sold-out evening show.",
                        "touch_and_kinesthetics": "Warm brass armrest near the apron.",
                        "smell": "Timber polish and rain-washed air off Grindlay Street.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 134 clashing with Finch outside Harriet Benton's South Bank office."],
                    "emotions": {
                        "surface_emotion": "fierce_dry_amusement",
                        "hidden_underlying_emotion": "sharp_strategic_focus_on_october_south_bank_without_naomi",
                    },
                    "needs": ["Keep August box office humming at capacity and plan South Bank cleanly with Harriet and Martha"],
                    "intentions": "Confirm tonight's 100% evening sellout sheet with Moira MacLeod.",
                    "internal_monologue": "King's Theatre grossed double and Alistair still walked four blocks north on a Thursday afternoon because raw spruce shook his room. Bring on October.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Bittersweet, electric focus realizing she has less than three weeks left on this Scottish deck before directing Chicago September 1.",
                    "whole_life_pressure": "Reviewing lighting ground-plans for her Chicago storefront opening during Edinburgh afternoons between shows.",
                    "sensory_perceptions": {
                        "sight": "Her Chicago director's binder open beside her Edinburgh prompt script in the dressing room.",
                        "hearing": "Rafael warming up his voice lightly down the stone corridor.",
                        "touch_and_kinesthetics": "Worn pencil balanced cleanly across her knuckles.",
                        "smell": "Stage makeup, hot tea, and wet Scottish wind.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Beat 66 stepping onto Beat 1's worn white spike tape and breaking Rafael's three-count groove."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_drive",
                        "hidden_underlying_emotion": "deep_fierce_affection_for_the_company_she_is_about_to_leave_cleanly",
                    },
                    "needs": ["Give every ounce of fire across her remaining three Edinburgh weeks and hand the closing four nights smoothly to Simone, Hannah, Callum, and Rafael"],
                    "intentions": "Play every single August performance at full razor edge until her final bow Tuesday August 24.",
                    "internal_monologue": "Three more weeks of stealing Rafael's diagonal on Scottish spruce, then Heathrow to O'Hare and my own rehearsal room on September first. Nobody ever leaves a company cleaner than this.",
                    "offscreen_activity": "Balances Edinburgh matinees and evenings with afternoon prep for her September 1 Chicago directing residency.",
                },
            ],
        },
        "screenplay_beat": {"script": script187},
        "player_handoff": {
            "active_dilemma": "Alistair Finch departed unbroken toward October West End, naming Naomi Delgado's August 25 Chicago exit as their next test; three blazing weeks pass to Tuesday night, August 24.",
            "prompt": "Advance nineteen days across a sold-out Edinburgh run to Tuesday night, August 24, at 11:10 PM BST backstage on the Royal Lyceum Sitka spruce deck for Naomi Delgado's earned farewell before her morning flight to Chicago.",
        },
    }

    # =========================================================================
    # BEAT 188: Tue Aug 24, 2027 - 22:10:00Z (+19d 7h 10m from Beat 187; 11:10 PM BST)
    # Royal Lyceum Theatre Mainstage, Edinburgh (after Naomi's final performance!).
    # NAOMI DELGADO'S EARNED FAREWELL & CLEAN AUGUST 25 CHICAGO HANDOFF!
    # Paying off Beat 161/162's exact promise without cheap sentimentality:
    # After 4 roaring sold-out weeks, Naomi finishes her final Royal Lyceum bow
    # before her 7:00 AM Heathrow-O'Hare flight to open her Sept 1 Chicago
    # directing residency! She passes the final closing-week deputy sheet back
    # to Simone, Hannah, Rafael, and Callum; teases Rafael dryly about Beat 66's
    # diagonal doorframe; Martha (who once tried to bury Naomi's billing in Beat 129!)
    # admits Chicago is lucky to steal a Co-Op alumna; real felt loss acknowledged!
    # =========================================================================
    p188 = (
        "Nineteen days later across three roaring sold-out Edinburgh weeks, on Tuesday night August 24 at "
        "11:10 PM BST on the quiet, work-lit Sitka spruce deck of the Royal Lyceum thirty minutes after Naomi "
        "Delgado's final festival curtain call, I stand beside Simone, Rafael, Hannah Doyle, Callum Reid, "
        "Claire, Daniel, Tessa, and Martha Rosen as Naomi slings her packed Chicago canvas bag over one "
        "shoulder ahead of her dawn Heathrow-to-O'Hare flight to open her September first directing residency. "
        "Watching Naomi hand the closing four-night schedule sheet cleanly back to Simone and Hannah, rib "
        "Rafael dryly about guarding Beat Sixty-Six's doorframe diagonal, and catch Martha Rosen actually "
        "smiling as she owns up to trying to bury Naomi's marquee back in April, I refuse melodramatic "
        "farewell speeches and speak to her plain as one director to another: "
        '"No violins, Naomi; you walked onto St. Mark\'s worn white spike tape last December refusing comp '
        "tickets because you would not play anybody's copycat, and you leave Scotland tonight with four "
        "sold-out weeks in your pocket and your own Chicago company opening in eight days. Losing your "
        "blade off our floor leaves a real hole for autumn, and nobody here is pretending otherwise. Keep "
        "one clean rule when you open your first Chicago rehearsal room September first: leave the door "
        "unlatched, let your actors argue with your punctuation, and ring us when you need a bare wooden "
        'chair shipped west. Fly safe, Director Delgado."'
    )
    script188 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - NIGHT",
        "",
        "11:10 PM BST. One work-lamp glows over Ewan's scuffed Sitka spruce deck and white spike tape. Naomi Delgado slings a packed canvas bag across her shoulder, sliding the closing four-night rotating deputy sheet neatly into Simone's and Hannah's hands beside Rafael, Callum, Claire, Daniel, Tessa, Martha, and Julian.",
        "",
        "NAOMI",
        f"""Four full Edinburgh weeks logged clean, Claire: zero missed cues, ninety-eight-point-six percent average so far, and tomorrow morning's seven AM flight puts me in Chicago tech Thursday afternoon for September first. Rafael, guard my diagonal doorframe through Sunday bows; if you slide soft into Simone's porch rhythm just because I left, I am flying back to heckle Row Four. {sc("M", "person_or_agent", "npc_naomi", 75, {"emotional": "sharp_territorial_heat -> luminous_earned_sovereign_farewell", "social_relational": "completed_august_25_edinburgh_to_chicago_handoff_cleanly_as_incoming_chicago_director"}, "Naomi Delgado completed her four-week Edinburgh commitment and handed closing week cleanly to the ensemble")}""",
        "",
        "RAFAEL",
        "Keep your Chicago heckling west of Lake Michigan, Delgado. Walking onto white spike tape without you challenging my breath count every Tuesday is going to feel way too polite. Go tear up Illinois.",
        "",
        "Martha Rosen steps forward briskly, gripping Naomi's forearm once with blunt, unvarnished Manhattan respect.",
        "",
        "MARTHA",
        f"""Back in April when Clause Four froze my fees, I tried to push your name under Simone's airport arrival, Naomi, and you tore my head off in daylight. Thank God you did. Chicago does not realize how sharp a director it just hired. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "acute_cross_default_alarm -> warm_unsentimental_producer_respect"}, "Martha Rosen honored Naomi Delgado's departure with blunt candid respect")}""",
        "",
        "JULIAN",
        "No violins, Naomi; you walked onto St. Mark's worn white spike tape last December refusing comp tickets because you would not play anybody's copycat, and you leave Scotland tonight with four sold-out weeks in your pocket and your own Chicago company opening in eight days. Losing your blade off our floor leaves a real hole for autumn, and nobody here is pretending otherwise. Keep one clean rule when you open your first Chicago rehearsal room September first: leave the door unlatched, let your actors argue with your punctuation, and ring us when you need a bare wooden chair shipped west. Fly safe, Director Delgado.",
        "",
        "Simone folds Naomi into one crisp, genuine embrace beside the white spike tape before stepping back with dry, shining eyes.",
        "",
        "SIMONE",
        "Four nights left on Grindlay Street, Naomi; Hannah, Callum, Rafael, and I will hold every last seat clean through Sunday. Dial into Sunday afternoon's audit from Chicago so Graham Whitaker can send your profit-share cheque west.",
        "",
        "NAOMI",
        "Count on it, Deputy Baptiste. Goodnight, Edinburgh; leave the spruce standing for autumn.",
    ])

    beat188 = {
        "turn_metadata": {
            "beat_id": 188,
            "scene_title": "Naomi Delgado's Final Lyceum Bow",
            "location_id": "loc_royal_lyceum_stage",
            "in_world_timestamp": "2027-08-24T22:10:00Z",
            "in_world_day_label": "Tuesday, Aug 24, 2027 | 11:10 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "19 days 7 hours 10 minutes",
            "calendar_check": "Advances monotonically +19d 7h 10m from Beat 187 (Thu Aug 5 15:00:00Z -> Tue Aug 24 22:10:00Z; Tuesday 11:10 PM BST Edinburgh).",
            "why_cut_here": "Pays off Naomi Delgado's entire Beat 66 -> Beat 129 -> Beat 162 arc with unsentimental dignity, honors Martha's blunt apology for April's billing clash, and preserves the real emotional and structural cost of losing Naomi to Chicago ahead of Season 4.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi wants a clean, unsentimental handoff after keeping every promise to Edinburgh; the company honors her exit honestly without pretending she is easily replaced.",
                    "what_if_they_fail": "Sentimental denial masks the real ensemble hole awaiting them in October.",
                    "why_now": "11:10 PM Tuesday August 24, eight hours before Naomi's morning flight to O'Hare.",
                },
                "value_charge_flip": "five_lead_ensemble: full_quintet -> bittersweet_quartet_celebrating_earned_graduation",
                "active_opposition_and_clock": "Four closing Edinburgh nights (Aug 25-29) carried by the folded quartet schedule; Sunday closing audit and Harriet Benton's Season 4 folders.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: True non-coercive ensemble governance means your strongest peers eventually graduate into leading their own rooms elsewhere. SHOULD: Celebrate Naomi's earned departure in Chicago while owning the real gap she leaves behind.",
            "pressure_and_dilemma": "Hold the final four nights of Edinburgh cleanly without Naomi and prepare to confront Season 4's South Bank transfer as a quartet needing a new peer.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone and Julian share quiet mutual pride watching Naomi step into directing cleanly.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Naomi retains her full equal 40% profit-share point for Sunday's audited closing distribution.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "98.6% festival average through Week 3.5; final four nights fold cleanly into extra Winter Quarters matinees as planned in Beat 162.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Naomi's Beat 162 August 25 Chicago handoff executes cleanly on open Equity record.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "98.6% cumulative ticket receipts guarantee massive net surplus ahead of Sunday's closing audit.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "She fulfilled four full weeks at the Royal Lyceum at 98.6% average capacity and handed closing week cleanly to Simone, Hannah, Callum, and Rafael",
                        "Her equal share of the 40% Edinburgh Touring Profit-Share Pool distributes Sunday afternoon",
                    ],
                    "falsely_believes": [
                        "The closing Sunday audit will simply wrap Edinburgh quietly without launching a whole new London broadcasting dilemma",
                    ],
                    "hides": [
                        "Fierce quiet lump in her chest leaving the finest ensemble floor she has ever stood on",
                    ],
                    "must_not_know": [
                        "That Harriet Benton is bringing a £450,000 international live-capture offer to Sunday's green room",
                    ],
                    "nested_tom": [
                        "Naomi believes Julian calling her 'Director Delgado' was the truest peer salute he could ever offer",
                    ],
                },
            },
            "cause_and_effect": "Three sold-out weeks bring Naomi cleanly to her Beat 162 August 25 Chicago handoff -> Because of that, she passes the final four-night schedule cleanly to Simone, Hannah, Rafael, and Callum with Martha's candid blessing -> Irreversible consequence: the quartet carries Edinburgh's closing four nights while facing the honest void of Naomi's exit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Weeps sentimentally as if she always loved Naomi.",
                    "original_chosen_reaction": "Bluntly recalls trying to bury Naomi's billing back in April and thanks her dryly for tearing her head off in daylight.",
                    "new_light_reframe": "Pays off Martha's Season 3 growth with authentic New York producer grit.",
                    "voice_fingerprint_check": "Unmistakable Martha Rosen bluntness ('I tried to push your name under Simone's airport arrival... Thank God you did').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Bittersweet, proud quiet realizing his former standby is stepping onto a plane to direct her own theater.",
                    "whole_life_pressure": "Four closing nights left before Sunday's audit and Harriet Benton's autumn proposals.",
                    "sensory_perceptions": {
                        "sight": "Naomi's worn canvas bag slung cleanly across her shoulder beside white spike tape.",
                        "hearing": "Rafael laughing dryly at Naomi's doorframe warning.",
                        "touch_and_kinesthetics": "Warmth of the wooden stage floor under his boots.",
                        "smell": "Resinous Sitka spruce and night rain off Grindlay Street.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 66 hearing Naomi tell Rafael to play the silence after he moves, not before."],
                    "emotions": {
                        "surface_emotion": "warm_unsentimental_pride",
                        "hidden_underlying_emotion": "honest_ache_losing_her_razor_edge_from_the_rehearsal_room",
                    },
                    "needs": ["See Naomi safely onto her morning flight and carry the closing four nights with Simone, Hannah, Callum, and Rafael"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Electric mix of farewell ache and fearless readiness for Chicago.",
                    "whole_life_pressure": "5:00 AM cab to Edinburgh Airport for the Heathrow-O'Hare connection.",
                    "sensory_perceptions": {
                        "sight": "All four peers smiling without a trace of bitterness beneath the single work-lamp.",
                        "hearing": "Julian calling her Director Delgado cleanly across the raw wood.",
                        "touch_and_kinesthetics": "Heavy canvas strap resting familiar across her collarbone.",
                        "smell": "Scottish timber and cool late-August mist.",
                        "taste": "Dry honey tea.",
                    },
                    "triggered_memories": ["Beat 161 realizing she did not have to choose between Edinburgh and directing Chicago."],
                    "emotions": {
                        "surface_emotion": "luminous_earned_sovereign_farewell",
                        "hidden_underlying_emotion": "profound_gratitude_for_a_room_that_never_caged_her",
                    },
                    "needs": ["Get four hours of sleep before her airport cab and call in for Sunday's profit-share audit"],
                    "intentions": "Walk out the Grindlay Street stage door with her head high toward Chicago.",
                    "internal_monologue": "Four sold-out Scottish weeks, Martha Rosen admitting I was right, and Julian calling me Director Delgado. Not a single regret left on this spruce.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic anticipation drafting two historic Season 4 folders on London's South Bank.",
                    "whole_life_pressure": "Boarding the Friday train north to Edinburgh to present both offers cleanly on Closing Sunday.",
                    "sensory_perceptions": {
                        "sight": "National Theatre's Lyttelton October Repertory Transfer contract beside a £450,000 European/UK Prestige Live-Capture Broadcast term sheet.",
                        "hearing": "Evening riverboats moving past the South Bank terraces.",
                        "touch_and_kinesthetics": "Heavy navy folders stacked neatly inside her leather attaché.",
                        "smell": "Fresh printer ink and Thames air.",
                        "taste": "Dry white wine.",
                    },
                    "triggered_memories": ["Beat 185 watching 650 people hold eight seconds of unbroken stillness on Opening Night."],
                    "emotions": {
                        "surface_emotion": "crisp_institutional_vision",
                        "hidden_underlying_emotion": "keen_curiosity_how_julian_and_daniel_will_react_to_cameras_inside_a_bare_room",
                    },
                    "needs": ["Deliver both South Bank transfer and the £450K live-capture offer in open daylight on Sunday August 29"],
                    "intentions": "Wait respectfully until Closing Sunday's afternoon audit finishes before opening both folders in the Royal Lyceum green room.",
                    "internal_monologue": "Lyttelton in October right across the Thames from Alistair Finch, plus four hundred fifty thousand pounds from Thames Broadcast and Nordic Art-House to film three live nights. Daniel is going to hit the ceiling, and Martha is going to see five years of guild endowment.",
                    "offscreen_activity": "Finalizes National Theatre South Bank's October repertory transfer contract and reviews the £450,000 international live-capture offer ahead of Sunday's closing meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": script188},
        "player_handoff": {
            "active_dilemma": "Naomi Delgado stepped cleanly out toward O'Hare and Chicago September 1; the quartet carries the first closing-week performance tomorrow before a quiet night off Victoria Street.",
            "prompt": "Advance twenty-four hours and fifty minutes to Wednesday night, August 25, at 11:59 PM BST inside Julian and Simone's Old Town flat after the first closing-week show without Naomi for Consensual Adult Intimacy Sequence #2.",
        },
    }

    return [(p185, beat185), (p186, beat186), (p187, beat187), (p188, beat188)]


def build_chunk_14_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 189-192: Quiet After O'Hare (Adult Intimacy #2), The Clean Ledger (Profit Share & Recoupment), Across the Thames and Through the Lens (Season 4 Hooks), Nine-Fifteen on Scottish Spruce (Season 3 Finale)."""

    # =========================================================================
    # BEAT 189: Wed Aug 25, 2027 - 22:55:00Z (+1d 0h 45m from Beat 188; 11:55 PM BST)
    # Julian & Simone's Old Town Stone Flat, Victoria Street, Edinburgh.
    # CONSENSUAL ADULT INTIMACY SEQUENCE #2 (50% Soft-Erotic Literary Prose / 50% Fade-to-Black)
    #   - Honors trg_offstage_parity_vow after Naomi Delgado's morning departure
    #     to Chicago and the quartet's first folded closing-week performance!
    #   - Beat 64's spare brass key rests beside Beat 124's filled stitched
    #     notebook on the narrow pine table; real vulnerability about returning
    #     to two cities and Harriet Benton's Sunday meeting ahead.
    #   - ZERO banned clichés, ZERO "bare [body part]", >=80% dialogue ratio!
    # =========================================================================
    p189 = (
        "Nearly twenty-five hours later on Wednesday night, August 25, at 11:55 PM BST inside our quiet "
        "Old Town stone flat hours after seeing Naomi Delgado off toward O'Hare and watching Simone, "
        "Hannah, Callum, and Rafael carry our first closing-week performance cleanly on the folded four-"
        "person schedule, I lock the heavy timber door against drifting Scottish mist, switch my phone "
        "completely off, and set Beat One-Twenty-Four's full stitched notebook beside her Beat Sixty-Four "
        "spare brass key on the pine table under one warm bedside lamp. Stepping across the wooden boards "
        "where Simone unpins her dark hair beside the narrow stone hearth in a soft ivory linen slip, I "
        "honor our Offstage Parity Rule completely without pretending Sunday's closing curtain does not "
        "scare me a little: "
        '"Phone dark, your Grove Street key beside Hannah\'s filled notebook, and Naomi already landed in '
        "Chicago. Tell you the quiet truth under our rule before I touch you, Simone: tonight watching the "
        "four of you fold into that extra Winter Quarters balance without missing a heartbeat felt "
        "magnificent, and yet knowing Sunday night packs this flat up and puts an ocean back between "
        "London and Manhattan makes my chest ache. Whatever Harriet Benton puts on our table Sunday "
        "afternoon, I do not want to spend autumn living out of airport terminals away from you. Right now "
        'leave Sunday outside the latch and come close to me."'
    )
    script189 = "\n".join([
        "INT. EDINBURGH OLD TOWN FLAT - VICTORIA STREET - NIGHT",
        "",
        "11:55 PM BST. Late-August mist drifts past tall stone windows. One warm lamp glows over Beat 64's brass key and Beat 124's full stitched notebook on the pine table. Julian powers his phone off as Simone unpins her dark hair beside the hearth in a soft ivory linen slip.",
        "",
        "JULIAN",
        f"""Phone dark, your Grove Street key beside Hannah's filled notebook, and Naomi already landed in Chicago. Tell you the quiet truth under our rule before I touch you, Simone: tonight watching the four of you fold into that extra Winter Quarters balance without missing a heartbeat felt magnificent, and yet knowing Sunday night packs this flat up and puts an ocean back between London and Manhattan makes my chest ache. Whatever Harriet Benton puts on our table Sunday afternoon, I do not want to spend autumn living out of airport terminals away from you. Right now leave Sunday outside the latch and come close to me. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "warm_unsentimental_pride -> deeply_grounded_unguarded_devotion"}, "Julian spoke plainly about not wanting an ocean between them under Offstage Parity")}""",
        "",
        "Simone walks unhurriedly across the warm floorboards straight into his chest, resting both warm hands gently along the sides of his face.",
        "",
        "SIMONE",
        f"""You finally said it out loud without hiding behind a single schedule, Julian. Four weeks sharing one stone staircase and one kettle taught me the exact same truth: I do not want another winter of five-hour time gaps either. Whatever Harriet brings Sunday afternoon, we build autumn together as two grown partners, not two ships passing Heathrow. Now stop talking about airports and kiss me slow. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_unguarded_sensual_closeness -> radiant_unarmored_partnership", "social_relational": "committed_to_building_autumn_together_with_julian_on_equal_adult_terms"}, "Simone met Julian's candor with complete unarmored partnership and physical closeness")}""",
        "",
        "Her mouth meets his warm and unhurried, lips parting softly beneath his deep kiss as Julian's palms glide slowly down smooth linen along her waist and shoulders.",
        "",
        "SIMONE",
        "Stay close right here, Julian. Let me feel your hands warm against me and your breath steady along my neck while the whole street sleeps.",
        "",
        "His lips move softly from the corner of her mouth along her heated jawline to the quiet hollow beneath her ear and across her smooth collarbone. Her fingertips slip his dark cotton shirt open across his chest, gliding warm over his skin as quiet breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm on my throat until morning mist clears off the roofs. Come to bed with me.",
        "",
        "Warm palms ease the soft ivory strap gently off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the bedside lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat189 = {
        "turn_metadata": {
            "beat_id": 189,
            "scene_title": "Quiet After O'Hare",
            "location_id": "edinburgh_old_town_flat",
            "in_world_timestamp": "2027-08-25T22:55:00Z",
            "in_world_day_label": "Wednesday, Aug 25, 2027 | 11:55 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 0 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d 0h 45m from Beat 188 (Tue Aug 24 22:10:00Z -> Wed Aug 25 22:55:00Z; Wednesday 11:55 PM BST Edinburgh).",
            "why_cut_here": "Delivers Chunk 14's second earned consensual adult intimacy sequence (50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black) honoring trg_offstage_parity_vow cleanly as Julian and Simone name their real adult commitment ahead of Closing Sunday's audit and Season 4's autumn leap.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want honest, unhurried closeness and real clarity about not spending another autumn split across Heathrow.",
                    "what_if_they_fail": "Leaving their transatlantic life unspoken lets institutional schedules dictate their private future again.",
                    "why_now": "11:55 PM Wednesday August 25, four days before Closing Sunday packs up their shared Edinburgh month.",
                },
                "value_charge_flip": "relational_future: transatlantic_distance -> chosen_adult_partnership_in_daylight",
                "active_opposition_and_clock": "Four closing nights remaining until Sunday August 29 closing audit and Harriet Benton's two Season 4 folders.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Four glorious weeks sharing one stone flat in Edinburgh end Sunday night unless they intentionally choose how to build autumn together. SHOULD: Name that truth plainly under Offstage Parity without hiding behind theater calendars.",
            "pressure_and_dilemma": "Balancing two sovereign artistic careers across New York and London without turning love into either sacrifice or logistics.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires at full relational maturity: phone powered dark beside Beat 64's key and Beat 124's full notebook as both choose autumn partnership openly.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Suppressed cleanly off company property overnight.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "First folded closing-week night without Naomi cleared spotless.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Four nights remain before the Edinburgh deputy compact completes its run.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Final four sold-out nights lock in audited profit for Sunday's closing release.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Naomi Delgado landed safely in Chicago to begin tech for September 1",
                        "Julian spoke plainly that he wants them building autumn together rather than separated across Heathrow",
                    ],
                    "falsely_believes": [
                        "Sunday's closing meeting with Harriet Benton is purely about a routine National Theatre South Bank transfer",
                    ],
                    "hides": [
                        "Deep, luminous certainty that sharing this quiet stone flat with Julian proved their parity outlives crisis",
                    ],
                    "must_not_know": [
                        "That Harriet Benton is also carrying a £450,000 international live-capture streaming offer that will test their belief in unrecorded live theater",
                    ],
                    "nested_tom": [
                        "Simone believes Julian's willingness to admit the ache of packing up Sunday proves complete emotional honesty",
                    ],
                },
            },
            "cause_and_effect": "Naomi's smooth departure and the quartet's first closing-week triumph remind Julian and Simone that their shared Edinburgh month ends Sunday -> Because of that, Julian voices his desire to build autumn together unadorned under Offstage Parity -> Irreversible consequence: both enter Closing Sunday rooted in unshakeable adult partnership before Season 4's twin dilemmas land.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Promises to give up her own career projects to follow Julian anywhere.",
                    "original_chosen_reaction": "Matches his candor with clear-eyed parity ('we build autumn together as two grown partners, not two ships passing Heathrow') and draws him cleanly into slow, unhurried intimacy.",
                    "new_light_reframe": "Honors Season 1-3's core relational theme: genuine closeness requires two whole sovereign adults.",
                    "voice_fingerprint_check": "Grounded, radiant Simone cadence ('Four weeks sharing one stone staircase and one kettle taught me the exact same truth').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled warmth knowing he never has to guard a syllable inside this doorway again.",
                    "whole_life_pressure": "Four days left before Edinburgh Closing Sunday's audit and Harriet Benton's autumn proposals.",
                    "sensory_perceptions": {
                        "sight": "Soft ivory linen catching low bedside amber beside Beat 64's dull brass key.",
                        "hearing": "Quiet Edinburgh midnight hush beyond wet glass.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms framing his face and smooth fabric gliding under his hands.",
                        "smell": "Rain mist, woodsmoke from neighboring chimneys, and warm skin.",
                        "taste": "Warm lips and quiet breath.",
                    },
                    "triggered_memories": ["Beat 13 laying down the Offstage Parity Rule in his Hell's Kitchen loft nine months ago."],
                    "emotions": {
                        "surface_emotion": "deeply_grounded_unguarded_devotion",
                        "hidden_underlying_emotion": "serene_certainty_that_real_belonging_outlasts_control",
                    },
                    "needs": ["Hold Simone close through the quiet midnight before Closing Week finishes"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unguarded softness paired with bright, steady clarity.",
                    "whole_life_pressure": "Four final Lyceum performances through Sunday night.",
                    "sensory_perceptions": {
                        "sight": "Beat 124's full stitched notebook sitting closed beside her brass house key.",
                        "hearing": "Julian's steady breath warming beside her ear.",
                        "touch_and_kinesthetics": "Warm mouth tracing her jawline and smooth collarbone, steady hands at her waist.",
                        "smell": "Clean cotton, Scottish rain, and warm skin.",
                        "taste": "Soft warmth of his kiss.",
                    },
                    "triggered_memories": ["Beat 127 closing the Montreal laptop in falling Quebec snow."],
                    "emotions": {
                        "surface_emotion": "radiant_unarmored_partnership",
                        "hidden_underlying_emotion": "quiet_thrill_choosing_autumn_together_with_zero_armor_left",
                    },
                    "needs": ["Savor tonight completely before Sunday's closing ledger arrives"],
                    "intentions": "Guide Julian gently into the dark bedroom and switch the bedside lamp off.",
                    "internal_monologue": "One stone staircase, one kettle, zero brass lighter, and a man who finally speaks the whole truth without rehearsing it. Sunday can wait.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, quietly pleased precision auditing Royal Lyceum's final week receipts from his Threadneedle Street desk.",
                    "whole_life_pressure": "Boarding Saturday's King's Cross-Waverley train north to chair Closing Sunday's audit in person.",
                    "sensory_perceptions": {
                        "sight": "98.7% projected four-week capacity and £72,000 net touring surplus printed cleanly in black ink.",
                        "hearing": "Late City traffic humming outside his tall London office.",
                        "touch_and_kinesthetics": "Drafting Exception #2 unanimous early release deed for Julian's £35K and Daniel's £40K.",
                        "smell": "Fountain pen ink and crisp bond paper.",
                        "taste": "Dry sherry.",
                    },
                    "triggered_memories": ["Beat 156 promising Julian a proper Scotch on Threadneedle Street when charity books cleared spotless."],
                    "emotions": {
                        "surface_emotion": "crisp_fiduciary_satisfaction",
                        "hidden_underlying_emotion": "genuine_quiet_admiration_preparing_to_return_their_75k_early",
                    },
                    "needs": ["Certify the £28,800 equal profit-share pool and execute Exception #2 cleanly Sunday afternoon"],
                    "intentions": "Bring six printed profit-share vouchers and the unanimous Exception #2 recoupment release straight to Edinburgh.",
                    "internal_monologue": "Ninety-eight-point-seven percent, seventy-two thousand net profit, zero charity claims, and twenty-eight thousand eight hundred split equally six ways. Exception Two was written for moments exactly like Sunday.",
                    "offscreen_activity": "Finalizes the audited Edinburgh closing accounts (£72K net surplus, £28.8K 40% profit pool) and drafts the unanimous Exception #2 recoupment release deed for Julian and Daniel.",
                },
            ],
        },
        "screenplay_beat": {"script": script189},
        "player_handoff": {
            "active_dilemma": "Closing Week fades smoothly toward Sunday afternoon, August 29, when Graham Whitaker arrives in Edinburgh with the final festival audit, profit-share cheques, and Exception #2.",
            "prompt": "Cut three days and sixteen and a half hours past the fade-to-black to Closing Sunday afternoon, August 29, at 4:30 PM BST inside the Royal Lyceum boardroom right after the final matinee.",
        },
    }

    # =========================================================================
    # BEAT 190: Sun Aug 29, 2027 - 15:30:00Z (+3d 16h 30m from Beat 189; 4:30 PM BST)
    # Royal Lyceum Theatre Boardroom, Edinburgh (FADE IN — Closing Sunday Afternoon!).
    # FULL FINANCIAL & TRIGGER CLOSURE IN BLACK INK!
    # 1. Audited 4-week Edinburgh average: 98.7% paid capacity -> £72,000 net
    #    touring profit after every union bill, Ewan's BECTU Scottish crew payroll,
    #    and City Council rigging bond cleared spotless!
    # 2. 40% Equal-Share Touring Profit-Share Pool (£28,800) splits cleanly 6 ways
    #    = £4,800 each across Simone, Naomi (live on screen from Chicago tech!),
    #    Rafael (remembering Beat 6's $400 checking account!), Hannah, Callum, Claire!
    # 3. Graham Whitaker invokes Exception #2 of trg_september_lockup_reciprocity_deed
    #    (unanimous written early release signed by Julian, Daniel, & Audit Chair)
    #    returning Julian's £35,000 and Daniel's £40,000 clean!
    # 4. INLINE STATE CHANGE RETIREMENTS #3, #4, #5:
    #    - trg_september_lockup_reciprocity_deed -> expired
    #    - trg_five_lead_deputy_rotation_compact -> expired
    #    - trg_edinburgh_national_repertoire_crucible -> expired
    # =========================================================================
    p190 = (
        "Cutting three days and sixteen and a half hours past the fade-to-black into bright Closing Sunday "
        "afternoon, August 29, at 4:30 PM BST inside the Royal Lyceum's wood-paneled boardroom right after "
        "our final sold-out matinee bows, sitting beside Simone, Rafael, Hannah Doyle, Callum Reid, Daniel, "
        "Claire, Tessa Byrne, Martha Rosen, Ewan MacAllister, Moira MacLeod, Gareth Price, Sir Malcolm "
        "Aldridge, and Graham Whitaker while Naomi Delgado joins beaming on screen from her Chicago tech "
        "table beside Greg Okafor in New York, I watch Graham Whitaker lay down the cleanest black-ink "
        "verdict of our lives: ninety-eight-point-seven percent four-week festival capacity, seventy-two "
        "thousand pounds audited net touring profit after every Scottish BECTU rigger and union bill cleared, "
        "twenty-eight thousand eight hundred pounds split equally six ways at four thousand eight hundred "
        "pounds each across Simone, Naomi, Rafael, Hannah, Callum, and Claire, AND Graham himself sliding "
        "across Exception Two's unanimous written release returning Daniel's forty thousand pounds and my "
        "thirty-five thousand pounds early with zero charity exposure left. Lifting my pen cleanly beside "
        "Daniel and Whitaker to sign the closing ledger across both oceans, I retire every completed Season "
        "Three compact in daylight: "
        '"Ninety-eight-point-seven percent across four August weeks, zero union bills owed, and seventy-two '
        "thousand audited net pounds in black ink: Graham Whitaker, I owe you that Threadneedle Street Scotch "
        "after all. Put your signature beside mine and Daniel's on Exception Two returning our seventy-five "
        "thousand clean, and hand Rafael, Simone, Naomi, Hannah, Callum, and Claire their four-thousand-eight-"
        "hundred-pound equal profit-share cheques right where Beat Six's four-hundred-dollar checking account "
        "can see them! Stamp all three completed compacts fulfilled in full and retired permanently on both "
        "union books, Gareth and Greg: the September Lock-Up Reciprocity Deed, the Five-Lead Edinburgh "
        "Deputy Compact, and our August Edinburgh Repertoire Crucible. Keep our Transatlantic Co-Op Charter "
        "and Offstage Parity alive; now let us go downstairs and hear what Harriet Benton brought up from "
        'London in those two navy folders."'
    )
    script190 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - BOARDROOM - LATE AFTERNOON",
        "",
        "FADE IN.",
        "",
        "4:30 PM BST / 10:30 AM CDT. Bright late-August sun fills dark wood. Graham Whitaker spreads audited closing vouchers across the table before Julian, Simone, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Martha, Ewan, Moira, Gareth, and Sir Malcolm while Naomi Delgado and Greg Okafor join live on screen.",
        "",
        "WHITAKER",
        f"""Closing Sunday audit certified spotless: four weeks at ninety-eight-point-seven percent paid capacity, every Scottish BECTU rigger and union invoice paid in full, yielding seventy-two thousand pounds net touring profit! Forty percent equal touring profit-share pool equals twenty-eight thousand eight hundred pounds: four thousand eight hundred pounds each wired cleanly to Simone, Naomi, Rafael, Hannah, Callum, and Claire! And since Royal Court's charity touring indemnity closes with zero claims and forty-three thousand two hundred surplus reserve, I hereby execute Exception Two alongside Julian and Daniel releasing your thirty-five thousand and forty thousand recoupment early today! {sc("M", "person_or_agent", "npc_whitaker", 50, {"emotional": "brusque_fiduciary_friction -> dry_vindicated_respect"}, "Graham Whitaker certified £72K net surplus, £4,800 equal profit-shares, and Exception #2 early release of £75K")}""",
        "",
        "Rafael holds up his audited four-thousand-eight-hundred-pound voucher, breaking into a bright, fierce grin toward Martha and Greg on screen.",
        "",
        "RAFAEL",
        f"""Four thousand eight hundred pounds in equal ownership beside five peers, zero Schedule Six cages, and my name still sitting clean above the title! Take that straight back to Beat Six's four hundred bucks! {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "radiant_fighting_pride -> deep_settled_sovereign_vindication"}, "Rafael collected his audited £4,800 equal profit-share proving open-ledger ownership paid real dividends")}""",
        "",
        "NAOMI (ON SCREEN)",
        "Four thousand eight hundred sterling hitting my Chicago account three days before my storefront premiere! Best closing audit I have ever dialed into, Graham!",
        "",
        "JULIAN",
        f"""Ninety-eight-point-seven percent across four August weeks, zero union bills owed, and seventy-two thousand audited net pounds in black ink: Graham Whitaker, I owe you that Threadneedle Street Scotch after all. Put your signature beside mine and Daniel's on Exception Two returning our seventy-five thousand clean, and hand Rafael, Simone, Naomi, Hannah, Callum, and Claire their four-thousand-eight-hundred-pound equal profit-share cheques right where Beat Six's four-hundred-dollar checking account can see them! Stamp all three completed compacts fulfilled in full and retired permanently on both union books, Gareth and Greg: the September Lock-Up Reciprocity Deed, the Five-Lead Edinburgh Deputy Compact, and our August Edinburgh Repertoire Crucible. Keep our Transatlantic Co-Op Charter and Offstage Parity alive; now let us go downstairs and hear what Harriet Benton brought up from London in those two navy folders. {sc("N", "rule_or_effect", "trg_september_lockup_reciprocity_deed", 100, {"activation_status": "active -> expired"}, "Unanimous Exception #2 written release signed by Julian, Daniel, and Graham Whitaker discharged £75K recoupment cleanly upon solvent closing, retiring trg_september_lockup_reciprocity_deed", trigger_id="trg_september_lockup_reciprocity_deed")} {sc("N", "rule_or_effect", "trg_five_lead_deputy_rotation_compact", 100, {"activation_status": "active -> expired"}, "Four-week Edinburgh rotating deputy run and Naomi's August 25 Chicago handoff completed unbroken, retiring trg_five_lead_deputy_rotation_compact", trigger_id="trg_five_lead_deputy_rotation_compact")} {sc("N", "rule_or_effect", "trg_edinburgh_national_repertoire_crucible", 100, {"activation_status": "active -> expired"}, "August 2027 Edinburgh International Festival twin-bill closed at 98.7% capacity with £72,000 net surplus, retiring trg_edinburgh_national_repertoire_crucible", trigger_id="trg_edinburgh_national_repertoire_crucible")}""",
        "",
        "GARETH",
        f"""Stamped at four-thirty-eight PM across Equity UK and Equity US: all three Season Three operational compacts fulfilled cleanly and retired permanently! Co-Op Charter holds active entering Year Two! {sc("M", "person_or_agent", "pc_julian", 50, {"financial_state": "35k_personal_savings_returned_clean_via_exception_two_and_broadway_director_fees_unfrozen"}, "Julian's £35,000 personal savings returned cleanly via Exception #2 unanimous release")}""",
        "",
        "DANIEL",
        "Forty grand back in my mortgage account, zero Mayfair first refusal on my desk, and Harriet Benton waiting in the green room with two thick navy folders. Let us see what London wants next.",
    ])

    beat190 = {
        "turn_metadata": {
            "beat_id": 190,
            "scene_title": "The Clean Ledger: Profit Share and Recoupment",
            "location_id": "royal_lyceum_boardroom_edinburgh",
            "in_world_timestamp": "2027-08-29T15:30:00Z",
            "in_world_day_label": "Sunday, Aug 29, 2027 | 4:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 16 hours 30 minutes",
            "calendar_check": "Advances monotonically +3d 16h 30m from Beat 189 (Wed Aug 25 22:55:00Z -> Sun Aug 29 15:30:00Z; Sunday 4:30 PM BST / 10:30 AM CDT).",
            "why_cut_here": "Pays off every remaining Season 3 financial and governance ledger item in exact black ink (98.7% capacity, £72K net surplus, £28.8K / £4,800 equal profit-share cheques across six artists, Graham Whitaker's lawful Exception #2 early release of £75K) and cleanly retires all three final Season 3 triggers ahead of Harriet Benton's Season 4 launchpad.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire transatlantic Co-Op wants audited closure of Edinburgh's ledger, equal profit-share payouts, and lawful release of Julian's and Daniel's subordinated £75,000.",
                    "what_if_they_fail": "Leaving any compact ambiguously open weakens institutional accountability entering Season 4.",
                    "why_now": "4:30 PM Closing Sunday August 29, right after the final matinee and before evening closing curtain.",
                },
                "value_charge_flip": "season_3_ledger: personal_sacrifice_and_debt_wall -> audited_72k_surplus_and_clean_release",
                "active_opposition_and_clock": "Harriet Benton waiting downstairs in the green room at 6:15 PM with two Season 4 folders that will split the company anew.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 3 staked personal savings, charity law, and equal profit-sharing against commercial scale. SHOULD: Audit every penny in daylight, pay every artist equally, and retire every completed Season 3 compact cleanly before opening the next door.",
            "pressure_and_dilemma": "Closing Season 3 cleanly proves the Co-Op model works, yet success immediately invites far larger institutional and commercial temptations downstairs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Remains active permanently into Season 4 as Julian and Simone close Edinburgh side by side.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Remains active into Year Two; open-book profit-sharing distributes £28,800 equally across six artists.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "FULFILLED IN FULL & EXPIRED EXPLICITLY: August 2027 Edinburgh International Festival twin-bill completed at 98.7% capacity with £72,000 net surplus.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "FULFILLED IN FULL & EXPIRED EXPLICITLY: Four-week Edinburgh rotating deputy schedule and Naomi's August 25 Chicago handoff executed unbroken.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "FULFILLED IN FULL & EXPIRED EXPLICITLY: Unanimous Exception #2 written release signed by Julian, Daniel, and Graham Whitaker returning £75,000 early with zero charity exposure.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Edinburgh closed at 98.7% yielding £72,000 net surplus and £4,800 equal profit-share cheques across six artists",
                        "Julian's £35K and Daniel's £40K released cleanly via Exception #2",
                    ],
                    "falsely_believes": [
                        "Harriet Benton's two green-room folders are purely a straightforward autumn South Bank run",
                    ],
                    "hides": [
                        "Fierce quiet pride calling his mother tonight to tell her equal ownership beat Alistair Finch's cage",
                    ],
                    "must_not_know": [
                        "That Harriet Benton's second folder carries a £450,000 live-capture streaming deal about to ignite a fierce fight between Daniel and Martha",
                    ],
                    "nested_tom": [
                        "Rafael believes Naomi Delgado is going to frame her £4,800 Co-Op voucher right beside her Chicago director's desk",
                    ],
                },
            },
            "cause_and_effect": "Four weeks at 98.7% capacity generate £72,000 audited net surplus with zero charity claims -> Because of that, Whitaker distributes £4,800 equal profit-shares to all six artists, executes Exception #2 returning £75K to Julian and Daniel, and both unions retire all three final Season 3 compacts cleanly -> Irreversible consequence: the Co-Op walks downstairs solvent and debt-free straight into Harriet Benton's Season 4 crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Turns sentimental and hugs Julian after reading the numbers.",
                    "original_chosen_reaction": "Cites exact sterling figures down to the hundred and executes Exception #2 purely because zero charity claims remain—making his respect feel earned to the bone.",
                    "new_light_reframe": "Rewards long-term continuity by using the exact Exception #2 clause planted back in Beat 148.",
                    "voice_fingerprint_check": "Exact Threadneedle Street charity-audit cadence ('since Royal Court's charity touring indemnity closes with zero claims and forty-three thousand two hundred surplus reserve, I hereby execute Exception Two').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded lightness signing Exception #2 knowing neither his £35K nor Daniel's £40K ever broke charity trust.",
                    "whole_life_pressure": "Final Edinburgh evening performance in three hours, plus Harriet Benton waiting downstairs.",
                    "sensory_perceptions": {
                        "sight": "Six crisp £4,800 equal vouchers fanned across dark Edinburgh boardroom wood.",
                        "hearing": "Naomi laughing bright across the Chicago video link.",
                        "touch_and_kinesthetics": "Heavy fountain pen moving smoothly across Graham Whitaker's clean vellum release.",
                        "smell": "Polished oak and warm late-August breeze off Grindlay Street.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 113 emptying £35,000 of personal savings in January without knowing if he would ever see a pound back."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_completion",
                        "hidden_underlying_emotion": "sharp_alert_curiosity_about_harriets_two_navy_folders_downstairs",
                    },
                    "needs": ["Step downstairs into the green room and hear Harriet Benton's autumn proposals in full daylight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant, grounded self-respect holding real equal profit-share ink without having bowed once to Finch.",
                    "whole_life_pressure": "Closing evening performance in three hours; flying home to New York Tuesday morning.",
                    "sensory_perceptions": {
                        "sight": "Four thousand eight hundred pounds stamped cleanly beside his own name.",
                        "hearing": "Greg Okafor clapping once dryly from Manhattan.",
                        "touch_and_kinesthetics": "Crisp paper cheque folded safely into his jacket pocket.",
                        "smell": "Warm wood and coffee.",
                        "taste": "Sweet relief.",
                    },
                    "triggered_memories": ["Beat 6 telling Julian he had four hundred bucks in his checking account."],
                    "emotions": {
                        "surface_emotion": "deep_settled_sovereign_vindication",
                        "hidden_underlying_emotion": "fierce_excitement_for_whatever_season_four_brings_to_london",
                    },
                    "needs": ["Hear Harriet Benton's South Bank offer and deliver one unforgettable final Edinburgh night"],
                    "intentions": "Follow Julian, Simone, and Daniel straight down to the green room.",
                    "internal_monologue": "Four hundred dollars in November to four thousand eight hundred equal profit share in Scotland without kissing Alistair Finch's ring. Worth every bruised knee.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, coiled anticipation seated downstairs in the Royal Lyceum green room with two thick navy folders.",
                    "whole_life_pressure": "Her South Bank executive board AND Thames Broadcast/Nordic Art-House want a framework answer within 45 days.",
                    "sensory_perceptions": {
                        "sight": "Two matching navy National Theatre folders resting squarely on the green-room oak.",
                        "hearing": "Footsteps descending the stone staircase from the boardroom.",
                        "touch_and_kinesthetics": "Silver spectacles adjusted cleanly.",
                        "smell": "Strong black tea and backstage timber.",
                        "taste": "Dry Earl Grey.",
                    },
                    "triggered_memories": ["Beat 130 doubting whether an open-ledger Co-Op could survive post-Easter softness."],
                    "emotions": {
                        "surface_emotion": "poised_institutional_command",
                        "hidden_underlying_emotion": "genuine_excitement_testing_whether_live_bare_boards_can_survive_global_cameras",
                    },
                    "needs": ["Lay both the October South Bank Lyttelton transfer and the £450,000 live-capture dilemma cleanly onto the Co-Op table"],
                    "intentions": "Present both folders plainly without hiding the sharp artistic tension inside Folder Two.",
                    "internal_monologue": "They proved independent governance beats billionaire patronage. Now let us see how their open republic handles the National Theatre Lyttelton across the river from Alistair Finch AND four hundred fifty thousand pounds of global live-capture cameras.",
                    "offscreen_activity": "Waits in the Royal Lyceum green room with two signed South Bank folders ready to ignite Season 4.",
                },
            ],
        },
        "screenplay_beat": {"script": script190},
        "player_handoff": {
            "active_dilemma": "All five Season 3 operational compacts are fulfilled and retired cleanly in black ink; Harriet Benton waits downstairs in the green room with two navy folders launching Season 4.",
            "prompt": "Advance one hour and forty-five minutes to 6:15 PM BST inside the Royal Lyceum green room as Harriet Benton opens both Season 4 folders before the company.",
        },
    }

    # =========================================================================
    # BEAT 191: Sun Aug 29, 2027 - 17:15:00Z (+1h 45m from Beat 190; 6:15 PM BST)
    # Royal Lyceum Theatre Green Room, Edinburgh (3 hours before Beat 192 ghost light!).
    # SEASON 4 LAUNCHPAD — PLANTING 2 CRISP, GROUNDED SEASON 4 TRIGGERS!
    # Harriet Benton lays two thick navy folders on the green-room oak before
    # Julian, Simone, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Martha, Gareth:
    # 1. Folder One (`trg_south_bank_autumn_repertory_transfer`): National Theatre
    #    South Bank's October-December 2027 Lyttelton Repertory Transfer pairing
    #    Winter Quarters & The Glass Porch directly across the Thames from Alistair
    #    Finch & Peter Halvorsen's October Duke of York's Hargrave run, requiring
    #    the quartet to integrate a new peer co-lead after Naomi's Chicago move
    #    without reverting to star hierarchy while St. Mark holds >=90%!
    # 2. Folder Two (`trg_live_capture_broadcast_rights_dilemma`): £450,000 global
    #    prestige live-capture & international streaming offer (Thames Broadcast &
    #    Nordic Art-House Consortium via NT Live & Katrin Lindstrom's European
    #    producer!) to film three live South Bank nights—enough to endow the Co-Op
    #    Guild for five years, YET sparking sharp immediate friction as Daniel
    #    erupts against putting streaming cameras inside an unrecorded live room
    #    while Martha snaps that turning down £450K endowment is madness!
    # Julian binds both folders to open Season 4 Co-Op rules cleanly!
    # =========================================================================
    p191 = (
        "An hour and forty-five minutes later at 6:15 PM BST inside the Royal Lyceum green room ahead of "
        "our final Edinburgh evening curtain, Harriet Benton lays two thick navy South Bank folders squarely "
        "across the table before Simone, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, "
        "Martha Rosen, Gareth Price, and me. Folder One offers National Theatre South Bank's October-through-"
        "December Lyttelton Repertory Transfer opening across the Thames the exact week Alistair Finch and "
        "Peter Halvorsen open Duke of York's, requiring our quartet to bring in a new peer co-lead cleanly "
        "without star hierarchy now that Naomi Delgado directs Chicago; Folder Two drops a four-hundred-"
        "fifty-thousand-pound international live-capture and global streaming offer from Thames Broadcast "
        "and Nordic Art-House Consortium, brokered via NT Live and Katrin Lindstrom's European producer, to "
        "film three live South Bank nights. Instantly the room splits raw as Martha snaps that four hundred "
        "fifty thousand pounds endows our Co-Op Guild for five years while Daniel explodes that putting "
        "streaming cameras inside bare timber turns unrepeatable live silence into a frozen museum relic "
        "and Simone asks coldly who owns final cut on our three-count breath. Refusing to decide either "
        "folder alone, I plant both Season Four covenants cleanly into Equity minutes before tonight's "
        "final curtain: "
        '"Nobody signs a single camera clause or autumn cast list in haste tonight, Martha and Daniel. Log '
        "both proposals straight into our open Season Four docket, Gareth and Harriet. First, accept South "
        "Bank's October Lyttelton Repertory Transfer in principle under our Co-Op Charter: we meet Alistair "
        "Finch and Peter Halvorsen across the Thames in October, and our four remaining leads elect and "
        "audition Naomi's peer successor openly on white spike tape with zero star casting while St. Mark "
        "holds ninety percent. Second, lock this four-hundred-fifty-thousand-pound Live-Capture Broadcast "
        "Rights Dilemma under a forty-five-day unanimous ensemble, playwright, and dual-union ratification "
        "clock: zero editorial cuts, zero camera interference with live audience sightlines, equal global "
        "residuals across every actor and stage manager, and if Daniel or any single lead says cameras kill "
        'the room, we walk away from every penny. Tonight we play our closing show on live wood first."'
    )
    script191 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - GREEN ROOM - EARLY EVENING",
        "",
        "6:15 PM BST. Evening light crosses two navy National Theatre folders on the scarred oak table. Harriet Benton faces Julian, Simone, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Martha, and Gareth Price.",
        "",
        "HARRIET",
        f"""Folder One: National Theatre South Bank offers your twin-bill the Lyttelton mainstage October through December, opening the exact week Alistair Finch and Peter Halvorsen launch Hargrave across the Thames at Duke of York's, meaning your quartet must integrate a new peer co-lead cleanly after Naomi's Chicago move. Folder Two: Thames Broadcast and Nordic Art-House Consortium, joined by Katrin Lindstrom's European producer, just offered four hundred fifty thousand pounds for global theatrical live-capture and streaming rights across three South Bank performances. {sc("M", "person_or_agent", "npc_harriet", 50, {"emotional": "sharp_tactical_alarm -> poised_season_4_catalyst"}, "Harriet Benton delivered South Bank's October Lyttelton transfer and the £450,000 global live-capture offer")}""",
        "",
        "MARTHA",
        f"""Four hundred fifty thousand pounds?! Do you hear that number, Tessa?! That endows our Transatlantic Co-Op Guild for five straight years so Clause Four never chokes another winter! Sign Folder Two before they change their minds! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "warm_unsentimental_producer_respect -> fierce_endowment_urgency"}, "Martha pressed hard to seize the £450,000 live-capture endowment immediately")}""",
        "",
        "Daniel slams his open palm flat onto Folder Two, anger cracking instantly across his face.",
        "",
        "DANIEL",
        f"""Put four HD camera cranes inside our three-count silence and stream it to living-room phones?! Are you out of your mind, Martha?! The entire soul of bare timber is that nobody gets a replay button! Sell permanent streaming rights and you turn living breath into a glass museum relic! {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "deeply_moved_artistic_vindication -> fierce_protective_revolt_against_cameras"}, "Daniel exploded against turning unrepeatable live theater into a streamed museum artifact")}""",
        "",
        "SIMONE",
        "Hold both tempers one second: I worked with Katrin's producer in Montreal, and he respects craft, yet Daniel's question is razor-real. Who owns the edit on an eight-second pause, and who owns global residuals?",
        "",
        "JULIAN",
        f"""Nobody signs a single camera clause or autumn cast list in haste tonight, Martha and Daniel. Log both proposals straight into our open Season Four docket, Gareth and Harriet. First, accept South Bank's October Lyttelton Repertory Transfer in principle under our Co-Op Charter: we meet Alistair Finch and Peter Halvorsen across the Thames in October, and our four remaining leads elect and audition Naomi's peer successor openly on white spike tape with zero star casting while St. Mark holds ninety percent. Second, lock this four-hundred-fifty-thousand-pound Live-Capture Broadcast Rights Dilemma under a forty-five-day unanimous ensemble, playwright, and dual-union ratification clock: zero editorial cuts, zero camera interference with live audience sightlines, equal global residuals across every actor and stage manager, and if Daniel or any single lead says cameras kill the room, we walk away from every penny. Tonight we play our closing show on live wood first. {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 100, {"name": "The National Theatre South Bank Autumn Repertory Transfer", "activation_status": "active", "condition": "Commits the Co-Op to mount Winter Quarters and The Glass Porch in repertory at National Theatre South Bank's Lyttelton stage October-December 2027 directly across the Thames from Alistair Finch & Peter Halvorsen's October Duke of York's Hargrave opening; requires the quartet (Simone, Rafael, Hannah, Callum) to openly audition and ratify Naomi Delgado's peer co-lead successor under Equity minutes with zero commercial star-hierarchy override while St. Mark holds >=90.0% capacity.", "exceptions": ["Unanimous quartet and dual-board scheduling amendment signed in daylight"], "hard_invariants": ["Forbids bypassing ensemble peer-ratification to plug a celebrity film name into Naomi Delgado's vacated seat to beat Alistair Finch across the Thames"], "intensity_driver": "october_lyttelton_vs_duke_of_yorks_thames_showdown_and_replacing_naomi_without_star_hierarchy", "cooldown_or_timer_hours": 1080.0}, "Planted Season 4 Trigger #1 (trg_south_bank_autumn_repertory_transfer) committing to South Bank October repertory and open peer casting of Naomi's successor", trigger_id="trg_south_bank_autumn_repertory_transfer", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"])} {sc("N", "rule_or_effect", "trg_live_capture_broadcast_rights_dilemma", 100, {"name": "The Four-Hundred-Fifty-Thousand Live-Capture & Streaming Rights Dilemma", "activation_status": "active", "condition": "Governs Thames Broadcast & Nordic Art-House Consortium's £450,000 offer to film three live South Bank performances for global theatrical live-capture and streaming release: enforces a strict 45-day unanimous ratification clock across all four leads, Daniel (Dramatists Guild silence copyright), Claire, Martha, Tessa, and both Equity unions, mandating zero editorial cuts, zero camera intrusion on live stalls sightlines, and equal global residual splits across cast and stage management.", "exceptions": ["Single-veto walkaway by playwright or any lead actor if live intimacy is compromised"], "hard_invariants": ["Forbids majority-voting away live-room unrecorded intimacy or selling commercial cut-control over Daniel's registered stage pauses in exchange for five-year endowment cash"], "intensity_driver": "450k_five_year_coop_endowment_colliding_with_unrepeatable_live_theater_intimacy", "cooldown_or_timer_hours": 1080.0}, "Planted Season 4 Trigger #2 (trg_live_capture_broadcast_rights_dilemma) locking the £450K global live-capture offer to 45-day unanimous live-intimacy rails", trigger_id="trg_live_capture_broadcast_rights_dilemma", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"])}""",
        "",
        "HARRIET",
        "Forty-five days on the broadcast clock and October Lyttelton ink logged cleanly at six-twenty-four PM, Gareth. Break legs on your closing Scottish curtain, all of you; South Bank starts in September.",
    ])

    beat191 = {
        "turn_metadata": {
            "beat_id": 191,
            "scene_title": "Across the Thames and Through the Lens",
            "location_id": "royal_lyceum_green_room_edinburgh",
            "in_world_timestamp": "2027-08-29T17:15:00Z",
            "in_world_day_label": "Sunday, Aug 29, 2027 | 6:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 190 (Sun Aug 29 15:30:00Z -> Sun Aug 29 17:15:00Z; Sunday 6:15 PM BST Edinburgh).",
            "why_cut_here": "Plants two razor-sharp, organically earned Season 4 hooks/triggers (trg_south_bank_autumn_repertory_transfer and trg_live_capture_broadcast_rights_dilemma) with genuine room-splitting friction between Martha's endowment hunger and Daniel's fierce defense of unrecorded live intimacy right before Beat 192's timeless ghost-light closing curtain.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet and Martha want to seize October South Bank and £450K of five-year guild endowment; Daniel and Simone demand uncompromised live-room truth and peer-owned casting.",
                    "what_if_they_fail": "Selling editorial control to streaming platforms betrays the living silence that built the Co-Op; rejecting £450K keeps commercial winter fragility alive.",
                    "why_now": "6:15 PM Closing Sunday August 29, three hours before the Edinburgh curtain falls for good.",
                },
                "value_charge_flip": "future_horizon: earned_closure -> brand_new_philosophical_and_thames_crucible",
                "active_opposition_and_clock": "45-day unanimous ratification clock on £450K live-capture offer; October Lyttelton opening across the Thames from Finch & Halvorsen's Duke of York's.",
                "someone_behaves_badly": "Martha snaps greedily to sign £450K immediately while Daniel slams his palm onto Harriet's folder accusing her of turning living breath into a glass museum relic.",
            },
            "core_problem": "IS: Winning independence in Season 3 immediately invites a £450,000 camera rig and an October South Bank clash across the river from Alistair Finch. SHOULD: Bind both Season 4 crucibles to unanimous open-ledger rails before playing Edinburgh's final night.",
            "pressure_and_dilemma": "Can live bare-boards theater accept global cameras without destroying the unrepeatable fourth wall, and can four equals elect Naomi's successor without sliding back into star casting?",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone and Julian enter Season 4's London autumn together as clear-eyed equals.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Year Two Co-Op Charter frames both the South Bank Lyttelton transfer and the 45-day live-capture ratification rule.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "National Theatre South Bank offered the Lyttelton mainstage October-December across the Thames from Finch and Halvorsen",
                        "Thames Broadcast and Nordic Art-House offered £450,000 for global live-capture streaming rights subject to his single-veto unanimous ratification rail",
                    ],
                    "falsely_believes": [
                        "No live camera rig can capture an eight-second silent pause without warping how actors breathe inside the room",
                    ],
                    "hides": [
                        "Quiet gratitude that Julian immediately protected his Dramatists Guild pause veto against Martha's panic",
                    ],
                    "must_not_know": [
                        "Whether Katrin Lindstrom's European director will propose a radical zero-cut single-perspective acoustic capture in Season 4",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha is going to lobby him relentlessly across September over that £450,000 endowment",
                    ],
                },
            },
            "cause_and_effect": "Edinburgh's 98.7% five-star triumph attracts National Theatre South Bank and a £450,000 global broadcast offer -> Because of that, Martha and Daniel collide sharply over permanent endowment vs unrecorded live intimacy -> Irreversible consequence: Julian plants Season 4's two triggers cleanly and walks the company onto Scottish spruce for one final closing performance.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Happily cheers at getting his play filmed for global streaming fame.",
                    "original_chosen_reaction": "Slams his hand onto the £450,000 offer defending unrepeatable live silence as the very soul of bare timber.",
                    "new_light_reframe": "Ignites a genuinely philosophical Season 4 dilemma that tests the heart of theater itself.",
                    "voice_fingerprint_check": "Passionate, prickly playwright conviction ('The entire soul of bare timber is that nobody gets a replay button!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Electric, sharp recognition that Season 4's dilemma—live breath vs permanent camera—goes straight to the marrow of why he directs.",
                    "whole_life_pressure": "Final Edinburgh evening curtain rises in seventy-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Two navy National Theatre folders resting open between Martha's clenched knuckles and Daniel's flat palm.",
                        "hearing": "Claire calling thirty-minute closing-night half-hour over the backstage tannoy.",
                        "touch_and_kinesthetics": "Calm steadiness of both feet planted on worn backstage stone.",
                        "smell": "Warm tea and greasepaint.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 12 hearing Simone turned down a streaming pilot because she wanted the live room instead of glass."],
                    "emotions": {
                        "surface_emotion": "razor_clear_executive_calm",
                        "hidden_underlying_emotion": "deep_thrilled_anticipation_for_the_questions_waiting_in_london",
                    },
                    "needs": ["Hold tonight's final Edinburgh curtain sacred and step beneath the 9:15 PM ghost light cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective instinct flaring the instant global streaming cameras threaten the unrecorded sanctity of Act Two.",
                    "whole_life_pressure": "Knowing £450,000 would free his playwrights' co-op from commercial winter dread forever—making his refusal genuinely costly.",
                    "sensory_perceptions": {
                        "sight": "Harriet Benton noting his objection with calm, serious respect.",
                        "hearing": "Julian guaranteeing a single-veto walkaway clause if cameras kill the room.",
                        "touch_and_kinesthetics": "Warm cardboard cover of Folder Two beneath his palm.",
                        "smell": "Ink and backstage tea.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Beat 3 catching himself recording Tuesday rehearsal audio and swearing never to weaponize a live room again."],
                    "emotions": {
                        "surface_emotion": "fierce_protective_revolt_against_cameras",
                        "hidden_underlying_emotion": "deep_respect_for_julian_refusing_to_override_him_for_endowment_cash",
                    },
                    "needs": ["Watch tonight's final unrecorded Edinburgh performance and weigh all forty-five days honestly"],
                    "intentions": "Take his quiet seat in Row Four for closing night with zero cameras anywhere in the stalls.",
                    "internal_monologue": "Four hundred fifty grand buys five years of peace, and it still makes my skin crawl imagining four lenses zooming in on Simone's three-count silence. Forty-five days to fight it out honestly.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_fiona",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, deep Scottish satisfaction reviewing Royal Lyceum's 98.7% final return from Glasgow.",
                    "whole_life_pressure": "Filing Caledonian Arts Trust's cleanest annual impact report in twenty years.",
                    "sensory_perceptions": {
                        "sight": "Ewan MacAllister's signed six-rigger BECTU payroll completion sheet.",
                        "hearing": "Sunday evening bells ringing across Glasgow.",
                        "touch_and_kinesthetics": "Warm fountain pen closing the 2027 Edinburgh Festival ledger.",
                        "smell": "Leather bindings and rain.",
                        "taste": "Single malt neat.",
                    },
                    "triggered_memories": ["Beat 153 watching Julian hand over his lanyard cleanly in Row Six."],
                    "emotions": {
                        "surface_emotion": "crisp_statutory_pride",
                        "hidden_underlying_emotion": "warm_personal_respect_for_a_company_that_kept_every_word",
                    },
                    "needs": ["Close Caledonian's 2027 file spotless and recommend the Co-Op model to Scottish arts boards"],
                    "intentions": "Raise one quiet glass to raw timber and honest books.",
                    "internal_monologue": "Sixty-one thousand five hundred pounds in Caledonian grants returned ninety-eight-point-seven percent, full Scottish BECTU union wages, and zero compromises. Every arts trust in Britain should read their ledger.",
                    "offscreen_activity": "Closes Caledonian Arts Trust's 2027 Edinburgh file with full statutory commendation.",
                },
            ],
        },
        "screenplay_beat": {"script": script191},
        "player_handoff": {
            "active_dilemma": "Season 4's two new crucibles (October South Bank Lyttelton transfer vs. Alistair Finch & the £450,000 Live-Capture Streaming Rights Dilemma) are logged cleanly in open minutes; three hours remain until the final 9:15 PM Edinburgh ghost light.",
            "prompt": "Advance three hours past the final Edinburgh standing ovation to Sunday night, August 29, at 9:15 PM BST on the quiet Sitka spruce deck of Edinburgh's Royal Lyceum for Beat 192's Season 3 Finale Final Curtain Image.",
        },
    }

    # =========================================================================
    # BEAT 192: Sun Aug 29, 2027 - 20:15:00Z (+3h 00m from Beat 191; 9:15 PM BST)
    # Royal Lyceum Theatre Mainstage, Edinburgh.
    # SEASON 3 FINALE FINAL CURTAIN IMAGE!
    # Echoing Beat 1 (9:15 PM on St. Mark's white spike tape), Beat 64 (9:15 PM
    # St. Mark ghost light & Grove Street key), and Beat 128 (9:15 PM twin ghost
    # lights on Royal Court's raw boards):
    # One single warm ghost light glows dead center on Ewan MacAllister's Scottish
    # Sitka spruce modular deck where Callum's plain sideways wooden chair meets
    # worn white spike tape. Hannah, Callum, Rafael, Daniel, Tessa, Martha, Ewan,
    # Gareth, and Claire (with Naomi and Greg warm on speaker from Chicago & NYC!)
    # step quietly off toward Edinburgh night air, leaving Julian and Simone alone
    # beside the warm ghost light with Beat 64's spare key and Beat 124's full
    # stitched notebook in Julian's coat—zero brass lighter (vaulted forever in
    # Equity File 44-B), zero strings. Simone echoes Beat 1's 9:15 PM question
    # one last time, unadorned, before they step side by side off the spruce past
    # the single warm ghost light as the stage door clicks softly shut. FADE OUT.
    # =========================================================================
    p192 = (
        "Three hours later on Sunday night, August 29, at 9:15 PM BST, forty-two weeks to the minute after "
        "one brass click on worn white spike tape started everything, I stand empty-handed on Ewan "
        "MacAllister's scuffed Scottish Sitka spruce deck inside Edinburgh's hushed six-hundred-fifty-seat "
        "Royal Lyceum as Claire wheels a single warm ghost light dead center right where Callum Reid's "
        "plain sideways wooden chair meets the white tape of The Glass Porch. With Hannah Doyle, Callum, "
        "Rafael, Daniel, Tessa Byrne, Martha Rosen, Ewan MacAllister, and Gareth Price gathered easy in "
        "late-August coats while Naomi Delgado from Chicago and Greg Okafor from New York hum warm on "
        "speaker beside Beat One-Twenty-Four's full stitched notebook and my Beat Sixty-Four Grove Street "
        "key resting quiet inside my coat pocket, I answer Beat One's nine-fifteen question across every "
        "stage we built without a single trick left in the room: "
        '"Nine-fifteen on Scottish spruce, forty-two weeks since white spike tape in Hell\'s Kitchen. '
        "Ninety-eight-point-seven percent across four Edinburgh weeks, zero billionaire leashes, Ewan's "
        "union timber standing proud, Naomi opening her own rehearsal room in Chicago Wednesday morning, "
        "and that brass lighter sealed inside Equity File Forty-Four-B forever. Thank you, every single one "
        "of you, for refusing to let me stay smaller than this room. Goodnight, Chicago; goodnight, Forty-"
        "Fourth Street; goodnight, Sloane Square. Come September we face South Bank, Alistair Finch across "
        "the Thames, and four hundred fifty thousand pounds of cameras in broad daylight. Tonight, Simone, "
        'leave the ghost light burning and walk me home through Edinburgh rain."'
    )
    script192 = "\n".join([
        "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - NIGHT",
        "",
        "9:15 PM BST. Forty-two weeks since the brass click. One warm ghost light glows dead center on Ewan MacAllister's scuffed Sitka spruce deck right where Callum's plain sideways chair meets worn white spike tape. Six hundred fifty crimson seats sit hushed. Claire sets the open Equity ledger beside Julian's speakerphone linking Naomi in Chicago and Greg in Manhattan as Hannah, Callum, Rafael, Daniel, Tessa, Martha, Ewan, Gareth, and Simone stand easy in evening coats.",
        "",
        "JULIAN",
        f"""Nine-fifteen on Scottish spruce, forty-two weeks since white spike tape in Hell's Kitchen. Ninety-eight-point-seven percent across four Edinburgh weeks, zero billionaire leashes, Ewan's union timber standing proud, Naomi opening her own rehearsal room in Chicago Wednesday morning, and that brass lighter sealed inside Equity File Forty-Four-B forever. Thank you, every single one of you, for refusing to let me stay smaller than this room. Goodnight, Chicago; goodnight, Forty-Fourth Street; goodnight, Sloane Square. Come September we face South Bank, Alistair Finch across the Thames, and four hundred fifty thousand pounds of cameras in broad daylight. Tonight, Simone, leave the ghost light burning and walk me home through Edinburgh rain. {sc("M", "person_or_agent", "pc_julian", 75, {"location": "loc_royal_lyceum_stage", "emotional": "serene_unarmored_completion -> luminous_season_3_closing_grace"}, "Julian closed Season 3 at 9:15 PM BST on Edinburgh's Sitka spruce deck under one warm ghost light echoing Beat 1, Beat 64, and Beat 128")}""",
        "",
        "CLAIRE",
        "Nine-sixteen PM, house clear, zero director cues logged across four weeks in Scotland, and ghost light set straight on Ewan's spruce. Goodnight, Edinburgh.",
        "",
        "NAOMI (V.O.)",
        "Nine-sixteen Scotland, three-sixteen Chicago: tell South Bank to save me a balcony seat in October, Julian. Goodnight, everybody.",
        "",
        "HANNAH",
        "Four blocks north of Mayfair's velvet, peer to peer on raw wood, and not one trick left in your wool coat, Julian. See you on the South Bank next month.",
        "",
        "EWAN",
        "My spruce will pack neatly onto a train south for the National Theatre whenever you ring, Tessa. Goodnight, all of you.",
        "",
        "One by one, coats buttoned against cool Scottish dusk, the company steps quietly off the Sitka spruce toward Grindlay Street, leaving Julian and Simone alone inside the ghost light's warm amber halo. Simone slips her fingers lightly into Julian's open palm.",
        "",
        "SIMONE",
        f"""Forty-two weeks ago at nine-fifteen on white spike tape I asked whether you clicked brass to save a scene or just prove you still could. Look around this empty house tonight, Julian: an entire company learned to breathe on its own, even a rival's apprentices carried that silence four blocks south, and neither of us needs a single trick to stay close. Come on. Let the fourth wall keep breathing on its own. {sc("M", "person_or_agent", "npc_simone", 75, {"location": "loc_royal_lyceum_stage", "emotional": "radiant_unarmored_partnership -> serene_luminous_season_3_completion"}, "Simone echoed Beat 1's 9:15 PM question beneath Royal Lyceum's single warm ghost light closing Season 3")}""",
        "",
        "Side by side in late-August coats, Julian and Simone step softly off Ewan's Sitka spruce past the single warm ghost light as the Royal Lyceum stage door clicks quietly shut behind them.",
        "",
        "FADE OUT.",
    ])

    beat192 = {
        "turn_metadata": {
            "beat_id": 192,
            "scene_title": "Nine-Fifteen on Scottish Spruce",
            "location_id": "loc_royal_lyceum_stage",
            "in_world_timestamp": "2027-08-29T20:15:00Z",
            "in_world_day_label": "Sunday, Aug 29, 2027 | 9:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 0 minutes",
            "calendar_check": "Advances monotonically +3h 00m from Beat 191 (Sun Aug 29 17:15:00Z -> Sun Aug 29 20:15:00Z; Sunday 9:15 PM BST Edinburgh).",
            "why_cut_here": "Delivers the unforgettable, understated HBO Season 3 Finale closing curtain image echoing Beat 1 (9:15 PM white spike tape), Beat 64 (9:15 PM St. Mark ghost light & Grove Street key), and Beat 128 (9:15 PM twin ghost lights) on Edinburgh's Royal Lyceum Sitka spruce timber deck under a single warm ghost light.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Simone, and the transatlantic Co-Op close Season 3 cleanly without melodrama, honoring every cost paid and every peer earned before Season 4's South Bank & camera crucible begins.",
                    "what_if_they_fail": "Overplaying triumph breaks the quiet, unsentimental dignity that defines the whole series.",
                    "why_now": "9:15 PM BST Sunday August 29, forty-two weeks to the minute after Beat 1's single brass click.",
                },
                "value_charge_flip": "season_3_arc: precarious_survival_vs_svengali_past -> sovereign_open_ledger_mastery_with_season_4_horizon_open",
                "active_opposition_and_clock": "Season 4 launches in September: National Theatre South Bank October Lyttelton transfer opposite Alistair Finch/Halvorsen + 45-day clock on the £450,000 Live-Capture Streaming Rights Dilemma.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 3 proved shared ensemble governance, open ledgers, and teaching craft transparently even to a rival's adult apprentices outlasts both Svengali control and commercial sieges. SHOULD: Step quietly off the Scottish spruce beside Simone under one warm ghost light, ready for Season 4's South Bank & global-lens test.",
            "pressure_and_dilemma": "No illusions left: autumn across the Thames brings Alistair Finch's Duke of York's run, replacing Naomi Delgado cleanly, and deciding whether live unrecorded intimacy can survive a £450,000 camera lens.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Shines quietly at Season 3's final curtain as Julian and Simone step off the Sitka spruce side by side with zero tricks left between them.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Stands intact and solvent entering Year Two across Broadway, Sloane Square, and South Bank.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Launches Season 4 in September: October Lyttelton opening opposite Finch/Halvorsen + open peer audition for Naomi's successor.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Launches Season 4's 45-day unanimous ratification clock pitting £450K five-year guild endowment against live unrecorded theater intimacy.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Season 3 closed at 98.7% capacity, £72K net surplus, £4,800 equal profit-shares, and clean return of Julian's and Daniel's £75K",
                        "Season 4 opens in September with National Theatre South Bank and a 45-day £450,000 live-capture streaming dilemma",
                    ],
                    "falsely_believes": [
                        "They have a quiet two-week September breather before autumn South Bank auditions and broadcast negotiations heat up",
                    ],
                    "hides": [
                        "Quiet, radiant certainty walking off Scottish spruce hand in hand with Julian",
                    ],
                    "must_not_know": [
                        "What bold new actor will walk onto Beat 1's white spike tape in September to audition for Naomi Delgado's vacated seat",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally answered Beat 1's nine-fifteen question not with words, but with an entire self-governing company",
                    ],
                },
            },
            "cause_and_effect": "Season 3's final Edinburgh standing ovation fades into quiet Sunday night -> Because of that, Claire sets one warm ghost light on Ewan's Sitka spruce deck where Callum's chair meets white spike tape and Simone echoes Beat 1's 9:15 PM question one final time -> Irreversible consequence: Season 3 closes in luminous HBO grace while Season 4's South Bank transfer and £450K live-capture dilemma await in September daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Delivers a sweeping theatrical toast claiming they conquered the world forever.",
                    "original_chosen_reaction": "Echoes Beat 1's quiet 9:15 PM question unadorned beside the warm ghost light, honoring even the rival's apprentices who carried their silence four blocks south.",
                    "new_light_reframe": "Creates an unforgettable four-point structural mirror uniting Beat 1, Beat 64, Beat 128, and Beat 192.",
                    "voice_fingerprint_check": "Pure, unadorned Simone Baptiste music ('an entire company learned to breathe on its own... Let the fourth wall keep breathing on its own').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet stillness—zero impulse to reach for brass, cues, or control; only genuine presence beside Simone.",
                    "whole_life_pressure": "Packing their Old Town flat tomorrow morning before flying back to start Season 4 in September.",
                    "sensory_perceptions": {
                        "sight": "One warm amber ghost light haloing pale Scottish Sitka spruce, Callum's sideways chair, and scuffed white spike tape.",
                        "hearing": "The soft click of the Royal Lyceum stage door behind them as Edinburgh rain mists Grindlay Street.",
                        "touch_and_kinesthetics": "Warmth of Simone's fingers resting calm inside his open palm; Beat 64's key and Beat 124's notebook sitting quiet in his coat.",
                        "smell": "Resinous Sitka spruce and cool Scottish August rain.",
                        "taste": "Clean night air.",
                    },
                    "triggered_memories": ["Beat 1 at 9:15 PM on white spike tape, Beat 64 receiving Simone's Grove Street key, Beat 128 beneath Royal Court's twin ghost lights."],
                    "emotions": {
                        "surface_emotion": "luminous_season_3_closing_grace",
                        "hidden_underlying_emotion": "profound_humble_belonging_entering_season_four",
                    },
                    "needs": ["Walk home through Edinburgh rain beside Simone and open Season 4 cleanly in September"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Serene, unarmored fullness walking off a triumph that never cost either of them their soul.",
                    "whole_life_pressure": "Flying south with Julian tomorrow morning to plan their shared autumn between London and New York.",
                    "sensory_perceptions": {
                        "sight": "Six hundred fifty quiet crimson-and-gold seats glowing dim beyond one warm filament.",
                        "hearing": "Distant chimes and soft late-August rain over Edinburgh stone.",
                        "touch_and_kinesthetics": "Julian's steady hand warm around hers in the quiet dark.",
                        "smell": "Scottish timber, wool coats, and cool mist.",
                        "taste": "Crisp night air.",
                    },
                    "triggered_memories": ["Beat 1 standing on white spike tape guarding her breath from a pocket brass lighter."],
                    "emotions": {
                        "surface_emotion": "serene_luminous_season_3_completion",
                        "hidden_underlying_emotion": "fierce_quiet_joy_facing_south_bank_and_cameras_as_equals",
                    },
                    "needs": ["Step quietly out into Edinburgh night air beside Julian"],
                    "intentions": "Leave the single warm ghost light burning over Ewan's Sitka spruce and walk home down Victoria Street.",
                    "internal_monologue": "Nine-fifteen on Scottish spruce, forty-two weeks since that lighter clicked. Every wall worth keeping still breathes on its own. Come on home, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet craftsman's smile closing King's Theatre's four-week Edinburgh run four blocks south.",
                    "whole_life_pressure": "Packing scripts for London ahead of October Duke of York's opening across the Thames from South Bank.",
                    "sensory_perceptions": {
                        "sight": "Nadia Patel locking up the rehearsal binder beside his unclicked Beat 45 silver pen.",
                        "hearing": "Late festival crowds drifting down Lothian Road in gentle mist.",
                        "touch_and_kinesthetics": "Warm wool scarf looped neatly around his collar.",
                        "smell": "Rain on Edinburgh stone.",
                        "taste": "Dry single malt.",
                    },
                    "triggered_memories": ["Beat 186 lifting his coffee cup to Hannah Doyle halfway down Lothian Road."],
                    "emotions": {
                        "surface_emotion": "unsentimental_craftsman_peace",
                        "hidden_underlying_emotion": "sharp_sporting_anticipation_for_october_across_the_thames",
                    },
                    "needs": ["Carry Nadia Patel's stark Act Three edge intact past Alistair Finch's West End chandeliers in October"],
                    "intentions": "Meet Julian Kaczmarek across the Thames in October when National Theatre Lyttelton and Duke of York's open the same week.",
                    "internal_monologue": "Four blocks north, Julian's ghost light is glowing on raw Scottish spruce. Good. Let us see what happens when both of us cross the Thames in October.",
                    "offscreen_activity": "Closes King's Theatre's Edinburgh run four blocks south and prepares for October's West End Duke of York's opening opposite National Theatre South Bank.",
                },
            ],
        },
        "screenplay_beat": {"script": script192},
        "player_handoff": {
            "active_dilemma": "SEASON 3 FINALE COMPLETE (BEAT 192 — 192 CUMULATIVE BEATS): June 15 solvency cleared at £263K, Edinburgh closed at 98.7% (£72K surplus, £4,800 equal profit-shares, £75K recoupment returned cleanly via Exception #2), all five Season 3 operational compacts retired, and Season 4 launches in September with National Theatre South Bank's October Lyttelton transfer opposite Alistair Finch/Halvorsen AND the 45-day £450,000 Live-Capture Streaming Rights Dilemma.",
            "prompt": "Launch Season 4 (Chunk 15, Beats 193-208) in September 2027 as the Co-Op auditions Naomi Delgado's peer successor on Beat 1's white spike tape and confronts the £450,000 global live-capture camera dilemma ahead of October's Thames showdown!",
        },
    }

    return [(p189, beat189), (p190, beat190), (p191, beat191), (p192, beat192)]


def build_chunk_14_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_14_part_a()
        + build_chunk_14_part_b()
        + build_chunk_14_part_c()
        + build_chunk_14_part_d()
    )


def append_curated_chunk_14_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->192 cross-season multi-hop, exact financial audit, and Season 3 Finale trigger-closure QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "june_15_exact_math_and_1972_trust_quorum_reversal",
            "target_entity": "trg_june_15_dual_stage_solvency_covenant",
            "evidence_beats": [168, 175, 176, 177, 178, 179, 180, 181],
            "question": "Trace the exact pound-for-pound arithmetic and quorum crisis that cleared the June 15 5:00 PM BST wall across Beats 176-181, naming who initially wavered on Door One, how Alistair Finch nearly stalled Clause Twelve at 19 of 20, and who broke the deadlock.",
            "ground_truth": {
                "june_15_resolution": "Standing at £212,000 verified (£14,000 short of £226,000 gating Dr. Fiona Campbell's £35,000 Second Tranche toward £261,000), Daniel briefly wavered under financial exhaustion and Martha pushed to accept Alistair Finch's £14,000 Co-Presentation Offer before Rafael's Schedule Six reminder united the company to vote unanimously NO on Door One and YES on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend (Beat 177). At 9:15 AM Tuesday, Alistair Finch arrived in person citing a 7:30 AM NDA memo to King's Theatre apprentices and Clause Twelve's strict 20-fellow adult postgraduate quorum while delayed Scottish trains pinned Gareth Price at 19 of 20 (Beat 178). At 12:10 PM, Peter Halvorsen walked quietly into Row Six escorting six of his own King's Theatre adult postgraduate apprentices (ages 24-27), smashing the statutory quorum at 25 accredited adult fellows (Beat 179). After 90 unedited minutes breaking and repairing a live seam before 25 fellows and King's Theatre directing fellow Nadia Patel (25), Lincoln's Inn Trust counsel wired £16,000 CHAPS (Beat 180). At 4:50 PM BST (Beat 181), Barclays stamped £212,000 + £16,000 = £228,000 cleared (+£2K over £226K), firing Fiona Campbell's £35,000 simultaneously to £263,000 (+£2K over £261K), locking Harriet Benton's £60K NT co-commission and Royal Lyceum, and retiring trg_june_15_dual_stage_solvency_covenant permanently.",
            },
        },
        {
            "category": "four_block_edinburgh_reckoning_and_clydebank_closure",
            "target_entity": "trg_clydebank_scottish_timber_escrow_pact",
            "evidence_beats": [45, 56, 131, 167, 168, 169, 179, 180, 182, 184, 185, 186, 187],
            "question": "How did Edinburgh Opening Night and its Thursday morning aftermath pay off Ewan MacAllister's Sitka spruce deck, Callum Reid's vocal rasp, Nadia Patel's June 15 lesson, and Alistair Finch's non-cartoonish walk-up matinee visit while retiring trg_clydebank_scottish_timber_escrow_pact?",
            "ground_truth": {
                "edinburgh_reckoning": "On August 2, Ewan MacAllister and six Scottish BECTU riggers installed the kiln-dried Sitka spruce deck with brass bushings passing City Council inspection with zero defects; Deputy Simone and Ewan used wool felt strips to solve Hannah and Naomi's live Victorian horseshoe acoustic clash (Beat 182). On Opening Morning August 4, Alistair Finch's Euston Sleeper Train Gala swept morning front pages while Callum Reid woke with a medically cleared 99.4 fever and gravel rasp (Beat 184); recalling Simone's Beat 56 Critics' Preview rasp, Julian refused panic notes. That night (Beat 185), Callum's gritty voice, Claire's 82-second Amber Nine crossfade on silent brass bushings, and Beat 11/12's porch lines held 650 seats in eight seconds of absolute stillness before a roaring standing ovation. Thursday morning on Lothian Road (Beat 186), Robert Gallagher gave King's Theatre a strong 4 stars and Royal Lyceum 5 stars; Peter Halvorsen laid his Beat 45 silver pen unclicked and admitted Nadia Patel carried June 15's bare-boards pause straight into sharpening his own Act Three, while Fiona Campbell certified trg_clydebank_scottish_timber_escrow_pact fulfilled and retired. At 4 PM (Beat 187), Alistair Finch lingered by Row Four with a paid £35 matinee ticket (echoing Kenneth Hargrave in Beat 131), conceding craft respect while noting King's Theatre grossed double on 1,300 seats and putting them on notice for October Duke of York's (85% sold) without Naomi Delgado.",
            },
        },
        {
            "category": "naomi_chicago_handoff_profit_share_and_exception_two_recoupment",
            "target_entity": "trg_september_lockup_reciprocity_deed",
            "evidence_beats": [6, 66, 113, 129, 148, 162, 163, 188, 190],
            "question": "Trace how Naomi Delgado's August 25 Chicago handoff, the 40% equal-share Edinburgh Touring Profit-Share Pool, and Graham Whitaker's Exception #2 release settled every Season 3 financial and ensemble compact on August 24-29.",
            "ground_truth": {
                "closing_ledger": "On Tuesday night August 24 (Beat 188), after four sold-out Edinburgh weeks (98.6% average), Naomi Delgado handed the final four-night folded schedule cleanly back to Simone, Hannah, Callum, and Rafael ahead of her morning Aug 25 Heathrow-O'Hare flight to direct her Sept 1 Chicago residency, receiving Martha Rosen's candid apology for April's Beat 129 billing clash and Julian's salute as 'Director Delgado.' On Closing Sunday August 29 (Beat 190), Graham Whitaker certified the 4-week run at 98.7% capacity yielding £72,000 audited net touring profit after all Scottish BECTU and union bills cleared. The 40% Touring Profit-Share Pool (£28,800) paid £4,800 equal vouchers to Simone, Naomi (on screen from Chicago), Rafael (answering Beat 6's $400 checking account), Hannah, Callum, and Claire. With £43,200 reserve and zero charity touring claims, Whitaker, Julian, and Daniel executed Exception #2 of trg_september_lockup_reciprocity_deed early, returning Julian's £35,000 savings and Daniel's £40,000 advance cleanly while both unions retired trg_september_lockup_reciprocity_deed, trg_five_lead_deputy_rotation_compact, and trg_edinburgh_national_repertoire_crucible permanently.",
            },
        },
        {
            "category": "season_4_launchpad_and_four_season_ghost_light_mirror",
            "target_entity": "pc_julian",
            "evidence_beats": [1, 13, 42, 64, 124, 128, 183, 189, 191, 192],
            "question": "What two grounded Season 4 triggers did Harriet Benton and Julian plant in Beat 191, which two foundational triggers stayed active permanently, and how did Beat 192's final curtain image mirror Beats 1, 64, and 128?",
            "ground_truth": {
                "season_4_and_mirror": "In Beat 191, Harriet Benton delivered two Season 4 crucibles: (1) trg_south_bank_autumn_repertory_transfer (National Theatre South Bank's October-December Lyttelton transfer opening opposite Alistair Finch and Peter Halvorsen's Duke of York's Hargrave run, requiring the quartet to openly elect and audition Naomi's peer co-lead successor without star hierarchy while St. Mark holds >=90%), and (2) trg_live_capture_broadcast_rights_dilemma (£450,000 global live-capture & streaming offer from Thames Broadcast and Nordic Art-House Consortium sparking fierce conflict between Martha's five-year endowment urgency and Daniel's refusal to put streaming lenses inside unrecorded three-count silence, bound to a 45-day unanimous ratification & single-veto walkaway rail). Only trg_offstage_parity_vow (deepened across two unarmored Edinburgh nights in Beats 183 and 189) and trg_transatlantic_coop_guild_charter remained active from Seasons 1-3. At 9:15 PM BST in Beat 192, exactly forty-two weeks after Beat 1's 9:15 PM brass click and mirroring Beat 64 (St. Mark ghost light & Grove Street key) and Beat 128 (Royal Court twin ghost lights), Claire set one warm ghost light on Ewan's Sitka spruce deck where Callum's sideways chair met white spike tape; with Beat 42's lighter vaulted forever and Beat 64's key plus Beat 124's full notebook quiet in Julian's coat, Simone echoed Beat 1's founding question unadorned before they walked side by side off the spruce into Edinburgh rain.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_15_handoff_brief(handoff_path: Path) -> None:
    """Append Season 4 Launchpad Brief (Chunk 15: Beats 193-208 — South Bank Transfer & The Live-Capture Dilemma)."""
    extra = """
---

## 3. Season 4 Launchpad Brief (Chunk 15: Beats 193-208: *Across the Thames & Through the Lens*)

### Season 3 Finale Settled Ledger (Beats 177-192: Closed & Irreversible)
1. **June 15 Solvency Cleared in Black Ink (Beats 177-181):** After Daniel briefly wavered under financial fatigue and Martha pushed for Alistair Finch's £14,000 Co-Presentation Offer, Rafael's Schedule Six reminder united the company to vote unanimously NO on Door One and YES on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend (Beat 177). When Finch's 7:30 AM NDA memo and delayed Scottish trains pinned Royal Court at 19 of Clause Twelve's strict 20-fellow adult postgraduate quorum (Beat 178), Peter Halvorsen walked quietly into Row Six escorting six of his own King's Theatre adult postgraduate apprentices (ages 24-27), smashing quorum at 25 accredited adult fellows (Beat 179). Ninety unedited minutes breaking and repairing a live seam before 25 adult fellows and King's Theatre directing fellow Nadia Patel (25) earned Lincoln's Inn's 1972 compliance certificate and £16,000 CHAPS wire (Beat 180). At 4:50 PM BST June 15 (Beat 181), Barclays stamped £212K + £16K = £228K cleared (+£2K over £226K), automatically firing Dr. Fiona Campbell's £35K Second Tranche to **£263,000** (+£2K over £261K), locking Harriet Benton's £60K NT co-commission and Moira MacLeod's Royal Lyceum, and explicitly retiring `trg_june_15_dual_stage_solvency_covenant`.
2. **Edinburgh Opening Night & Four-Block Reckoning (Beats 182-187):** On August 2, Ewan MacAllister's Sitka spruce modular deck with brass bushings and six Scottish BECTU riggers passed City Council inspection with zero defects as Opening Week Deputy Simone and Ewan solved Hannah and Naomi's live horseshoe acoustic clash with wool felt pads (Beat 182). Following an unarmored Opening Eve night off Victoria Street (Beat 183) and an Opening Morning press blitz where Finch's Euston Gala took front pages while Callum Reid woke medically cleared with a gritty vocal rasp (Beat 184), August 4 Opening Night fused both plays into eight unbroken seconds of silence and a 650-seat standing ovation (Beat 185). Thursday morning on Lothian Road (Beat 186), Robert Gallagher awarded King's Theatre 4 stars and Royal Lyceum 5 stars; Peter Halvorsen laid his Beat 45 silver pen unclicked, revealing Nadia Patel's June 15 craft lesson sharpened his own Act Three, while Dr. Fiona Campbell retired `trg_clydebank_scottish_timber_escrow_pact`. At 4 PM (Beat 187), Alistair Finch paid £35 for a walk-up matinee seat (echoing Kenneth Hargrave in Beat 131), conceding craft respect while noting King's Theatre grossed double on 1,300 seats and putting them on crisp notice for October's 85%-sold Duke of York's run across the Thames without Naomi Delgado.
3. **Naomi's Chicago Handoff, Equal Profit Share & Exception #2 Recoupment (Beats 188-190):** After four sold-out weeks, Naomi Delgado completed her clean August 25 Edinburgh-to-Chicago handoff to open her Sept 1 Chicago directing residency with Martha Rosen's candid apology for April's billing clash and Julian's peer salute as "Director Delgado" (Beat 188). After one deeply grounded closing-week night off Victoria Street committing to build autumn together (Beat 189), Closing Sunday August 29 certified **98.7% average capacity** and **£72,000 audited net touring profit**, distributing the **40% Equal-Share Touring Profit-Share Pool (£28,800 -> £4,800 each)** across Simone, Naomi, Rafael, Hannah, Callum, and Claire, while Graham Whitaker executed **Exception #2** returning Julian's **£35,000** and Daniel's **£40,000** early with zero charity claims, retiring `trg_september_lockup_reciprocity_deed`, `trg_five_lead_deputy_rotation_compact`, and `trg_edinburgh_national_repertoire_crucible`.
4. **Season 4 Launchpad & Beat 192 Final Curtain (Beats 191-192):** In Beat 191, Harriet Benton launched Season 4's two grounded crucibles (`trg_south_bank_autumn_repertory_transfer` and `trg_live_capture_broadcast_rights_dilemma`), splitting Martha (five-year £450K endowment) against Daniel (refusal to put streaming lenses inside unrecorded three-count silence). In Beat 192 at 9:15 PM BST (echoing Beats 1, 64, and 128), Claire set one warm ghost light on Ewan's Sitka spruce deck where Callum's sideways chair met white spike tape, and Simone and Julian stepped side by side into Edinburgh rain.

### Active Triggers Entering Season 4 (All 4 Clean, Crisp & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone): Unarmored adult parity as both commit to building autumn together across London and New York rather than living out of airport terminals.
2. **`trg_transatlantic_coop_guild_charter`** (`active`: St. Mark & Royal Court Year Two): Open-ledger Co-Op Guild governance, 90.0% Clause Four floor, and zero commercial buyouts without unanimous Ensemble & Guild ratification.
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: 45-day clock / October-December 2027): National Theatre South Bank Lyttelton transfer directly across the Thames from Alistair Finch & Peter Halvorsen's October Duke of York's *Hargrave* opening; quartet (Simone, Rafael, Hannah, Callum) must openly audition and ratify Naomi Delgado's peer co-lead successor on white spike tape with zero celebrity star-casting override while St. Mark holds >=90%.
4. **`trg_live_capture_broadcast_rights_dilemma`** (`active`: 45-day unanimous ratification clock): Thames Broadcast & Nordic Art-House Consortium's £450,000 global live-capture & streaming rights offer (via NT Live & Katrin Lindstrom's European producer); pits five-year Co-Op Guild financial endowment against unrepeatable live-room intimacy, Daniel's Guild silence copyright, zero editorial cut-control, equal global residuals, and single-veto walkaway.
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_13_checkpoint()
    beats = build_chunk_14_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 14, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 14 Season 3 Finale (Beats 177-192) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=177):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = int(v.metrics.get("clean_words", 0))
        d_ratio = float(v.metrics.get("dialogue_ratio", 0.0))
        print(
            f"  Beat {offset:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"words={clean_words} "
            f"dial_ratio={d_ratio:.3f} "
            f"inline_sc={v.metrics.get('inline_state_changes')} "
            f"errors={len(v.errors)} warnings={len(v.warnings)}"
        )
        for e in v.errors:
            print(f"    ERROR: {e}")
        for w in v.warnings:
            print(f"    WARN:  {w}")

        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} produced warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, (
            f"Beat {offset} visible word count {clean_words} outside required 350-500 window!"
        )
        assert d_ratio >= 0.80, f"Beat {offset} dialogue ratio {d_ratio:.3f} below 0.80 target!"

        engine.apply_beat(player_input, beat_json)
        beat_metrics.append({
            "beat_id": offset,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "clean_words": clean_words,
            "dialogue_ratio": d_ratio,
            "inline_state_changes": v.metrics.get("inline_state_changes"),
        })

    assert engine.beat_count == 192, f"Expected 192 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Rejecting Alistair Finch's £14,000 first-refusal collar unanimously after Daniel's brief fatigue wavering, "
        "the Co-Op stakes June 15 on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend. "
        "When Finch's 7:30 AM NDA memo pins Royal Court at 19 of 20 adult postgraduate fellows, Peter Halvorsen "
        "escorts six of his own King's Theatre adult apprentices into Row Six (25 fellows), earning Lincoln's Inn "
        "certification through 90 unedited minutes of bare-boards craft. At 4:50 PM BST June 15, Barclays clears "
        "£228,000 (+£16K), firing Dr. Fiona Campbell's £35,000 to £263,000 (+£2K over £261K) and retiring June 15's "
        "covenant. In August Edinburgh, Ewan MacAllister's Sitka spruce deck and Callum's gritty Opening Night rasp "
        "win five stars and eight seconds of stillness opposite Halvorsen's four-star King's Theatre; Naomi completes "
        "her August 25 Chicago handoff, 98.7% capacity distributes £4,800 equal profit-shares and returns £75,000 via "
        "Exception Two, retiring all five Season 3 compacts while launching Season 4's South Bank transfer and £450,000 "
        "live-capture dilemma beneath Royal Lyceum's 9:15 PM ghost light."
    )
    engine.arc_summaries.append({
        "chunk_index": 14,
        "beat_range": "177-192",
        "time_span": "2027-06-14T21:20:00Z -> 2027-08-29T20:15:00Z (75d 22h 55m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_14_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=15,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_15_handoff.md",
    )
    append_chunk_15_handoff_brief(handoff_path)

    chunk14_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_14_beats": len(beats),
        "chunk_14_errors": total_errors,
        "chunk_14_warnings": total_warnings,
        "chunk_14_visible_words": chunk14_words,
        "chunk_14_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "full_screenplay_em_dashes": em_dash_count,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_14_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 14 (SEASON 3 FINALE) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
