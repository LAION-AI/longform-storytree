#!/usr/bin/env python3
"""Build Chunk 18 (Beats 241-256, Season 4 Finale: White Spike Tape One Year On,
Nov 11 Capture, Nov 12 Court of Appeal & Nov 15 Double Reckoning)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 17 checkpoint (beat_count == 240,
running build_chunk_17.py first if needed), advances 16 sequential HBO-grade beats
(Beats 241-256) with monotonic ISO timestamps (2027-11-01T10:30:00Z ->
2027-11-15T21:15:00Z), validates every beat via validate_beat() asserting 0 errors,
0 warnings, 350-500 visible words, >=80% dialogue discipline, zero em-dashes, and
zero en-dashes, folds all inline W/M/N state changes, executes:
  - Beat 242 exact 1-year anniversary of Beat 1 (Nov 4, 2027 21:15:45Z) &
    completion of Daniel's 3-week unrecorded sanctuary;
  - Craft Matinees #3 & #4 (+£16,000 net -> £54,000 verified of £90,000) and
    Ewan MacAllister's doubled Scottish wool baffles locking 15.8 dB;
  - Thu Nov 11 Lyttelton brass-pinned Clean-Glass live capture across 450 cinemas
    (including Manchester HOME and Naomi Delgado at Chicago's Music Box),
    retiring trg_chancery_ringfence_capture_audit (Gate Two £160K PASSED);
  - Fri Nov 12 Royal Courts of Justice Court of Appeal 3-0 dismissal of
    Martin Cavendish KC's appeal under UK TULRCA/Albany labor immunity,
    permanently codifying and retiring trg_cross_thames_clean_glass_union_front
    while keeping Thames Broadcast's £90K youth grant permanently cancelled;
  - Mon Nov 15 5:00 PM double reckoning: £160K cleared + St. Mark 92.3%
    retiring trg_broadway_clause_four_winter_bridge (closing docket buried),
    and £38,500 Nov 11 UK regional cinema receipts lifting NT Youth Access Fund
    to £92,500 (+£2,500 surplus), retiring trg_south_bank_youth_endowment_pledge
    and trg_south_bank_autumn_repertory_transfer (December extension locked);
  - Two earned consensual adult sensual sequences in Southwark under
    trg_offstage_parity_vow (50% non-graphic soft-erotic / 50% fade-to-black);
  - Two grounded Season 5 (Final Season) hooks planted cleanly at Beat 255
    (trg_broadway_clean_glass_homecoming_pact and trg_coop_founder_succession_crucible);
  - Beat 256 bare Sitka spruce 9:15 PM ghost-light curtain echoing Beats 1, 64, 128, 192.
Exports:
  - world_state.json (256 cumulative beats)
  - beats.jsonl (256 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 256 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->256 multi-hop & Season 4 Finale QA)
  - chunk_19_handoff.md (Season 5 Series Finale Launchpad brief for Beats 257-272)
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
CHUNK17_SCRIPT = OUT_DIR / "build_chunk_17.py"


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


def ensure_chunk_17_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-240 Chunk 17 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 240:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 17 checkpoint (Beats 1-240) first...")
        subprocess.run([sys.executable, str(CHUNK17_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 240, f"Expected Chunk 17 checkpoint at beat_count==240, got {engine.beat_count}"
    return engine


def build_chunk_18_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 241-244: The Public-Subsidy Brief, One Year to the Second, Matinee Three & Seventeen Point Six Decibels, Week Forty-Four & Cavendish's Stay."""

    # =========================================================================
    # BEAT 241: Mon Nov 1, 2027 - 10:30:00Z (+2d18h15m from Beat 240; 10:30 AM GMT / 6:30 AM EDT)
    # Note: UK clocks fell back from BST to GMT on Sun Oct 31, 2027! US still EDT until Nov 7.
    # National Theatre South Bank, River Boardroom.
    # Priya dissects Martin Cavendish KC's Court of Appeal brief targeting South Bank's
    # public subsidy + Broadway winter bridge under Subsidy Control & Competition law.
    # Harriet's Finance Chair threatens to pull NT's legal indemnification before Nov 12;
    # Hannah snaps sharp; Sir Malcolm Aldridge & Kenneth Hargrave bring hard Schedule B steel.
    # =========================================================================
    p241 = (
        "Two days and eighteen hours later on Monday morning, November 1, at ten-thirty AM GMT inside National Theatre's glass-walled "
        "River Boardroom after UK clocks fell back to winter light, I sit beside Priya Subramanian, Gareth Price, Harriet Benton, "
        "Tessa Byrne, Daniel, Hannah Doyle, Kenneth Hargrave, and Sir Malcolm Aldridge as Priya spreads Martin Cavendish KC's "
        "Court of Appeal skeleton flat across the oak. Listening without flinching as Priya explains Cavendish abandoned attacking "
        "Covent Garden's cleared private capture and aimed straight at Lyttelton's November eleventh one-hundred-sixty-thousand wire "
        "under UK Subsidy Control and Competition rules, claiming National Theatre's state subsidy unlawfully cross-finances St. Mark "
        "Broadway, while Harriet admits her Finance Chair just threatened to pull South Bank's appellate legal indemnity by Wednesday "
        "noon and Hannah explodes at boardroom nerves, I turn Sir Malcolm's blue-bound Schedule B charter open beside Priya's tabs: "
        "\"Stop swinging at Harriet's chair, Hannah; her Finance Chair is staring down a real statutory Subsidy Control brief, not a gossip column. "
        "Look at why Alistair Finch's one hundred ten thousand cleared private this morning while Cavendish aimed both barrels straight at South Bank: "
        "he wants Harriet's board spooked into withdrawing support before November twelfth. "
        "Read Schedule B of the Transatlantic Co-Op Charter Sir Malcolm drafted in March, Priya: zero pounds of National Theatre or Royal Court public subsidy "
        "ever cross the Atlantic into St. Mark's Broadway payroll. Put our audited Schedule B bank walls, Sir Malcolm's charity affidavit, and Kenneth's "
        "1972 public-trust certificate straight into Wednesday's Court of Appeal bundle before noon.\""
    )

    script241 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - MORNING",
        "",
        "10:30 AM GMT / 6:30 AM EDT. Pale November rain crosses Waterloo Bridge outside tall glass. Priya taps Cavendish's blue-backed Court of Appeal skeleton beside Sir Malcolm's charity binder before Julian, Gareth, Harriet, Tessa, Daniel, Hannah, and Kenneth.",
        "",
        "PRIYA",
        "Alistair's one hundred ten thousand cleared Barclays at nine AM strictly private, so Cavendish dropped Covent Garden completely. His November twelfth appeal aims straight at Lyttelton's one-hundred-sixty-thousand Nordic wire under UK Subsidy Control and Competition law, claiming a publicly funded National Theatre is unlawfully subsidizing a commercial Broadway run at St. Mark!",
        "",
        "Harriet sets a folded memorandum flat beside Priya's tabs, posture taut.",
        "",
        "HARRIET",
        f"""And my Finance Chair read Cavendish's brief at eight-thirty AM! Unless we file sworn charity-law proof separating South Bank's state subsidy from St. Mark's Broadway bridge by Wednesday noon, he pulls National Theatre's legal indemnification before November twelfth! {sc("W", "group_or_faction", "grp_production_equity", 25, {"alert_level": "cavendish_subsidy_control_appeal_targets_lyttelton_160k_and_nt_legal_indemnity"}, "Cavendish shifted his Nov 12 appeal to attack NT public subsidy and Broadway bridge ties")}""",
        "",
        "Hannah shoves her mug two inches forward across the oak, voice sharp.",
        "",
        "HANNAH",
        "Every single time Thames Broadcast waves a letterhead, your Finance Chair hunts for the fire exit, Harriet! We sold ninety-five-point-four percent of his theatre, and he still flinches when a City silk sneezes!",
        "",
        "SIR MALCOLM",
        f"""Steady, Miss Doyle. Subsidy Control audits can strip a royal charter faster than bad reviews, and Harriet's chair is asking a lawful question. Fortunately, in March I insisted on Schedule B inside our Co-Op Charter forbidding cross-subsidies between UK charity funds and Manhattan! My sworn affidavit proves zero public pounds ever touched St. Mark! {sc("M", "person_or_agent", "npc_sir_malcolm", 25, {"location": "loc_nt_river_room", "emotional": "profound_unsentimental_respect -> razor_statutory_command", "knowledge_gained": "Prepared sworn Schedule B charity affidavit countering Cavendish's UK Subsidy Control appeal"}, "Sir Malcolm brought Schedule B's zero-cross-subsidy charity wall straight into Priya's appellate defense")}""",
        "",
        "KENNETH",
        "And my Lincoln's Inn affidavit confirms regional cinema producer receipts flow strictly out of private Nordic box-office shares, never Treasury grant lines.",
        "",
        "JULIAN",
        f"""Stop swinging at Harriet's chair, Hannah; her Finance Chair is staring down a real statutory Subsidy Control brief, not a gossip column. Look at why Alistair Finch's one hundred ten thousand cleared private this morning while Cavendish aimed both barrels straight at South Bank: he wants Harriet's board spooked into withdrawing support before November twelfth. Read Schedule B of the Transatlantic Co-Op Charter Sir Malcolm drafted in March, Priya: zero pounds of National Theatre or Royal Court public subsidy ever cross the Atlantic into St. Mark's Broadway payroll. Put our audited Schedule B bank walls, Sir Malcolm's charity affidavit, and Kenneth's 1972 public-trust certificate straight into Wednesday's Court of Appeal bundle before noon. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_nt_river_room", "emotional": "razor_season_4_finale_runway_resolve -> disciplined_appellate_precision"}, "Julian anchored Priya's Nov 12 defense on Sir Malcolm's Beat 126 Schedule B zero-cross-subsidy wall")}""",
        "",
        "PRIYA",
        "Schedule B plus Barclays' segregated Broadway escrow logs blow Cavendish's state-aid theory clean out of the water. Filing Wednesday at eleven AM sharp, Harriet; hand your chair the draft before supper.",
    ])

    beat241 = {
        "turn_metadata": {
            "beat_id": 241,
            "scene_title": "The Public-Subsidy Brief",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-11-01T10:30:00Z",
            "in_world_day_label": "Monday, Nov 1, 2027 - 10:30 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 18 hours 15 minutes",
            "calendar_check": "Advances monotonically +2d18h15m from Beat 240 (2027-10-29T16:15:00Z) to Mon Nov 1, 2027 10:30:00Z (10:30 AM GMT / 6:30 AM EDT following Sun Oct 31 UK clock change).",
            "why_cut_here": "Cuts right as Beat 126's Schedule B zero-cross-subsidy rule returns as the exact statutory shield defeating Cavendish's Subsidy Control brief ahead of Wednesday's Court of Appeal filing cutoff.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Priya and Harriet need ironclad statutory proof separating UK public subsidy from St. Mark Broadway before NT's Finance Chair pulls legal indemnity Wednesday noon",
                    "what_if_they_fail": "South Bank loses NT legal indemnification entering Nov 12 Court of Appeal, exposing the Co-Op to fatal adverse appellate costs and freezing Nov 11's £160K",
                    "why_now": "Finch's £110K cleared privately at 9:00 AM, isolating Lyttelton under Cavendish's Subsidy Control filing with a 48-hour filing clock",
                },
                "value_charge_flip": "appellate_posture: exposed_state_aid_vulnerability -> fortified_schedule_b_wall",
                "active_opposition_and_clock": "Martin Cavendish KC's UK Subsidy Control appellate theory + NT Finance Chair's Wed noon indemnity deadline",
                "someone_behaves_badly": "Hannah Doyle lashes out impatiently at Harriet Benton over her Finance Chair's nerves, ignoring genuine statutory charter risk until Sir Malcolm and Julian cool the table.",
            },
            "core_problem": "Cavendish bypassed private Covent Garden to attack National Theatre's public-subsidy neutrality, threatening to strip South Bank's legal backing before Nov 12.",
            "pressure_and_dilemma": "Satisfy NT's Finance Chair under strict UK Subsidy Control accounting without severing St. Mark Broadway's Nov 15 winter survival bridge.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour legal session; offstage boundary undisturbed."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Sir Malcolm's Beat 126 Schedule B anti-cross-subsidy clause becomes the exact statutory shield answering Cavendish's UK Subsidy Control attack."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "NT Finance Chair demands Subsidy Control proof by Wed noon to preserve South Bank legal indemnification."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Hannah attends representing the ensemble; five-lead parity untouched."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Cavendish dropped Covent Garden and targeted South Bank directly ahead of Nov 12."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Segregated private Nordic escrow protects St. Mark's Nov 15 bridge without touching UK state grants."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate One £110K cleared Barclays privately at 9:00 AM; Gate Two £160K sits 10 days out."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Kenneth confirms regional cinema shares derive strictly from private Nordic receipts, not Treasury subsidies."},
            ],
            "who_knows_what": {
                "npc_sir_malcolm": {
                    "knows": ["Finch's £110K cleared Barclays privately at 9 AM", "Cavendish's Nov 12 brief targets NT public subsidy under Subsidy Control law", "Schedule B of Beat 126's Charter explicitly barred cross-subsidy between UK charity funds and St. Mark"],
                    "falsely_believes": ["Filing his Schedule B affidavit Wednesday will deter Cavendish from seeking an emergency stay before Friday"],
                    "hides": ["Quiet vindication that his March insistence on rigid charity accounting just saved both theatres"],
                    "must_not_know": ["That Cavendish will still file a Rule 52 emergency stay on Sunday night naming Alistair Finch as a witness"],
                    "nested_tom": ["Sir Malcolm believes Harriet's Finance Chair will recognize his City solicitor rigor immediately"],
                },
                "npc_harriet": {
                    "knows": ["Her Finance Chair set a Wednesday noon cutoff for sworn Subsidy Control separation", "Sir Malcolm's Schedule B affidavit directly answers the chair's statutory exposure"],
                    "falsely_believes": ["Clearing Wednesday noon puts her board worries to bed until Nov 15"],
                    "hides": ["Sharp exhaustion from defending South Bank from both Mayfair and her own committee"],
                    "must_not_know": ["That Lyttelton's concrete HVAC will test Ewan's 18 dB ceiling on Saturday"],
                    "nested_tom": ["Harriet believes Hannah blames her personally for her Finance Chair's caution"],
                },
                "npc_priya": {
                    "knows": ["Schedule B bank segregation + Kenneth's affidavit defeat Cavendish's Subsidy Control angle", "Alistair's £110K cleared privately, removing Covent Garden from Cavendish's direct fire"],
                    "falsely_believes": ["Cavendish's appellate arsenal is now fully visible on paper"],
                    "hides": ["Fierce satisfaction watching March's open-ledger governance pay off in appellate court"],
                    "must_not_know": ["That Cavendish is preparing a Sunday Rule 52 stay motion over Oct 11 youth-fund timing"],
                    "nested_tom": ["Priya believes Julian's instant recall of Schedule B steadied Harriet's room faster than a legal memo could"],
                },
            },
            "cause_and_effect": "Beat 240 launched the 13-day finale gauntlet -> Because Cavendish's brief isolated South Bank's public subsidy after Finch's £110K cleared privately, Harriet's Finance Chair threatens to pull indemnity -> Irreversible consequence: Beat 126's Schedule B wall enters sworn Court of Appeal evidence Wednesday noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Gives a lofty speech about artistic freedom conquering corporate lawyers.",
                    "original_chosen_reaction": "Corrects Hannah briskly on real royal-charter legal exposure, then dryly produces the exact Schedule B accounting clause he demanded back in Beat 126.",
                    "new_light_reframe": "Pays off a 115-beat-old Season 2 governance detail as the exact legal weapon needed in Season 4's Finale.",
                    "voice_fingerprint_check": "Dry City-solicitor pragmatism and zero patience for melodrama belong uniquely to Sir Malcolm Aldridge.",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Nods politely at Harriet's Finance Chair.",
                    "original_chosen_reaction": "Snaps sharp across the oak at institutional timidity after delivering 95.4% houses.",
                    "new_light_reframe": "Keeps real human tension alive between frontline artists and cautious institutional boards.",
                    "voice_fingerprint_check": "Cutting, blunt Dublin-Chelsea candor belongs strictly to Hannah Doyle.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional pattern-recognition linking March's Schedule B to November's appellate threat without ego heat.",
                    "whole_life_pressure": "Ten days to Nov 11 capture, eleven to Court of Appeal, fourteen to Nov 15 double deadline.",
                    "sensory_perceptions": {
                        "sight": "Blue Court of Appeal ribbons lying beside Sir Malcolm's worn March Co-Op Charter.",
                        "hearing": "Rain tapping River Boardroom glass and Hannah's mug sliding across oak.",
                        "touch_and_kinesthetics": "Cool paper edge of Schedule B beneath his fingers.",
                        "smell": "Wet wool coats and black coffee.",
                        "taste": "Bitter morning espresso.",
                    },
                    "triggered_memories": ["Beat 126 when Sir Malcolm insisted on Schedule B auditing before signing the Transatlantic Co-Op Charter."],
                    "emotions": {"surface_emotion": "cool_forensic_focus", "hidden_underlying_emotion": "deep_gratitude_for_sir_malcolm_boring_march_rigor"},
                    "needs": ["Keep NT's legal indemnification intact entering Fri Nov 12"],
                    "intentions": "Deliver Schedule B and segregated Barclays statements into Priya's Wednesday filing.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of City charity law surfacing as quiet protective steel.",
                    "whole_life_pressure": "Royal Court's autumn trustee audit meets at 3:00 PM across town.",
                    "sensory_perceptions": {
                        "sight": "Harriet's pale concentration over Cavendish's Subsidy Control footnote.",
                        "hearing": "Hannah's sharp exasperation cutting across the table.",
                        "touch_and_kinesthetics": "Heavy fountain pen balanced easily between gloved knuckles.",
                        "smell": "Old binder linen and South Bank rain.",
                        "taste": "Weak Earl Grey.",
                    },
                    "triggered_memories": ["Beat 126 signing the Co-Op Charter with Schedule B bolted cleanly onto the back."],
                    "emotions": {"surface_emotion": "austere_dry_steadiness", "hidden_underlying_emotion": "quiet_pride_that_clean_law_beats_mayfair_every_time"},
                    "needs": ["Satisfy Harriet's Finance Chair cleanly without compromising Co-Op autonomy"],
                    "intentions": "Sign and swear his Schedule B affidavit before Priya's Wednesday deadline.",
                    "internal_monologue": "Everyone groaned when I insisted on Schedule B segregation in March. Funny how dull charity drafting looks like genius the morning a City KC walks into court.",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Defensive fatigue from taking crossfire from both Thames Broadcast and her own Finance Committee.",
                    "whole_life_pressure": "Three hours until afternoon budget review for December scheduling.",
                    "sensory_perceptions": {
                        "sight": "Waterloo Bridge traffic blurred behind rain-streaked glass.",
                        "hearing": "Hannah's sharp sting followed by Sir Malcolm's measured calm.",
                        "touch_and_kinesthetics": "Silver spectacles pressing lightly on the bridge of her nose.",
                        "smell": "Printer toner and wet concrete.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 231 refusing Thames Broadcast's 9:00 PM non-alignment bribe."],
                    "emotions": {"surface_emotion": "bruised_crisp_focus", "hidden_underlying_emotion": "profound_relief_seeing_schedule_b_hold_fast"},
                    "needs": ["Place Sir Malcolm's and Kenneth's affidavits on her Finance Chair's desk by supper"],
                    "intentions": "Secure permanent NT appellate indemnity before Wednesday noon.",
                    "internal_monologue": "Hannah thinks my chair is a coward, yet one royal-charter breach shuts this building. Thank God Sir Malcolm reads balance sheets better than Cavendish.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Smooth Mayfair satisfaction confirming Barclays stamped £110,000 cleared at 9:00 AM.",
                    "whole_life_pressure": "Reviewing West 45th Street Broadway house availability for a Spring 2028 Hargrave transfer.",
                    "sensory_perceptions": {"sight": "Green £110,000 Barclays clearing receipt on his Curzon Street desk.", "hearing": "Quiet Mayfair rain.", "touch_and_kinesthetics": "Cool silver letter opener.", "smell": "Cedar and fresh newsprint.", "taste": "Black coffee."},
                    "triggered_memories": ["Handing Priya Cavendish's brief beneath St. Martin's Lane marquee lights."],
                    "emotions": {"surface_emotion": "composed_triumph", "hidden_underlying_emotion": "curious_admiration_watching_whether_julian_beats_cavendish"},
                    "needs": ["Keep Covent Garden insulated from South Bank's appellate battle"],
                    "intentions": "Keep his private ledger spotless while quietly pricing Spring 2028 Broadway theatres.",
                    "internal_monologue": "One hundred ten thousand cleared clean at nine o'clock. Now let us see if Julian's charity knights survive Cavendish on the Strand.",
                    "offscreen_activity": "Confirms £110,000 cleared at Barclays and quietly asks his New York broker for Spring 2028 availability on West 45th Street.",
                },
            ],
        },
        "screenplay_beat": {"script": script241},
        "player_handoff": {
            "active_dilemma": "Schedule B answers Cavendish's Subsidy Control filing before Wednesday noon, yet Thursday November 4 marks the exact one-year anniversary of Beat 1 AND the end of Daniel's three-week unrecorded sanctuary.",
            "prompt": "Advance to Thursday night, November 4, at 9:15:45 PM on Lyttelton's Sitka spruce as Daniel's unrecorded sanctuary closes and Clive arrives with a satellite timing clash.",
        },
    }

    # =========================================================================
    # BEAT 242: Thu Nov 4, 2027 - 21:15:45Z (+3d10h45m45s from Beat 241; 9:15:45 PM GMT / 5:15:45 PM EDT)
    # EXACT ONE-YEAR ANNIVERSARY TO THE SECOND OF BEAT 1 (2026-11-04T21:15:45Z)!
    # National Theatre South Bank, Lyttelton Stage.
    # Final unrecorded performance closes at 96.0% (Week 3); Daniel officially lifts his
    # 3-week live-first bar so Ewan & Clive can rig baffles tomorrow, while keeping his
    # Nov 11 single veto armed. Clive arrives with a sharp live-capture collision: Nordic's
    # European satellite window hard-cuts at 10:02 PM GMT Nov 11, colliding with Rafael's
    # 86-second spruce ramp and Daniel's 9-second closing silence!
    # =========================================================================
    p242 = (
        "Three days and nearly eleven hours later on Thursday night, November 4, at exactly nine-fifteen and forty-five seconds PM GMT, "
        "one full year to the second after clicking a tarnished brass lighter on worn white spike tape in Hell's Kitchen, I stand empty-handed "
        "beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, and Ewan MacAllister on Lyttelton's "
        "Sitka spruce minutes after Week Three's final unrecorded curtain closes at ninety-six-point-zero percent. "
        "As Daniel officially closes his three-week unrecorded sanctuary so Ewan and Clive can rig the rear-circle wool baffles tomorrow morning "
        "while keeping his November eleventh veto pen sharp, Clive Henshaw hurries down the aisle holding Copenhagen's broadcast clock: "
        "four hundred fifty cinemas including Chicago's Music Box lock onto a hard ten-oh-two PM GMT satellite drop next Thursday, "
        "putting a four-minute squeeze straight onto Rafael's eighty-six-second ramp and Daniel's closing stillness unless we trim pacing. "
        "Glancing once down at Beat One's worn white spike tape beneath our boots before looking straight at Clive, Daniel, and Claire, I kill the trim flat: "
        "\"One year to the exact second since I clicked brass on white spike tape to force a room to move, Clive, and we are NOT letting a satellite clock "
        "shave one breath off Rafael's eighty-six-second knee ramp or Daniel's nine-second silence. "
        "Daniel kept twenty-one unrecorded nights sacred, and ninety-six percent paid capacity answered him cleanly; thank you for opening tomorrow's rig window, Daniel, "
        "and keep your veto pen right in your pocket. "
        "Claire, move Thursday November eleventh's Lyttelton curtain ten minutes earlier to seven-twenty PM GMT sharp with full box-office and Equity notice tomorrow morning: "
        "four hundred fifty screens including Chicago get every unhurried second of this play, and nobody touches a stopwatch onstage.\""
    )

    script242 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - NIGHT",
        "",
        "9:15:45 PM GMT / 5:15:45 PM EDT. Exactly one year to the second after Beat 1. Warm work-lights wash Ewan's Sitka spruce, Beat 1's worn white spike tape, Callum's sideways chair, and the flush 86-second ramp as the final unrecorded audience clears out.",
        "",
        "CLAIRE",
        "Nine-fifteen and forty-five seconds, everybody! Twenty-one straight nights wholly unrecorded, Week Three closing at ninety-six-point-zero percent, and Sir Malcolm's Schedule B bundle cleared Harriet's Finance Chair cleanly yesterday!",
        "",
        "Daniel touches the white spike tape once with the toe of his boot, voice quiet and unsentimental.",
        "",
        "DANIEL",
        f"""Three full live weeks breathing with zero lenses in the dark. I hereby lift my Opening Night unrecorded bar effective eight AM tomorrow so Ewan and Clive can bolt the wool baffles upstairs. One reminder before anyone grins: my November eleventh single veto stays armed straight through blackout. {sc("M", "person_or_agent", "npc_daniel", 25, {"location": "loc_lyttelton_stage", "emotional": "deeply_moved_yet_watchful_candor -> austere_anniversary_readiness", "knowledge_gained": "Completed 21 unrecorded nights cleanly and opened Lyttelton's baffle rigging window while keeping his Nov 11 veto armed"}, "Daniel formally closed his 3-week unrecorded sanctuary on Beat 1's exact one-year anniversary")}""",
        "",
        "Clive Henshaw hurries down the stalls aisle clutching a stamped Copenhagen transmission grid, face tight.",
        "",
        "CLIVE",
        "Hold the relief one second, everybody! Copenhagen's European satellite broker just locked our November eleventh window across four hundred fifty cinemas, including Chicago's Music Box matinee slot: hard transmission drop at ten-oh-two PM GMT sharp! Running Rafael's eighty-six-second ramp plus Daniel's nine-second silence from a seven-thirty curtain puts us ninety seconds past drop-dead!",
        "",
        "RAFAEL",
        "Wait a minute! Nobody is shaving four seconds back off my flush spruce ramp and shredding my knee for a European satellite dish!",
        "",
        "SIMONE",
        "And nobody is rushing page sixty-five to beat a broadcast clock, Clive. Not tonight, not one year to the minute since November fourth.",
        "",
        "JULIAN",
        f"""One year to the exact second since I clicked brass on white spike tape to force a room to move, Clive, and we are NOT letting a satellite clock shave one breath off Rafael's eighty-six-second knee ramp or Daniel's nine-second silence. Daniel kept twenty-one unrecorded nights sacred, and ninety-six percent paid capacity answered him cleanly; thank you for opening tomorrow's rig window, Daniel, and keep your veto pen right in your pocket. Claire, move Thursday November eleventh's Lyttelton curtain ten minutes earlier to seven-twenty PM GMT sharp with full box-office and Equity notice tomorrow morning: four hundred fifty screens including Chicago get every unhurried second of this play, and nobody touches a stopwatch onstage. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_stage", "emotional": "disciplined_appellate_precision -> luminous_anniversary_steadiness"}, "Julian honored Beat 1's exact one-year anniversary by shifting Nov 11 curtain 10 minutes earlier rather than trimming a single breath or knee-safety second")}""",
        "",
        "CLIVE",
        "Seven-twenty curtain buys eight full minutes of clean air before ten-oh-two without touching a single beat! Brilliant, Julian; emailing Copenhagen and Manchester HOME tonight!",
        "",
        "EWAN",
        "And at eight AM tomorrow morning, Scottish wool baffles go up on concrete!",
    ])

    beat242 = {
        "turn_metadata": {
            "beat_id": 242,
            "scene_title": "One Year to the Second",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-04T21:15:45Z",
            "in_world_day_label": "Thursday, Nov 4, 2027 - 09:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 10 hours 45 minutes 45 seconds",
            "calendar_check": "Advances monotonically +3d10h45m45s from Beat 241 (2027-11-01T10:30:00Z) to Thu Nov 4, 2027 21:15:45Z - exact 365-day anniversary to the second of Beat 1 (2026-11-04T21:15:45Z).",
            "why_cut_here": "Cuts right as Julian resolves the 10:02 PM satellite hard-drop by shifting curtain to 7:20 PM rather than compromising Rafael's knee or Daniel's silence, launching Ewan's morning baffle install.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive needs Lyttelton's Nov 11 broadcast to clear Copenhagen's 10:02 PM hard satellite drop without cutting Rafael's 86-second ramp or Daniel's silence",
                    "what_if_they_fail": "450 cinemas including Chicago's Music Box cut to black mid-curtain call or actors rush Act Two under a ticking clock",
                    "why_now": "Daniel's 3-week unrecorded sanctuary just closed on Beat 1's exact 1-year anniversary with 7 days left to Nov 11",
                },
                "value_charge_flip": "satellite_time_squeeze: threat_to_live_pacing -> protected_720_curtain_margin",
                "active_opposition_and_clock": "Copenhagen's 10:02 PM GMT hard transmission cutoff + 7 days to Nov 11 capture",
                "someone_behaves_badly": None,
            },
            "core_problem": "Commercial broadcast scheduling tries to compress live theatre time into a rigid satellite slot, testing whether the Co-Op bends craft to broadcast logistics.",
            "pressure_and_dilemma": "Protect Rafael's medically mandated 86-second spruce ramp and Daniel's unhurried silence while guaranteeing 450 cinemas never lose the final blackout.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone and Julian share Beat 1's exact 1-year anniversary cleanly onstage with empty pockets."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Sir Malcolm's Schedule B affidavit cleared NT Finance Chair cleanly yesterday."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Week 3 hits 96.0% paid capacity; 7:20 PM curtain shift requires NT box-office notice."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Rafael's 86-second knee safety protocol and five-lead rhythmic sovereignty protected intact."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Daniel's 3-week unrecorded live-first rule fulfilled in full on Nov 4, opening tomorrow's baffle rig window."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nov 11's £160K remains the key to lifting Nov 15's St. Mark closing docket."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate Two technical prep opens at 8 AM tomorrow with Daniel's single veto still armed."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£38,000 verified; Matinee #3 runs Saturday at £15 per seat."},
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": ["21 unrecorded nights closed at 96.0%", "Curtain shifts to 7:20 PM GMT Nov 11 so zero seconds get trimmed", "His single veto remains armed straight through Nov 11 blackout"],
                    "falsely_believes": ["Ewan's Lyttelton wool baffle will instantly match Duke of York's 16.1 dB reading Saturday"],
                    "hides": ["Quiet wonder remembering himself snapping a red pen at Julian in Row Four exactly one year ago tonight"],
                    "must_not_know": ["That Lyttelton's concrete HVAC duct will push Saturday's sound test to 17.6 dB"],
                    "nested_tom": ["Daniel believes Julian shifting curtain time instead of nudging actors proves the old director is truly gone"],
                },
                "npc_clive": {
                    "knows": ["7:20 PM GMT curtain gives 8 full minutes of buffer ahead of Copenhagen's 10:02 PM satellite drop", "450 cinemas including Chicago's Music Box are locked"],
                    "falsely_believes": ["Hardware rigging at Lyttelton will be smoother than Covent Garden since nobody is smuggling a pan-head"],
                    "hides": ["Deep relief that Julian solved the clock clash without triggering Daniel's veto"],
                    "must_not_know": ["That a North Sea gale on Nov 11 morning will knock out his primary northern UK satellite dish"],
                    "nested_tom": ["Clive believes Ewan's wool baffles will clear 18 dB on the very first pass"],
                },
            },
            "cause_and_effect": "Beat 241 cleared NT's Schedule B indemnity -> Because 21 unrecorded nights closed cleanly on Nov 4, Daniel unlocks baffle load-in right as Copenhagen's 10:02 PM drop threatens Act Two -> Irreversible consequence: Nov 11 curtain shifts to 7:20 PM GMT preserving every breath untouched.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives a tearful one-year anniversary toast praising Julian.",
                    "original_chosen_reaction": "Touches Beat 1's white spike tape once with his boot toe, opens tomorrow's rigging window cleanly, and reminds everyone his veto pen stays armed.",
                    "new_light_reframe": "Honors the exact 1-year milestone with austere craft dignity instead of melodrama.",
                    "voice_fingerprint_check": "Dry, unsentimental precision anchored in physical ink and timing belongs solely to Daniel.",
                },
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Demands the actors speed up Act Two by ninety seconds.",
                    "original_chosen_reaction": "Flags the 10:02 PM satellite drop honestly and immediately grabs Julian's 7:20 PM curtain shift with genuine relief.",
                    "new_light_reframe": "Shows Clive operating as a true Clean-Glass partner rather than a television boss.",
                    "voice_fingerprint_check": "Practical broadcast logistics mixed with blunt craft candor belongs strictly to Clive Henshaw.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet awe standing on white spike tape exactly 365 days to the second after Beat 1 with zero brass in his pockets.",
                    "whole_life_pressure": "Seven days to Nov 11 capture and eight to the Court of Appeal.",
                    "sensory_perceptions": {
                        "sight": "Scuffed white spike tape on Ewan's Scottish spruce under warm work-lights.",
                        "hearing": "Rafael's fierce defense of his knee ramp and Simone's steady voice beside him.",
                        "touch_and_kinesthetics": "Empty hands relaxed at his sides.",
                        "smell": "Kiln-dried Sitka spruce and autumn dusk from the loading dock.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1 at 9:15:45 PM clicking tarnished brass beside Simone on St. Mark's rehearsal floor."],
                    "emotions": {"surface_emotion": "calm_grounded_clarity", "hidden_underlying_emotion": "quiet_gratitude_for_a_whole_year_earned_unarmed"},
                    "needs": ["Protect Rafael's ramp and Daniel's silence from broadcast clock compression"],
                    "intentions": "Lock the 7:20 PM Nov 11 curtain shift with Claire and box office tomorrow morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Vivid physical memory of standing on white spike tape one year ago tonight refusing to sound pretty.",
                    "whole_life_pressure": "Three shows left this week plus Saturday's £15 craft matinee.",
                    "sensory_perceptions": {
                        "sight": "Julian standing empty-handed beside Daniel without a lighter or script.",
                        "hearing": "Clive's relieved laugh as the 7:20 PM solution snaps into place.",
                        "touch_and_kinesthetics": "Warm wool coat draped over her shoulders.",
                        "smell": "Spruce wood and faint stage rosin.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Beat 1 asking Julian if he clicked brass to save Act Two or just prove he still could."],
                    "emotions": {"surface_emotion": "luminous_steady_command", "hidden_underlying_emotion": "deep_affection_watching_julian_defend_the_silence_without_owning_it"},
                    "needs": ["Hold every second of Act Two clean for Nov 11"],
                    "intentions": "Walk back over Southwark Bridge beside Julian once the deck clears.",
                    "internal_monologue": "One year to the second since I told him not to tune me like a violin. Tonight he moved an entire European satellite curtain ten minutes just so nobody had to hurry one breath.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty to his repaired right knee and the 86-second flush ramp.",
                    "whole_life_pressure": "Icing his right knee for twenty minutes after every evening curtain.",
                    "sensory_perceptions": {
                        "sight": "Ewan's flush Sitka spruce wedge ramp gleaming stage right.",
                        "hearing": "Julian shutting down any stopwatch cut instantly.",
                        "touch_and_kinesthetics": "Right knee completely steady and pain-free.",
                        "smell": "Stage wood and cool air.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 223 when Imogen checked his pride and Ewan built the ramp."],
                    "emotions": {"surface_emotion": "sharp_defensive_grit", "hidden_underlying_emotion": "warm_trust_knowing_the_room_guards_his_body"},
                    "needs": ["Keep 86 seconds locked untouched on Nov 11"],
                    "intentions": "Hit the ice bucket in the green room and prep Saturday's craft matinee.",
                    "internal_monologue": "Four weeks on Ewan's ramp without a single twinge. Good to know nobody in this building trades a kneecap for a satellite dish.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Chicago pride watching Southport Avenue sell out for Nov 11.",
                    "whole_life_pressure": "Directing evening notes for her extended Chicago storefront run.",
                    "sensory_perceptions": {"sight": "Music Box Theatre marquee poster listed on her laptop inbox.", "hearing": "Brown Line train rumbling outside Lakeview glass.", "touch_and_kinesthetics": "Warm ceramic mug in her hands.", "smell": "Fresh Chicago coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 66 stepping onto St. Mark's white spike tape refusing balcony comps."],
                    "emotions": {"surface_emotion": "energized_chicago_pride", "hidden_underlying_emotion": "warm_kinship_across_the_ocean_on_beat_one_anniversary"},
                    "needs": ["Keep her own Chicago ensemble sharp while celebrating Nov 11 from Row Seven"],
                    "intentions": "Confirm the 1:20 PM CST Music Box start shift with the projectionist tomorrow.",
                    "internal_monologue": "Ten minutes earlier means one-twenty Chicago time at the Music Box. Seven hundred Lakeview seats watching Ewan's spruce without a single close-up.",
                    "offscreen_activity": "Confirms Music Box Theatre's 700-seat advance hit 96% and forwards the 1:20 PM CST curtain shift to Chicago's house manager.",
                },
            ],
        },
        "screenplay_beat": {"script": script242},
        "player_handoff": {
            "active_dilemma": "Daniel's unrecorded sanctuary closes clean on Beat 1's one-year anniversary and Nov 11 shifts to 7:20 PM GMT, yet Saturday's Matinee #3 and Lyttelton's live acoustic baffle test await.",
            "prompt": "Advance to Saturday afternoon, November 6, right after Craft Matinee #3 banks £8,000 and Ewan's initial rear-circle sound test collides with South Bank's concrete HVAC.",
        },
    }

    # =========================================================================
    # BEAT 243: Sat Nov 6, 2027 - 16:45:00Z (+1d19h29m15s from Beat 242; 4:45 PM GMT / 12:45 PM EDT)
    # National Theatre South Bank, Lyttelton Stage & Rear Circle.
    # Craft Matinee #3 (£15 tickets, hall fees waived by Kenneth's 1972 precedent) sells out
    # 890 seats and nets £8,000 -> £46,000 verified of £90,000 (£44,000 remaining!).
    # Immediate friction: Lyttelton's brutalist concrete HVAC duct pushes Ewan's initial
    # baffle check to 17.6 dB (only 0.4 dB below 18.0 dB cancellation!). Clive snaps at Daniel's
    # iron 18.0 dB refusal; Rafael and Callum bristle; Ewan steps in with Clydeside pride to
    # double-baffle the concrete return duct with Scottish wool felt before Tue Nov 9.
    # =========================================================================
    p243 = (
        "Nearly two days later on Saturday afternoon, November 6, at four-forty-five PM GMT inside the emptying Lyttelton auditorium "
        "minutes after Craft Matinee Three wraps to a roaring house of eight hundred ninety students and working families, banking "
        "eight thousand clean net pounds under Kenneth Hargrave's hall-fee waiver to lift National Theatre's Youth Access Fund to "
        "forty-six thousand verified of ninety thousand, acoustic friction explodes straight out of the rear dress circle. "
        "Priya Subramanian's Equity sound meter reads seventeen-point-six decibels on Ewan's first Lyttelton camera rig because "
        "South Bank's brutalist concrete cooling duct resonates straight behind the baffle, leaving only four-tenths of a decibel "
        "above our eighteen-decibel automatic kill switch. When Clive Henshaw snaps defensively at Daniel for refusing a half-decibel "
        "safety waiver five days before four hundred fifty cinemas and Callum bristles back from his sideways chair, I keep my boots "
        "planted in Row Four without lecturing anyone and back both Daniel's hard line and Ewan's union carpentry straight: "
        "\"Forty-six thousand verified tonight leaves forty-four thousand before November fifteenth, Harriet, with zero residual cuts. "
        "Now kill the shouting between the booth and the spruce: Daniel is dead right not to bend eighteen-point-zero decibels to eighteen-point-five, "
        "because the second we fudge one decimal for convenience, Clean-Glass turns into rubber ink. "
        "Clive, stop barking at the playwright over South Bank's nineteen-seventies concrete; that resonance is coming out of the return vent behind your housing, "
        "not Daniel's ego. Authorize Ewan MacAllister's BECTU crew for double-walled Scottish wool felt duct baffles Monday morning, Tessa, "
        "and Tuesday at three-thirty we test again dead cold under Priya's meter.\""
    )

    script243 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - LATE AFTERNOON",
        "",
        "4:45 PM GMT / 12:45 PM EDT. Empty rows cool after Craft Matinee #3. Harriet holds a stamped £8,000 cash-sheet beside Imogen and Tessa while Priya holds a glowing Equity decibel meter at the rear baffle beside Clive, Ewan, and Daniel.",
        "",
        "HARRIET",
        f"""Craft Matinee Three audited clean: eight hundred ninety seats at fifteen pounds with Kenneth waiving hall fees yields eight thousand pounds net straight into Youth Access! That lifts our verified total from thirty-eight thousand to forty-six thousand pounds, leaving forty-four thousand before November fifteenth! {sc("N", "rule_or_effect", "trg_south_bank_youth_endowment_pledge", 25, {"intensity_level": "46k_verified_of_90k_44k_remaining_after_matinee_three"}, "Craft Matinee #3 banked £8,000 net lifting NT Youth Access Fund to £46,000 of £90,000")}""",
        "",
        "Up at the rear dress-circle rail, Priya tilts her digital meter sharply toward Clive and Daniel.",
        "",
        "PRIYA",
        "Hold the applause, everybody! First Lyttelton acoustic test reads seventeen-point-six decibels! South Bank's concrete return vent is humming straight behind Ewan's box, leaving four-tenths of one decibel below our eighteen-point-zero automatic cancellation line!",
        "",
        "CLIVE",
        "Four-tenths under eighteen is STILL legal, Daniel! Do not stand there eyeing your red veto pen over concrete air-conditioning! Give us a half-decibel architectural tolerance on a seventy-year building five days before four hundred fifty cinemas!",
        "",
        "DANIEL",
        "Zero tolerance adjustments, Clive! Eighteen-point-zero was signed in Equity ink, not chalk! One humid Thursday crowd turns seventeen-point-six into eighteen-point-four straight across my silence!",
        "",
        "Callum drops his wooden chair sharply down onto Sitka spruce, glaring up toward the booth.",
        "",
        "CALLUM",
        "Stop yelling over my head, both of you! Nobody onstage wants a concrete hum buzzing through ten seconds of quiet either!",
        "",
        "Ewan taps the concrete soffit behind the baffle with one calloused knuckle, thick Glasgow pride cutting through the noise.",
        "",
        "EWAN",
        "Shut your traps and listen to a carpenter! It is not my lens box humming, it is that bare concrete duct mouth six inches behind it! Give me six yards of heavy Scottish wool felt and three BECTU hours Monday morning, and I will bury that duct below sixteen decibels!",
        "",
        "JULIAN",
        f"""Forty-six thousand verified tonight leaves forty-four thousand before November fifteenth, Harriet, with zero residual cuts. Now kill the shouting between the booth and the spruce: Daniel is dead right not to bend eighteen-point-zero decibels to eighteen-point-five, because the second we fudge one decimal for convenience, Clean-Glass turns into rubber ink. Clive, stop barking at the playwright over South Bank's nineteen-seventies concrete; that resonance is coming out of the return vent behind your housing, not Daniel's ego. Authorize Ewan MacAllister's BECTU crew for double-walled Scottish wool felt duct baffles Monday morning, Tessa, and Tuesday at three-thirty we test again dead cold under Priya's meter. {sc("W", "location", "loc_lyttelton_stage", 25, {"physical_condition": "rear_concrete_vent_flagged_17_6db_ewan_double_wool_baffle_authorized_monday"}, "Julian refused any 18 dB exception and authorized Ewan's union wool-felt duct baffling for Tuesday's seal")}""",
        "",
        "TESSA",
        "Overtime approved in full, Ewan. Clive, take a breath; Tuesday three-thirty sharp.",
    ])

    beat243 = {
        "turn_metadata": {
            "beat_id": 243,
            "scene_title": "Matinee Three and Seventeen Point Six",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-06T16:45:00Z",
            "in_world_day_label": "Saturday, Nov 6, 2027 - 04:45 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 19 hours 29 minutes 15 seconds",
            "calendar_check": "Advances monotonically +1d19h29m15s from Beat 242 (2027-11-04T21:15:45Z) to Sat Nov 6, 2027 16:45:00Z (4:45 PM GMT / 12:45 PM EDT).",
            "why_cut_here": "Cuts cleanly after logging £46K verified and refusing a convenient 0.5 dB loophole, putting Tuesday's acoustic seal squarely on Ewan's Scottish wool craft.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive wants a 0.5 dB concrete HVAC waiver from Daniel so Nov 11's 450 cinemas are safe; Daniel demands strict 18.0 dB compliance",
                    "what_if_they_fail": "Audience humidity pushes 17.6 dB past 18.0 dB on Nov 11, firing automatic cancellation and forfeiting £160K",
                    "why_now": "Only 5 days remain before Nov 11 capture and £44K still sits unverified for NT's schools",
                },
                "value_charge_flip": "acoustic_margin: perilous_17_6db_friction -> union_wool_engineering_fix",
                "active_opposition_and_clock": "Lyttelton's 1970s concrete HVAC resonance + 5 days to Nov 11 + £44K remaining youth gap",
                "someone_behaves_badly": "Clive Henshaw loses his temper at Daniel demanding a half-decibel waiver out of broadcast stress, and Callum snaps sharp from onstage before Ewan and Julian restore craft discipline.",
            },
            "core_problem": "Real architectural physics threatens the 18.0 dB Clean-Glass threshold, tempting a rationalized half-decibel compromise.",
            "pressure_and_dilemma": "Bend the written 18.0 dB rule to guarantee smooth cinema delivery, or pay union overtime and risk Tuesday's acoustic pass staying razor-tight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour acoustic conflict; offstage parity untouched."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger overtime authorized transparently without touching cast pay."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Matinee #3 lifts Youth Fund to £46K toward December's extension."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Callum defends onstage silence from acoustic shortcuts."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Refusing any 0.5 dB waiver keeps Equity UK's <=18.0 dB Clean-Glass hardware spec ironclad."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nov 11's £160K remains contingent on passing <=18.0 dB cleanly."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate Two independent <=18.0 dB audit cannot bend half a decibel without breaching Chancery's order."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£46,000 verified of £90,000 (£14K Matinees 1-2 + £24K Oct 28 + £8K Matinee 3); £44,000 remaining."},
            ],
            "who_knows_what": {
                "npc_ewan": {
                    "knows": ["Lyttelton's bare concrete return vent is causing the 17.6 dB resonance", "Tessa authorized union BECTU overtime for double Scottish wool duct baffles Monday morning"],
                    "falsely_believes": ["Getting beneath 16 dB Tuesday solves every technical hurdle before Nov 11"],
                    "hides": ["Fierce Clydeside pride proving wool felt beats 1970s London concrete"],
                    "must_not_know": ["That a North Sea storm will knock out Clive's northern satellite dish on Nov 11 morning"],
                    "nested_tom": ["Ewan believes Clive snapped solely from 450-cinema nerves, not disrespect for brass"],
                },
                "npc_clive": {
                    "knows": ["Julian refused any 0.5 dB waiver while backing Ewan's union wool-felt fix for Tuesday", "Daniel will enforce 18.0 dB without mercy"],
                    "falsely_believes": ["His main remaining stress is Tuesday's decibel test"],
                    "hides": ["Sharp embarrassment for snapping at Daniel in front of the cast"],
                    "must_not_know": ["That Cavendish will file an emergency Rule 52 stay tomorrow night"],
                    "nested_tom": ["Clive believes Julian stood firm on 18 dB specifically to protect Tuesday's appellate credibility"],
                },
            },
            "cause_and_effect": "Beat 242 opened baffle load-in -> Because Lyttelton's 1970s concrete duct hummed at 17.6 dB, Clive pushed for a 0.5 dB waiver -> Irreversible consequence: Julian enforces 18.0 dB strictly and authorizes Ewan's double wool-felt duct fix for Tuesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Smiles serenely and accepts a 0.4 dB hazard.",
                    "original_chosen_reaction": "Snaps sharply at Daniel under real 450-cinema deadline stress, demanding a pragmatic architectural tolerance.",
                    "new_light_reframe": "Shows how real craft allies still clash hard when stakes tighten.",
                    "voice_fingerprint_check": "Blunt British broadcast urgency belongs solely to Clive Henshaw.",
                },
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Apologizes for his wooden baffle.",
                    "original_chosen_reaction": "Taps the concrete soffit with a calloused knuckle and cuts through both men's shouting to pinpoint the duct mouth.",
                    "new_light_reframe": "Elevates blue-collar union craft as the actual problem-solver above artistic or legal egos.",
                    "voice_fingerprint_check": "Gruff Clydeside carpentry precision belongs strictly to Ewan MacAllister.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable boundary discipline forged across a full year of keeping written compacts exact.",
                    "whole_life_pressure": "Five days to Nov 11 capture and £44,000 left for NT's schools.",
                    "sensory_perceptions": {
                        "sight": "Priya's digital sound meter glowing 17.6 dB near the dark concrete soffit.",
                        "hearing": "Clive and Daniel colliding while Ewan raps the concrete vent.",
                        "touch_and_kinesthetics": "Cool wooden armrest beneath flat palms in Row Four.",
                        "smell": "Fresh wool felt and spruce sawdust.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 201 refusing to bend 18 dB up to 21 dB before September's Blind-Lens Test."],
                    "emotions": {"surface_emotion": "steady_unsentimental_resolve", "hidden_underlying_emotion": "quiet_respect_watching_ewan_command_the_room"},
                    "needs": ["Keep 18.0 dB intact and get Tuesday's baffle below 16 dB"],
                    "intentions": "Let Ewan work Monday and reconvene Tuesday at 3:30 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Shipwright's instinct diagnosing resonance by touch faster than engineers.",
                    "whole_life_pressure": "Booking two BECTU riggers for 7:00 AM Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Bare 1970s concrete return grille sitting six inches behind his spruce baffle.",
                        "hearing": "Low 60-cycle duct hum vibrating through the rail.",
                        "touch_and_kinesthetics": "Faint buzz through his knuckles on the concrete wall.",
                        "smell": "Lanolin wool felt and chalk.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Beat 202 bringing Lyttelton from 21 dB down to 15.4 dB overnight."],
                    "emotions": {"surface_emotion": "gruff_clydeside_authority", "hidden_underlying_emotion": "stubborn_joy_beating_london_concrete_twice"},
                    "needs": ["Drop Lyttelton cleanly below 16 dB by Tuesday 3:30 PM"],
                    "intentions": "Cut double-walled wool baffles Monday morning at dawn.",
                    "internal_monologue": "Never blame Scottish spruce for a concrete vent built in seventy-six. Six yards of heavy felt kills that hum dead by Tuesday lunch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cautious relief watching St. Mark's Saturday matinee and evening hold above 91.8%.",
                    "whole_life_pressure": "Preparing Week 44 audited close with Greg Okafor tomorrow afternoon.",
                    "sensory_perceptions": {"sight": "Saturday evening house count climbing past 92% on her St. Mark monitor.", "hearing": "Broadway curtain warm-up hum downstairs.", "touch_and_kinesthetics": "Crisp ledger sheet under her pen.", "smell": "Old Broadway velvet and espresso.", "taste": "Black coffee."},
                    "triggered_memories": ["Beat 235 thawing Clause Four at 91.6%."],
                    "emotions": {"surface_emotion": "focused_manhattan_grit", "hidden_underlying_emotion": "fierce_hope_nov_11_clears_160k_free_of_stays"},
                    "needs": ["Close Week 44 above 91.5% tomorrow night"],
                    "intentions": "Dial into Lyttelton's green room Sunday night at 5:20 PM EST with Greg.",
                    "internal_monologue": "Ninety-one-point-eight in November chill without a single discount code. Just hold that appellate court off our wire next Friday, Priya.",
                    "offscreen_activity": "Audits Saturday St. Mark receipts with Greg Okafor ahead of Sunday's Week 44 transatlantic close.",
                },
            ],
        },
        "screenplay_beat": {"script": script243},
        "player_handoff": {
            "active_dilemma": "Matinee #3 lifts Youth Access to £46,000 and Ewan tackles the 17.6 dB concrete duct Monday, yet Sunday brings St. Mark's Week 44 close and a sudden appellate curveball from Martin Cavendish KC.",
            "prompt": "Advance to Sunday night, November 7, in Lyttelton's green room as St. Mark closes Week 44 at 91.8%, Chicago's Music Box sells out, and Priya arrives with Cavendish's emergency Rule 52 stay.",
        },
    }

    # =========================================================================
    # BEAT 244: Sun Nov 7, 2027 - 22:20:00Z (+1d5h35m from Beat 243; 10:20 PM GMT / 5:20 PM EST)
    # Note: US clocks fell back to EST today (Sun Nov 7), restoring 5h UK-US difference!
    # National Theatre South Bank, Lyttelton Green Room.
    # St. Mark closes Week 44 at 91.8% (zero discounts); Naomi texts from Chicago that
    # Music Box Theatre sold out all 700 seats for Nov 11. Then Priya arrives with Cavendish's
    # emergency Court of Appeal Rule 52 stay application seeking to freeze Nordic's £160K BEFORE
    # Friday's judgment - AND summoning Alistair Finch as a Crown witness over whether NT's
    # Youth Access Fund was secretly tied during Oct 11's Covent Garden settlement!
    # =========================================================================
    p244 = (
        "Twenty-nine hours and thirty-five minutes later on Sunday night, November 7, at ten-twenty PM GMT inside Lyttelton's green room "
        "four days before Thursday's live capture, I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Tessa Byrne, "
        "Harriet Benton, and Gareth Price facing Martha Rosen and Greg Okafor live from Manhattan right as Greg stamps St. Mark Week Forty-Four "
        "at ninety-one-point-eight percent and Naomi Delgado sends a bright photo of Chicago's sold-out seven-hundred-seat Music Box marquee. "
        "Seconds later Priya Subramanian walks in straight from Lincoln's Inn carrying an emergency Sunday evening Rule Fifty-Two stay notice: "
        "Martin Cavendish KC is asking the Court of Appeal to freeze Nordic's one-hundred-sixty-thousand wire BEFORE Friday's ruling AND "
        "subpoenaed Alistair Finch's witness statement to probe whether South Bank's Youth Access Fund was secretly cooked up during October eleventh's "
        "Covent Garden settlement. Stopping Hannah before she calls across Waterloo Bridge to warn Finch, I hold Justice Henderson's Ring-Fence razor-clean: "
        "\"Ninety-one-point-eight percent in Manhattan and seven hundred seats sold out on Southport Avenue, Martha and Greg: our resident Broadway company "
        "is holding like granite, and Naomi just turned Beat One's white spike tape into a Chicago matinee. "
        "Now keep every phone off Covent Garden tonight, Hannah! Under Justice Henderson's Chancery Ring-Fence, calling Alistair Finch about his witness statement "
        "hands Cavendish witness tampering on a silver tray. Welcome Finch's sworn statement gladly, Priya: our Youth Access Pledge did not even exist until "
        "October nineteenth, eight full days AFTER October eleventh, strictly because Thames Broadcast cancelled ninety thousand pounds of school grants on October eighteenth! "
        "Put Gareth's dated October nineteenth minutes straight into Tuesday's response, and let Alistair protect his own cleared hundred and ten thousand under oath.\""
    )

    script244 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON GREEN ROOM - NIGHT",
        "",
        "10:20 PM GMT / 5:20 PM EST. US clocks fell back today. On Manhattan video, Greg stamps St. Mark's Week 44 sheet beside Martha while Claire holds up Naomi's photo of Chicago's sold-out Music Box marquee.",
        "",
        "GREG (ON SCREEN)",
        "Audited Week Forty-Four close at St. Mark, New York: ninety-one-point-eight percent paid capacity with zero discount codes! Third consecutive qualifying week cleanly above ninety percent!",
        "",
        "MARTHA (ON SCREEN)",
        "And Naomi Delgado just texted from Lakeview: Chicago's Music Box Theatre sold all seven hundred seats for Thursday's one-twenty PM matinee! Hold your nerve four more days, London!",
        "",
        "The green-room door swings sharp. Priya Subramanian steps in out of November rain carrying a blue-stamped Rule 52 notice.",
        "",
        "PRIYA",
        f"""Urgent Sunday ambush from Lincoln's Inn: Cavendish read Sir Malcolm's Schedule B wall and switched blades! He just filed an emergency Rule Fifty-Two stay asking the Court of Appeal to freeze Nordic's one-hundred-sixty-thousand wire BEFORE Friday's ruling, AND served a witness notice on Alistair Finch probing whether Imogen's Youth Access Fund was secretly tied during October eleventh's Covent Garden summit! {sc("W", "group_or_faction", "grp_production_equity", 25, {"alert_level": "cavendish_rule_52_stay_and_finch_witness_notice_filed_ahead_of_nov_12"}, "Cavendish filed an emergency Rule 52 wire stay and subpoenaed Alistair Finch over Oct 11 youth-fund timing")}""",
        "",
        "HANNAH",
        "Bloody hell, Priya! Ring Peter Halvorsen or Alistair right now so Mayfair does not twist October eleventh on paper!",
        "",
        "IMOGEN",
        "Wait a second! On October eleventh my regional cinema youth fund did not even EXIST yet! We only wrote it on October nineteenth after Thames Broadcast yanked ninety grand from twelve schools!",
        "",
        "JULIAN",
        f"""Ninety-one-point-eight percent in Manhattan and seven hundred seats sold out on Southport Avenue, Martha and Greg: our resident Broadway company is holding like granite, and Naomi just turned Beat One's white spike tape into a Chicago matinee. Now keep every phone off Covent Garden tonight, Hannah! Under Justice Henderson's Chancery Ring-Fence, calling Alistair Finch about his witness statement hands Cavendish witness tampering on a silver tray. Welcome Finch's sworn statement gladly, Priya: our Youth Access Pledge did not even exist until October nineteenth, eight full days AFTER October eleventh, strictly because Thames Broadcast cancelled ninety thousand pounds of school grants on October eighteenth! Put Gareth's dated October nineteenth minutes straight into Tuesday's response, and let Alistair protect his own cleared hundred and ten thousand under oath. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_green_room", "emotional": "steady_unsentimental_resolve -> razor_ringfence_discipline"}, "Julian blocked any contact with Finch under Chancery's Ring-Fence and pinned Cavendish's Rule 52 stay on Beat 234's Oct 19 timeline")}""",
        "",
        "PRIYA",
        "Dead right, Julian: Alistair has one hundred ten thousand cleared pounds of reasons to swear the exact calendar truth without a whisper from us. Tuesday morning I bury Rule Fifty-Two on October nineteenth's timestamp.",
    ])

    beat244 = {
        "turn_metadata": {
            "beat_id": 244,
            "scene_title": "Week Forty-Four and Cavendish's Stay",
            "location_id": "loc_lyttelton_green_room",
            "in_world_timestamp": "2027-11-07T22:20:00Z",
            "in_world_day_label": "Sunday, Nov 7, 2027 - 10:20 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 35 minutes",
            "calendar_check": "Advances monotonically +1d5h35m from Beat 243 (2027-11-06T16:45:00Z) to Sun Nov 7, 2027 22:20:00Z (10:20 PM GMT / 5:20 PM EST after Sun Nov 7 US clock change).",
            "why_cut_here": "Cuts on maximum legal suspense as Cavendish's Rule 52 stay and Finch witness notice collide directly with Justice Henderson's Ring-Fence four days before capture.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Cavendish wants an emergency Rule 52 stay freezing £160K before Nov 12 by painting Imogen's Youth Fund as an illegal Oct 11 producer tie; Julian must counter strictly via dated chronology without violating the Ring-Fence",
                    "what_if_they_fail": "Rule 52 freezes £160K past Nov 15, triggering Martha's Broadway closing docket automatically",
                    "why_now": "4 days to Nov 11 capture, 5 days to Court of Appeal, 8 days to Nov 15",
                },
                "value_charge_flip": "sunday_momentum: celebratory_91_8pct_and_chicago_sellout -> acute_rule_52_freeze_ambush",
                "active_opposition_and_clock": "Cavendish's emergency Rule 52 stay motion + Alistair Finch witness notice + Ring-Fence non-contact rule",
                "someone_behaves_badly": "Hannah impulsively pushes to ring Covent Garden right away, nearly tripping Justice Henderson's strict Chancery Ring-Fence before Julian stops her cold.",
            },
            "core_problem": "Cavendish uses Alistair Finch as a reluctant appellate witness to trap South Bank into either breaching the Ring-Fence or risking an emergency £160K stay.",
            "pressure_and_dilemma": "Trust Alistair Finch's cold self-interest to tell the calendar truth under oath without contacting him, while anchoring the defense on Oct 19's timestamp.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Company war-room session; offstage boundary intact."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "St. Mark hits 91.8% in Week 44 (3rd straight qualifying week above 90%)."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Cavendish's Rule 52 motion directly targets South Bank's Nov 11 receipts."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen immediately catches the 8-day chronological flaw in Cavendish's stay motion."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Priya prepares Tuesday's Rule 52 opposition protecting Equity UK's residual front."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark holds 91.8%, yet Rule 52 threatens to stall £160K past Nov 15."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Julian strictly enforces Chancery's non-contact Ring-Fence by blocking any call to Alistair Finch."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Gareth's dated Oct 19 minutes prove the Youth Fund arose 8 days AFTER Oct 11 in direct response to Thames Broadcast's Oct 18 cancellation."},
            ],
            "who_knows_what": {
                "npc_imogen": {
                    "knows": ["St. Mark hit 91.8% and Chicago's Music Box sold out 700 seats", "Cavendish's Rule 52 motion tries to tie her Youth Fund back to Oct 11", "Gareth's dated Oct 19 minutes disprove Cavendish flatly"],
                    "falsely_believes": ["Exposing the 8-day timeline gap will make Cavendish drop the stay before Friday"],
                    "hides": ["Fierce Manchester joy seeing her regional cinema idea reach Chicago's Music Box"],
                    "must_not_know": ["That Callum will tweak his lower back Thursday morning in Waterloo rain"],
                    "nested_tom": ["Imogen believes Alistair Finch will tell the exact truth purely to protect his cleared £110,000"],
                },
                "npc_martha": {
                    "knows": ["Week 44 closed at 91.8% with zero discounts", "Cavendish filed an emergency Rule 52 stay targeting £160K"],
                    "falsely_believes": ["Alistair Finch might still waver under subpoena out of spite for South Bank"],
                    "hides": ["Razor anxiety with eight days left on St. Mark's Nov 15 closing docket"],
                    "must_not_know": ["That Alistair's solicitor will deliver an ice-cold corroborating statement Wednesday afternoon"],
                    "nested_tom": ["Martha believes Julian blocking Hannah's call to Covent Garden just saved them from a fatal procedural trap"],
                },
            },
            "cause_and_effect": "Beat 241's Schedule B wall forced Cavendish to pivot -> Because Cavendish served a Rule 52 stay subpoenaing Finch over Oct 11 youth-fund ties, Hannah nearly breaches the Ring-Fence -> Irreversible consequence: Julian keeps non-contact absolute and arms Priya with Oct 19's dated union minutes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Panics that her youth fund caused a legal disaster.",
                    "original_chosen_reaction": "Cuts straight to the exact eight-day calendar proof without blinking.",
                    "new_light_reframe": "Reinforces Imogen's working-class clarity under high-stakes appellate fire.",
                    "voice_fingerprint_check": "Blunt northern common sense cutting straight through legalese belongs uniquely to Imogen Adeyemi.",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Frets over whether Alistair Finch will betray them.",
                    "original_chosen_reaction": "Reads Alistair's cleared £110K self-interest with dry barrister realism.",
                    "new_light_reframe": "Keeps Finch realistic and unsentimental rather than magically redeemed.",
                    "voice_fingerprint_check": "Forensic legal-incentive precision belongs solely to Priya Subramanian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined Ring-Fence restraint turning Cavendish's own witness subpoena back on him.",
                    "whole_life_pressure": "Four days to Nov 11 capture, five to Nov 12 Court of Appeal.",
                    "sensory_perceptions": {
                        "sight": "Naomi's bright Chicago Music Box marquee photo glowing beside Priya's blue Rule 52 stamp.",
                        "hearing": "Greg's steady Manhattan baritone over speaker and rain against South Bank glass.",
                        "touch_and_kinesthetics": "Warm green-room table edge under his steady palm.",
                        "smell": "Wet trench coat wool and lemon tea.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 236 standing silent behind Covent Garden's glass rail while Clive and Nadia held the line."],
                    "emotions": {"surface_emotion": "cool_tactical_discipline", "hidden_underlying_emotion": "quiet_pride_seeing_naomi_and_st_mark_thriving_independently"},
                    "needs": ["Keep Ring-Fence spotless and defeat Rule 52 cleanly"],
                    "intentions": "Let Priya file Oct 19's minutes Tuesday morning and attend Ewan's 3:30 PM acoustic seal.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp appellate focus anticipating every procedural trap Cavendish throws.",
                    "whole_life_pressure": "Drafting the Rule 52 opposition brief before 9:00 AM Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Gareth flipping straight to October 19's stamped Youth Endowment page.",
                        "hearing": "Imogen's crisp calendar rebuttal and Julian halting Hannah cleanly.",
                        "touch_and_kinesthetics": "Damp court folio gripped firmly in her left hand.",
                        "smell": "London rain and ink.",
                        "taste": "Cold peppermint.",
                    },
                    "triggered_memories": ["Beat 232 watching Justice Henderson accept the Ring-Fence Undertaking."],
                    "emotions": {"surface_emotion": "razor_focused_steel", "hidden_underlying_emotion": "fierce_determination_to_win_3_0_on_friday"},
                    "needs": ["File certified Oct 19 minutes ahead of Cavendish's Rule 52 mention"],
                    "intentions": "Deliver the sworn chronology to the Court of Appeal clerk Tuesday morning.",
                    "internal_monologue": "Cavendish tried to manufacture an October eleventh conspiracy out of a grant he himself cancelled on October eighteenth. Alistair will bury that myth in two paragraphs just to keep his hundred and ten grand spotless.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold irritation at Cavendish trying to drag his cleared Covent Garden cash back into court.",
                    "whole_life_pressure": "Instructing his Curzon Street silk on a clipped two-paragraph witness statement.",
                    "sensory_perceptions": {"sight": "Cavendish's witness notice lying beside his cleared £110K Barclays slip.", "hearing": "Clock ticking softly in his Mayfair study.", "touch_and_kinesthetics": "Heavy gold pen resting on cream stationery.", "smell": "Dry paper and wood polish.", "taste": "Single malt."},
                    "triggered_memories": ["Beat 219 sitting in Duke of York's Row Four negotiating Oct 28 cleanly."],
                    "emotions": {"surface_emotion": "icy_mayfair_annoyance", "hidden_underlying_emotion": "grudging_amusement_that_julian_did_not_ring_him"},
                    "needs": ["Keep Covent Garden completely firewalled from South Bank's appeal"],
                    "intentions": "File a surgically literal two-paragraph statement Wednesday confirming zero youth-fund talks occurred on Oct 11.",
                    "internal_monologue": "Cavendish drags my name back into court after I cleared clean? Two frigid paragraphs confirming October eleventh never mentioned a single school grant, and let South Bank sink or swim on its own.",
                    "offscreen_activity": "Instructs his City solicitor to draft an icily literal two-paragraph witness statement confirming zero National Theatre youth-grant discussion occurred on Oct 11.",
                },
            ],
        },
        "screenplay_beat": {"script": script244},
        "player_handoff": {
            "active_dilemma": "St. Mark hits 91.8% and Chicago's Music Box sells out 700 seats, yet Cavendish's Rule 52 stay looms while Ewan's double wool-felt baffles face Tuesday's decisive <=18.0 dB acoustic seal.",
            "prompt": "Advance to Tuesday afternoon, November 9, at 3:30 PM GMT in Lyttelton for Ewan's final acoustic & brass-lock seal and Daniel's viewfinder inspection.",
        },
    }

    return [(p241, beat241), (p242, beat242), (p243, beat243), (p244, beat244)]


def build_chunk_18_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 245-248: Fifteen Point Eight Decibels, Fifty-Four Thousand & One Night Left, Eve of Four Hundred Fifty Screens, Dawn of November Eleventh."""

    # =========================================================================
    # BEAT 245: Tue Nov 9, 2027 - 15:30:00Z (+1d17h10m from Beat 244; 3:30 PM GMT / 10:30 AM EST)
    # National Theatre South Bank, Lyttelton Stage & Rear Dress Circle.
    # Two days to Nov 11 capture. Ewan's double-walled Scottish wool felt duct baffles
    # drop Lyttelton cleanly from 17.6 dB to 15.8 dB! Both machined brass focus-lock pin
    # AND solid brass base-lock dowel are sealed tight by Gareth Price. Daniel climbs up
    # to the rear circle himself, peers through Clive's wide 35mm lens, spots the tiny red
    # tally LED, and watches Clive tape black gaffer straight over it without flinching.
    # =========================================================================
    p245 = (
        "Forty-one hours later on Tuesday afternoon, November 9, at three-thirty PM GMT inside the hushed Lyttelton auditorium "
        "forty-eight hours before Thursday's four-hundred-fifty-cinema live capture, I stand quietly in Row Four with both hands "
        "in my wool coat pockets as Priya Subramanian and Gareth Price hold the independent Equity sound meter beside Ewan MacAllister's "
        "newly double-baffled Scottish wool duct casing in the rear dress circle. When Priya certifies fifteen-point-eight decibels, "
        "two-point-two decibels cleanly under eighteen-point-zero, and Gareth stamps both Ewan's brass focus-lock pin and solid brass "
        "base-lock dowel completely immobile, Daniel climbs up the concrete steps himself to look straight through Clive Henshaw's wide "
        "thirty-five-millimeter viewfinder, spots a pinhole red recording tally light, and freezes until Clive tears a strip of matte "
        "black gaffer tape cleanly across the LED without asking permission. Looking up from Row Four across Simone, Imogen Adeyemi, "
        "Rafael, Hannah Doyle, Callum Reid, and Claire standing easy on Scottish spruce, I log the hardware seal cleanly: "
        "\"Fifteen-point-eight decibels inside a brutalist concrete hall, Ewan: Clydeside wool just beat nineteen-seventies London ductwork twice. "
        "Stamp both brass pins, zero motorized mounts, and Clive's black-taped tally LED straight into Equity UK's Chancery audit file, Gareth and Priya. "
        "Thank you for stepping up to that glass yourself, Daniel, and thank you for taping that red light dead without arguing, Clive. "
        "Zero cameras roll tomorrow during Matinee Four; Thursday at seven-twenty PM GMT, four hundred fifty screens get the exact unmoved wide frame "
        "Daniel just checked with his own eyes, and all six single vetoes stay armed straight through blackout.\""
    )

    script245 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - AFTERNOON",
        "",
        "3:30 PM GMT / 10:30 AM EST. House hushed under work-lights. Up at the rear circle rail, Ewan's doubled wool duct box surrounds Clive's wide 35mm camera as Priya checks the Equity sound meter beside Gareth and Daniel.",
        "",
        "PRIYA",
        f"""Three-thirty-two PM independent Equity acoustic certification: fifteen-point-eight decibels across the empty stalls! Two-point-two full decibels under our eighteen-point-zero ceiling, zero motorized pan-head, zero zoom gear! {sc("W", "location", "loc_lyttelton_stage", 50, {"physical_condition": "double_wool_baffles_15_8db_and_dual_brass_pins_certified_for_nov_11"}, "Ewan's doubled Scottish wool baffles dropped Lyttelton to 15.8 dB with both brass pins sealed")}""",
        "",
        "GARETH",
        "Brass focus-lock pin stamped tight, solid brass base-lock dowel bolted clean through the tripod plate, zero media loaded until Thursday evening!",
        "",
        "EWAN",
        "Told you heavy Scottish wool kills concrete hum dead, Clive! Neither barrel nor mount shifts a hair in a hurricane!",
        "",
        "Daniel leans quietly into Clive's wide 35mm viewfinder, studying all twenty feet of pale Sitka spruce below, then taps one tiny red LED beside the lens barrel.",
        "",
        "DANIEL",
        "The wide frame holds the whole spruce deck honest, Clive. Still, that tiny red tally diode glows like a cigarette in the dark circle. One actor catches that red dot out of the corner of an eye during Act Two, and the room turns into television.",
        "",
        "Without a word of protest, Clive rips two inches of matte black gaffer tape off his wrist and presses it dead flat over the red diode.",
        "",
        "CLIVE",
        f"""Tally light buried dark forever, Daniel. And apologies for barking at you Saturday over concrete ducts; you were right not to yield half a decibel. {sc("M", "person_or_agent", "npc_clive", 25, {"location": "loc_lyttelton_stage", "emotional": "unshakeable_craft_sovereignty -> humble_solidarity_with_daniel"}, "Clive apologized for Saturday's temper and taped the red tally LED dark on sight")}""",
        "",
        "Down on Sitka spruce, Simone glances up toward the darkened rear circle rail beside Imogen and Rafael.",
        "",
        "SIMONE",
        "Zero red glow from down here, Clive! You cannot even tell a lens sits behind that rail!",
        "",
        "JULIAN",
        f"""Fifteen-point-eight decibels inside a brutalist concrete hall, Ewan: Clydeside wool just beat nineteen-seventies London ductwork twice. Stamp both brass pins, zero motorized mounts, and Clive's black-taped tally LED straight into Equity UK's Chancery audit file, Gareth and Priya. Thank you for stepping up to that glass yourself, Daniel, and thank you for taping that red light dead without arguing, Clive. Zero cameras roll tomorrow during Matinee Four; Thursday at seven-twenty PM GMT, four hundred fifty screens get the exact unmoved wide frame Daniel just checked with his own eyes, and all six single vetoes stay armed straight through blackout. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "austere_anniversary_readiness -> quiet_earned_hardware_trust"}, "Daniel verified the unmoved 35mm wide frame and taped tally diode firsthand")}""",
        "",
        "CLAIRE",
        "Hardware locked at three-forty-one PM! Matinee Four sells out tomorrow afternoon, then one sleep to Thursday seven-twenty!",
    ])

    beat245 = {
        "turn_metadata": {
            "beat_id": 245,
            "scene_title": "Fifteen Point Eight Decibels",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-09T15:30:00Z",
            "in_world_day_label": "Tuesday, Nov 9, 2027 - 03:30 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 17 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d17h10m from Beat 244 (2027-11-07T22:20:00Z) to Tue Nov 9, 2027 15:30:00Z (3:30 PM GMT / 10:30 AM EST).",
            "why_cut_here": "Cuts cleanly once 15.8 dB, both brass pins, and Clive's black-taped tally diode earn Daniel's firsthand hardware trust two days before Nov 11.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ewan and Clive must prove <=18.0 dB and zero distracting glass presence to Daniel and Equity UK ahead of Nov 11",
                    "what_if_they_fail": "Daniel invokes his single veto or Chancery's acoustic audit fails, forfeiting £160K",
                    "why_now": "48 hours until Nov 11's 450-cinema capture",
                },
                "value_charge_flip": "acoustic_and_visual_trust: fragile_17_6db_doubt -> verified_15_8db_black_taped_trust",
                "active_opposition_and_clock": "48 hours to Nov 11 capture + live Rule 52 appellate mention pending",
                "someone_behaves_badly": None,
            },
            "core_problem": "Even after beating 18 dB physically, a tiny glowing red tally LED threatens to turn living breath back into self-conscious television.",
            "pressure_and_dilemma": "Prove that every sensory trace of the camera disappears completely before Thursday's 7:20 PM live curtain.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Stage acoustic seal; offstage boundary intact."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Priya filed Oct 19's dated union minutes against Cavendish's Rule 52 stay this morning."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton cleared hardware prep smoothly ahead of Matinee #4."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Simone confirms zero red tally glow from the Sitka spruce deck; all five actor vetoes stay live."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "15.8 dB + focus pin + base-lock dowel + black-taped tally LED certified under Equity UK Clean-Glass."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Hardware certified cleanly toward clearing Nov 11's £160K."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate Two pre-capture acoustic and brass-lock audit passes at 15.8 dB."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£46,000 verified; final Craft Matinee #4 runs tomorrow afternoon."},
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": ["Lyttelton cleared 15.8 dB with both brass pins bolted", "Wide 35mm frame holds the entire Sitka spruce honest", "Clive taped the red tally LED completely dark without arguing"],
                    "falsely_believes": ["Every technical risk to Thursday night is now completely solved"],
                    "hides": ["Startled relief realizing Clive genuinely respects the room's silence now"],
                    "must_not_know": ["That Thursday morning's North Sea gale will force an emergency fiber patch"],
                    "nested_tom": ["Daniel believes Clive apologizing for Saturday's temper meant he finally stopped thinking like a commercial director"],
                },
                "npc_clive": {
                    "knows": ["15.8 dB and dual brass pins are sealed on Gareth's Chancery audit", "Daniel verified the wide viewfinder and accepted the taped tally LED"],
                    "falsely_believes": ["Satellite uplink check Thursday morning will be routine"],
                    "hides": ["Quiet pride standing cleanly beside Ewan and Daniel"],
                    "must_not_know": ["That a North Sea storm will knock out his primary northern Ku-band dish at dawn Thursday"],
                    "nested_tom": ["Clive believes Daniel will keep his veto pen capped Thursday night if the feed holds clean"],
                },
            },
            "cause_and_effect": "Beat 243 authorized Ewan's doubled wool duct baffling -> Because Ewan dropped concrete resonance to 15.8 dB and Clive taped the red tally LED dark on Daniel's sightline check, Gate Two's hardware seal passes cleanly -> Irreversible consequence: Lyttelton stands technically certified 48 hours before Nov 11 capture.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Argues that standard broadcast cameras require tally lights for safety.",
                    "original_chosen_reaction": "Rips black gaffer tape straight off his wrist, seals the LED dark on the spot, and owns his Saturday temper cleanly.",
                    "new_light_reframe": "Completes Clive's arc from Beat 202's 2mm focus slip to total Clean-Glass craft integrity.",
                    "voice_fingerprint_check": "Hands-on gaffer-tape practicality paired with unsentimental British directness belongs solely to Clive Henshaw.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Refuses to even look through the viewfinder on principle.",
                    "original_chosen_reaction": "Climbs up to the concrete booth himself, checks the frame with an author's eye, and catches a tiny sensory detail nobody else noticed.",
                    "new_light_reframe": "Shows Daniel's rigor improving the actual broadcast craft rather than obstructing it.",
                    "voice_fingerprint_check": "Sharp sensory precision ('cigarette in the dark circle') belongs uniquely to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled peace watching Ewan, Clive, and Daniel solve a sensory flaw together while his own hands stay in his coat.",
                    "whole_life_pressure": "Matinee #4 tomorrow afternoon, then Thursday capture and Friday Court of Appeal.",
                    "sensory_perceptions": {
                        "sight": "Matte black gaffer tape pressing flat over a vanishing red dot above the dress circle.",
                        "hearing": "Complete stillness across 890 empty Lyttelton seats at 15.8 dB.",
                        "touch_and_kinesthetics": "Wool coat lining warm over empty hands in Row Four.",
                        "smell": "Clean wool felt and spruce timber.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 202 watching Daniel slam the talkback rail over Lens Two's 2mm pull."],
                    "emotions": {"surface_emotion": "quiet_grounded_assurance", "hidden_underlying_emotion": "profound_satisfaction_seeing_daniel_and_clive_reach_parity"},
                    "needs": ["Keep Wednesday's Matinee #4 crisp and preserve cast rest for Thursday"],
                    "intentions": "Step out with the company after Claire signs off the acoustic log.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Last layer of institutional suspicion melting into watchful craft partnership.",
                    "whole_life_pressure": "Finishing notes on his brand-new third play quietly at night.",
                    "sensory_perceptions": {
                        "sight": "Twenty feet of pale Sitka spruce centered cleanly inside Clive's wide 35mm frame.",
                        "hearing": "Sound of gaffer tape ripping crisp from Clive's wrist.",
                        "touch_and_kinesthetics": "Cool metal camera eyepiece against his spectacles.",
                        "smell": "Wool felt and adhesive tape.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 239 seeing Imogen's mother beaming in Manchester rain outside HOME cinema."],
                    "emotions": {"surface_emotion": "watchful_austere_nod", "hidden_underlying_emotion": "quiet_awe_that_a_camera_can_leave_a_room_unmolested"},
                    "needs": ["Guard Thursday's 7:20 PM live silence all the way to blackout"],
                    "intentions": "Sit beside Gareth's veto desk Thursday night and let the play breathe.",
                    "internal_monologue": "No red dot blinking in the dark, fifteen-point-eight decibels, and twenty feet of honest wood. If Thursday holds like this, Manchester gets the real play.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief hearing 15.8 dB passed while finalizing tomorrow's Matinee #4 seating.",
                    "whole_life_pressure": "Preparing Friday's Court of Appeal seating list for her Finance Chair.",
                    "sensory_perceptions": {"sight": "Matinee #4 100% sold-out seating chart on her South Bank desk.", "hearing": "Thames boat horn faint through double glass.", "touch_and_kinesthetics": "Warm porcelain mug.", "smell": "Fresh print programs.", "taste": "Green tea."},
                    "triggered_memories": ["Beat 234 signing the Youth Access Endowment Compact beside Imogen and Kenneth."],
                    "emotions": {"surface_emotion": "focused_administrative_calm", "hidden_underlying_emotion": "rising_conviction_that_90k_will_close_clean"},
                    "needs": ["Bank Matinee #4's final £8,000 tomorrow to hit £54,000 before Nov 11"],
                    "intentions": "Join the stage wrap tomorrow at 4:30 PM with verified Matinee #4 figures.",
                    "internal_monologue": "Forty-six thousand in the bank, eight thousand more tomorrow afternoon, and four hundred fifty cinemas Thursday night. Twelve state schools are about to beat Thames Broadcast fair and square.",
                    "offscreen_activity": "Verifies 100% paid ticket allocation for Wednesday's Craft Matinee #4 and confirms Kenneth Hargrave's hall-fee waiver.",
                },
            ],
        },
        "screenplay_beat": {"script": script245},
        "player_handoff": {
            "active_dilemma": "Lyttelton's hardware is sealed spotless at 15.8 dB with zero red tally glow; tomorrow brings Craft Matinee #4 (pushing Youth Access to £54,000) and Alistair Finch's sworn witness filing ahead of Nov 11.",
            "prompt": "Advance to Wednesday afternoon, November 10, at 4:30 PM GMT right after Craft Matinee #4 closes and Priya receives Alistair Finch's sworn two-paragraph statement.",
        },
    }

    # =========================================================================
    # BEAT 246: Wed Nov 10, 2027 - 16:30:00Z (+1d1h0m from Beat 245; 4:30 PM GMT / 11:30 AM EST)
    # National Theatre South Bank, Lyttelton Stage.
    # 27 hours before Nov 11 capture. Craft Matinee #4 sells out 890 seats & banks £8,000 net ->
    # £54,000 verified of £90,000 (£36,000 left strictly on tomorrow's 450 cinemas!).
    # Imogen shares Manchester HOME's 98% tally (her mother + 6 Salford hospital colleagues).
    # Halvorsen & Nadia Patel stop by with paid Row Four tickets for tomorrow night.
    # Priya arrives with Alistair Finch's icily literal 2-paragraph witness statement confirming
    # zero NT youth-grant talks occurred Oct 11 (filed purely to shield his cleared £110K!),
    # gutting Cavendish's Rule 52 emergency stay before Friday!
    # =========================================================================
    p246 = (
        "Twenty-five hours later on Wednesday afternoon, November 10, at four-thirty PM GMT on Lyttelton's quiet Sitka spruce "
        "minutes after Craft Matinee Four wraps before eight hundred ninety students and twelve state-school drama teachers, "
        "I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, "
        "and Kenneth Hargrave as Harriet stamps our fourth matinee's eight thousand net pounds onto the ledger, lifting National Theatre's "
        "Youth Access Fund to fifty-four thousand verified of ninety thousand with thirty-six thousand left strictly on tomorrow night's "
        "four hundred fifty cinemas. As Peter Halvorsen and Nadia Patel step quietly up to the apron holding paid Row Four stubs for "
        "tomorrow's seven-twenty capture and Priya Subramanian walks in waving Alistair Finch's newly filed two-paragraph sworn statement "
        "confirming zero youth-grant talks occurred on October eleventh, gutting Cavendish's Rule Fifty-Two stay strictly to keep his own "
        "cleared hundred and ten thousand uncontaminated, I clear the deck early with zero premature victory speeches: "
        "\"Fifty-four thousand verified in daylight across all four craft matinees and Covent Garden's regional seats, Harriet, "
        "thanks to Kenneth's hall-fee waiver and working audiences paying fifteen pounds a head. "
        "Thirty-six thousand stays on tomorrow night's four hundred fifty cinemas, and nobody counts a single pound until blackout clears. "
        "Thank you for buying your own Row Four seats tomorrow night, Peter and Nadia, and credit to Alistair's cold accounting mind, Priya: "
        "he did not swear two paragraphs out of affection for South Bank; he swore the calendar truth to protect his cleared hundred and ten thousand, "
        "and he just cut Cavendish's Rule Fifty-Two stay off at the knees. Claire, clear the deck right now so all five leads rest tonight before seven-twenty tomorrow.\""
    )

    script246 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON",
        "",
        "4:30 PM GMT / 11:30 AM EST. Twenty-seven hours to capture. Harriet stamps Matinee #4's £8,000 sheet beside Kenneth, Tessa, Imogen, and the cast as Peter Halvorsen and Nadia Patel pause at the apron holding paid stalls stubs.",
        "",
        "HARRIET",
        f"""Craft Matinee Four audited clean at eight thousand pounds net, Kenneth's hall-fee waiver logged! Verified Youth Access Fund rises from forty-six thousand to fifty-four thousand pounds of ninety thousand! Exactly thirty-six thousand remaining strictly on tomorrow night's four hundred fifty cinemas! {sc("N", "rule_or_effect", "trg_south_bank_youth_endowment_pledge", 25, {"intensity_level": "54k_verified_of_90k_36k_remaining_strictly_on_nov_11_cinemas"}, "Craft Matinee #4 banked £8,000 net lifting NT Youth Access Fund to £54,000 of £90,000")}""",
        "",
        "IMOGEN",
        "And Manchester HOME just locked ninety-eight percent sold at twelve pounds a seat, Harriet! My mum bought six seats straight across Row Eight for her whole Salford hospital ward!",
        "",
        "HALVORSEN",
        "And Nadia and I bought two face-value Row Four seats for seven-twenty tomorrow night, Daniel. Fair warning: Alistair quietly bought a paid aisle seat in Row Nine too. He never misses the second half of a double bill.",
        "",
        "Priya Subramanian steps crisp down the side aisle holding a stamped Court of Appeal filing receipt.",
        "",
        "PRIYA",
        f"""Better yet, everybody: at three-forty-five PM Alistair Finch's City silk filed his sworn witness statement in answer to Cavendish's subpoena! Two icily literal paragraphs attesting under penalty of perjury that zero discussion of National Theatre youth grants occurred on October eleventh! He did it strictly to firewall his cleared one hundred ten thousand from appellate contamination, and the Court of Appeal clerk just listed Cavendish's Rule Fifty-Two stay for summary refusal Friday morning! {sc("M", "person_or_agent", "npc_priya", 25, {"location": "loc_lyttelton_stage", "emotional": "razor_focused_steel -> electric_pre_appellate_command", "knowledge_gained": "Finch's sworn 2-paragraph statement gutted Cavendish's Rule 52 stay ahead of Friday"}, "Alistair Finch's self-interested sworn calendar truth dismantled Cavendish's emergency Rule 52 stay")}""",
        "",
        "NADIA PATEL",
        "Alistair really hates sloppy lawyers more than he hates losing a bet. Break legs tomorrow night, all five of you!",
        "",
        "JULIAN",
        f"""Fifty-four thousand verified in daylight across all four craft matinees and Covent Garden's regional seats, Harriet, thanks to Kenneth's hall-fee waiver and working audiences paying fifteen pounds a head. Thirty-six thousand stays on tomorrow night's four hundred fifty cinemas, and nobody counts a single pound until blackout clears. Thank you for buying your own Row Four seats tomorrow night, Peter and Nadia, and credit to Alistair's cold accounting mind, Priya: he did not swear two paragraphs out of affection for South Bank; he swore the calendar truth to protect his cleared hundred and ten thousand, and he just cut Cavendish's Rule Fifty-Two stay off at the knees. Claire, clear the deck right now so all five leads rest tonight before seven-twenty tomorrow. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_stage", "emotional": "quiet_grounded_assurance -> poised_eve_of_capture_calm"}, "Julian honored Matinee #4's £54K milestone and cleared the stage early for full ensemble rest before Nov 11")}""",
        "",
        "CLAIRE",
        "Deck clear at four-forty-two PM! Rest your voices, everybody; tomorrow morning fiber and satellite test at ten, curtain seven-twenty sharp!",
    ])

    beat246 = {
        "turn_metadata": {
            "beat_id": 246,
            "scene_title": "Fifty-Four Thousand and One Night Left",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-10T16:30:00Z",
            "in_world_day_label": "Wednesday, Nov 10, 2027 - 04:30 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 1 hour",
            "calendar_check": "Advances monotonically +1d1h from Beat 245 (2027-11-09T15:30:00Z) to Wed Nov 10, 2027 16:30:00Z (4:30 PM GMT / 11:30 AM EST).",
            "why_cut_here": "Cuts cleanly at £54K verified and Rule 52 gutted, giving the five leads one quiet night before Thursday's 450-cinema crucible.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op needs Matinee #4's final £8K and Finch's honest calendar testimony to clear the runway for tomorrow's 450-cinema capture",
                    "what_if_they_fail": "Rule 52 freezes £160K before Friday or the Youth Access gap stays too wide for Nov 11 to bridge",
                    "why_now": "27 hours until Nov 11 capture and 41 hours until Fri Nov 12 Court of Appeal",
                },
                "value_charge_flip": "pre_capture_runway: dual_legal_and_funding_squeeze -> 54k_cleared_rule_52_blunted",
                "active_opposition_and_clock": "£36,000 remaining strictly on Nov 11's 450 cinemas + Fri Nov 12 full Court of Appeal argument",
                "someone_behaves_badly": None,
            },
            "core_problem": "All four craft matinees are now exhausted at £54,000; the final £36,000 for twelve schools AND St. Mark's £160K survival ride entirely on one live unedited performance tomorrow night.",
            "pressure_and_dilemma": "Rest five artists cleanly on the eve of 450 cinemas while holding full legal focus for Friday's Court of Appeal hearing.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Deck clears early ahead of Julian and Simone's quiet eve-of-capture evening in Southwark."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Schedule B and Oct 19 open minutes neutralize Cavendish's Rule 52 stay."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "All four craft matinees complete; December extension now rests squarely on Nov 11 regional UK cinema turnout."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen's mother and six Salford ward colleagues booked Row Eight at Manchester HOME (98% sold)."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Halvorsen and Nadia buy Row Four tickets for Nov 11; Finch buys Row Nine and files cold corroborating statement."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Rule 52 stay blunted ahead of Friday, keeping Barclays' Nov 11 £160K path clear."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Ring-Fence respected 100%; Finch swore the truth wholly independently without South Bank contact."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£54,000 verified of £90,000 (£14K + £24K + £8K + £8K); final £36,000 rides solely on tomorrow's 450 cinemas."},
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": ["£54,000 is verified of £90,000 after all four craft matinees", "Manchester HOME hit 98% sold", "Finch's sworn statement blunted Cavendish's Rule 52 stay"],
                    "falsely_believes": ["Tomorrow morning's uplink check will be smooth sailing"],
                    "hides": ["Quiet awe realizing twelve state schools are within one night of full funding"],
                    "must_not_know": ["That a North Sea storm will knock out the northern UK satellite dish overnight"],
                    "nested_tom": ["Harriet believes Alistair buying Row Nine shows genuine sporting respect underneath his Mayfair armor"],
                },
                "npc_halvorsen": {
                    "knows": ["He and Nadia hold paid Row Four seats tomorrow night", "Alistair bought a paid aisle seat in Row Nine", "Finch's two-paragraph affidavit protected his own £110K while helping South Bank"],
                    "falsely_believes": ["Alistair's only remaining plan for 2028 is touring Europe"],
                    "hides": ["Warm genuine pride standing on Lyttelton's apron beside Nadia Patel"],
                    "must_not_know": ["That Alistair is quietly optioning a West 45th Street Broadway house for Spring 2028"],
                    "nested_tom": ["Halvorsen believes Nadia Patel is ready to direct her own mainstage production next year"],
                },
            },
            "cause_and_effect": "Beat 244 preserved strict Ring-Fence non-contact -> Because Finch protected his own cleared £110K with a literal two-paragraph statement and Matinee #4 banked £8K, Rule 52 stalls and Youth Access hits £54K -> Irreversible consequence: the entire £36K youth remainder and £160K Broadway wire ride on tomorrow night's single unmoving frame.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Declares Alistair Finch has finally had a change of heart.",
                    "original_chosen_reaction": "Points out crisply that Finch swore two icy paragraphs solely to firewall his own cleared £110,000 from appellate contamination.",
                    "new_light_reframe": "Preserves Alistair Finch's shrewd, self-interested realism completely intact.",
                    "voice_fingerprint_check": "Dry, unsentimental barrister clarity belongs solely to Priya Subramanian.",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Gives a solemn speech about the democratization of art.",
                    "original_chosen_reaction": "Grins fiercely announcing her mum bought six seats straight across Row Eight at Manchester HOME for her whole Salford hospital ward.",
                    "new_light_reframe": "Grounds 450 global screens in six specific hospital cleaners sitting together in Manchester.",
                    "voice_fingerprint_check": "Warm, specific northern working-class pride belongs uniquely to Imogen Adeyemi.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed composure protecting the cast's evening rest before the biggest 48 hours of the season.",
                    "whole_life_pressure": "Nov 11 capture tomorrow night, Nov 12 Court of Appeal Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Harriet's clean £54,000 ledger resting beside Priya's stamped Court of Appeal receipt.",
                        "hearing": "Nadia Patel's quick laugh and Claire dismissing the stage early.",
                        "touch_and_kinesthetics": "Dry evening chill drifting from the loading dock.",
                        "smell": "Spruce wood and faint autumn rain.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 234 when £90,000 looked like an impossible cliff right after Chancery."],
                    "emotions": {"surface_emotion": "poised_pre_battle_calm", "hidden_underlying_emotion": "warm_anticipation_of_one_quiet_night_home_with_simone"},
                    "needs": ["Get Simone home off South Bank before evening rain worsens"],
                    "intentions": "Walk back across Southwark Bridge beside Simone and switch both phones off.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Pure northern joy seeing Manchester HOME sell 98% for her mother's ward.",
                    "whole_life_pressure": "Her mum texted twice asking what color cardigan shows up best outside cinema lobbies.",
                    "sensory_perceptions": {
                        "sight": "Four completed matinee tallies stacked crisp on Harriet's clipboard.",
                        "hearing": "Halvorsen and Nadia wishing all five leads well.",
                        "touch_and_kinesthetics": "Warm steel tea flask tucked under her elbow.",
                        "smell": "Yorkshire tea and Sitka spruce.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Beat 196 telling Daniel her mum worked forty years as a Manchester hospital cleaner."],
                    "emotions": {"surface_emotion": "radiant_northern_pride", "hidden_underlying_emotion": "fierce_resolve_to_nail_every_syllable_for_row_eight_in_manchester"},
                    "needs": ["Eat early supper and sleep nine hours before Thursday night"],
                    "intentions": "Head straight back to her Southwark rental with Hannah and Callum.",
                    "internal_monologue": "Six Salford ward nurses sitting across Row Eight at Manchester HOME tomorrow night. Thirty-six grand left for twelve schools, and we are taking it clean.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Stepped out five minutes early to grab dry groceries near Waterloo before rain turns heavy.",
                    "whole_life_pressure": "Carrying his own heavy rain-slick crate of stage-side herbal tea and books home.",
                    "sensory_perceptions": {"sight": "Wind whipping rain sideways across Waterloo pavements.", "hearing": "Bus brakes hissing on wet asphalt.", "touch_and_kinesthetics": "Cool rain on his wool collar.", "smell": "Wet concrete.", "taste": "Cold air."},
                    "triggered_memories": ["Beat 184 pushing through Edinburgh Opening Night with a fever rasp."],
                    "emotions": {"surface_emotion": "cheerful_glasgow_grit", "hidden_underlying_emotion": "quiet_excitement_for_four_hundred_fifty_cinemas"},
                    "needs": ["Get dry indoors and rest before Thursday"],
                    "intentions": "Rest his voice tonight ahead of tomorrow's live capture.",
                    "internal_monologue": "Glasgow Film Theatre is sold out at twelve quid a seat tomorrow night. My auntie gets to see our sideways chair without buying a Euston ticket.",
                    "offscreen_activity": "Walks home through gathering North Sea gale rain past Waterloo station ahead of tomorrow morning's crate-lifting back tweak.",
                },
            ],
        },
        "screenplay_beat": {"script": script246},
        "player_handoff": {
            "active_dilemma": "Matinee #4 lifts Youth Access to £54,000 and Finch's sworn statement blunts Rule 52, leaving one quiet Southwark evening before Thursday's 450-cinema capture.",
            "prompt": "Advance to Wednesday night, November 10, at 10:10 PM GMT inside Julian and Simone's Southwark flat under trg_offstage_parity_vow.",
        },
    }

    # =========================================================================
    # BEAT 247: Wed Nov 10, 2027 - 22:10:00Z (+5h40m from Beat 246; 10:10 PM GMT / 5:10 PM EST)
    # Southwark Brick Flat near Borough Market.
    # Earned Consensual Adult Intimacy under trg_offstage_parity_vow:
    # 50% non-graphic soft-erotic adult sensuality / 50% crisp HBO fade-to-black!
    # Both phones powered dark beside Beat 64's brass Grove Street key & plain London latch key.
    # =========================================================================
    p247 = (
        "Five hours and forty minutes later on Wednesday night, November 10, at ten-ten PM GMT inside our quiet brick flat near Borough Market "
        "as a rising North Sea gale rattles dark slate casements outside, I switch both our phones completely dark beside Beat Sixty-Four's "
        "Grove Street brass key and our plain London latch key on the narrow oak table under one low amber reading lamp. "
        "Crossing worn floorboards toward the shuttered window where Simone leans easy in a soft bronze silk slip dress with her dark hair "
        "unpinned across one shoulder, I drop every single trace of tomorrow's four hundred fifty cinemas and Friday's Court of Appeal under "
        "our Offstage Parity Rule and answer her quiet look straight before touching her: "
        "\"Both phones dark beside our two keys, Simone, and zero satellites or appellate briefs crossing this floor until dawn. "
        "Take one unvarnished truth under our rule before I kiss you: tomorrow night four hundred fifty screens across two continents watch "
        "what we built on white spike tape a year ago, and Friday morning the Court of Appeal decides whether it stays law. "
        "Yet standing three feet from you tonight, the only thing I truly fear losing is forgetting how to be ordinary together once the siege ends. "
        "Stop listening to the wind against that glass and come close to me.\""
    )

    script247 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:10 PM GMT / 5:10 PM EST. Rising autumn wind brushes dark Borough panes. One warm reading lamp glows over Beat 64's Grove Street brass key, their plain London latch key, and two dark phones. Simone turns from the shuttered casement in a soft bronze silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark beside our two keys, Simone, and zero satellites or appellate briefs crossing this floor until dawn. Take one unvarnished truth under our rule before I kiss you: tomorrow night four hundred fifty screens across two continents watch what we built on white spike tape a year ago, and Friday morning the Court of Appeal decides whether it stays law. Yet standing three feet from you tonight, the only thing I truly fear losing is forgetting how to be ordinary together once the siege ends. Stop listening to the wind against that glass and come close to me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_southwark_flat", "emotional": "poised_eve_of_capture_calm -> deeply_unarmored_eve_of_nov_11_devotion"}, "Julian honored trg_offstage_parity_vow completely on the eve of Nov 11's 450-cinema capture")}""",
        "",
        "Simone smiles slow and luminous, stepping straight across worn oak floorboards into his reach as both warm hands slide lightly up behind his neck.",
        "",
        "SIMONE",
        f"""Listen to you, naming the quiet fear nobody ever puts on a Playbill. Four hundred fifty screens tomorrow, a courtroom Friday, and yet right here you are asking how we keep our ordinary mornings once the noise stops. You never have to manufacture a crisis to keep me in your doorway, Julian. Now forget the gale outside and kiss me slow. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_southwark_flat", "emotional": "radiant_unhurried_devotion -> luminous_unhurried_intimacy", "social_relational": "deepened_southwark_adult_parity_eve_of_nov_11"}, "Simone met Julian's unarmored honesty in complete equal adult closeness on the eve of Nov 11")}""",
        "",
        "Her lips part warm and unhurried against his in a slow, deep kiss as Julian's palms glide gently down smooth bronze silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while the wind runs over the river. Nobody owns a single breath of tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm along my throat and leave every camera and courtroom in London until sunrise wakes up. Come inside with me now.",
        "",
        "Warm palms ease the slender bronze strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat247 = {
        "turn_metadata": {
            "beat_id": 247,
            "scene_title": "Eve of Four Hundred Fifty Screens",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-11-10T22:10:00Z",
            "in_world_day_label": "Wednesday, Nov 10, 2027 - 10:10 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 40 minutes",
            "calendar_check": "Advances monotonically +5h40m from Beat 246 (2027-11-10T16:30:00Z) to Wed Nov 10, 2027 22:10:00Z (10:10 PM GMT / 5:10 PM EST).",
            "why_cut_here": "Cuts cleanly on 50% non-graphic soft-erotic adult sensuality / 50% crisp HBO fade-to-black right before Thursday morning's storm-struck capture dawn.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone claim one wholly unarmored, camera-free adult night on the eve of the 48-hour climax",
                    "what_if_they_fail": "They slip back into crisis-driven adrenaline instead of real human partnership",
                    "why_now": "Eve of Thu Nov 11's 450-cinema capture and Fri Nov 12's Court of Appeal",
                },
                "value_charge_flip": "intimate_grounding: pre_climax_tension -> unhurried_equal_devotion",
                "active_opposition_and_clock": "Rising North Sea gale outside Southwark glass + 21 hours to 7:20 PM live capture",
                "someone_behaves_badly": None,
            },
            "core_problem": "After a full year of nonstop institutional sieges, Julian quietly fears what happens to their intimacy when crisis stops acting as glue.",
            "pressure_and_dilemma": "Name that ordinary human vulnerability aloud under trg_offstage_parity_vow rather than hiding behind pre-opening bravery.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly in complete unarmored adult parity; zero director armor, zero stage cues."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Left off theater property with phones powered dark until dawn."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Left outside the flat latch until morning."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Ensemble resting cleanly offstage until tomorrow's call."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Phones dark overnight ahead of Nov 11 capture and Nov 12 Court of Appeal."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark holds steady while London rests."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate Two hardware stands sealed at 15.8 dB for tomorrow night."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "£54,000 verified; final £36,000 waits for tomorrow night."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Both phones are dark beside Beat 64's Grove Street key and their London latch key", "Julian admitted honestly he wants to keep ordinary mornings alive once the siege ends"],
                    "falsely_believes": ["Tomorrow morning's fiber and satellite check will be routine"],
                    "hides": ["Deep, radiant certainty that she wants a real post-siege home beside him"],
                    "must_not_know": ["That a North Sea gale will knock out Clive's northern satellite dish overnight and Callum will tweak his lower back at Waterloo"],
                    "nested_tom": ["Simone believes Julian naming his fear of ordinary quiet proves his old need for dramatic armor is gone forever"],
                },
            },
            "cause_and_effect": "Beat 246 cleared the deck early after Matinee #4 hit £54K -> Because Julian and Simone protect their unarmored adult parity before the 48-hour climax, both enter Capture Day completely grounded -> Irreversible consequence: their relationship pivots cleanly toward real post-siege partnership as the North Sea storm hits dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Promises dramatically that tomorrow will be the greatest triumph of their lives.",
                    "original_chosen_reaction": "Answers Julian's fear of post-siege ordinariness directly and warmly, affirming she never needed crisis adrenaline to choose him.",
                    "new_light_reframe": "Foreshadows Season 5's deeper personal question of building a life after winning.",
                    "voice_fingerprint_check": "Clear, unsentimental, unhurried emotional honesty belongs strictly to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total release of director armor under trg_offstage_parity_vow on the eve of the biggest 48 hours of Season 4.",
                    "whole_life_pressure": "Phones dark until 8:15 AM GMT.",
                    "sensory_perceptions": {
                        "sight": "Amber reading lamp catching bronze silk and both brass house keys side by side.",
                        "hearing": "Autumn wind brushing dark Borough glass and Simone's low breath.",
                        "touch_and_kinesthetics": "Warm palms sliding along smooth silk and warm skin.",
                        "smell": "Rain air and warm linen.",
                        "taste": "Warm skin and quiet breath.",
                    },
                    "triggered_memories": ["Beat 13 first stepping inside offstage parity one year ago."],
                    "emotions": {"surface_emotion": "unhurried_tenderness", "hidden_underlying_emotion": "deep_settled_belonging"},
                    "needs": ["Hold Simone completely present with zero clocks between them"],
                    "intentions": "Switch off every outside thought and stay wholly inside the quiet evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete adult ease matching Julian's unarmored candor.",
                    "whole_life_pressure": "7:20 PM live capture tomorrow across 450 screens.",
                    "sensory_perceptions": {
                        "sight": "Julian's open unguarded gaze in warm amber light.",
                        "hearing": "Soft gale wind outside and quiet heartbeat beneath her palm.",
                        "touch_and_kinesthetics": "Warm mouth along her throat and collarbone, steady hands at her waist.",
                        "smell": "Clean cotton and autumn rain.",
                        "taste": "Warmth of his kiss.",
                    },
                    "triggered_memories": ["Beat 64 placing her ordinary Grove Street spare key in his palm."],
                    "emotions": {"surface_emotion": "radiant_unhurried_warmth", "hidden_underlying_emotion": "complete_equal_devotion"},
                    "needs": ["Meet Julian wholly unhurried before tomorrow wakes up"],
                    "intentions": "Draw him into the darkened bedroom and leave the gale outside.",
                    "internal_monologue": "No director armor, no brass clicks, no crisis keeping us in the same doorway. Just two grown adults choosing each other before the storm wakes up.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Checking overnight Met Office gale warnings from Lyttelton's broadcast truck.",
                    "whole_life_pressure": "Monitoring primary Ku-band northern UK satellite signal strength through midnight gusts.",
                    "sensory_perceptions": {"sight": "Amber wind-shear alert flashing across his uplink monitor.", "hearing": "Gale rattling aluminum roof panels on South Bank.", "touch_and_kinesthetics": "Cold coffee mug gripped tight.", "smell": "Warm electronics.", "taste": "Stale espresso."},
                    "triggered_memories": ["Beat 239 celebrating 412 spotless screens at Covent Garden."],
                    "emotions": {"surface_emotion": "alert_technical_vigilance", "hidden_underlying_emotion": "growing_dread_that_the_north_sea_gale_will_clip_manchester_uplink"},
                    "needs": ["Keep Manchester HOME and Glasgow Film Theatre live tomorrow night"],
                    "intentions": "Stand by at 5:00 AM with fiber routing diagrams if the Ku-band dish drops.",
                    "internal_monologue": "Fifty-knot gusts slamming into the northern satellite hub right now. If Ku-band drops before sunrise, Ewan and I are running dedicated fiber through South Bank concrete.",
                    "offscreen_activity": "Monitors intensifying North Sea gale gusts degrading the primary Ku-band satellite feed to 42 northern UK cinemas.",
                },
            ],
        },
        "screenplay_beat": {"script": script247},
        "player_handoff": {
            "active_dilemma": "Southwark's unarmored evening fades cleanly to black as the North Sea gale intensifies outside.",
            "prompt": "Cut past the fade-to-black to Thursday morning, November 11, at 8:15 AM GMT as live Capture Day crises hit both Clive's northern UK link and Callum's back.",
        },
    }

    # =========================================================================
    # BEAT 248: Thu Nov 11, 2027 - 08:15:00Z (+10h05m from Beat 247; 8:15 AM GMT / 3:15 AM EST)
    # Southwark Brick Flat Kitchen - Dawn Aftermath cut directly from Beat 247 fade-to-black!
    # Double live-capture crisis:
    # 1) Clive Henshaw reports a North Sea gale knocked out the primary Ku-band satellite dish
    #    feeding 42 northern UK cinemas (including Manchester HOME & Glasgow Film Theatre!),
    #    forcing an emergency dedicated fiber patch with Ewan before 5:00 PM with zero audio compression.
    # 2) Hannah Doyle calls raw-voiced: Callum Reid tweaked his lower back helping lift a wet
    #    crate outside Waterloo in the storm - cleared by Equity physio with zero line loss,
    #    yet cannot yank his sideways wooden chair across raw spruce one-handed!
    # =========================================================================
    p248 = (
        "Cutting ten hours and five minutes past the fade-to-black into storm-washed Thursday dawn, November 11, at eight-fifteen AM GMT "
        "inside our Southwark kitchen beside two steaming coffee mugs and both brass house keys on the oak counter, I power my phone back on "
        "straight into two sharp Capture Day emergencies eleven hours before our seven-twenty curtain. "
        "First, Clive Henshaw crackles urgent from Lyttelton's broadcast truck reporting that overnight North Sea gale gusts knocked out "
        "the primary Ku-band satellite dish feeding forty-two northern UK cinemas including Imogen's mother at Manchester HOME and Glasgow Film Theatre, "
        "requiring a dedicated dark-fiber reroute patched cleanly through South Bank before five PM with zero audio compression. "
        "Second, Hannah Doyle breaks in on speaker reporting Callum Reid tweaked his lower back lifting a rain-slick crate outside Waterloo "
        "this morning: Equity physio cleared him cleanly to perform tonight, yet he cannot haul his Beat One-Eighteen sideways wooden chair "
        "across raw spruce one-handed without flaring the spasm. Setting the carafe flat beside Simone's steady hand without panicking or "
        "stepping onto the cast's floor, I answer both calls straight: "
        "\"Zero compression shortcuts on that backup fiber, Clive, and nobody lets Manchester HOME or Glasgow go dark while Imogen's mum holds Row Eight tickets. "
        "Put Ewan MacAllister straight onto National Theatre's dark-fiber conduit with your broadcast engineer right now so forty-two northern screens "
        "lock green beside Chicago's Music Box by four PM, keeping our fifteen-point-eight-decibel seal untouched. "
        "And hear me dead clear on Callum, Hannah: thank him for calling Equity physio at seven-thirty instead of hiding a back spasm. "
        "Zero director re-blocking from Southwark: at two o'clock sound check, Ewan puts wool felt glide pads under Callum's chair legs, "
        "and you, Imogen, and Callum share that chair turn smoothly inside Amber Nine's eighty-six seconds without Callum lifting a pound.\""
    )

    script248 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:15 AM GMT / 3:15 AM EST. Gale rain lashes Borough glass above two steaming mugs and both brass keys. Simone leans steady in a slate cardigan beside Julian as Clive Henshaw and Hannah Doyle cut in urgent on speaker.",
        "",
        "CLIVE (V.O.)",
        "Bad weather report from Lyttelton's truck, you two! Fifty-knot North Sea gusts snapped the primary Ku-band satellite uplink at six AM! Forty-two northern UK cinemas just lost satellite lock, including Manchester HOME and Glasgow Film Theatre! I can patch onto National Theatre's dedicated dark-fiber backbone before five PM, provided Ewan helps pull conduit without breaking our fifteen-point-eight-decibel seal!",
        "",
        "HANNAH (V.O.)",
        f"""And add a live human hit before nine AM, Julian and Simone! Callum Reid tweaked his lower back hauling a soaked book crate out of a puddle at Waterloo twenty minutes ago! Equity UK physio already examined him: zero disc injury, medically cleared for seven-twenty tonight, yet if he yanks our sideways wooden chair one-handed across raw spruce, his back locks cold! {sc("M", "person_or_agent", "npc_callum", 25, {"physiological": "healthy -> mild_lower_back_spasm_medically_cleared_zero_lifting"}, "Callum tweaked his lower back in Waterloo gale rain on the morning of Nov 11 capture")}""",
        "",
        "Simone sets her mug down calmly, dark eyes bright with dry, fearless clarity.",
        "",
        "SIMONE",
        "First my winter rasp before Critics' Preview, then Callum's fever in Edinburgh, then Rafael's knee before Opening Night, and now a North Sea gale plus Callum's back on Capture Day. We really never get an easy curtain, do we?",
        "",
        "JULIAN",
        f"""Zero compression shortcuts on that backup fiber, Clive, and nobody lets Manchester HOME or Glasgow go dark while Imogen's mum holds Row Eight tickets. Put Ewan MacAllister straight onto National Theatre's dark-fiber conduit with your broadcast engineer right now so forty-two northern screens lock green beside Chicago's Music Box by four PM, keeping our fifteen-point-eight-decibel seal untouched. And hear me dead clear on Callum, Hannah: thank him for calling Equity physio at seven-thirty instead of hiding a back spasm. Zero director re-blocking from Southwark: at two o'clock sound check, Ewan puts wool felt glide pads under Callum's chair legs, and you, Imogen, and Callum share that chair turn smoothly inside Amber Nine's eighty-six seconds without Callum lifting a pound. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_southwark_flat", "emotional": "deeply_unarmored_eve_of_nov_11_devotion -> razor_capture_day_command"}, "Julian routed northern UK screens onto uncompressed dark fiber and kept Callum's chair fix peer-led on wool felt pads")}""",
        "",
        "CLIVE (V.O.)",
        "Dark-fiber patch rolling with Ewan right now! Manchester HOME and Glasgow stay live!",
        "",
        "HANNAH (V.O.)",
        "Wool felt glide pads under the chair and Imogen sharing the angle with me at two PM! Callum sends his stubborn Glaswegian thanks; see you both at Lyttelton!",
    ])

    beat248 = {
        "turn_metadata": {
            "beat_id": 248,
            "scene_title": "Dawn of November Eleventh: Gale Over Manchester",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-11-11T08:15:00Z",
            "in_world_day_label": "Thursday, Nov 11, 2027 - 08:15 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 5 minutes",
            "calendar_check": "Advances monotonically +10h05m from Beat 247 (2027-11-10T22:10:00Z) to Thu Nov 11, 2027 08:15:00Z (8:15 AM GMT / 3:15 AM EST).",
            "why_cut_here": "Cuts crisp from the overnight fade-to-black into genuine live-theater & technical Capture Day friction, launching the sprint to 7:20 PM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive needs dark-fiber rerouting to save 42 northern UK cinemas (including Manchester HOME) and Hannah/Callum need a zero-lift solution for the sideways chair before 7:20 PM",
                    "what_if_they_fail": "42 northern UK screens go black (killing £36K youth fund receipts) or Callum's back locks mid-capture triggering a veto",
                    "why_now": "11 hours until Lyttelton's single unrepeatable Nov 11 capture night",
                },
                "value_charge_flip": "capture_morning: calm_afterglow -> double_storm_and_injury_fire",
                "active_opposition_and_clock": "North Sea gale Ku-band outage (42 northern screens) + Callum's lower-back spasm + 11h to 7:20 PM",
                "someone_behaves_badly": None,
            },
            "core_problem": "Nature and ordinary human fragility strike simultaneously on Capture Day morning, testing whether hardware and ensemble solidarity hold under load.",
            "pressure_and_dilemma": "Fix both 42 northern screens and Callum's sideways chair without violating 15.8 dB, zero audio compression, or ensemble floor autonomy.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Clean dawn transition from unarmored night into aligned Capture Day partnership."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Zero shortcuts on audio fidelity or actor safety."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "42 northern UK cinemas carry the bulk of tonight's £36K youth-fund remainder."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Hannah, Imogen, and Callum solve the chair turn peer-to-peer on wool glide pads during 2 PM sound check."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Dark-fiber reroute preserves uncompressed audio and 15.8 dB acoustic seal intact."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark's Nov 15 survival rides on tonight's £160K passing clean."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate Two tonight requires 15.8 dB and zero compression intact across all 450 screens."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Saving Manchester HOME and Glasgow Film Theatre protects tonight's £36K+ regional receipts."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["North Sea gale knocked out northern UK Ku-band satellite for 42 cinemas including Manchester HOME", "Clive and Ewan are patching dedicated dark fiber by 4 PM", "Callum tweaked his lower back and Hannah/Imogen will glide the felt-padded chair with him at 2 PM"],
                    "falsely_believes": ["Callum will be nervous about sharing the chair turn live on 450 screens"],
                    "hides": ["Quiet amusement realizing every opening they have ever survived had one last human curveball"],
                    "must_not_know": ["How deeply Daniel's eyes will soften when he watches Hannah and Imogen glide Callum's chair seamlessly tonight"],
                    "nested_tom": ["Simone believes Imogen finding out Manchester HOME nearly went dark will make her play tonight like lightning"],
                },
                "npc_callum": {
                    "knows": ["Equity physio cleared him strictly with zero heavy lifting", "Ewan is fitting wool felt glide pads under his sideways chair legs", "Hannah and Imogen will share the chair turn cleanly during 2 PM sound check"],
                    "falsely_believes": ["Sharing the chair turn might look clumsy on Clive's wide 35mm lens"],
                    "hides": ["Sharp embarrassment tweaking his back on the morning of 450 cinemas"],
                    "must_not_know": ["That sharing the chair turn silently will actually deepen Act Two's visual intimacy on the wide frame"],
                    "nested_tom": ["Callum believes Julian refusing to step in from Southwark shows complete trust in the five of them"],
                },
            },
            "cause_and_effect": "Beat 247 grounded Julian and Simone before Capture Day -> Because a North Sea gale knocked out 42 northern screens and Callum tweaked his back, Clive/Ewan reroute dark fiber and Hannah/Imogen/Callum adapt the felt-padded chair hands-off -> Irreversible consequence: all 450 cinemas and all 5 actors arrive at 7:12 PM intact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics that the broadcast is cursed.",
                    "original_chosen_reaction": "Dryly ticks off every real human snag they turned into live gold from Critics' Preview to Edinburgh to Opening Night.",
                    "new_light_reframe": "Weaves all four seasons of lived continuity naturally into one witty, grounded line.",
                    "voice_fingerprint_check": "Dry historical self-awareness and calm courage belong strictly to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Calm operational clarity linking fiber redundancy and wool glide pads without crossing onto actor territory.",
                    "whole_life_pressure": "Eleven hours until 7:20 PM GMT live capture curtain.",
                    "sensory_perceptions": {
                        "sight": "Gale rain streaming down dark Borough glass beside two steaming stoneware mugs.",
                        "hearing": "Clive's urgent truck radio static and Hannah's crisp calm.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting steady against his palm.",
                        "smell": "Fresh black coffee and toast.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Beat 222 handling Rafael's swollen knee with Ewan's Sitka spruce ramp 29 days ago."],
                    "emotions": {"surface_emotion": "razor_calm_pragmatism", "hidden_underlying_emotion": "fierce_trust_in_ewan_and_the_five_leads"},
                    "needs": ["Verify 450 cinemas locked green on dark fiber by 4 PM"],
                    "intentions": "Walk across Southwark Bridge with Simone and check Clive's fiber link from the rear rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded morning resilience after a wholly unarmored night.",
                    "whole_life_pressure": "Vocal warm-ups at 5:30 PM ahead of 7:20 PM live capture.",
                    "sensory_perceptions": {
                        "sight": "Both brass house keys shining quietly beside Julian's phone.",
                        "hearing": "Wind rattling sash frames while Julian answers both crises flat and steady.",
                        "touch_and_kinesthetics": "Warm slate cardigan wrapped snug around her shoulders.",
                        "smell": "Coffee and rain.",
                        "taste": "Hot coffee.",
                    },
                    "triggered_memories": ["Beat 55 stepping into Critics' Preview with a raw vocal rasp."],
                    "emotions": {"surface_emotion": "dry_fearless_warmth", "hidden_underlying_emotion": "electric_readiness_for_tonight"},
                    "needs": ["Keep her voice warm and support Callum at 2 PM sound check"],
                    "intentions": "Finish breakfast and walk over the bridge to Lyttelton.",
                    "internal_monologue": "Winter rasp in New York, fever in Scotland, Rafael's knee in October, and a North Sea gale on November eleventh. Every single time, the flaw became the heart of the night.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Grinning fiercely pulling dark-fiber conduit alongside NT sound engineers while keeping wool felt strips in his pocket for Callum's chair.",
                    "whole_life_pressure": "Three hours to lock 42 northern screens green AND glue wool glide pads onto Callum's chair.",
                    "sensory_perceptions": {"sight": "Yellow fiber-optic cable snaking cleanly into South Bank's junction box.", "hearing": "Gale roaring outside the loading bay shutter.", "touch_and_kinesthetics": "Thick rubber cable sheathing slick in his hands.", "smell": "Ozone, rain, and wool felt.", "taste": "Strong tea."},
                    "triggered_memories": ["Beat 236 dropping a machined brass base-lock dowel onto Finch's velvet rail."],
                    "emotions": {"surface_emotion": "fierce_clydeside_grit", "hidden_underlying_emotion": "deep_pride_saving_glasgow_and_manchester_screens"},
                    "needs": ["Lock Glasgow Film Theatre and Manchester HOME green by 4 PM"],
                    "intentions": "Patch fiber clean, verify 15.8 dB still holds, and pad Callum's chair legs before 2 PM.",
                    "internal_monologue": "No gale out of the North Sea is shutting Glasgow Film Theatre tonight. Fiber patched by three, felt pads glued by two, fifteen-point-eight decibels unbroken.",
                    "offscreen_activity": "Pulls dedicated dark-fiber redundancy with Clive's broadcast engineer restoring 42 northern UK screens and fits silent wool glide pads to Callum's sideways chair.",
                },
            ],
        },
        "screenplay_beat": {"script": script248},
        "player_handoff": {
            "active_dilemma": "Dark fiber is being patched for 42 northern screens and wool felt glide pads are going under Callum's sideways chair as the clock races toward 7:20 PM GMT live capture.",
            "prompt": "Advance to Thursday night, November 11, at 7:12 PM GMT - eight minutes before Lyttelton's single brass-pinned wide 35mm capture goes live across 450 cinemas including Manchester HOME and Chicago's Music Box!",
        },
    }

    return [(p245, beat245), (p246, beat246), (p247, beat247), (p248, beat248)]


def build_chunk_18_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 249-252: Eight Minutes to Four Hundred Fifty Screens, One Unmoving Frame Across Two Continents, The Strand Courtroom 71, Precedent on the Strand."""

    # =========================================================================
    # BEAT 249: Thu Nov 11, 2027 - 19:12:00Z (+10h57m from Beat 248; 7:12 PM GMT / 2:12 PM EST / 1:12 PM CST)
    # National Theatre South Bank, Lyttelton Rear Sound Rail & Stage.
    # 8 minutes to shifted 7:20 PM GMT live capture curtain!
    # 450 cinemas locked green on dark fiber + satellite (Manchester HOME 98% w/ Imogen's mum;
    # Chicago's Music Box 100% w/ Naomi Delgado in Row Seven texting Claire from Lakeview).
    # 15.8 dB seal intact; both brass pins sealed; wool glide pads under Callum's chair.
    # Halvorsen & Nadia in Row Four; Alistair Finch alone in a paid Row Nine aisle seat.
    # Daniel stands beside Gareth's veto desk with his red pen uncapped.
    # =========================================================================
    p249 = (
        "Nearly eleven hours later on Thursday night, November 11, at seven-twelve PM GMT, eight minutes before Lyttelton's shifted "
        "seven-twenty live capture curtain, I stand completely motionless with empty hands at the darkened rear sound rail beside Daniel, "
        "Gareth Price, Priya Subramanian, Tessa Byrne, and Harriet Benton overlooking eight hundred ninety packed seats. "
        "Down in Row Four sit Robert Gallagher, Owen Pritchard, Kenneth Hargrave, Sir Malcolm Aldridge, Peter Halvorsen, and Nadia Patel; "
        "five rows behind them in a paid Row Nine aisle seat sits Alistair Finch wholly alone. "
        "Up behind the blackened baffle rail, Ewan MacAllister's double wool casing holds fifteen-point-eight decibels spotless with both "
        "machined brass pins stamped tight and zero tally glow, while Clive Henshaw's monitor flashes four hundred fifty green cinema locks "
        "across Britain, Europe, and North America, including ninety-eight percent at Manchester HOME on Ewan's dark fiber AND Naomi Delgado's "
        "crisp text from Row Seven of Chicago's sold-out Music Box Theatre. "
        "Glancing once at Daniel's uncapped red veto pen resting beside Gareth's open Chancery sheet without asking him to lower his guard, "
        "I speak low into the eight-minute hush: "
        "\"Four hundred fifty green locks across two continents, Clive and Ewan: forty-two northern UK screens saved on uncompressed dark fiber, "
        "fifteen-point-eight decibels unbroken, and Naomi Delgado sitting quietly in Row Seven of Chicago's Music Box watching white spike tape reach Lake Michigan. "
        "Keep that red veto pen uncapped right beside Gareth's sheet, Daniel; nobody here asks you to trade your spine for a hundred and sixty thousand pounds. "
        "Hannah and Imogen glided Callum's felt-padded chair dead silent at two o'clock, and Rafael's spruce ramp waits flush. "
        "Seven-twenty sharp, Claire: zero close-ups, zero pan, one honest wide frame, let five sovereign leads breathe.\""
    )

    script249 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - NIGHT",
        "",
        "7:12 PM GMT / 2:12 PM EST / 1:12 PM CST. Eight minutes to curtain. All 890 seats are filled: Halvorsen and Nadia Patel in Row Four beside Gallagher, Owen, Kenneth, and Sir Malcolm; Alistair Finch seated alone in Row Nine. Behind the blackened 15.8 dB rail stand Julian, Daniel, Gareth, Priya, Clive, and Ewan.",
        "",
        "CLIVE",
        "Four hundred fifty of four hundred fifty cinema uplinks locked green! Ewan's dark-fiber patch brought all forty-two northern screens back at zero compression, Manchester HOME at ninety-eight percent, Glasgow Film Theatre sold out! Zero red tally glow, both brass pins double-sealed at fifteen-point-eight decibels!",
        "",
        "CLAIRE (OVER HEADSET)",
        "Seven-fourteen PM! Just got a text from Naomi Delgado sitting in Row Seven of Chicago's Music Box Theatre: 'Seven hundred seats dark on Southport Avenue. White spike tape reached Lake Michigan. Break legs.' And Callum's felt-padded chair glided silent through two o'clock check with Hannah and Imogen sharing the angle!",
        "",
        "EWAN",
        "Dark fiber held against a fifty-knot gale, Scottish wool held fifteen-point-eight, and Clydeside felt saved Callum's spine! Not bad for a rainy Thursday!",
        "",
        "Beside Gareth's stamped Chancery Gate Two audit ledger, Daniel holds his uncapped red pen steady above the veto line, eyes fixed calmly on Clive's unmoving wide 35mm monitor.",
        "",
        "DANIEL",
        "Look at that single wide frame, Clive: twenty feet of Scottish spruce, Beat One's white spike tape, zero camera pans, and Alistair Finch actually paid for Row Nine to watch us do it. My pen stays uncapped until final blackout, just like we agreed.",
        "",
        "PRIYA",
        "Independent Equity UK acoustic seal verified live at seven-fifteen PM: fifteen-point-eight decibels, zero motorized hardware, zero producer cross-conditioning. Gate Two audit active.",
        "",
        "JULIAN",
        f"""Four hundred fifty green locks across two continents, Clive and Ewan: forty-two northern UK screens saved on uncompressed dark fiber, fifteen-point-eight decibels unbroken, and Naomi Delgado sitting quietly in Row Seven of Chicago's Music Box watching white spike tape reach Lake Michigan. Keep that red veto pen uncapped right beside Gareth's sheet, Daniel; nobody here asks you to trade your spine for a hundred and sixty thousand pounds. Hannah and Imogen glided Callum's felt-padded chair dead silent at two o'clock, and Rafael's spruce ramp waits flush. Seven-twenty sharp, Claire: zero close-ups, zero pan, one honest wide frame, let five sovereign leads breathe. {sc("W", "location", "loc_lyttelton_stage", 50, {"atmosphere": "transcendent_unrecorded_oct_14_opening_night_ovation -> electric_450_cinema_clean_glass_capture_curtain"}, "All 450 cinemas including Manchester HOME and Chicago's Music Box locked green at 15.8 dB for Lyttelton's shifted 7:20 PM Clean-Glass capture")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Seven-nineteen and fifty seconds! House lights to half. House out. Stand by four hundred fifty cinemas. Amber Nine and sound one, go!",
    ])

    beat249 = {
        "turn_metadata": {
            "beat_id": 249,
            "scene_title": "Eight Minutes to Four Hundred Fifty Screens",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-11T19:12:00Z",
            "in_world_day_label": "Thursday, Nov 11, 2027 - 07:12 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 57 minutes",
            "calendar_check": "Advances monotonically +10h57m from Beat 248 (2027-11-11T08:15:00Z) to Thu Nov 11, 2027 19:12:00Z (7:12 PM GMT / 2:12 PM EST / 1:12 PM CST in Chicago).",
            "why_cut_here": "Cuts on the exact electric second house lights drop to black across 890 London seats and 450 global cinemas with Daniel's red veto pen still uncapped.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire Co-Op must execute one unrepeatable, unedited brass-pinned live capture across 450 cinemas without tripping Daniel's veto or 18 dB",
                    "what_if_they_fail": "Gate Two forfeits £160K independently, collapsing St. Mark's Nov 15 bridge and leaving NT's schools £36K short",
                    "why_now": "7:20 PM shifted curtain rises in 8 minutes with 450 screens locked green",
                },
                "value_charge_flip": "pre_curtain_readiness: storm_jeopardy -> locked_450_screen_convergence",
                "active_opposition_and_clock": "Unrepeatable live capture window (7:20 PM - 10:02 PM) + armed single vetoes + Chancery Gate Two audit",
                "someone_behaves_badly": None,
            },
            "core_problem": "One single unedited live performance must simultaneously satisfy artistic truth, Daniel's armed single veto, Callum's injured back, Rafael's knee ramp, 15.8 dB acoustics, and 450 global screens.",
            "pressure_and_dilemma": "Step completely back at the rear sound rail with zero control levers and trust five actors, one fixed lens, and an uncapped veto pen.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone takes center spruce completely unarmored while Julian stays hands-off at the rear rail."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Sir Malcolm in Row Four, Martha and Greg watching live from New York, Naomi watching from Chicago's Music Box."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Lyttelton's 890 seats and 450 cinemas converge live at 7:20 PM."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads hold equal perpetual residuals and live single vetoes entering curtain; Hannah and Imogen shield Callum's back on felt pads."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Halvorsen and Nadia watch from Row Four; Finch watches from Row Nine; Clean-Glass 15.8 dB dual-brass-pin spec runs live."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark's Nov 15 closing docket waits on tonight's £160K passing Gate Two cleanly."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "firing", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "Gate Two independent Lyttelton £160K capture audit officially begins at 7:20 PM."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "42 northern UK cinemas saved via dark fiber, carrying Manchester HOME (98%) and Glasgow toward the final £36K."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["Chicago's Music Box Theatre is 100% sold out (700 seats) on Southport Avenue for the 1:20 PM CST live feed", "She texted Claire's booth from Row Seven before house lights dimmed"],
                    "falsely_believes": ["Her evening after Music Box is simply returning to her Chicago rehearsal hall"],
                    "hides": ["Fierce, bright tears held cleanly back watching white spike tape light up a 1929 Chicago movie palace"],
                    "must_not_know": ["That Martha, Greg, and Tessa are preparing a Spring 2028 Broadway homecoming and succession conversation Monday"],
                    "nested_tom": ["Naomi believes Imogen Adeyemi is about to blow the roof off Lakeview without copying a single breath of hers"],
                },
                "npc_daniel": {
                    "knows": ["450 screens including Manchester HOME and Chicago's Music Box are locked green", "15.8 dB and zero tally glow hold spotless", "His red veto pen sits uncapped beside Gareth's sheet"],
                    "falsely_believes": ["He might still feel the cold glass intrusion the moment Act Two goes quiet"],
                    "hides": ["Quiet awe seeing Alistair Finch pay for Row Nine and Naomi text from Chicago"],
                    "must_not_know": ["That ten unbroken seconds of silence are about to make him cap his red pen voluntarily"],
                    "nested_tom": ["Daniel believes Julian standing completely silent beside him is the truest gift a director ever gave a playwright"],
                },
            },
            "cause_and_effect": "Beat 248 launched Ewan's dark-fiber patch and wool felt chair pads -> Because all 450 screens lock green at 15.8 dB and all five leads step cleanly onstage, Gate Two live capture begins at 7:20 PM GMT -> Irreversible consequence: the entire Season 4 climax now plays out unedited in real time.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Puts his veto pen away before curtain saying he trusts everyone completely.",
                    "original_chosen_reaction": "Notes Alistair Finch paying for Row Nine with dry irony and keeps his red pen uncapped until blackout proves itself.",
                    "new_light_reframe": "Maintains real dramatic tension all the way through the live performance.",
                    "voice_fingerprint_check": "Dry observant vigilance grounded in concrete proof belongs strictly to Daniel.",
                },
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Gives an emotional speech about Scottish solidarity.",
                    "original_chosen_reaction": "Sums up defeating a fifty-knot gale, concrete hum, and a back spasm in one gruff, delighted sentence about a rainy Thursday.",
                    "new_light_reframe": "Anchors high-wire prestige drama in authentic working-class understatement.",
                    "voice_fingerprint_check": "Gruff Clydeside pride ('Not bad for a rainy Thursday!') belongs uniquely to Ewan MacAllister.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total stillness at the rear rail - zero impulse to direct, fix, or control a single heartbeat.",
                    "whole_life_pressure": "Two hours and thirty-eight minutes of live unedited cinema followed by tomorrow morning's Court of Appeal.",
                    "sensory_perceptions": {
                        "sight": "450 tiny green lock indicators glowing softly on Clive's dimmed rack above 890 hushed silhouettes.",
                        "hearing": "Claire's quiet headset countdown dropping into absolute 15.8 dB stillness.",
                        "touch_and_kinesthetics": "Empty hands resting easy atop the dark rail beside Daniel.",
                        "smell": "Scottish wool felt, Sitka spruce, and autumn rain off the foyer.",
                        "taste": "Clean dark air.",
                    },
                    "triggered_memories": ["Beat 31 standing hands behind his back at St. Mark's rear rail during First Preview."],
                    "emotions": {"surface_emotion": "serene_watchful_stillness", "hidden_underlying_emotion": "profound_trust_in_every_artist_on_that_deck"},
                    "needs": ["Watch cleanly and honor Daniel's live veto space"],
                    "intentions": "Remain utterly silent from curtain rise to final blackout.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Deep artistic serenity stepping back from the locked wide 35mm barrel with both hands off the camera.",
                    "whole_life_pressure": "Watching fiber telemetry quietly without touching a single lens dial.",
                    "sensory_perceptions": {
                        "sight": "Matte black gaffer tape holding dark over the tally diode; 450 green screen locks steady.",
                        "hearing": "15.8 dB silence wrapping the concrete circle.",
                        "touch_and_kinesthetics": "Hands folded cleanly behind his back two feet clear of Ewan's brass pins.",
                        "smell": "Warm electronics and wool.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Beat 236 pulling his own silver hex wrench to unplug Finch's motorized pan-head."],
                    "emotions": {"surface_emotion": "calm_professional_pride", "hidden_underlying_emotion": "quiet_gratitude_to_capture_honest_theatre_once_in_his_life"},
                    "needs": ["Keep fiber clean across all 450 screens until 9:58 PM"],
                    "intentions": "Never touch the lens barrel or tripod mount for a single second tonight.",
                    "internal_monologue": "Four hundred fifty screens, hands behind my back, not one millimeter moved. This is the only frame I ever needed to shoot.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Sitting quiet in Row Seven of Chicago's historic Music Box Theatre as Southport Avenue rain taps the marquee outside.",
                    "whole_life_pressure": "Her own Chicago evening curtain rises at 7:30 PM CST tonight.",
                    "sensory_perceptions": {"sight": "Ewan's Sitka spruce and white spike tape glowing crisp on the giant 1929 cinema screen.", "hearing": "Seven hundred Chicago patrons falling dead silent as Amber Nine rises.", "touch_and_kinesthetics": "Worn velvet cinema armrest beneath her palms.", "smell": "Old Chicago cinema velvet and autumn wool.", "taste": "Warm coffee."},
                    "triggered_memories": ["Beat 188 handing over the closing schedule in Edinburgh before flying west to O'Hare."],
                    "emotions": {"surface_emotion": "radiant_quiet_pride", "hidden_underlying_emotion": "deep_belonging_across_an_ocean_without_ever_needing_to_leave_chicago"},
                    "needs": ["Watch Imogen, Simone, Rafael, Hannah, and Callum own the wide frame cleanly"],
                    "intentions": "Text Claire the second Chicago's standing ovation breaks after blackout.",
                    "internal_monologue": "Seven hundred people in Lakeview holding their breath over one unmoving wide lens. Imogen made that fifth seat pure fire, and not one syllable of it is karaoke.",
                    "offscreen_activity": "Watches Lyttelton's live 1:20 PM CST Clean-Glass broadcast quietly from Row Seven of Chicago's sold-out Music Box Theatre.",
                },
            ],
        },
        "screenplay_beat": {"script": script249},
        "player_handoff": {
            "active_dilemma": "House lights fade across 890 London seats and 450 cinemas from Manchester HOME to Chicago's Music Box with Daniel's red veto pen uncapped beside Gareth's Chancery ledger.",
            "prompt": "Advance two hours and forty-six minutes to 9:58 PM GMT - the climax of Lyttelton's single unmoving wide 35mm capture, Daniel's final verdict on his red pen, and Gate Two's £160,000 certification!",
        },
    }

    # =========================================================================
    # BEAT 250: Thu Nov 11, 2027 - 21:58:00Z (+2h46m from Beat 249; 9:58 PM GMT / 4:58 PM EST / 3:58 PM CST)
    # National Theatre South Bank, Lyttelton Auditorium & Rear Rail.
    # SEASON 4 LIVE-CAPTURE CLIMAX!
    # 9:58 PM GMT - four minutes clear of Copenhagen's 10:02 PM satellite/fiber drop!
    # Inside one completely immobile brass-pinned 35mm wide frame at 15.8 dB:
    # Rafael glides dead level on Ewan's spruce ramp, Hannah & Imogen glide Callum's
    # felt-padded chair silently without jarring his back, Simone delivers Daniel's final line
    # into TEN unbroken seconds of living stillness across 890 London seats & 450 cinemas!
    # Daniel caps his red veto pen and signs Gareth's Clean-Glass Capture Certificate!
    # RETIRES trg_chancery_ringfence_capture_audit -> expired (Gate Two £160K PASSED spotless!).
    # Regional UK cinemas hit 97% capacity -> provisional £38,500 producer share toward NT Youth Fund!
    # Alistair Finch pauses dryly at the stalls exit: Cavendish waits on the Strand in 12 hours.
    # =========================================================================
    p250 = (
        "Two hours and forty-six minutes later at nine-fifty-eight PM GMT, four clean minutes clear of Copenhagen's ten-oh-two transmission drop, "
        "I stand dead still beside Daniel, Gareth Price, Priya Subramanian, Clive Henshaw, and Ewan MacAllister at Lyttelton's darkened rear rail "
        "as one completely unmoving, brass-pinned wide thirty-five-millimeter frame holds all twenty feet of Ewan's Sitka spruce at fifteen-point-eight "
        "decibels. Down in Amber Nine, Rafael glides dead level across the flush ramp, Hannah Doyle and Imogen Adeyemi glide Callum's felt-padded "
        "sideways chair seamlessly so his back never takes a pound of strain, and Simone locks Daniel's final four words into ten unbroken seconds "
        "of breathless stillness before blackout detonates simultaneously across eight hundred ninety London seats, ninety-seven-percent northern UK "
        "screens including Manchester HOME, and Chicago's roaring Music Box Theatre. "
        "Watching Daniel slowly click the cap back onto his red veto pen and sign Gareth's Chancery Gate Two certificate cleanly, releasing Nordic "
        "Art-House's one-hundred-sixty-thousand balance pending tomorrow morning's Court of Appeal, while Alistair Finch pauses dryly beside Row Nine "
        "reminding us Cavendish waits on the Strand in twelve hours, I seal Gate Two in daylight: "
        "\"Ten unbroken seconds inside one unmoving wide lens at fifteen-point-eight decibels, zero zooms, zero pans, zero vetoes invoked, and four "
        "minutes left on Copenhagen's clock. Thank you for keeping your red pen honest straight to blackout, Daniel, and thank you for capping it on "
        "what your own eyes saw. Stamp Gate Two PASSED spotless and retire Mr. Justice Henderson's Chancery Ring-Fence Capture Audit fulfilled in full "
        "on both unions' books, Gareth and Priya: both houses cleared independent Clean-Glass audits, releasing our one hundred sixty thousand pending "
        "tomorrow morning's appeal AND putting thirty-eight thousand five hundred provisional regional pounds straight behind Harriet's schools. "
        "Goodnight, Alistair; ten-fifteen sharp on the Strand tomorrow morning, Priya, we finish Cavendish in the Court of Appeal.\""
    )

    script250 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - NIGHT",
        "",
        "9:58 PM GMT / 4:58 PM EST / 3:58 PM CST. Four minutes ahead of the 10:02 PM cutoff. In Clive's motionless wide 35mm frame, Rafael glides level across Ewan's spruce ramp, Hannah and Imogen glide Callum's felt-padded chair silently, and Simone holds ten unbroken seconds of stillness before blackout erupts across 890 seats.",
        "",
        "CLIVE",
        "Nine-fifty-eight PM! Zero pan, zero zoom, fifteen-point-eight decibels unbroken across two hours thirty-eight minutes! Four hundred fifty cinemas held clean through blackout: Manchester HOME ninety-eight percent, Glasgow sold out, Chicago's Music Box standing on their feet! Four minutes clear of ten-oh-two!",
        "",
        "Daniel stares two quiet beats at the wide glowing monitor where five linked actors take one flat bow, then slowly clicks the cap onto his red veto pen and signs Gareth's Chancery ledger.",
        "",
        "DANIEL",
        f"""Not one stolen blink, Clive. Watching Hannah and Imogen glide Callum's chair together inside that wide frame nearly broke me. Zero veto invoked. Sign it, Gareth; Manchester and Chicago got the real room. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "quiet_earned_hardware_trust -> profound_unarmored_artistic_peace", "knowledge_gained": "Witnessed ten unbroken seconds inside one unmoving wide 35mm frame across 450 cinemas and capped his red veto pen voluntarily"}, "Daniel capped his red veto pen voluntarily after witnessing 10 seconds of unmolested stillness across 450 cinemas")}""",
        "",
        "GARETH",
        f"""Gate Two independent Lyttelton Clean-Glass Capture Audit CERTIFIED PASSED at nine-fifty-nine PM! Both houses cleared Justice Henderson's dual-house undertaking cleanly! Chancery Ring-Fence Capture Audit fulfilled in full and formally RETIRED! Nordic's one-hundred-sixty-thousand balance unlocks pending tomorrow's Court of Appeal! {sc("N", "rule_or_effect", "trg_chancery_ringfence_capture_audit", 100, {"activation_status": "active -> expired", "intensity_level": "gate_one_110k_and_gate_two_160k_both_passed_spotless_retired"}, "Lyttelton passed Gate Two spotless at 15.8 dB across 450 cinemas with zero vetoes, retiring trg_chancery_ringfence_capture_audit")}""",
        "",
        "HARRIET",
        "And Nordic's UK ticketing desk just flashed ninety-seven percent northern regional capacity at twelve pounds: thirty-eight thousand five hundred provisional producer pounds clearing Monday, lifting our Youth Access tally straight past ninety thousand to ninety-two thousand five hundred!",
        "",
        "Up the darkened side aisle from Row Nine, Alistair Finch pauses neatly beside Julian, buttoning his cashmere coat with cool Mayfair precision.",
        "",
        "ALISTAIR",
        "Credit where earned, Julian and Daniel: watching five actors glide a wooden chair across raw spruce without a single camera twitch was rather extraordinary. Enjoy tonight; Martin Cavendish waits in Courtroom Seventy-One in twelve hours.",
        "",
        "JULIAN",
        f"""Ten unbroken seconds inside one unmoving wide lens at fifteen-point-eight decibels, zero zooms, zero pans, zero vetoes invoked, and four minutes left on Copenhagen's clock. Thank you for keeping your red pen honest straight to blackout, Daniel, and thank you for capping it on what your own eyes saw. Stamp Gate Two PASSED spotless and retire Mr. Justice Henderson's Chancery Ring-Fence Capture Audit fulfilled in full on both unions' books, Gareth and Priya: both houses cleared independent Clean-Glass audits, releasing our one hundred sixty thousand pending tomorrow morning's appeal AND putting thirty-eight thousand five hundred provisional regional pounds straight behind Harriet's schools. Goodnight, Alistair; ten-fifteen sharp on the Strand tomorrow morning, Priya, we finish Cavendish in the Court of Appeal. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_lyttelton_stage", "emotional": "razor_capture_day_command -> serene_post_capture_conviction"}, "Julian certified Gate Two passed across 450 cinemas and focused the company squarely on Friday's Court of Appeal showdown")}""",
    ])

    beat250 = {
        "turn_metadata": {
            "beat_id": 250,
            "scene_title": "One Unmoving Frame Across Two Continents",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-11T21:58:00Z",
            "in_world_day_label": "Thursday, Nov 11, 2027 - 09:58 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 46 minutes",
            "calendar_check": "Advances monotonically +2h46m from Beat 249 (2027-11-11T19:12:00Z) to Thu Nov 11, 2027 21:58:00Z (9:58 PM GMT / 4:58 PM EST / 3:58 PM CST).",
            "why_cut_here": "Cuts cleanly after Daniel voluntarily caps his red veto pen, trg_chancery_ringfence_capture_audit retires to expired, and Alistair points squarely toward tomorrow morning's Court of Appeal.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op needs an uncompromised brass-pinned live capture that satisfies Daniel's veto, Gate Two's £160K audit, and 450 cinemas ahead of 10:02 PM",
                    "what_if_they_fail": "£160K forfeits independently and NT's youth endowment falls £36K short",
                    "why_now": "9:58 PM climax - 4 minutes clear of 10:02 PM drop and 12 hours before Court of Appeal",
                },
                "value_charge_flip": "capture_legitimacy: contested_veto_hazard -> sovereign_450_screen_triumph",
                "active_opposition_and_clock": "12 hours until Martin Cavendish KC in Courtroom 71 at the Royal Courts of Justice",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving live cinema can preserve unrepeatable ensemble stillness across 450 screens without stealing an actor's face or bowing to commercial zooms.",
            "pressure_and_dilemma": "Celebrate an extraordinary artistic victory without losing razor focus twelve hours before the Court of Appeal decides whether £160K clears.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone takes one flat linked bow onstage while Julian watches hands-off from the rear rail."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger global cinema triumph proven across London, Manchester, Glasgow, and Chicago."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Provisional £38,500 UK regional share lifts Youth Access toward £92,500 pending Monday Barclays clearing."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads earned perpetual equal-pool residuals across 450 cinemas with zero solo-star hierarchy."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Verified 15.8 dB Gate Two audit hands Priya devastating live proof entering tomorrow morning's Court of Appeal."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nordic's £160K balance unlocked by Gate Two, pending tomorrow's Court of Appeal refusal of Cavendish's stay."},
                {"trigger_id": "trg_chancery_ringfence_capture_audit", "status": "expired_explicitly", "targets": ["pc_julian", "npc_alistair", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_clive", "npc_ewan", "npc_daniel", "npc_simone", "npc_imogen", "npc_harriet", "npc_martha"], "interaction_or_collision": "EXPIRED EXPLICITLY: Both Gate One (Oct 28 £110K) and Gate Two (Nov 11 £160K) passed wholly independently under brass-pinned Clean-Glass specs with zero vetoes invoked."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "97% northern UK cinema turnout produces £38,500 provisional producer share (+£54,000 verified = £92,500 pending Monday Barclays clearing)."},
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": ["All 450 screens held clean at 15.8 dB through 10 seconds of unbroken silence", "He voluntarily capped his red veto pen and certified Gate Two passed", "Provisional UK regional receipts hit £38,500 lifting Youth Access past £90,000"],
                    "falsely_believes": ["Capping his pen ends his biggest creative leap of the year"],
                    "hides": ["Quiet realization that he already knows the exact closing speech for his third play"],
                    "must_not_know": ["That Tessa, Hannah, and Simone are going to propose a 2028 Founder Succession Crucible on Monday"],
                    "nested_tom": ["Daniel believes Alistair Finch pausing at Row Nine means Mayfair genuinely respected tonight's craft"],
                },
                "npc_alistair": {
                    "knows": ["Lyttelton passed Gate Two spotless at 15.8 dB across 450 cinemas", "Daniel capped his red pen voluntarily", "Court of Appeal opens at 10:15 AM tomorrow in Courtroom 71"],
                    "falsely_believes": ["Julian has no idea he is already optioning a West 45th Street Broadway house for Spring 2028"],
                    "hides": ["Genuine, unsentimental admiration for five actors gliding Callum's chair silently across raw spruce"],
                    "must_not_know": ["That Martha and Greg are already preparing St. Mark's own Spring 2028 Broadway homecoming"],
                    "nested_tom": ["Alistair believes Priya will beat Cavendish 3-0 tomorrow, doubling the global cinema value of his own Oct 28 Hargrave print too"],
                },
            },
            "cause_and_effect": "Beat 249 launched live capture at 7:20 PM -> Because all five leads held 10 seconds of stillness inside Clive's motionless 15.8 dB frame across 450 cinemas, Daniel caps his red veto pen and Gareth certifies Gate Two passed -> Irreversible consequence: trg_chancery_ringfence_capture_audit retires to expired, unlocking £160K and provisional £38,500 youth receipts pending Friday's Court of Appeal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Hugs Clive weeping that cinema is the future of theatre.",
                    "original_chosen_reaction": "Stares two quiet beats at the monitor, clicks the cap back onto his red pen, and cites Hannah and Imogen gliding Callum's chair as the moment that convinced him.",
                    "new_light_reframe": "Pays off Callum's morning back spasm as the exact human grace that won Daniel's heart on wide glass.",
                    "voice_fingerprint_check": "Quiet, tactile, unsentimental playwright's precision belongs strictly to Daniel.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Congratulates Julian warmly and pledges lifelong friendship.",
                    "original_chosen_reaction": "Offers one dry, clipped compliment on the chair glide while buttoning his coat and reminding Julian Cavendish waits in twelve hours.",
                    "new_light_reframe": "Keeps Alistair sharply himself - observant, sporting, and permanently unsentimental.",
                    "voice_fingerprint_check": "Cool Mayfair understatement belongs uniquely to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep luminous steadiness watching every single piece of a year's craft hold without a single directorial hand on the wheel.",
                    "whole_life_pressure": "10:15 AM sharp tomorrow at the Royal Courts of Justice on the Strand.",
                    "sensory_perceptions": {
                        "sight": "Daniel clicking the red cap neatly over his veto pen beside Gareth's stamped Chancery ledger.",
                        "hearing": "Roaring London stalls mingling with Clive's radio relay of Manchester HOME and Chicago's Music Box.",
                        "touch_and_kinesthetics": "Warm quiet palms resting flat on the wooden sound rail.",
                        "smell": "Sitka spruce, warm stage dust, and cool night air.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Beat 191 when Martha and Daniel nearly tore the green room apart over cameras in Edinburgh."],
                    "emotions": {"surface_emotion": "serene_unhurried_pride", "hidden_underlying_emotion": "fierce_readiness_for_tomorrow_morning_on_the_strand"},
                    "needs": ["Stand beside Priya at 10:15 AM tomorrow and defeat Cavendish cleanly"],
                    "intentions": "Meet Simone at the stage door for one quiet walk across Southwark Bridge before Friday's Court of Appeal.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming relief seeing provisional £38,500 regional receipts lift Youth Access past £90,000.",
                    "whole_life_pressure": "Sitting beside her Finance Chair in Courtroom 71 tomorrow morning at 10:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Nordic's 97% northern regional box-office ticker glowing green on her tablet.",
                        "hearing": "900 Londoners still cheering five equal bows below.",
                        "touch_and_kinesthetics": "Silver spectacles slightly misted from clapping.",
                        "smell": "Theatre programmes and autumn rain.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 233 watching her Finance Chair walk coldly toward the Rolls Building lifts."],
                    "emotions": {"surface_emotion": "bright_composed_triumph", "hidden_underlying_emotion": "deep_vindication_refusing_thames_broadcast_bribe"},
                    "needs": ["Win Friday's appeal so Barclays clears £160K and £38,500 by Monday"],
                    "intentions": "Brief her Finance Chair at 9:30 AM outside the Strand gates.",
                    "internal_monologue": "Ninety-two thousand five hundred off honest twelve-pound northern seats and four craft matinees. Wait until my Finance Chair sees that decimal at nine-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated relief watching Claire's 9:58 PM feed from St. Mark's mezzanine beside Greg Okafor.",
                    "whole_life_pressure": "Drafting a confidential Spring 2028 Broadway Homecoming dossier with Greg Okafor.",
                    "sensory_perceptions": {"sight": "Gate Two PASSED flashing across her Manhattan monitor.", "hearing": "Greg laughing aloud beside St. Mark's oak table.", "touch_and_kinesthetics": "Nov 15 closing notice poised for the shredder pending Friday's court.", "smell": "Broadway coffee and rain on 44th Street.", "taste": "Black espresso."},
                    "triggered_memories": ["Beat 217 slapping the Nov 15 closing notice onto the agenda in despair."],
                    "emotions": {"surface_emotion": "fierce_manhattan_joy", "hidden_underlying_emotion": "sharp_new_alarm_over_the_broadway_league_email_that_just_hit_her_inbox"},
                    "needs": ["Watch Priya beat Cavendish tomorrow so Nov 15 buries the closing docket forever"],
                    "intentions": "Hold her bombshell Broadway League & US streaming consortium warning until after Monday's Barclays clearing.",
                    "internal_monologue": "Gate Two passed spotless! Now pray Priya crushes Cavendish tomorrow, because the Broadway League just sent Greg and me an ugly warning about bringing Clean-Glass back to Forty-Fourth Street next spring.",
                    "offscreen_activity": "Celebrates Gate Two passing with Greg Okafor in St. Mark's mezzanine while reading a stark warning email from the Broadway League contesting Clean-Glass perpetual residuals for Spring 2028.",
                },
            ],
        },
        "screenplay_beat": {"script": script250},
        "player_handoff": {
            "active_dilemma": "Gate Two passed spotless across 450 cinemas retiring trg_chancery_ringfence_capture_audit, yet Martin Cavendish KC awaits in Courtroom 71 at the Royal Courts of Justice in twelve hours.",
            "prompt": "Advance to Friday morning, November 12, at 10:15 AM GMT inside Royal Courts of Justice, Courtroom 71 on the Strand as Priya Subramanian faces Martin Cavendish KC before a three-judge Court of Appeal panel!",
        },
    }

    # =========================================================================
    # BEAT 251: Fri Nov 12, 2027 - 10:15:00Z (+12h17m from Beat 250; 10:15 AM GMT / 5:15 AM EST)
    # Royal Courts of Justice, Strand - Court of Appeal, Courtroom 71.
    # Three-judge panel led by Lady Justice Ashworth (ordinary, grounded British judicial name - ZERO promptonyms!).
    # Martin Cavendish KC argues UK Subsidy Control & unlawful cross-border tying over NT subsidy + Broadway + Youth Fund.
    # Priya Subramanian counters surgically with Sir Malcolm's Schedule B charity wall, Alistair Finch's
    # sworn Oct 11 statement, Gareth's certified Nov 11 15.8 dB Gate Two audit, and UK TULRCA/Albany labor immunity!
    # Friction during recess: Cavendish quietly floats a face-saving settlement carve-out dropping the stay on £160K
    # IF Equity UK limits Clean-Glass perpetual residuals strictly to subsidized houses (leaving commercial West End unprotected!).
    # Julian and Priya shut the carve-out down cold.
    # =========================================================================
    p251 = (
        "Twelve hours and seventeen minutes later on Friday morning, November 12, at ten-fifteen AM GMT inside the high oak paneling "
        "of Courtroom Seventy-One at the Royal Courts of Justice on the Strand, I sit motionless in the respondents' bench beside "
        "Priya Subramanian, Gareth Price, Sir Malcolm Aldridge, Kenneth Hargrave, Harriet Benton, Daniel, Imogen Adeyemi, Clive Henshaw, "
        "and Nadia Patel while Owen Pritchard and Nadia Osei fill the press row and Harriet's Finance Chair watches from the public gallery. "
        "Before Lady Justice Ashworth and two fellow appellate judges, Martin Cavendish KC attacks South Bank's public National Theatre subsidy "
        "and our regional youth-cinema receipts as an unlawful state-backed commercial tie outside union immunity, until Priya systematically "
        "dismantles every plank using Sir Malcolm's March Schedule B bank segregation, Alistair Finch's sworn October eleventh statement, "
        "and Gareth's certified fifteen-point-eight-decibel Gate Two audit from last night. "
        "When the panel retires until two-forty-five PM and Cavendish catches Priya and me beside the corridor doors floating a sleek settlement "
        "carve-out, dropping his Rule Fifty-Two stay immediately so our one hundred sixty thousand clears Monday IF Equity UK agrees to limit "
        "Clean-Glass perpetual residuals solely to subsidized charities rather than commercial West End houses, I look straight at Nadia Patel "
        "and Priya and refuse the bait flat: "
        "\"Nice try splitting subsidized London off from commercial Shaftesbury Avenue in a hallway, Mr. Cavendish. "
        "Nadia Patel and fourteen Covent Garden actors stood up thirteen to one for perpetual residuals because actors' livelihoods do not shrink "
        "when they walk north across Waterloo Bridge. "
        "We already proved zero pounds of state subsidy touched St. Mark under Schedule B, Alistair's own sworn statement buried your October eleventh "
        "conspiracy theory, and four hundred fifty cinemas proved brass-pinned wide glass works last night at fifteen-point-eight decibels. "
        "Keep your corridor carve-out; we wait right here for Lady Justice Ashworth's two-forty-five ruling on the open record.\""
    )

    script251 = "\n".join([
        "INT. ROYAL COURTS OF JUSTICE, STRAND - COURTROOM 71 - MORNING",
        "",
        "10:15 AM GMT / 5:15 AM EST. Neo-Gothic oak towers above three Court of Appeal judges led by LADY JUSTICE ASHWORTH (64, crisp spectacles). Martin Cavendish KC addresses the bench before Priya, Gareth, Sir Malcolm, Kenneth, Harriet, Daniel, Imogen, Clive, Nadia Patel, and Julian.",
        "",
        "CAVENDISH",
        "My Lady, Mr. Justice Henderson erred in extending TULRCA labor immunity to a publicly subsidized National Theatre channeling UK cinema proceeds into lost sponsorship while propping up a private Broadway venue! That is state-subsidized commercial tying, not collective bargaining, and warrants an immediate Rule Fifty-Two stay over Nordic's one hundred sixty thousand!",
        "",
        "Priya rises crisp at counsel's desk, lifting three tabbed exhibits calmly toward the bench.",
        "",
        "PRIYA",
        "My Lady, three sworn primary records answer every syllable. Tab One: Sir Malcolm Aldridge's Schedule B charity audit proves zero public National Theatre or Royal Court pounds ever crossed into New York. Tab Two: Mr. Alistair Finch's own sworn witness statement confirms zero youth-grant discussion occurred on October eleventh, proving Imogen Adeyemi's regional endowment arose eight days later purely because the Appellant cancelled ninety thousand pounds of school grants on October eighteenth! Tab Three: last night's certified fifteen-point-eight-decibel Gate Two audit across four hundred fifty screens proves wholly independent Equity UK collective residual standards protected squarely under TULRCA and Albany!",
        "",
        "LADY JUSTICE ASHWORTH",
        "Remarkably thorough chronology, Miss Subramanian. The Court will rise to confer and deliver judgment at two-forty-five sharp.",
        "",
        "Outside the heavy oak doors in the echoing Gothic corridor, Cavendish slows smoothly beside Priya, Nadia Patel, and Julian.",
        "",
        "CAVENDISH",
        "A pragmatic word before two-forty-five, Miss Subramanian and Mr. Kaczmarek. Drop commercial West End venues from your perpetual Clean-Glass precedent so TULRCA binds subsidized houses only, and my client withdraws its Rule Fifty-Two stay right now so your one hundred sixty thousand clears Monday morning guaranteed.",
        "",
        "NADIA PATEL",
        "Sell out Covent Garden's fourteen actors in a courthouse hallway so South Bank clears Monday?! Not on your life, Mr. Cavendish!",
        "",
        "JULIAN",
        f"""Nice try splitting subsidized London off from commercial Shaftesbury Avenue in a hallway, Mr. Cavendish. Nadia Patel and fourteen Covent Garden actors stood up thirteen to one for perpetual residuals because actors' livelihoods do not shrink when they walk north across Waterloo Bridge. We already proved zero pounds of state subsidy touched St. Mark under Schedule B, Alistair's own sworn statement buried your October eleventh conspiracy theory, and four hundred fifty cinemas proved brass-pinned wide glass works last night at fifteen-point-eight decibels. Keep your corridor carve-out; we wait right here for Lady Justice Ashworth's two-forty-five ruling on the open record. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_rcj_court_71", "emotional": "serene_post_capture_conviction -> unbending_appellate_solidarity"}, "Julian rejected Cavendish's hallway carve-out that would have sacrificed commercial West End actors' residuals")}""",
        "",
        "PRIYA",
        "Zero carve-outs, Martin. See you back at two-forty-five for judgment.",
    ])

    beat251 = {
        "turn_metadata": {
            "beat_id": 251,
            "scene_title": "The Strand: Court of Appeal, Courtroom 71",
            "location_id": "loc_rcj_court_71",
            "in_world_timestamp": "2027-11-12T10:15:00Z",
            "in_world_day_label": "Friday, Nov 12, 2027 - 10:15 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 17 minutes",
            "calendar_check": "Advances monotonically +12h17m from Beat 250 (2027-11-11T21:58:00Z) to Fri Nov 12, 2027 10:15:00Z (10:15 AM GMT / 5:15 AM EST).",
            "why_cut_here": "Cuts cleanly right after Julian and Priya reject Cavendish's tempting hallway carve-out, putting total UK perpetual residuals on the line for 2:45 PM judgment.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Cavendish offers a guaranteed Monday £160K release if Equity UK exempts commercial West End theatres from Clean-Glass perpetual residuals",
                    "what_if_they_fail": "Refusing the carve-out risks an adverse appellate ruling freezing £160K past Nov 15; accepting betrays Nadia Patel's 14 actors and every commercial performer in Britain",
                    "why_now": "Recess before 2:45 PM Court of Appeal judgment",
                },
                "value_charge_flip": "appellate_temptation: safe_charity_only_deal -> all_or_nothing_industry_precedent",
                "active_opposition_and_clock": "Martin Cavendish KC's divide-and-conquer settlement carve-out + 2:45 PM Court of Appeal ruling",
                "someone_behaves_badly": "Martin Cavendish KC slides smoothly into the hallway during judicial recess to tempt Julian and Priya into sacrificing commercial West End actors in exchange for guaranteed Monday cash.",
            },
            "core_problem": "Corporate counsel offers an easy guaranteed payday strictly on condition that subsidized artists abandon commercial West End performers.",
            "pressure_and_dilemma": "Take guaranteed solvency for South Bank and St. Mark today, or risk everything on Lady Justice Ashworth's 2:45 PM ruling to protect commercial West End actors too.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone rests voice ahead of Friday evening curtain while Julian attends Courtroom 71."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Sir Malcolm's Schedule B bank segregation enters appellate record as Tab One."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Harriet's Finance Chair observes Priya's Subsidy Control rebuttal from the public gallery."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen sits in court watching her Oct 19 youth-endowment chronology crush Rule 52."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "firing", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "Julian and Priya refuse to sacrifice commercial West End actors' perpetual residuals in Cavendish's hallway carve-out."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "St. Mark's Nov 15 closing docket awaits 2:45 PM refusal of Cavendish's Rule 52 stay."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Tab Two proves the Youth Fund was created Oct 19 strictly after Thames Broadcast cancelled NT's £90K grant on Oct 18."},
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": ["Lady Justice Ashworth praised her three-tab chronology", "Cavendish floated a hallway carve-out proving he senses he is losing on TULRCA", "Julian and Nadia rejected any commercial-house exemption flat"],
                    "falsely_believes": ["Winning 3-0 this afternoon might also force Thames Broadcast to negotiate over NT's cancelled £90K youth grant"],
                    "hides": ["Fierce courtroom electricity sensing historic 3-0 UK labor precedent within reach"],
                    "must_not_know": ["That Lady Justice Ashworth will still explicitly affirm private sponsors' legal right to withdraw voluntary grants, leaving NT's £90K permanently cancelled"],
                    "nested_tom": ["Priya believes Cavendish making a recess offer means he already saw all three judges' faces turn cold during Tab Two"],
                },
                "npc_nadia_patel": {
                    "knows": ["Cavendish tried to cut commercial West End actors out of Clean-Glass residuals during recess", "Julian backed Covent Garden's 14 actors without blinking even with £160K on the line"],
                    "falsely_believes": ["Her work with the Co-Op ends once December closes at South Bank"],
                    "hides": ["Deep, fierce loyalty watching South Bank refuse to trade her cast away in a corridor"],
                    "must_not_know": ["That Julian and the Co-Op are about to name her as a prime candidate for the 2028 ensemble-elected director succession"],
                    "nested_tom": ["Nadia believes Cavendish underestimated how solid the cross-Thames bond actually is"],
                },
            },
            "cause_and_effect": "Beat 250 certified Gate Two at 15.8 dB -> Because Priya armed the Court of Appeal with Schedule B, Finch's sworn Oct 11 statement, and Gate Two's audit, Cavendish tries a recess divide-and-conquer carve-out -> Irreversible consequence: Julian and Priya refuse to abandon commercial West End actors, forcing a full binding judgment at 2:45 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Gives a passionate speech about the soul of British theatre.",
                    "original_chosen_reaction": "Cuts through Cavendish's Subsidy Control theory with three numbered documentary tabs and cold statutory precision.",
                    "new_light_reframe": "Grounds the Court of Appeal climax in authentic English appellate advocacy.",
                    "voice_fingerprint_check": "Clipped, numbered barrister cadence ('Tab One... Tab Two... Tab Three') belongs uniquely to Priya Subramanian.",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Waits passively for Julian or Priya to speak for Covent Garden.",
                    "original_chosen_reaction": "Cuts straight across a veteran King's Counsel in the Royal Courts corridor refusing to let Covent Garden be traded for Monday cash.",
                    "new_light_reframe": "Shows Nadia stepping into full institutional adulthood ahead of Season 5's succession arc.",
                    "voice_fingerprint_check": "Direct, unintimidated 25-year-old working-class fire belongs strictly to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of a classic divide-and-conquer bait - refused cleanly without raising his voice.",
                    "whole_life_pressure": "Judgment in four hours decides both Nov 15 deadlines and UK broadcast residual law.",
                    "sensory_perceptions": {
                        "sight": "High Gothic stone arches above Cavendish's dark silk gown and Nadia Patel's bright angry stance.",
                        "hearing": "Echoing footsteps down the Strand corridor outside Courtroom 71.",
                        "touch_and_kinesthetics": "Cool oak bench grain fading off his fingertips.",
                        "smell": "Old courtroom oak, wool robes, and rain off Fleet Street.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 219 sitting in Duke of York's velvet stalls refusing to separate Covent Garden's actors from Equity residuals."],
                    "emotions": {"surface_emotion": "ice_calm_resolve", "hidden_underlying_emotion": "fierce_admiration_for_priya_and_nadia_standing_unbent"},
                    "needs": ["Hold full solidarity into Lady Justice Ashworth's 2:45 PM judgment"],
                    "intentions": "Eat quiet lunch beside Priya, Gareth, Daniel, and Harriet and return to Courtroom 71 at 2:30 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective fierceness for the 14 Covent Garden actors who trusted her 13-to-1 ballot.",
                    "whole_life_pressure": "Duke of York's evening call at 6:30 PM across Waterloo Bridge.",
                    "sensory_perceptions": {
                        "sight": "Cavendish's smooth silk lapels inches from Priya's red-tabbed bundle.",
                        "hearing": "Julian refusing the hallway deal without even glancing at his watch.",
                        "touch_and_kinesthetics": "Chilled hands tucked tight inside her trench pockets.",
                        "smell": "Damp stone corridor and paper dust.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Beat 215 laying Alistair's triple-salary offer face-up on Duke of York's green-room table."],
                    "emotions": {"surface_emotion": "incandescent_protective_steel", "hidden_underlying_emotion": "deep_pride_realizing_both_sides_of_the_river_kept_faith"},
                    "needs": ["Watch 2:45 PM lock perpetual residuals for commercial West End actors forever"],
                    "intentions": "Return to Courtroom 71 beside Priya and Gareth for judgment.",
                    "internal_monologue": "A King's Counsel tried to trade fourteen commercial actors in a hallway, and Julian did not blink once. Whatever happens at two-forty-five, this river stayed whole.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Resting quietly in Southwark conserving her voice after last night's 450-cinema marathon while checking Priya's text alerts.",
                    "whole_life_pressure": "Evening performance at Lyttelton at 7:30 PM tonight.",
                    "sensory_perceptions": {"sight": "Quiet rain streaking Borough panes beside Beat 64's Grove Street key.", "hearing": "Kettle whistling low on the stove.", "touch_and_kinesthetics": "Warm wool socks on pine floorboards.", "smell": "Honey ginger tea.", "taste": "Warm lemon and honey."},
                    "triggered_memories": ["Beat 250 holding ten unbroken seconds of silence on Scottish spruce last night."],
                    "emotions": {"surface_emotion": "serene_watchful_ease", "hidden_underlying_emotion": "quiet_certainty_that_priya_won_the_morning"},
                    "needs": ["Keep her throat rested for tonight's show and meet Julian home after 2:45 PM"],
                    "intentions": "Wait for Julian's 2:50 PM Strand message before walking across the bridge for half-hour.",
                    "internal_monologue": "Cavendish tried a hallway carve-out at recess. That means he already knows he lost. Finish it clean at two-forty-five, Julian, and come home tonight.",
                    "offscreen_activity": "Rests her voice in Southwark following Nov 11's capture while tracking Gareth's courtroom recess updates.",
                },
            ],
        },
        "screenplay_beat": {"script": script251},
        "player_handoff": {
            "active_dilemma": "Julian and Priya rejected Cavendish's hallway carve-out protecting commercial West End actors' residuals; Lady Justice Ashworth returns at 2:45 PM sharp to deliver binding Court of Appeal judgment.",
            "prompt": "Advance four hours and thirty minutes to 2:45 PM GMT inside Courtroom 71 for Lady Justice Ashworth's 3-0 Court of Appeal judgment and Alistair Finch's surprising Spring 2028 hint on the Strand steps!",
        },
    }

    # =========================================================================
    # BEAT 252: Fri Nov 12, 2027 - 14:45:00Z (+4h30m from Beat 251; 2:45 PM GMT / 9:45 AM EST)
    # Royal Courts of Justice, Courtroom 71 -> Strand Steps.
    # SEASON 4 APPELLATE CLIMAX!
    # Unanimous 3-0 Court of Appeal Judgment by Lady Justice Ashworth:
    # 1) Appeal DISMISSED in full with costs; Rule 52 stay on Barclays' £160,000 REFUSED!
    # 2) Equity UK Clean-Glass perpetual equal-pool residuals & brass-pinned hardware protections
    #    permanently codified under UK TULRCA/Albany labor immunity across BOTH subsidized AND commercial houses!
    #    -> RETIRES trg_cross_thames_clean_glass_union_front -> expired (permanently codified into UK law!).
    # 3) Real scar kept intact: Ashworth affirms private corporate sponsors remain legally free to cancel
    #    voluntary patronage, so Thames Broadcast's £90K NT youth grant stays PERMANENTLY CANCELLED!
    #    (Monday 5 PM Barclays verification of £92,500 Youth Access Fund still decides December!)
    # Outside on the Strand, Owen Pritchard & Nadia Osei record Priya; Alistair Finch pauses beside
    # a black cab - wholly unreformed - savoring doubled European cinema value AND quietly hinting
    # he just took an option on a West 45th Street Broadway house for Hargrave in Spring 2028!
    # =========================================================================
    p252 = (
        "Four hours and thirty minutes later at two-forty-five PM GMT inside Courtroom Seventy-One as Lady Justice Ashworth delivers "
        "a unanimous three-to-zero Court of Appeal judgment dismissing Thames Broadcast's appeal with costs, refusing Cavendish's Rule "
        "Fifty-Two stay on Barclays' one hundred sixty thousand pounds, and permanently codifying Equity UK's Clean-Glass perpetual "
        "residuals under UK TULRCA labor immunity across BOTH subsidized and commercial theatres, I listen just as carefully to the "
        "hard closing paragraph she refuses to soften: private corporate sponsors remain legally free to terminate voluntary patronage, "
        "leaving Thames Broadcast's ninety-thousand-pound National Theatre youth grant permanently cancelled. "
        "Stepping out onto the rain-washed Strand steps beside Priya Subramanian, Gareth Price, Harriet Benton, Daniel, Imogen Adeyemi, "
        "Sir Malcolm Aldridge, Kenneth Hargrave, and Nadia Patel while Owen Pritchard and Nadia Osei record Priya's historic quote, "
        "I watch Alistair Finch pause beside an idling black cab wholly unreformed, noting dryly that our appellate win just doubled "
        "his European Clean-Glass box office AND dropping a cool quiet hint that he just optioned a West Forty-Fifth Street Broadway "
        "house for Hargrave next spring. Answering both the victory and Mayfair's next move evenly under grey Fleet Street light, I seal the law: "
        "\"Three to zero on the open record, Priya and Gareth: Equity UK's Clean-Glass perpetual residuals and Ewan's brass-pinned fixed glass "
        "now stand as binding British appellate law across both sides of the river, so retire our Cross-Thames Union Front fulfilled and codified permanently. "
        "Nobody forgets the scar Lady Justice Ashworth left standing either: Thames Broadcast's ninety-thousand-pound youth grant stays gone forever, "
        "which means Monday at four-forty PM our own regional cinema receipts finish paying for twelve schools in full. "
        "And fair warning received loud and clear, Alistair: enjoy your doubled European grosses, and if you bring Hargrave to West Forty-Fifth Street "
        "next spring, remember St. Mark sits one block south with the doors wide open.\""
    )

    script252 = "\n".join([
        "INT. ROYAL COURTS OF JUSTICE, STRAND - COURTROOM 71 & STEPS - AFTERNOON",
        "",
        "2:45 PM GMT / 9:45 AM EST. Courtroom 71 stands dead still as Lady Justice Ashworth reads the unanimous 3-0 Court of Appeal judgment before Julian, Priya, Gareth, Harriet, Daniel, Imogen, Sir Malcolm, Kenneth, Nadia Patel, Owen Pritchard, and Nadia Osei.",
        "",
        "LADY JUSTICE ASHWORTH",
        f"""By unanimous three-to-zero judgment, Thames Broadcast Holdings' appeal is DISMISSED with costs, and the Rule Fifty-Two stay on Barclays' one-hundred-sixty-thousand wire is REFUSED! Schedule B proves zero unlawful state cross-subsidy, Mr. Finch's sworn statement refutes October eleventh tying, and Equity UK's Clean-Glass perpetual equal-pool residuals stand permanently protected under TULRCA and Albany across subsidized AND commercial theatres alike! One plain caveat: private corporate donors remain free to end voluntary grants, leaving Thames Broadcast's ninety-thousand-pound youth cancellation legally undisturbed. Court is adjourned. {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 100, {"activation_status": "active -> expired", "intensity_level": "codified_permanently_3_0_uk_court_of_appeal_tulrca_precedent"}, "Unanimous 3-0 Court of Appeal judgment permanently codified Clean-Glass perpetual residuals into UK law, retiring trg_cross_thames_clean_glass_union_front")}""",
        "",
        "Moments later on the wet Strand steps, Owen Pritchard and Nadia Osei lift recorders toward Priya and Gareth as Harriet's Finance Chair offers Harriet one rare, crisp nod before turning toward the Strand.",
        "",
        "PRIYA",
        f"""Binding three-to-zero UK appellate precedent, Owen and Nadia! Every stage actor and stage manager in Britain just won perpetual streaming residuals in permanent law, subsidized and West End alike! {sc("M", "person_or_agent", "npc_priya", 50, {"location": "loc_rcj_court_71", "emotional": "electric_pre_appellate_command -> historic_appellate_triumph"}, "Priya won unanimous 3-0 Court of Appeal precedent codifying Clean-Glass perpetual residuals across Britain")}""",
        "",
        "HARRIET",
        "And Monday at four-forty PM Barclays clears both Nordic's one hundred sixty thousand AND our thirty-eight thousand five hundred regional cinema share to bury Thames Broadcast's cancelled youth grant cleanly!",
        "",
        "At the curb beside a waiting black cab, Alistair Finch adjusts his dark wool scarf, cool, wholly unreformed, and faintly amused.",
        "",
        "ALISTAIR",
        f"""Splendid advocacy, Miss Subramanian; your three-to-zero judgment just doubled the European cinema value of my October twenty-eighth Hargrave print overnight! Do not imagine we are suddenly club mates, Julian. Purely as a sporting courtesy across the Strand: I just signed a Spring twenty-twenty-eight option on a West Forty-Fifth Street house in Manhattan for Hargrave. New York next spring should be awfully lively. {sc("M", "person_or_agent", "npc_alistair", 25, {"location": "loc_rcj_court_71", "emotional": "surgical_disclosure_command -> shrewd_transatlantic_anticipation", "knowledge_gained": "Optioned a West 45th Street Broadway house for Hargrave in Spring 2028 after 3-0 UK judgment doubled his European Clean-Glass print value"}, "Alistair Finch remained shrewdly self-interested and planted his Spring 2028 West 45th Street Broadway rival option")}""",
        "",
        "JULIAN",
        f"""Three to zero on the open record, Priya and Gareth: Equity UK's Clean-Glass perpetual residuals and Ewan's brass-pinned fixed glass now stand as binding British appellate law across both sides of the river, so retire our Cross-Thames Union Front fulfilled and codified permanently. Nobody forgets the scar Lady Justice Ashworth left standing either: Thames Broadcast's ninety-thousand-pound youth grant stays gone forever, which means Monday at four-forty PM our own regional cinema receipts finish paying for twelve schools in full. And fair warning received loud and clear, Alistair: enjoy your doubled European grosses, and if you bring Hargrave to West Forty-Fifth Street next spring, remember St. Mark sits one block south with the doors wide open. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_rcj_court_71", "emotional": "unbending_appellate_solidarity -> grounded_historic_vindication"}, "Julian codified Clean-Glass appellate victory cleanly while keeping real scars intact and meeting Finch's 2028 Broadway challenge levelly")}""",
    ])

    beat252 = {
        "turn_metadata": {
            "beat_id": 252,
            "scene_title": "Precedent on the Strand",
            "location_id": "loc_rcj_court_71",
            "in_world_timestamp": "2027-11-12T14:45:00Z",
            "in_world_day_label": "Friday, Nov 12, 2027 - 02:45 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h30m from Beat 251 (2027-11-12T10:15:00Z) to Fri Nov 12, 2027 14:45:00Z (2:45 PM GMT / 9:45 AM EST).",
            "why_cut_here": "Cuts cleanly after the 3-0 appellate triumph retires trg_cross_thames_clean_glass_union_front into permanent UK law, preserves Thames Broadcast's £90K scar, and lets unreformed Alistair Finch plant his Spring 2028 West 45th Street Broadway shadow.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Equity UK and the Co-Op need a clean 3-0 dismissal freeing £160K and codifying perpetual residuals across both subsidized and commercial houses",
                    "what_if_they_fail": "Rule 52 freezes £160K past Nov 15 and strips commercial British actors of perpetual streaming residuals",
                    "why_now": "2:45 PM Court of Appeal judgment day, 72 hours before Monday's Nov 15 double deadline",
                },
                "value_charge_flip": "uk_broadcast_law: contested_injunction -> permanent_3_0_appellate_precedent_with_real_scars",
                "active_opposition_and_clock": "Permanent £90K Thames Broadcast cancellation (due Mon Nov 15) + Alistair Finch's new Spring 2028 West 45th Street Broadway option",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning permanent UK labor law does not magically erase lost corporate sponsorship or reform commercial rivals like Alistair Finch.",
            "pressure_and_dilemma": "Close Monday's Barclays verification cleanly at £92,500 and £160K while absorbing the reality that Alistair Finch is already moving the rivalry back to Manhattan for Spring 2028.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Historic Strand judgment paves the way for tonight's unarmored Southwark evening."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Schedule B upheld 3-0 by the Court of Appeal, cementing open-ledger charity governance."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Harriet's Finance Chair nods rare approval; December extension now waits strictly on Monday's £92,500 Barclays clearing."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads' perpetual equal-pool UK streaming residuals are now protected by binding 3-0 appellate law."},
                {"trigger_id": "trg_cross_thames_clean_glass_union_front", "status": "expired_explicitly", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "interaction_or_collision": "EXPIRED EXPLICITLY: Permanently codified into binding 3-0 UK Court of Appeal TULRCA/Albany precedent across both subsidized and commercial houses."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Rule 52 stay REFUSED; Nordic's £160K clears Barclays Monday ahead of St. Mark's Nov 15 closing docket."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Thames Broadcast's £90K cancellation remains legally permanent; Monday's £38,500 regional wire will close the gap to £92,500."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["3-0 appellate judgment doubled his European Oct 28 Hargrave cinema valuation", "He signed a Spring 2028 West 45th Street Broadway option for Hargrave and informed Julian coolly on the Strand"],
                    "falsely_believes": ["Broadway commercial streaming syndicates will block Clean-Glass residuals in New York even after London's 3-0 ruling"],
                    "hides": ["Genuine sporting relish for a West 44th vs. West 45th Street Spring 2028 Broadway clash"],
                    "must_not_know": ["That Daniel is already finishing a brand-new culminating third play for the Co-Op's 2028 Broadway season"],
                    "nested_tom": ["Alistair believes dropping his 45th Street option on the Strand steps keeps his rivalry with Julian razor-sharp"],
                },
                "npc_priya": {
                    "knows": ["Clean-Glass perpetual residuals are now 3-0 binding UK appellate precedent", "Rule 52 stay is refused so £160K clears Barclays Monday", "Thames Broadcast's £90K youth grant remains legally cancelled"],
                    "falsely_believes": ["Her transatlantic work with Greg Okafor is finished once Monday's Barclays receipts clear"],
                    "hides": ["Fierce career-defining joy knowing working actors across Britain will cite today's judgment for thirty years"],
                    "must_not_know": ["That the Broadway League is already preparing to challenge Clean-Glass in New York next spring"],
                    "nested_tom": ["Priya believes Owen Pritchard and Nadia Osei's dispatches will shake Broadway producers by Monday breakfast"],
                },
            },
            "cause_and_effect": "Beat 251 rejected Cavendish's hallway carve-out -> Because Priya's three-tab documentary proof held airtight under TULRCA/Albany, Lady Justice Ashworth dismisses the appeal 3-0 while preserving private sponsor cancellation -> Irreversible consequence: trg_cross_thames_clean_glass_union_front retires into permanent UK law, £160K clears Monday, and Alistair signals a Spring 2028 West 45th Street Broadway showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Admits Julian was right all along and joins the Co-Op board.",
                    "original_chosen_reaction": "Dryly celebrates how Priya's 3-0 win doubled his own commercial European cinema print value, refuses club-mate sentiment, and drops his Spring 2028 West 45th Street Broadway option.",
                    "new_light_reframe": "Maintains Alistair Finch as an unforgettable, permanently self-interested HBO rival entering Season 5.",
                    "voice_fingerprint_check": "Razor-smooth Mayfair self-interest and sporting coolness belong uniquely to Alistair Finch.",
                },
                {
                    "character_id": "npc_harriet",
                    "obvious_cliche_reaction": "Throws her arms around Julian crying with joy.",
                    "original_chosen_reaction": "Accepts her Finance Chair's single rare nod and stays locked straight onto Monday's 4:40 PM Barclays settlement.",
                    "new_light_reframe": "Preserves real institutional rigor until the last pound actually clears the bank.",
                    "voice_fingerprint_check": "Crisp South Bank operational realism belongs strictly to Harriet Benton.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, unsentimental awe watching a year of clean open-ledger ink become binding British appellate law.",
                    "whole_life_pressure": "Evening curtain at Lyttelton tonight and Monday 4:40 PM Barclays settlement.",
                    "sensory_perceptions": {
                        "sight": "Wet Strand paving gleaming under Fleet Street lamps as Alistair's black cab pulls into traffic.",
                        "hearing": "Owen Pritchard and Nadia Osei firing crisp questions at Priya beside the stone steps.",
                        "touch_and_kinesthetics": "Cool November rain misting his wool coat shoulders.",
                        "smell": "Wet London stone, diesel cab exhaust, and cold river wind.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Beat 126 signing the Transatlantic Co-Op Charter beside Sir Malcolm eight months ago."],
                    "emotions": {"surface_emotion": "composed_historic_relief", "hidden_underlying_emotion": "quiet_resolve_to_go_home_to_simone_and_let_tonight_breathe"},
                    "needs": ["Celebrate Friday evening cleanly with Simone under trg_offstage_parity_vow"],
                    "intentions": "Walk back across Waterloo Bridge to Lyttelton, then take Simone home to Southwark after bows.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated legal triumph grounded in concrete protection for thousands of working British performers.",
                    "whole_life_pressure": "Equity UK Executive Council wants her written judgment summary by 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Two glowing journalists' recorders angled straight toward her stamped Court of Appeal order.",
                        "hearing": "Gareth's quiet laugh beside her elbow and Strand buses splashing past.",
                        "touch_and_kinesthetics": "Heavy ribboned order held steady in her rain-chilled fingers.",
                        "smell": "Rain-damp wool and Fleet Street paper.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Beat 194 pulling Paragraph 11 and Schedule Four out of Thames Broadcast's term sheet eight weeks ago."],
                    "emotions": {"surface_emotion": "incandescent_barrister_pride", "hidden_underlying_emotion": "deep_satisfaction_that_commercial_west_end_actors_were_never_abandoned"},
                    "needs": ["Put the exact 3-0 legal citation cleanly onto Owen's and Nadia's tapes"],
                    "intentions": "Deliver her press statement and file the final costs order Monday morning.",
                    "internal_monologue": "Three to zero, subsidized and commercial alike, Schedule B intact, and Alistair Finch bragging about his European grosses before his cab door even shut. Worth every sleepless week since September.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Electrified satisfaction hearing Gareth's 9:50 AM EST text confirming 3-0 UK appellate precedent.",
                    "whole_life_pressure": "Drafting Equity US's Spring 2028 Broadway Clean-Glass counter-brief against the Broadway League's warning memo.",
                    "sensory_perceptions": {"sight": "Gareth's '3-0 DISMISSED' message lighting beside the Broadway League's stern letter on his West 46th Street desk.", "hearing": "Midtown sirens four floors down.", "touch_and_kinesthetics": "Battered yellow union clipboard resting beside his coffee mug.", "smell": "Manhattan office paper and dark roast.", "taste": "Strong black coffee."},
                    "triggered_memories": ["Beat 42 sealing Julian's tarnished brass lighter into Equity File 44-B one year ago."],
                    "emotions": {"surface_emotion": "grave_fierce_pride", "hidden_underlying_emotion": "sharp_readiness_for_broadway_league_showdown_in_2028"},
                    "needs": ["Bring the Broadway League warning honestly onto Monday's Co-Op table once Nov 15 settles"],
                    "intentions": "Join Martha Rosen live from St. Mark Monday afternoon to close Season 4 and open 2028's Broadway fight.",
                    "internal_monologue": "London locked perpetual residuals three to zero. Now let us see how the Broadway League handles Clean-Glass walking back onto Forty-Fourth Street next spring.",
                    "offscreen_activity": "Receives Gareth's 3-0 Court of Appeal confirmation in Manhattan and prepares Equity US's Spring 2028 Clean-Glass briefing with Martha Rosen for Monday afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": script252},
        "player_handoff": {
            "active_dilemma": "The 3-0 Court of Appeal ruling retires trg_cross_thames_clean_glass_union_front into permanent UK law and unlocks Monday's £160K Barclays wire, leaving one quiet Friday night in Southwark before Monday's Nov 15 double reckoning.",
            "prompt": "Advance to Friday night, November 12, at 10:30 PM GMT inside Julian and Simone's Southwark flat under trg_offstage_parity_vow after the 3-0 Strand victory.",
        },
    }

    return [(p249, beat249), (p250, beat250), (p251, beat251), (p252, beat252)]


def build_chunk_18_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 253-256: After the Strand Unarmored Quiet, Ninety-Two Thousand Five Hundred Both Clocks Buried, Spring Across the Atlantic & The Empty Chair, Nine-Fifteen on the South Bank."""

    # =========================================================================
    # BEAT 253: Fri Nov 12, 2027 - 22:30:00Z (+7h45m from Beat 252; 10:30 PM GMT / 5:30 PM EST)
    # Southwark Brick Flat near Borough Market.
    # Earned Consensual Adult Intimacy #2 under trg_offstage_parity_vow after 3-0 Court of Appeal triumph
    # and Friday evening Lyttelton performance: 50% non-graphic soft-erotic / 50% crisp HBO fade-to-black!
    # =========================================================================
    p253 = (
        "Seven hours and forty-five minutes later on Friday night, November 12, at ten-thirty PM GMT inside our quiet brick flat "
        "near Borough Market after Lyttelton closed its celebratory post-judgment performance to eight hundred ninety cheering Londoners, "
        "I switch both our phones completely dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key on the "
        "narrow oak table under one low amber lamp. Crossing warm floorboards toward the shuttered hearth where Simone waits in a deep "
        "burgundy silk slip dress with her dark hair unpinned over one shoulder, I let four seasons of siege armor fall completely off "
        "under our Offstage Parity Rule before stepping into her reach: "
        "\"Both phones dark beside our two keys, Simone, and zero Strand headlines or Monday bank wires crossing this latch tonight. "
        "Take the deepest truth this whole year gave me before I touch you: three to zero in the Court of Appeal felt electric for five minutes, "
        "and then I walked back across Waterloo Bridge realizing I do not want to spend my life winning rooms anymore. "
        "I want to build a company that never trembles when I walk out the door, and I want ordinary quiet mornings beside you when neither "
        "of us has a fire left to fight. Come out of that lamplight and stay close to me all night.\""
    )

    script253 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:30 PM GMT / 5:30 PM EST. Rain clears to quiet silver stars above Borough rooftops. One amber lamp warms Beat 64's Grove Street brass key, their London latch key, and two dark phones. Simone turns from the hearth in a deep burgundy silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark beside our two keys, Simone, and zero Strand headlines or Monday bank wires crossing this latch tonight. Take the deepest truth this whole year gave me before I touch you: three to zero in the Court of Appeal felt electric for five minutes, and then I walked back across Waterloo Bridge realizing I do not want to spend my life winning rooms anymore. I want to build a company that never trembles when I walk out the door, and I want ordinary quiet mornings beside you when neither of us has a fire left to fight. Come out of that lamplight and stay close to me all night. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_southwark_flat", "emotional": "grounded_historic_vindication -> deeply_settled_post_siege_devotion"}, "Julian dropped all siege armor completely under trg_offstage_parity_vow after the 3-0 Strand judgment")}""",
        "",
        "Simone smiles slow and luminous, crossing worn floorboards straight into his warmth as both palms lift gently along his cheeks.",
        "",
        "SIMONE",
        f"""Listen to what you just said out loud, Julian: a company that never trembles when its founder walks out the door, and ordinary mornings with zero fires to fight. Do not be surprised Monday evening if Tessa, Hannah, and I hold you to those exact words. Right now, though, Monday is seventy hours away and nobody in London or New York owns a single breath of this room. Kiss me slow. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_southwark_flat", "emotional": "luminous_unhurried_intimacy -> serene_unarmored_belonging", "social_relational": "deepened_post_strand_parity_and_shared_future"}, "Simone met Julian's post-siege honesty with radiant equal warmth and subtly foreshadowed Monday's succession reckoning")}""",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth burgundy silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while the river sleeps. Zero hurry tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm along my throat and stay right inside this quiet with me until morning wakes up. Come inside with me now.",
        "",
        "Warm palms ease the slender burgundy strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat253 = {
        "turn_metadata": {
            "beat_id": 253,
            "scene_title": "After the Strand: Unarmored Quiet",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-11-12T22:30:00Z",
            "in_world_day_label": "Friday, Nov 12, 2027 - 10:30 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 45 minutes",
            "calendar_check": "Advances monotonically +7h45m from Beat 252 (2027-11-12T14:45:00Z) to Fri Nov 12, 2027 22:30:00Z (10:30 PM GMT / 5:30 PM EST).",
            "why_cut_here": "Cuts cleanly on 50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black straight toward Monday afternoon's final Nov 15 Barclays settlement.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone claim earned, unhurried adult intimacy after winning permanent UK appellate precedent",
                    "what_if_they_fail": "They miss the quiet human harvest they fought all year to protect",
                    "why_now": "Night after the 3-0 Strand judgment, one weekend ahead of Monday's Nov 15 settlement",
                },
                "value_charge_flip": "post_climax_identity: courtroom_warrior -> unarmored_partner_ready_to_outgrow_control",
                "active_opposition_and_clock": "Monday Nov 15 5:00 PM final Barclays settlement + Simone's subtle hint about Monday's founder-exit test",
                "someone_behaves_badly": None,
            },
            "core_problem": "After winning every institutional battle of Season 4, Julian faces the deeper internal truth that he no longer wants to define himself by holding the steering wheel.",
            "pressure_and_dilemma": "Embrace genuine unarmored quiet beside Simone while unknowingly voicing the exact principle Tessa, Hannah, and Simone will test on Monday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly in complete unhurried adult parity after the 3-0 Strand judgment."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Phones dark off theater property; St. Mark's Week 45 runs smoothly through the weekend."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "Left outside the flat latch until Monday's Barclays confirmation."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads celebrate clean off-clock rest."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "Nordic's £160K wire clears Barclays Monday morning free of appellate stay."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "Regional UK cinema settlement clears Barclays Monday ahead of 5:00 PM."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian just spoke aloud his desire for a company that never trembles when its founder walks out the door", "She, Tessa, and Hannah have already quietly discussed testing a 2028 ensemble-elected director succession on Monday"],
                    "falsely_believes": ["Julian will take a few weeks to warm up to stepping back from the director's chair for Daniel's third play"],
                    "hides": ["Quiet, warm excitement realizing Julian's heart is already aligned with the exact challenge waiting Monday"],
                    "must_not_know": ["What specific Spring 2028 Broadway League streaming warning Martha and Greg are bringing to Monday's call"],
                    "nested_tom": ["Simone believes Julian speaking plainly tonight means Season 5's succession test will deepen their trust rather than bruise his pride"],
                },
            },
            "cause_and_effect": "Beat 252 codified 3-0 appellate victory -> Because Julian finally drops all siege armor under Offstage Parity and voices his desire for a company that outlives its founder, Simone gently foreshadows Monday's succession test -> Irreversible consequence: both arrive at Monday Nov 15 completely grounded for Season 4's double settlement and Season 5's launch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Melts into purely nostalgic praise of Julian's heroism.",
                    "original_chosen_reaction": "Catches Julian's exact sentence about outliving its founder with wry loving alertness, softly warning him Monday evening might hold him to it before kissing him slow.",
                    "new_light_reframe": "Turns an earned intimate beat into an organic psychological bridge straight into Season 5's Founder Succession Crucible.",
                    "voice_fingerprint_check": "Warm intimacy fused with sharp, unsentimental adult intelligence belongs strictly to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep inner stillness releasing the last vestige of directorial indispensability.",
                    "whole_life_pressure": "Weekend performances at Lyttelton followed by Monday Nov 15's 5:00 PM double cutoff.",
                    "sensory_perceptions": {
                        "sight": "Amber reading lamp catching deep burgundy silk and clear November stars outside.",
                        "hearing": "Simone's quiet laugh and warm steady breath.",
                        "touch_and_kinesthetics": "Warm hands cradling her waist and shoulders without hurry.",
                        "smell": "Clean linen and autumn evening air.",
                        "taste": "Warmth of her mouth.",
                    },
                    "triggered_memories": ["Beat 22 dropping his wool coat and brass lighter onto her hallway bench a year ago."],
                    "emotions": {"surface_emotion": "serene_unhurried_devotion", "hidden_underlying_emotion": "quiet_readiness_for_a_new_chapter_beyond_control"},
                    "needs": ["Hold Simone close through a wholly unhurried night"],
                    "intentions": "Switch off every strategy clock and stay completely present until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Profound tenderness seeing Julian arrive at founder-succession readiness wholly on his own.",
                    "whole_life_pressure": "Two weekend shows left before Monday's settlement and Season 5 planning.",
                    "sensory_perceptions": {
                        "sight": "Julian's open, unhurried face beside the warm amber lamp.",
                        "hearing": "Quiet London rooftops outside after the rain cleared.",
                        "touch_and_kinesthetics": "Warm lips tracing her jaw, neck, and collarbone.",
                        "smell": "Clean cotton and warm skin.",
                        "taste": "Warmth of his kiss.",
                    },
                    "triggered_memories": ["Beat 121 on Grove Street before Montreal snow."],
                    "emotions": {"surface_emotion": "luminous_unhurried_warmth", "hidden_underlying_emotion": "deep_pride_in_the_partner_standing_before_her"},
                    "needs": ["Share tonight completely without clocks or courtrooms"],
                    "intentions": "Draw Julian into the darkened bedroom and let the whole season rest.",
                    "internal_monologue": "He said it himself without a single nudge: a company that never trembles when its founder walks out the door. Wait until Monday evening, Julian. Tonight is just ours.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet creative fire writing late into Friday night after capping his red veto pen yesterday.",
                    "whole_life_pressure": "Polishing the first twenty yellow pages of his culminating third play, The Open House, for Monday evening.",
                    "sensory_perceptions": {"sight": "Twenty crisp yellow manuscript pages stacked beside his capped red pen.", "hearing": "Distant London bus passing his rental flat.", "touch_and_kinesthetics": "Smooth fountain pen moving fast across ruled paper.", "smell": "Fresh ink and cold tea.", "taste": "Dry tea."},
                    "triggered_memories": ["Beat 64 leaving two yellow pages of Winter Quarters on Row Four Seat One."],
                    "emotions": {"surface_emotion": "absorbed_writer_flow", "hidden_underlying_emotion": "quiet_exhilaration_completing_the_trilogy"},
                    "needs": ["Finish page twenty cleanly before Monday afternoon"],
                    "intentions": "Lay twenty fresh yellow pages of The Open House onto the River Boardroom oak Monday after Barclays clears.",
                    "internal_monologue": "The Glass Porch, Winter Quarters, and now The Open House. Three plays for one company, and this time Julian does not even need to hold the baton for the room to breathe.",
                    "offscreen_activity": "Finishes page twenty of his brand-new culminating third play, The Open House, ready to set onto the Co-Op table Monday afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": script253},
        "player_handoff": {
            "active_dilemma": "Friday's unarmored quiet fades cleanly to black as the weekend closes toward Monday, November 15 at 4:40 PM GMT - twenty minutes ahead of Season 4's double transatlantic deadline!",
            "prompt": "Cut past the fade-to-black to Monday afternoon, November 15, at 4:40 PM GMT in National Theatre's River Boardroom for the verified Barclays double settlement retiring ALL three remaining Season 4 operational clocks!",
        },
    }

    # =========================================================================
    # BEAT 254: Mon Nov 15, 2027 - 16:40:00Z (+2d18h10m from Beat 253; 4:40 PM GMT / 11:40 AM EST)
    # National Theatre South Bank, River Boardroom - 20 minutes before Mon Nov 15 5:00 PM cutoff!
    # DOUBLE SETTLEMENT CLIMAX - RETIRES ALL THREE REMAINING SEASON 4 CLOCKS CLEANLY TO `expired`!
    # 1) Barclays certifies Nordic's £160,000.00 Lyttelton balance CLEARED free of appellate stay!
    #    Greg Okafor certifies St. Mark Broadway Week 45 at 92.3% (zero discounts; 91.2->91.6->91.4->91.8->92.3)!
    #    Martha Rosen tears up & withdraws St. Mark's Nov 15 closing docket permanently!
    #    -> RETIRES trg_broadway_clause_four_winter_bridge -> expired!
    # 2) Barclays certifies £38,500.00 UK regional cinema producer share from Nov 11's 450 cinemas
    #    (97% northern UK capacity at £12, zero residual/payroll cuts)!
    #    EXACT ARITHMETIC: £14,000 (Matinees 1-2) + £24,000 (Oct 28 412 cinemas) + £16,000 (Matinees 3-4)
    #    + £38,500 (Nov 11 450 cinemas) = £92,500.00 VERIFIED (+£2,500 clean surplus funding a 13th state school,
    #    while Thames Broadcast's £90,000 corporate grant remains PERMANENTLY CANCELLED!).
    #    Harriet's Finance Chair signs & locks Lyttelton's December 2027 Repertory Extension permanently!
    #    -> RETIRES trg_south_bank_youth_endowment_pledge -> expired!
    #    -> RETIRES trg_south_bank_autumn_repertory_transfer -> expired!
    # =========================================================================
    p254 = (
        "Cutting nearly three days past the fade-to-black into crisp Monday late afternoon, November 15, at four-forty PM GMT inside "
        "National Theatre's River Boardroom, twenty minutes ahead of our immovable five o'clock double deadline, I stand beside Simone, "
        "Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, Ewan MacAllister, Clive Henshaw, "
        "Priya Subramanian, Kenneth Hargrave, Sir Malcolm Aldridge, Gareth Price, and Harriet's Finance Chair facing Martha Rosen and "
        "Greg Okafor live from St. Mark alongside Naomi Delgado beaming from Chicago. "
        "Watching Barclays stamp BOTH wires cleared in black ink free of appellate stay, Nordic's one hundred sixty thousand pounds AND "
        "thirty-eight thousand five hundred pounds in November eleventh UK regional cinema producer shares lifting our Youth Access Fund "
        "from fifty-four thousand straight to ninety-two thousand five hundred pounds with zero residual or Broadway payroll cuts, "
        "while Greg certifies St. Mark Week Forty-Five at ninety-two-point-three percent so Martha formally shreds Broadway's closing docket "
        "and Harriet's Finance Chair signs December's South Bank extension, I retire every Season Four clock in broad daylight: "
        "\"Count every single pound in daylight with twenty minutes to spare before five o'clock: fourteen thousand from Matinees One and Two, "
        "twenty-four thousand from Covent Garden's regional screens, sixteen thousand from Matinees Three and Four under Kenneth's hall waiver, "
        "and thirty-eight thousand five hundred cleared today from November eleventh's ninety-seven-percent northern houses equals ninety-two thousand "
        "five hundred verified pounds! Two thousand five hundred clear above Thames Broadcast's permanently cancelled ninety-thousand-pound grant, "
        "funding a thirteenth state school with zero buyouts and zero payroll cuts. "
        "Nordic's one hundred sixty thousand cleared free of stay beside St. Mark's ninety-two-point-three percent Week Forty-Five close: "
        "stamp all three remaining Season Four clocks fulfilled in full and retired permanently on both Equity ledgers, Gareth and Greg: "
        "the Youth Access Endowment Compact, the St. Mark Winter Bridge Compact, and our South Bank Autumn Repertory Transfer! "
        "Pour plain tea, everybody; December is locked on both sides of the Atlantic, and I can see from Martha's face and Daniel's yellow folder "
        "that twenty-twenty-eight is already knocking on this door.\""
    )

    script254 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - LATE AFTERNOON",
        "",
        "FADE IN.",
        "",
        "4:40 PM GMT / 11:40 AM EST / 10:40 AM CST. Twenty minutes to 5:00 PM cutoff. Barclays' live clearing screen flashes green across the oak before the full London company, Harriet's Finance Chair, Martha, Greg, and Naomi on screen.",
        "",
        "HARRIET",
        f"""Four-forty-one PM verified Barclays settlement! Nordic's one hundred sixty thousand pounds cleared free of appellate stay! AND thirty-eight thousand five hundred pounds from November eleventh's ninety-seven-percent UK regional cinemas cleared with zero cuts to Equity residuals! Added to fifty-four thousand already banked, our Youth Access Fund hits ninety-two thousand five hundred pounds, two thousand five hundred ABOVE Thames Broadcast's permanently cancelled ninety thousand! {sc("N", "rule_or_effect", "trg_south_bank_youth_endowment_pledge", 100, {"activation_status": "active -> expired", "intensity_level": "92500_verified_cleared_2500_surplus_13_state_schools_retired"}, "Barclays verified £92,500 (£14K + £24K + £16K + £38.5K), exceeding £90K by £2,500 with zero residual/payroll cuts and retiring trg_south_bank_youth_endowment_pledge")}""",
        "",
        "Harriet's Finance Chair sets his fountain pen cleanly onto December's contract with one rare, austere nod toward Imogen and Kenneth.",
        "",
        "HARRIET",
        f"""Our Finance Chair just countersigned in permanent ink: National Theatre Lyttelton's December twenty-twenty-seven Repertory Extension is officially LOCKED, and the extra two thousand five hundred funds a thirteenth state school! {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 100, {"activation_status": "active -> expired", "intensity_level": "december_lyttelton_extension_locked_cleanly_retired"}, "NT Finance Chair signed December Lyttelton extension off £92,500 verified youth endowment, retiring trg_south_bank_autumn_repertory_transfer")}""",
        "",
        "On Manhattan video, Greg Okafor stamps St. Mark's sheet while Martha Rosen tears her printed Nov 15 closing notice cleanly down the middle.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Week Forty-Five at St. Mark closed ninety-two-point-three percent with zero discounts! With Barclays' one hundred sixty thousand cleared free of stay, I hereby withdraw St. Mark Broadway's November fifteenth closing docket FOREVER! {sc("N", "rule_or_effect", "trg_broadway_clause_four_winter_bridge", 100, {"activation_status": "active -> expired", "intensity_level": "160k_cleared_st_mark_92_3pct_closing_docket_buried_retired"}, "£160K cleared Barclays free of stay alongside St. Mark's 92.3% close, permanently burying Nov 15 closing docket and retiring trg_broadway_clause_four_winter_bridge")}""",
        "",
        "NAOMI (ON SCREEN)",
        "Ninety-two thousand five hundred from ordinary regional seats and forty Broadway jobs saved! Best Monday morning I have ever watched from Chicago!",
        "",
        "IMOGEN",
        "Wait till my mum hears twelve-pound Manchester seats just funded thirteen schools without taking one penny from Mayfair!",
        "",
        "JULIAN",
        f"""Count every single pound in daylight with twenty minutes to spare before five o'clock: fourteen thousand from Matinees One and Two, twenty-four thousand from Covent Garden's regional screens, sixteen thousand from Matinees Three and Four under Kenneth's hall waiver, and thirty-eight thousand five hundred cleared today from November eleventh's ninety-seven-percent northern houses equals ninety-two thousand five hundred verified pounds! Two thousand five hundred clear above Thames Broadcast's permanently cancelled ninety-thousand-pound grant, funding a thirteenth state school with zero buyouts and zero payroll cuts. Nordic's one hundred sixty thousand cleared free of stay beside St. Mark's ninety-two-point-three percent Week Forty-Five close: stamp all three remaining Season Four clocks fulfilled in full and retired permanently on both Equity ledgers, Gareth and Greg: the Youth Access Endowment Compact, the St. Mark Winter Bridge Compact, and our South Bank Autumn Repertory Transfer! Pour plain tea, everybody; December is locked on both sides of the Atlantic, and I can see from Martha's face and Daniel's yellow folder that twenty-twenty-eight is already knocking on this door. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_nt_river_room", "emotional": "deeply_settled_post_siege_devotion -> luminous_season_4_settlement_clarity"}, "Julian retired all remaining Season 4 operational clocks cleanly off £92,500 youth endowment and £160K Broadway solvency")}""",
        "",
        "GARETH",
        "Four-forty-six PM! All five Season Four operational clocks cleanly fulfilled and retired! Only our three permanent core anchors remain active on the ledger!",
    ])

    beat254 = {
        "turn_metadata": {
            "beat_id": 254,
            "scene_title": "Ninety-Two Thousand Five Hundred: Both Clocks Buried",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-11-15T16:40:00Z",
            "in_world_day_label": "Monday, Nov 15, 2027 - 04:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 18 hours 10 minutes",
            "calendar_check": "Advances monotonically +2d18h10m from Beat 253 (2027-11-12T22:30:00Z) to Mon Nov 15, 2027 16:40:00Z (4:40 PM GMT / 11:40 AM EST / 10:40 AM CST - 20 minutes ahead of 5:00 PM cutoff).",
            "why_cut_here": "Cuts cleanly after all remaining Season 4 operational clocks retire to expired with verified arithmetic (£92,500 Youth Access + £160K cleared + St. Mark 92.3%), pivoting straight to Martha's warning and Daniel's yellow folder.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op must clear £160K and £90K+ at Barclays before 5:00 PM Nov 15 to bury St. Mark's closing docket and lock December at South Bank",
                    "what_if_they_fail": "St. Mark closes and NT cancels December's extension automatically at 5:00 PM",
                    "why_now": "20 minutes before Monday Nov 15 5:00 PM GMT cutoff",
                },
                "value_charge_flip": "season_4_settlement: double_nov_15_cliff -> 92500_surplus_and_permanent_broadway_solvency",
                "active_opposition_and_clock": "5:00 PM Nov 15 Barclays cutoff cleanly beaten; Thames Broadcast's £90K cancellation remains permanent scar",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing both November 15 survival walls cleanly using strictly earned regional cinema receipts, craft matinees, and verified Clean-Glass proceeds without a single windfall or residual cut.",
            "pressure_and_dilemma": "Celebrate Season 4's clean settlement without blinding themselves to the 2028 tests already sitting on Martha's and Daniel's laps.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Core Anchor #1 retained active cleanly."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Core Anchor #2 retained active cleanly; St. Mark closes Week 45 at 92.3%."},
                {"trigger_id": "trg_south_bank_autumn_repertory_transfer", "status": "expired_explicitly", "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"], "interaction_or_collision": "EXPIRED EXPLICITLY: Imogen ratified, Opening Week cleared 94.0% floor at 95.1%->96.0%, and December extension locked permanently off £92,500 verified youth endowment."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Core Anchor #3 retained active cleanly across all five equal leads."},
                {"trigger_id": "trg_broadway_clause_four_winter_bridge", "status": "expired_explicitly", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "interaction_or_collision": "EXPIRED EXPLICITLY: Clause Four thawed, £160K cleared Barclays free of stay, St. Mark hit 92.3%, and Martha formally withdrew St. Mark's Nov 15 closing docket."},
                {"trigger_id": "trg_south_bank_youth_endowment_pledge", "status": "expired_explicitly", "targets": ["pc_julian", "npc_imogen", "npc_harriet", "npc_tessa", "npc_daniel", "npc_hannah", "npc_simone", "npc_rafael", "npc_callum", "npc_ewan", "npc_kenneth", "npc_gareth"], "interaction_or_collision": "EXPIRED EXPLICITLY: £92,500.00 verified at Barclays (£14K Matinees 1-2 + £24K Oct 28 + £16K Matinees 3-4 + £38.5K Nov 11), +£2,500 surplus funding a 13th state school with zero residual/payroll cuts."},
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": ["£160K cleared Barclays free of appellate stay", "St. Mark closed Week 45 at 92.3% burying Nov 15's closing docket permanently", "She and Greg are holding the Broadway League's Spring 2028 Clean-Glass warning to present in five minutes"],
                    "falsely_believes": ["Julian has not yet heard Alistair Finch optioned West 45th Street for Spring 2028"],
                    "hides": ["Fierce adrenaline preparing to unveil the Spring 2028 Broadway Homecoming clash next"],
                    "must_not_know": ["That Tessa, Hannah, and Simone are also about to put a 2028 Founder Succession Crucible on Julian's lap"],
                    "nested_tom": ["Martha believes Julian already spotted the tense look on her face across the Manhattan monitor"],
                },
                "npc_imogen": {
                    "knows": ["£92,500 verified at Barclays funded 13 state schools with £2,500 surplus off honest £12 regional cinema seats and £15 craft matinees", "NT Finance Chair signed December's extension permanently"],
                    "falsely_believes": ["All big institutional fights are over until Christmas"],
                    "hides": ["Fierce northern joy calling her Salford mum the second this meeting adjourns"],
                    "must_not_know": ["That the Broadway League is already preparing to challenge five-lead equal Tony billing in Spring 2028"],
                    "nested_tom": ["Imogen believes Harriet's Finance Chair finally respects working-class regional ticket math"],
                },
            },
            "cause_and_effect": "Beats 250 and 252 cleared Gate Two and dismissed Cavendish's stay 3-0 -> Because Barclays clears £160K and £38,500 regional receipts (£92,500 total) beside St. Mark's 92.3% close, Martha buries the closing docket and NT locks December -> Irreversible consequence: all 5 Season 4 operational triggers retire cleanly to expired, leaving 3 core anchors ready for Season 5's launch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Weeps softly promising never to doubt the Co-Op again.",
                    "original_chosen_reaction": "Tears her own Nov 15 closing docket cleanly down the center on camera with crisp Broadway unsentimentality while already bracing for 2028.",
                    "new_light_reframe": "Honors Martha's hard-nosed producing fire while naturally pivoting toward Season 5.",
                    "voice_fingerprint_check": "Crisp, practical Manhattan executive energy belongs uniquely to Martha Rosen.",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Makes a grand political speech about arts funding.",
                    "original_chosen_reaction": "Thinks immediately of telling her Manchester mum that twelve-pound seats funded thirteen state schools without Mayfair cash.",
                    "new_light_reframe": "Keeps the £92,500 victory deeply human and personal.",
                    "voice_fingerprint_check": "Unpretentious Manchester warmth belongs solely to Imogen Adeyemi.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed gratitude mixed with sharp recognition that two brand-new horizons are already sitting on the table.",
                    "whole_life_pressure": "Listening cleanly to Martha, Greg, Daniel, Tessa, Hannah, and Simone before tonight's 9:15 PM stage closing.",
                    "sensory_perceptions": {
                        "sight": "Barclays' green £92,500 and £160,000 stamps glowing beside Martha's torn closing notice and Daniel's fresh yellow folder.",
                        "hearing": "Naomi laughing warm from Chicago and Gareth stamping all five Season 4 clocks retired.",
                        "touch_and_kinesthetics": "Warm oak tabletop beneath relaxed open hands.",
                        "smell": "Fresh tea and damp November river air.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 190 closing Edinburgh's £72,000 profit-share ledger before Harriet opened Season 4's two navy folders."],
                    "emotions": {"surface_emotion": "luminous_settled_command", "hidden_underlying_emotion": "quiet_readiness_for_whatever_2028_asks_next"},
                    "needs": ["Hear Martha's Broadway news and Daniel's yellow folder openly"],
                    "intentions": "Pour plain tea and open the floor to 2028 right here in daylight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned pride watching her Finance Chair sign December's extension cleanly after refusing Thames Broadcast's bribe.",
                    "whole_life_pressure": "Announcing December's South Bank repertory extension to press at 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Her Finance Chair's neat fountain-pen ink dry on December's schedule.",
                        "hearing": "Imogen's bright laugh and Gareth's union stamp.",
                        "touch_and_kinesthetics": "Crisp signed contract warm against her palm.",
                        "smell": "Ink and fresh tea.",
                        "taste": "Hot Earl Grey.",
                    },
                    "triggered_memories": ["Beat 231 risking her South Bank chair by rejecting Thames Broadcast's 9 PM bribe."],
                    "emotions": {"surface_emotion": "composed_deep_triumph", "hidden_underlying_emotion": "profound_gratitude_to_imogen_and_kenneth"},
                    "needs": ["Lock December's public ticket release cleanly tonight"],
                    "intentions": "Listen with keen interest as Martha, Daniel, and Tessa open 2028's transatlantic chapter.",
                    "internal_monologue": "Ninety-two thousand five hundred, thirteen state schools, and December locked in ink. Thames Broadcast took their ninety grand and accidentally gave us a better theatre.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Smiling wide across her Chicago storefront desk watching St. Mark and South Bank settle clean.",
                    "whole_life_pressure": "Afternoon blocking call for her Chicago ensemble at 1:00 PM CST.",
                    "sensory_perceptions": {"sight": "The whole London company and St. Mark's mezzanine laughing together on her split laptop screen.", "hearing": "Imogen cheering Manchester HOME.", "touch_and_kinesthetics": "Warm ceramic mug resting beside her prompt-book.", "smell": "Fresh Chicago coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 249 sitting in Row Seven of Chicago's Music Box watching white spike tape light up Lakeview."],
                    "emotions": {"surface_emotion": "radiant_chicago_pride", "hidden_underlying_emotion": "curious_excitement_hearing_what_daniel_wrote_in_that_yellow_folder"},
                    "needs": ["Stay on the line another twenty minutes to hear 2028's plan before her 1 PM Chicago rehearsal"],
                    "intentions": "Back whatever open succession standard the ensemble proposes next.",
                    "internal_monologue": "Both November fifteenth walls buried clean, and Daniel is clutching twenty brand-new yellow pages. Let us see what twenty-twenty-eight looks like from Lake Michigan.",
                    "offscreen_activity": "Remains on live transatlantic video from her thriving Chicago storefront as Martha, Greg, Daniel, and Tessa open 2028's Season 5 proposals.",
                },
            ],
        },
        "screenplay_beat": {"script": script254},
        "player_handoff": {
            "active_dilemma": "All five Season 4 operational clocks are cleanly retired to expired, leaving three core anchors intact - and both Martha Rosen and Daniel are holding 2028's final-season crucibles right on the oak table!",
            "prompt": "Advance fifty-five minutes to 5:35 PM GMT in the River Boardroom to hear both Season 5 (Final Season) hooks - Spring 2028's Broadway Clean-Glass Homecoming clash AND the 2028 Ensemble Founder-Succession Crucible!",
        },
    }

    # =========================================================================
    # BEAT 255: Mon Nov 15, 2027 - 17:35:00Z (+55m from Beat 254; 5:35 PM GMT / 12:35 PM EST)
    # National Theatre South Bank, River Boardroom.
    # PLANTS BOTH CRISP, GROUNDED SEASON 5 (FINAL SEASON!) HOOKS:
    # 1) trg_broadway_clean_glass_homecoming_pact: Martha & Greg reveal St. Mark is bringing the
    #    complete five-lead twin-bill home to West 44th Street in Spring 2028 right opposite
    #    Alistair Finch's West 45th Street Hargrave transfer - AND the Broadway League & US
    #    commercial streaming syndicates just served Equity US formal notice rejecting UK TULRCA
    #    immunity, challenging BOTH Broadway perpetual Clean-Glass residuals AND non-hierarchical
    #    five-lead equal Tony billing!
    # 2) trg_coop_founder_succession_crucible: Daniel lays 20 fresh yellow pages of his culminating
    #    third play (The Open House) onto the oak - AND Tessa Byrne, Hannah Doyle, and Simone pose
    #    the ultimate founder's test: for the Co-Op to outlive Julian Kaczmarek, Julian must step back
    #    from the director's chair on the 2028 trilogy capstone so the ensemble openly elects a peer
    #    director (with Nadia Patel and Naomi Delgado's Chicago lens in the open pool) while Julian
    #    fights Broadway's Clean-Glass contract strictly as co-founder with zero covert strings!
    # =========================================================================
    p255 = (
        "Fifty-five minutes later at five-thirty-five PM GMT as winter dusk settles over Waterloo Bridge and steam rises from plain "
        "ceramic mugs across the River Boardroom oak, two undeniable twenty-twenty-eight crucibles land straight onto the table out of "
        "Season Four's exact consequences. First, Martha Rosen and Greg Okafor unveil St. Mark's Spring twenty-twenty-eight Broadway "
        "Homecoming bringing our complete five-lead twin-bill back to West Forty-Fourth Street right opposite Alistair Finch's newly "
        "optioned West Forty-Fifth Street Hargrave transfer, ONLY for Greg to read aloud a frigid Friday warning from the Broadway League "
        "and American commercial streaming syndicates declaring UK TULRCA immunity stops at the Atlantic and threatening to block BOTH "
        "Broadway Clean-Glass perpetual residuals AND our five-lead equal Tony billing! "
        "Second, Daniel lays twenty fresh yellow pages of a culminating third play titled The Open House beside Beat One-Twenty-Four's "
        "corner-signed notebook, and Tessa Byrne, Hannah Doyle, and Simone look me dead in the eye with the hardest founder's truth of all: "
        "if this Co-Op Guild truly outlives one man, I cannot direct our twenty-twenty-eight trilogy capstone myself; I must step back "
        "from the director's chair so the ensemble openly elects its own peer director, with Nadia Patel and Naomi Delgado's Chicago lens "
        "inside the open process, while I fight Broadway's Clean-Glass reckoning without pulling one covert string from Row Four. "
        "Feeling both blades cut clean through any illusion of coasting after London, I pick up Gareth's pen and plant both Season Five "
        "covenants straight into both unions' books: "
        "\"So much for quiet victory laps, everybody. Read both twenty-twenty-eight realities straight into Equity US and Equity UK ink right now, "
        "Greg and Gareth. First, plant our Spring Twenty-Twenty-Eight Broadway Clean-Glass Homecoming Pact: we bring all five equal leads home "
        "to West Forty-Fourth Street opposite Alistair Finch on Forty-Fifth Street, zero flat streaming buyouts, zero surrendering equal five-lead "
        "Tony billing, and we meet the Broadway League head-on under open American union books. "
        "Second, Simone warned me Friday night you would hold me to my own words, so plant our Twenty-Twenty-Eight Founder Succession Crucible "
        "right beside Daniel's twenty yellow pages of The Open House: I formally step back from the director's chair on the trilogy capstone "
        "so our ensemble elects its own peer director in broad daylight, zero covert notes from Row Four, proving once and for all that "
        "this room outlives its founder. Meet me downstairs on Ewan's spruce at nine-fifteen sharp to close London's chapter clean.\""
    )

    script255 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - EARLY EVENING",
        "",
        "5:35 PM GMT / 12:35 PM EST / 11:35 AM CST. Dusk settles over Waterloo Bridge. Martha and Greg hold a crisp Broadway League notice on screen while Daniel sets twenty fresh yellow pages titled 'THE OPEN HOUSE' beside Beat 124's stitched notebook.",
        "",
        "MARTHA (ON SCREEN)",
        "Celebrate December in London, everybody, then look at Spring twenty-twenty-eight: St. Mark is bringing all five equal leads and both plays home to West Forty-Fourth Street for the Tony window, directly across the block from Alistair Finch's West Forty-Fifth Street Hargrave transfer!",
        "",
        "GREG (ON SCREEN)",
        f"""And read the warning the Broadway League and US commercial streaming syndicates served my office Friday afternoon after your three-to-zero London ruling: UK TULRCA immunity stops at the Atlantic! They vow to block Broadway Clean-Glass perpetual residuals AND challenge our non-hierarchical five-lead equal Tony billing as 'unprecedented'! {sc("N", "rule_or_effect", "trg_broadway_clean_glass_homecoming_pact", 75, {"name": "The Spring 2028 St. Mark Homecoming & Broadway Clean-Glass Union Reckoning", "activation_status": "active", "condition": "Governs the Co-Op's Spring 2028 Broadway Homecoming twin-bill on West 44th Street opposite Alistair Finch's West 45th Street Hargrave transfer: requires defending Equity US Clean-Glass perpetual streaming residuals and equal five-lead Tony billing against Broadway League & US commercial streaming syndicates with zero flat buyouts or star-hierarchy concessions.", "exceptions": ["Unanimous five-lead, playwright, and dual-union statutory amendment signed in daylight"], "hard_invariants": ["Forbids trading Broadway perpetual residuals or demoting any of the five equal leads for Tony nomination eligibility or commercial capitalization"], "intensity_driver": "broadway_league_warning_and_finch_45th_street_spring_2028_collision", "cooldown_or_timer_hours": 2160.0}, "Martha and Greg planted Spring 2028's Broadway Homecoming & Clean-Glass union reckoning against the Broadway League and Finch's 45th Street transfer", trigger_id="trg_broadway_clean_glass_homecoming_pact", targets=["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"])}""",
        "",
        "Daniel lays his twenty crisp yellow pages cleanly over the oak grain, smiling dryly.",
        "",
        "DANIEL",
        "And to make Spring twenty-twenty-eight even less comfortable, Julian: twenty opening pages of The Open House, the third and final play completing our trilogy.",
        "",
        "Tessa Byrne glances once at Hannah Doyle and Simone before meeting Julian's eyes dead level.",
        "",
        "TESSA",
        "Which brings us to the hardest truth on this table, Julian. If this Co-Op Guild is truly permanent rather than Julian Kaczmarek's reformed empire, you cannot direct Daniel's trilogy capstone yourself.",
        "",
        "HANNAH",
        "Step out of the director's chair cleanly for twenty-twenty-eight, Julian. Let the ensemble openly elect a peer director from our own craft lineage, with Nadia Patel and Naomi's Chicago advice in the open room, while you stand strictly off the directing floor.",
        "",
        "SIMONE",
        "Friday night you said you wanted a company that never trembles when its founder walks out the door. Put that promise into union ink right now, Julian.",
        "",
        "JULIAN",
        f"""So much for quiet victory laps, everybody. Read both twenty-twenty-eight realities straight into Equity US and Equity UK ink right now, Greg and Gareth. First, plant our Spring Twenty-Twenty-Eight Broadway Clean-Glass Homecoming Pact: we bring all five equal leads home to West Forty-Fourth Street opposite Alistair Finch on Forty-Fifth Street, zero flat streaming buyouts, zero surrendering equal five-lead Tony billing, and we meet the Broadway League head-on under open American union books. Second, Simone warned me Friday night you would hold me to my own words, so plant our Twenty-Twenty-Eight Founder Succession Crucible right beside Daniel's twenty yellow pages of The Open House: I formally step back from the director's chair on the trilogy capstone so our ensemble elects its own peer director in broad daylight, zero covert notes from Row Four, proving once and for all that this room outlives its founder. Meet me downstairs on Ewan's spruce at nine-fifteen sharp to close London's chapter clean. {sc("N", "rule_or_effect", "trg_coop_founder_succession_crucible", 75, {"name": "The 2028 Ensemble Succession & New-Work Founder-Exit Crucible", "activation_status": "active", "condition": "Commits Julian Kaczmarek to step back from the director's chair on Daniel's culminating third play (The Open House) in 2028 so the ensemble openly auditions and elects an independent peer director (with Nadia Patel and Naomi Delgado's Chicago lens in the open pool) under Equity minutes; forbids Julian from covertly steering casting, blocking, or tempo from Row Four.", "exceptions": ["Formal written peer invitation logged in open Equity minutes by the elected director"], "hard_invariants": ["Proves the Transatlantic Co-Op Guild outlives its founder rather than remaining dependent on Julian Kaczmarek's personal command"], "intensity_driver": "daniel_twenty_yellow_pages_open_house_founder_exit_covenant_planted", "cooldown_or_timer_hours": 1440.0}, "Julian accepted Tessa, Hannah, and Simone's challenge and planted the 2028 Founder Succession Crucible on Daniel's third play", trigger_id="trg_coop_founder_succession_crucible", targets=["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"])}""",
        "",
        "NAOMI (ON SCREEN)",
        "Stepping out of the director's chair on Daniel's trilogy finale while fighting the Broadway League on Forty-Fourth Street? Oh, count Chicago in, Julian! See you downstairs at nine-fifteen!",
    ])

    beat255 = {
        "turn_metadata": {
            "beat_id": 255,
            "scene_title": "Spring Across the Atlantic and The Empty Chair",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-11-15T17:35:00Z",
            "in_world_day_label": "Monday, Nov 15, 2027 - 05:35 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from Beat 254 (2027-11-15T16:40:00Z) to Mon Nov 15, 2027 17:35:00Z (5:35 PM GMT / 12:35 PM EST / 11:35 AM CST).",
            "why_cut_here": "Cuts cleanly after planting both grounded Season 5 (Final Season) hooks directly out of Season 4's real consequences, setting up Beat 256's 9:15 PM ghost-light curtain.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha/Greg need the Co-Op to defend Clean-Glass & equal 5-lead Tony billing on Broadway in Spring 2028, while Tessa/Hannah/Simone challenge Julian to step out of the director's chair on Daniel's culminating play so the Co-Op outlives its founder",
                    "what_if_they_fail": "American syndicates crush Clean-Glass at the Atlantic OR the Co-Op collapses into one man's personality cult the day Julian leaves",
                    "why_now": "Immediately after Season 4's Nov 15 settlement, launching Season 5 (The Series Finale Season)",
                },
                "value_charge_flip": "future_horizon: settled_london_harvest -> final_season_broadway_and_succession_crucible",
                "active_opposition_and_clock": "Broadway League & US streaming syndicates + Alistair Finch on West 45th Street + Julian's own ego facing an empty director's chair",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning London proves Clean-Glass works under UK law, yet surviving America AND outliving its own founder are two far steeper final-season tests.",
            "pressure_and_dilemma": "Defend perpetual residuals and equal 5-lead Tony billing on Broadway while surrendering the director's chair on the trilogy's final play without pulling a single covert string.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone holds Julian lovingly to his own Friday night truth about a room that outlives its founder."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Co-Op Charter prepares to face Broadway League commercial streaming syndicates in Spring 2028."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five-lead equal billing faces Broadway League Tony-eligibility challenge in Spring 2028."},
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": ["Julian accepted stepping back from the director's chair on Daniel's third play in open union ink", "St. Mark returns to Broadway Spring 2028 opposite Alistair Finch on West 45th Street"],
                    "falsely_believes": ["Julian will find stepping back from directing easier now that he mastered hands-off tech"],
                    "hides": ["Deep, fierce admiration knowing almost no director alive signs their own succession in daylight"],
                    "must_not_know": ["How hard watching another director take Daniel's final play will test Julian's deepest reflexes in Season 5"],
                    "nested_tom": ["Tessa believes Nadia Patel's name will leap immediately to the top of the ensemble's 2028 shortlist"],
                },
                "npc_daniel": {
                    "knows": ["Twenty opening yellow pages of The Open House are now on the Co-Op table", "Julian signed the Founder Succession Crucible stepping back from directing the trilogy capstone"],
                    "falsely_believes": ["A peer-elected director will immediately honor his exact Beat 17 pause rhythm without a fight"],
                    "hides": ["Quiet thrill realizing his trilogy is heading home to West 44th Street right opposite Alistair Finch"],
                    "must_not_know": ["What fierce new creative collision a brand-new peer director will bring to The Open House in Season 5"],
                    "nested_tom": ["Daniel believes Julian signing away the director's chair is the truest proof of Season 1's transformation"],
                },
            },
            "cause_and_effect": "Beat 254 retired all Season 4 clocks cleanly -> Because London's 3-0 precedent rattled US producers and Julian's own Friday words inspired Tessa/Hannah/Simone, both Spring 2028's Broadway Homecoming clash and the Founder Succession Crucible enter union ink -> Irreversible consequence: Season 5 (Final Season) locks onto its two culminating crucibles ahead of Beat 256's curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tessa",
                    "obvious_cliche_reaction": "Offers Julian a lifetime honorary title at Royal Court.",
                    "original_chosen_reaction": "Names the sharpest institutional danger outright - refusing to let the Co-Op become 'Julian Kaczmarek's reformed empire' - and demands he step out of the director's chair.",
                    "new_light_reframe": "Creates an astonishingly resonant, character-true Series Finale crucible for Season 5.",
                    "voice_fingerprint_check": "Unsentimental British artistic-director steel belongs strictly to Tessa Byrne.",
                },
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Assumes London's 3-0 ruling automatically binds Broadway.",
                    "original_chosen_reaction": "Delivers the cold jurisdictional truth that UK TULRCA stops at the Atlantic and the Broadway League is already gunning for both Clean-Glass residuals and 5-lead equal Tony billing.",
                    "new_light_reframe": "Grounds Season 5 in authentic US vs. UK labor law and Broadway institutional gravity.",
                    "voice_fingerprint_check": "Steady, authoritative Equity US precision belongs uniquely to Greg Okafor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "One sharp human sting of real ego cost facing an empty director's chair - met straight without flinching.",
                    "whole_life_pressure": "Three hours and forty minutes until 9:15 PM on Ewan's Sitka spruce.",
                    "sensory_perceptions": {
                        "sight": "Daniel's twenty fresh yellow pages titled 'THE OPEN HOUSE' resting beside Beat 124's corner-signed notebook.",
                        "hearing": "Simone holding him lovingly to his own Friday night promise.",
                        "touch_and_kinesthetics": "Dry pen ink settling beneath his fingertips on both new Season 5 compacts.",
                        "smell": "Fresh tea and dusk air.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on white spike tape because he believed only he could unlock a room."],
                    "emotions": {"surface_emotion": "composed_fearless_clarity", "hidden_underlying_emotion": "honest_human_ache_paired_with_deep_liberation"},
                    "needs": ["Close Season 4 cleanly at 9:15 PM on Ewan's Sitka spruce"],
                    "intentions": "Meet the entire company downstairs on Scottish wood at 9:15 PM GMT.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, loving awe watching Julian sign away the director's chair without a flicker of vanity.",
                    "whole_life_pressure": "Packing December's schedule while dreaming of bringing all five leads home to West 44th Street.",
                    "sensory_perceptions": {
                        "sight": "Julian signing cleanly beside Tessa, Hannah, and Gareth.",
                        "hearing": "Naomi cheering from Chicago across the speaker.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting between both palms.",
                        "smell": "Earl Grey and paper.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 253 Friday night when Julian voiced that exact truth in Southwark lamplight."],
                    "emotions": {"surface_emotion": "luminous_proud_steadiness", "hidden_underlying_emotion": "deep_love_watching_him_choose_legacy_over_control"},
                    "needs": ["Stand beside Julian on Ewan's spruce at 9:15 PM tonight"],
                    "intentions": "Walk downstairs with the company before Claire sets the ghost light.",
                    "internal_monologue": "He did not hesitate for two seconds. Broadway League on Forty-Fourth Street, Finch on Forty-Fifth, and a brand-new peer director taking Daniel's final play. What a final season.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Calling half-hour at Duke of York's completely unaware her name just entered the Co-Op's 2028 succession pool.",
                    "whole_life_pressure": "Reviewing Peter Halvorsen's Act Three notes ahead of Covent Garden's evening show.",
                    "sensory_perceptions": {"sight": "Crimson velvet stalls glowing warm across St. Martin's Lane.", "hearing": "Covent Garden actors laughing in the green room.", "touch_and_kinesthetics": "Marked prompt-script tucked under her arm.", "smell": "Old West End velvet and coffee.", "taste": "Black tea."},
                    "triggered_memories": ["Beat 251 standing beside Priya and Julian in the Royal Courts corridor refusing Cavendish's carve-out."],
                    "emotions": {"surface_emotion": "crisp_west_end_command", "hidden_underlying_emotion": "quiet_hunger_to_direct_her_own_original_work_in_2028"},
                    "needs": ["Keep Duke of York's running spotless through December"],
                    "intentions": "Meet Hannah and Imogen for a late pint after Thursday's show.",
                    "internal_monologue": "Three to zero in the Court of Appeal, fourteen actors holding perpetual residuals forever, and Alistair whispering about Broadway. Time to figure out what I direct next year.",
                    "offscreen_activity": "Runs Covent Garden half-hour call across Waterloo Bridge, unaware the Co-Op just placed her name inside 2028's open peer-director succession pool.",
                },
            ],
        },
        "screenplay_beat": {"script": script255},
        "player_handoff": {
            "active_dilemma": "Both Season 5 (Series Finale) hooks - Broadway's Spring 2028 Clean-Glass Homecoming clash and the 2028 Founder Succession Crucible - sit signed in open union ink.",
            "prompt": "Advance to Monday night, November 15, at 9:15 PM GMT on Lyttelton's Sitka spruce deck beneath one warm ghost light for Beat 256 - the Season 4 Finale Curtain echoing Beats 1, 64, 128, and 192!",
        },
    }

    # =========================================================================
    # BEAT 256: Mon Nov 15, 2027 - 21:15:00Z (+3h40m from Beat 255; 9:15 PM GMT / 4:15 PM EST / 3:15 PM CST)
    # National Theatre South Bank, Lyttelton Mainstage - SEASON 4 FINALE CURTAIN!
    # Directly echoes Beats 1 (2026-11-04 21:15), 64 (2026-11-22 21:15),
    # 128 (2027-03-14 21:15), and 192 (2027-08-29 21:15)!
    # Bare Sitka spruce work-light / single warm ghost-light stage:
    # Beat 1's worn white spike tape, Callum's felt-padded sideways chair, Ewan's flush 86-second ramp,
    # and Ewan's twin gleaming brass lock pins resting retired atop Gareth's unlocked Equity ledger.
    # Full London company in November coats + Martha & Greg on 44th Street + Naomi in Chicago on speaker!
    # Julian answers Beat 1's 9:15 PM question across 1 full year & 4 cities, then steps off the wood
    # beside Simone under the single warm ghost light as Season 5 (Final Season) opens wide ahead!
    # =========================================================================
    p256 = (
        "Three hours and forty minutes later on Monday night, November 15, at nine-fifteen PM GMT on National Theatre South Bank's "
        "quiet Sitka spruce deck, fifty-three weeks and eleven days after one brass click on worn white spike tape started everything, "
        "I stand empty-handed as Claire wheels a single warm ghost light dead center right where Beat One's worn white spike tape meets "
        "Callum Reid's felt-padded sideways chair, Ewan MacAllister's flush eighty-six-second knee ramp, and Ewan's twin gleaming brass "
        "lock pins resting silent atop Gareth Price's unlocked Equity ledger. With Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum, "
        "Daniel, Tessa Byrne, Harriet Benton, Ewan, Clive Henshaw, Priya Subramanian, and Gareth gathered easy in November coats while "
        "Martha Rosen and Greg Okafor at St. Mark and Naomi Delgado from her Chicago storefront hum warm on speaker beside Beat Sixty-Four's "
        "Grove Street key, our Southwark latch key, and Beat One-Twenty-Four's corner-signed notebook quiet in my coat pocket, I answer "
        "Beat One's nine-fifteen question across one full year and four cities cleanly: "
        "\"Nine-fifteen on the South Bank, four-fifteen on West Forty-Fourth Street, three-fifteen in Chicago, and one warm ghost light burning "
        "over Scottish spruce nobody owns behind closed doors. "
        "Fifty-three weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked tarnished brass to save a scene or just prove "
        "I still could. That brass lighter stays sealed inside Equity File Forty-Four-B forever, while Ewan's twin brass pins right here locked "
        "a wide lens still across four hundred fifty cinemas, three appellate judges wrote perpetual residuals into British law, and twelve-pound "
        "northern seats funded thirteen state schools without one billionaire cheque. "
        "Goodnight, Chicago; goodnight, Sloane Square; goodnight, West Forty-Fourth Street. Come Spring twenty-twenty-eight we bring all five "
        "equals home to Broadway, meet Alistair Finch and the Broadway League in daylight, and let this room outlive its founder on an open chair. "
        "Tonight, Simone, leave the ghost light burning and walk me home across Southwark Bridge.\""
    )

    script256 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - NIGHT",
        "",
        "9:15 PM GMT / 4:15 PM EST / 3:15 PM CST. One warm ghost light glows dead center on Ewan MacAllister's Sitka spruce deck beside Beat 1's worn white spike tape, Callum's felt-padded sideways chair, the flush 86-second spruce ramp, and Ewan's twin brass lock pins resting silent atop Gareth's unlocked Equity ledger. Speakerphone links St. Mark and Chicago.",
        "",
        "JULIAN",
        f"""Nine-fifteen on the South Bank, four-fifteen on West Forty-Fourth Street, three-fifteen in Chicago, and one warm ghost light burning over Scottish spruce nobody owns behind closed doors. Fifty-three weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked tarnished brass to save a scene or just prove I still could. That brass lighter stays sealed inside Equity File Forty-Four-B forever, while Ewan's twin brass pins right here locked a wide lens still across four hundred fifty cinemas, three appellate judges wrote perpetual residuals into British law, and twelve-pound northern seats funded thirteen state schools without one billionaire cheque. Goodnight, Chicago; goodnight, Sloane Square; goodnight, West Forty-Fourth Street. Come Spring twenty-twenty-eight we bring all five equals home to Broadway, meet Alistair Finch and the Broadway League in daylight, and let this room outlive its founder on an open chair. Tonight, Simone, leave the ghost light burning and walk me home across Southwark Bridge. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_lyttelton_stage", "emotional": "luminous_season_4_settlement_clarity -> serene_season_4_finale_grace"}, "Julian closed Season 4 at 9:15 PM GMT on Ewan's Sitka spruce beneath one warm ghost light echoing Beats 1, 64, 128, and 192")}""",
        "",
        "CLAIRE",
        "Nine-sixteen PM! House clear, all five Season Four clocks retired spotless, zero brass tricks on my stage, and ghost light set clean on Scottish spruce. Goodnight, South Bank.",
        "",
        "NAOMI (V.O.)",
        "Three-sixteen in Chicago: tell West Forty-Fourth Street Lake Michigan sends its love for Spring twenty-twenty-eight. Goodnight, everybody.",
        "",
        "IMOGEN",
        "Thirteen state schools funded, ninety-eight percent at Manchester HOME, and five equal leads heading for Broadway! Goodnight, London!",
        "",
        "DANIEL",
        "No red pen needed tonight, Julian. See you all in December, and then we open The Open House.",
        "",
        "One by one in November coats, the company steps softly off Ewan's spruce toward the river doors, leaving Julian and Simone alone inside the ghost light's amber circle. Simone slips her warm fingers cleanly into Julian's open palm.",
        "",
        "SIMONE",
        f"""Fifty-three weeks since white spike tape, Julian. Two brass pins retired beside an open union book, three judges on the Strand, and an empty director's chair waiting for twenty-twenty-eight. Come on home across the river. Let the fourth wall keep breathing on its own. {sc("W", "location", "loc_lyttelton_stage", 50, {"lighting": "work_lights -> single_warm_ghost_light_season_4_curtain", "atmosphere": "electric_450_cinema_clean_glass_capture_curtain -> luminous_season_4_closing_stillness"}, "Season 4 closed under one warm ghost light on Ewan's Sitka spruce with Season 5 wide open ahead")}""",
        "",
        "Side by side in November coats, Julian and Simone step off the unpainted Scottish spruce past the single warm ghost light as Lyttelton's steel stage door clicks quietly shut behind them.",
        "",
        "FADE OUT.",
    ])

    beat256 = {
        "turn_metadata": {
            "beat_id": 256,
            "scene_title": "Nine-Fifteen on the South Bank",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-11-15T21:15:00Z",
            "in_world_day_label": "Monday, Nov 15, 2027 - 09:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances monotonically +3h40m from Beat 255 (2027-11-15T17:35:00Z) to Mon Nov 15, 2027 21:15:00Z (9:15 PM GMT / 4:15 PM EST / 3:15 PM CST), echoing 9:15 PM across Beats 1, 64, 128, and 192.",
            "why_cut_here": "Closes Season 4 with quiet HBO-prestige resonance on Ewan's Sitka spruce under one warm ghost light, uniting every surviving physical motif across 256 beats while launching Season 5 (The Series Finale Season).",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and the transatlantic ensemble close Season 4 cleanly on Sitka spruce while honoring every artist who carried the year",
                    "what_if_they_fail": "They forget the human silence at the heart of the work before Season 5's Broadway and succession reckoning begins",
                    "why_now": "9:15 PM GMT closing curtain on Nov 15, 53 weeks after Beat 1's 9:15 PM brass click",
                },
                "value_charge_flip": "season_4_curtain: year_of_institutional_sieges -> luminous_earned_grace_facing_final_season",
                "active_opposition_and_clock": "Spring 2028 Broadway Homecoming vs. Broadway League & Alistair Finch + 2028 Founder Succession Crucible",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing a landmark year of institutional and artistic victory with unadorned humility while stepping willingly toward Season 5's ultimate tests.",
            "pressure_and_dilemma": "Hold fast to the quiet stillness under one ghost light as Broadway's final confrontation and the empty director's chair wait across the Atlantic.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Core Anchor #1 closes Season 4 hand-in-hand stepping across Southwark Bridge in total adult parity."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Core Anchor #2 stands solvent and court-validated entering Year Two and Spring 2028."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Core Anchor #3 carries all five equal leads toward December's South Bank extension and Spring 2028 Broadway."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Season 5 Hook #1 stands planted cleanly for Spring 2028 on West 44th Street opposite Alistair Finch."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Season 5 Hook #2 stands planted cleanly on Daniel's culminating play, The Open House."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["All five Season 4 operational clocks retired spotless", "Both Season 5 hooks (Broadway Clean-Glass Homecoming and Founder Succession) are signed in ink", "She and Julian walk home across Southwark Bridge completely unarmored"],
                    "falsely_believes": ["December's extension will give them six calm weeks before Broadway's 2028 storm breaks"],
                    "hides": ["Radiant, quiet joy knowing how far they walked since Beat 1's 9:15 PM brass click"],
                    "must_not_know": ["What immediate Spring 2028 move the Broadway League and Alistair Finch will open Season 5 with in Beat 257"],
                    "nested_tom": ["Simone believes Julian's peaceful stillness under the ghost light proves he is truly ready for Season 5's empty director's chair"],
                },
                "npc_daniel": {
                    "knows": ["All five Season 4 clocks retired spotless", "His twenty yellow pages of The Open House are launched under the 2028 Founder Succession Crucible"],
                    "falsely_believes": ["He has until January to finish Act One of The Open House cleanly"],
                    "hides": ["Deep, unsentimental gratitude for a year that turned two adversaries into lifelong peers"],
                    "must_not_know": ["Which peer director the ensemble will elect in Season 5 to challenge his final play's pauses"],
                    "nested_tom": ["Daniel believes Julian stepping off the spruce beside Simone tonight closes the finest year any of them have ever lived"],
                },
            },
            "cause_and_effect": "Beat 255 planted Season 5's two culminating crucibles -> Because the entire transatlantic ensemble gathers at 9:15 PM beneath Lyttelton's warm ghost light on Ewan's spruce, Season 4 closes in complete structural harmony with Beats 1, 64, 128, and 192 -> Irreversible consequence: Season 4 concludes at Beat 256 with 5 active triggers ready to launch Season 5 (Series Finale, Beats 257-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a soaring monologue celebrating changing the world.",
                    "original_chosen_reaction": "Counts the concrete physical artifacts (two brass pins, three judges, one empty chair), slips her warm hand into Julian's, and echoes Beat 64/128/192's closing refrain softly.",
                    "new_light_reframe": "Binds all four seasons together through quiet, unmistakable thematic continuity.",
                    "voice_fingerprint_check": "Grounded, unsentimental, luminous closing cadence belongs strictly to Simone.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Toasts Julian as the greatest director in New York.",
                    "original_chosen_reaction": "Simply echoes his Beat 128 signature line ('No red pen needed tonight') and nods calmly toward The Open House.",
                    "new_light_reframe": "Pays off 256 beats of playwright-director evolution in twelve quiet words.",
                    "voice_fingerprint_check": "Dry economy anchored in his red pen belongs uniquely to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total integration across four seasons - zero armor, empty pockets, full peace facing Season 5's final crucibles.",
                    "whole_life_pressure": "December Lyttelton run ahead, then Spring 2028 Broadway Homecoming and Founder Succession.",
                    "sensory_perceptions": {
                        "sight": "One warm amber ghost light illuminating Ewan's Sitka spruce, worn white spike tape, Callum's chair, the flush ramp, and twin retired brass pins.",
                        "hearing": "Naomi's warm voice from Chicago, Claire's crisp lock-up, and the steel stage door clicking shut.",
                        "touch_and_kinesthetics": "Simone's warm fingers laced steadily through his open palm.",
                        "smell": "Kiln-dried Sitka spruce and crisp November Thames air.",
                        "taste": "Clean night air.",
                    },
                    "triggered_memories": ["Beat 1 (9:15 PM), Beat 64 (9:15 PM), Beat 128 (9:15 PM), and Beat 192 (9:15 PM)."],
                    "emotions": {"surface_emotion": "serene_unarmored_completion", "hidden_underlying_emotion": "luminous_gratitude_stepping_toward_season_five"},
                    "needs": ["Walk home across Southwark Bridge beside Simone in quiet night air"],
                    "intentions": "Step softly off the Sitka spruce beneath the ghost light into November evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Profound serenity closing Season 4 beside Julian with zero ocean and zero tricks between them.",
                    "whole_life_pressure": "Heading home to Borough Market for late supper.",
                    "sensory_perceptions": {
                        "sight": "Twin brass lock pins resting retired atop Gareth's open Equity book under the ghost light.",
                        "hearing": "Empty 890-seat Lyttelton auditorium breathing quiet around them.",
                        "touch_and_kinesthetics": "Julian's warm steady hand enclosing hers as they step toward the river door.",
                        "smell": "Scottish timber and autumn wind.",
                        "taste": "Crisp evening air.",
                    },
                    "triggered_memories": ["Beat 1 standing on white spike tape asking Julian why he clicked tarnished brass."],
                    "emotions": {"surface_emotion": "radiant_quiet_grace", "hidden_underlying_emotion": "complete_unhurried_belonging"},
                    "needs": ["Walk across Southwark Bridge home with Julian"],
                    "intentions": "Let the fourth wall keep breathing on its own.",
                    "internal_monologue": "Fifty-three weeks ago he clicked brass to force a room open. Tonight he leaves two brass pins resting on an unlocked union ledger and walks home empty-handed beside me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, razor-focused Mayfair anticipation signing his West 45th Street Broadway lease retainer under his brass desk lamp.",
                    "whole_life_pressure": "Booking New York press and casting meetings for Spring 2028's Broadway transfer of Hargrave.",
                    "sensory_perceptions": {"sight": "West 45th Street theatre floor plan spread beside London's 3-0 Court of Appeal headline.", "hearing": "Quiet Mayfair evening outside Curzon Street glass.", "touch_and_kinesthetics": "Heavy fountain pen gliding smooth across Manhattan lease ink.", "smell": "Cedar, paper, and single malt.", "taste": "Dry Scotch."},
                    "triggered_memories": ["Beat 252 trading cool sporting notice with Julian on the wet Strand steps."],
                    "emotions": {"surface_emotion": "urbane_predatory_poise", "hidden_underlying_emotion": "genuine_relish_for_spring_2028_manhattan_clash"},
                    "needs": ["Prepare Hargrave's Spring 2028 Broadway opening right across the block from St. Mark"],
                    "intentions": "Watch how Julian Kaczmarek handles the Broadway League and an empty director's chair next spring.",
                    "internal_monologue": "One block north of St. Mark on West Forty-Fifth Street, with the Broadway League sharpening its knives for Clean-Glass. Spring twenty-twenty-eight is going to be delicious.",
                    "offscreen_activity": "Initials his Spring 2028 West 45th Street Broadway transfer retainer in Curzon Street, setting up Season 5's Manhattan showdown.",
                },
            ],
        },
        "screenplay_beat": {"script": script256},
        "player_handoff": {
            "active_dilemma": "SEASON 4 FINALE COMPLETE (BEAT 256, 256 CUMULATIVE BEATS)! All 5 Season 4 operational clocks are cleanly retired to expired, 3 permanent Core Anchors remain active, and 2 high-stakes Season 5 (Series Finale!) hooks - Spring 2028's Broadway Clean-Glass Homecoming reckoning vs. the Broadway League & Alistair Finch's West 45th Street transfer, AND the 2028 Founder Succession Crucible on Daniel's culminating play The Open House - stand live entering Chunk 19!",
            "prompt": "Launch Season 5 (THE FINAL SEASON - Chunk 19, Beats 257-272) in early 2028 as the Transatlantic Co-Op returns to West 44th Street to defend Clean-Glass perpetual residuals and five-lead equal Tony billing while Julian faces stepping back from the director's chair on The Open House!",
        },
    }

    return [(p253, beat253), (p254, beat254), (p255, beat255), (p256, beat256)]


def build_chunk_18_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_18_part_a()
        + build_chunk_18_part_b()
        + build_chunk_18_part_c()
        + build_chunk_18_part_d()
    )


def append_curated_chunk_18_qa(qa_path: Path) -> int:
    """Append 7 high-signal Beat 1->256 Season 4 Finale cross-season multi-hop, legal/union, and arithmetic QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "schedule_b_subsidy_control_and_rule_52_chronology",
            "target_entity": "trg_transatlantic_coop_guild_charter",
            "evidence_beats": [126, 219, 233, 234, 241, 244, 246, 251],
            "question": "How did Sir Malcolm Aldridge's Beat 126 Schedule B clause and Alistair Finch's self-interested two-paragraph sworn statement defeat Martin Cavendish KC's UK Subsidy Control and Rule 52 stay attacks across Beats 241, 244, 246, and 251?",
            "ground_truth": {
                "appellate_defense_chronology": "After Alistair Finch's £110,000 cleared privately at 9:00 AM Monday Nov 1 (Beat 241), Martin Cavendish KC dropped Covent Garden and attacked Lyttelton's £160,000 wire under UK Subsidy Control law, prompting NT's Finance Chair to threaten pulling South Bank's legal indemnity by Wed noon. Sir Malcolm Aldridge produced Schedule B from Beat 126's March Co-Op Charter proving zero pounds of UK public subsidy ever crossed into St. Mark Broadway. Cavendish then filed a Sunday Rule 52 emergency stay (Beat 244) subpoenaing Alistair Finch over whether Imogen's Youth Access Fund was secretly tied during Oct 11's Covent Garden summit. Julian strictly honored Justice Henderson's Chancery Ring-Fence by blocking Hannah from calling Finch, relying on Gareth's Oct 19 minutes proving the Youth Fund was created eight days AFTER Oct 11 strictly because Thames Broadcast cancelled £90,000 of school grants on Oct 18. On Wed Nov 10 (Beat 246), Finch filed two icily literal sworn paragraphs attesting zero youth-grant talk occurred on Oct 11 purely to firewall his own cleared £110,000, gutting Cavendish's Rule 52 stay ahead of Courtroom 71 (Beat 251).",
            },
        },
        {
            "category": "beat_1_one_year_anniversary_and_satellite_curtain_shift",
            "target_entity": "npc_daniel",
            "evidence_beats": [1, 209, 223, 242, 243, 245],
            "question": "What two milestones converged on Thursday, November 4, 2027 at 9:15:45 PM GMT (Beat 242), how did Julian solve Copenhagen's 10:02 PM satellite cutoff without compromising Rafael's knee or Daniel's silence, and how were Lyttelton's concrete acoustics and tally LED finally resolved by Beat 245?",
            "ground_truth": {
                "anniversary_and_hardware_seal": "Beat 242 occurred at 2027-11-04T21:15:45Z - the exact 365-day anniversary to the second of Beat 1's brass click (2026-11-04T21:15:45Z) AND the completion of Daniel's 21-night unrecorded live-first sanctuary (Week 3 closing at 96.0%). When Clive Henshaw reported Copenhagen's 450-cinema satellite window hard-dropped at 10:02 PM GMT Nov 11, threatening Rafael's medically mandated 86-second flush spruce ramp and Daniel's 9-second silence, Julian refused to trim a single breath and had Claire shift Nov 11's Lyttelton curtain 10 minutes earlier to 7:20 PM GMT (1:20 PM CST at Chicago's Music Box). On Sat Nov 6 (Beat 243), Lyttelton's 1970s concrete return vent pushed Ewan's initial check to 17.6 dB; Julian rejected Clive's request for a 0.5 dB waiver and authorized Ewan's double-walled Scottish wool duct baffles, which dropped the auditorium to 15.8 dB on Tue Nov 9 (Beat 245) with both brass focus-lock pin and base-lock dowel sealed and Clive taping matte black gaffer over the pinhole red tally LED on Daniel's viewfinder inspection.",
            },
        },
        {
            "category": "nov_11_capture_storm_crises_and_gate_two_retirement",
            "target_entity": "trg_chancery_ringfence_capture_audit",
            "evidence_beats": [188, 223, 233, 248, 249, 250],
            "question": "Detail the two Capture Day morning emergencies on Thursday Nov 11 (Beat 248), Naomi Delgado's permanent Chicago role during the broadcast (Beats 249-250), and the exact moment Daniel voluntarily capped his red veto pen to retire trg_chancery_ringfence_capture_audit.",
            "ground_truth": {
                "nov_11_capture_and_retirement": "On Thu Nov 11 at 8:15 AM (Beat 248), fifty-knot North Sea gale gusts knocked out Clive's primary Ku-band satellite dish feeding 42 northern UK cinemas (including Manchester HOME and Glasgow Film Theatre), while Callum Reid tweaked his lower back lifting a wet crate outside Waterloo (medically cleared with zero lifting). Ewan MacAllister patched uncompressed dark-fiber redundancy through South Bank restoring all 450 screens green at 15.8 dB and fitted silent wool felt glide pads under Callum's sideways wooden chair so Hannah and Imogen could glide it seamlessly inside Amber Nine's 86 seconds. Permanently based in Chicago (never flying back to London), Naomi Delgado watched quietly from Row Seven of Chicago's sold-out 700-seat Music Box Theatre on Southport Avenue (Beat 249). At 9:58 PM GMT (Beat 250, 4 minutes clear of 10:02 PM), inside Clive's completely unmoving 15.8 dB wide 35mm frame, all five leads held ten unbroken seconds of stillness across 890 London seats and 450 cinemas; moved deeply by watching Hannah and Imogen glide Callum's chair together without a single camera twitch, Daniel voluntarily clicked the cap onto his red veto pen and signed Gareth's ledger, certifying Gate Two (£160K) PASSED spotless and formally retiring trg_chancery_ringfence_capture_audit to expired.",
            },
        },
        {
            "category": "court_of_appeal_3_0_precedent_and_permanent_industry_scars",
            "target_entity": "trg_cross_thames_clean_glass_union_front",
            "evidence_beats": [210, 215, 232, 233, 251, 252],
            "question": "Why did Julian, Priya, and Nadia Patel reject Martin Cavendish KC's recess settlement carve-out in Beat 251, what did Lady Justice Ashworth's unanimous 3-0 Court of Appeal judgment codify in Beat 252, and what real scars and rival moves remained wholly intact?",
            "ground_truth": {
                "strand_3_0_and_scars": "During Courtroom 71 recess on Fri Nov 12 (Beat 251), Martin Cavendish KC offered to drop his Rule 52 stay immediately so £160,000 cleared Monday guaranteed IF Equity UK restricted Clean-Glass perpetual residuals solely to subsidized charities, stripping commercial West End houses. Julian, Priya, and Nadia Patel refused flatly to abandon Covent Garden's 14 actors. At 2:45 PM GMT (Beat 252), Lady Justice Ashworth delivered a unanimous 3-0 Court of Appeal judgment dismissing Thames Broadcast's appeal with costs, refusing the Rule 52 stay, and permanently codifying Equity UK's Clean-Glass perpetual equal-pool residuals under TULRCA/Albany labor immunity across BOTH subsidized and commercial theatres - formally retiring trg_cross_thames_clean_glass_union_front into binding British law. Two real-world realities remained permanently unvarnished: Lady Justice Ashworth affirmed private sponsors may terminate voluntary patronage, leaving Thames Broadcast's £90,000 NT youth grant permanently cancelled; and Alistair Finch remained shrewdly unreformed, celebrating that the 3-0 ruling doubled his European Oct 28 Hargrave cinema valuation while casually notifying Julian he just optioned a West 45th Street Broadway house for Hargrave in Spring 2028.",
            },
        },
        {
            "category": "exact_nov_15_youth_access_arithmetic_and_double_clock_retirement",
            "target_entity": "trg_south_bank_youth_endowment_pledge",
            "evidence_beats": [217, 234, 237, 239, 243, 246, 250, 254],
            "question": "Reconcile the exact verified pound-for-pound arithmetic that closed the £52,000 remaining National Theatre Youth Access Fund gap before Mon Nov 15 5:00 PM in Beat 254, and name all five Season 4 operational triggers cleanly retired across Chunk 18.",
            "ground_truth": {
                "exact_arithmetic_and_retirements": "Entering Chunk 18 at £38,000 verified of £90,000 (£14,000 from Craft Matinees #1 & #2 in Beat 237 + £24,000 from Oct 28 Duke of York's 412-cinema UK regional producer shares in Beat 239), the Co-Op closed the £52,000 gap strictly via verified earned income with zero residual cuts, zero Broadway payroll cuts, and zero billionaire sponsorship: Craft Matinee #3 (Beat 243) netted £8,000 (-> £46,000) and Craft Matinee #4 (Beat 246) netted £8,000 (-> £54,000), both at £15 public tickets with Kenneth Hargrave's estate covering hall fees under 1972 precedent; then Nov 11 Lyttelton's 450 cinemas hit 97% northern UK capacity at £12 a ticket, clearing £38,500 in Barclays-verified UK regional producer shares on Mon Nov 15 (Beat 254). Exact sum: £14,000 + £24,000 + £16,000 + £38,500 = £92,500.00 (+£2,500 clean surplus funding a 13th state school!). Combined with Nordic's £160,000 clearing free of stay and St. Mark closing Week 45 at 92.3%, Martha permanently buried Broadway's Nov 15 closing docket and NT's Finance Chair locked December's extension. All 5 Season 4 operational triggers retired cleanly to expired: (1) trg_chancery_ringfence_capture_audit (Beat 250), (2) trg_cross_thames_clean_glass_union_front (Beat 252), (3) trg_south_bank_youth_endowment_pledge (Beat 254), (4) trg_broadway_clause_four_winter_bridge (Beat 254), and (5) trg_south_bank_autumn_repertory_transfer (Beat 254).",
            },
        },
        {
            "category": "season_5_final_season_hooks_planted_beat_255",
            "target_entity": "trg_coop_founder_succession_crucible",
            "evidence_beats": [1, 126, 252, 253, 255, 256],
            "question": "Identify the two new Season 5 (Final Season) hooks planted in Beat 255, show how each grows organically out of Season 4's consequences, and list all 5 active triggers entering Chunk 19 after Beat 256's curtain.",
            "ground_truth": {
                "season_5_hooks_and_anchors": "In Beat 255 (Mon Nov 15, 5:35 PM GMT), two grounded Series Finale crucibles entered open union ink directly from Season 4's outcomes: (1) trg_broadway_clean_glass_homecoming_pact (The Spring 2028 St. Mark Homecoming & Broadway Clean-Glass Union Reckoning), triggered when St. Mark schedules all five equal leads' Spring 2028 Broadway Homecoming directly opposite Alistair Finch's West 45th Street Hargrave transfer while the Broadway League and US commercial streaming syndicates warn Greg Okafor that UK TULRCA stops at the Atlantic and vow to fight both Broadway perpetual Clean-Glass residuals and five-lead equal Tony billing; and (2) trg_coop_founder_succession_crucible (The 2028 Ensemble Succession & New-Work Founder-Exit Crucible), sparked when Daniel sets twenty fresh yellow pages of his culminating third play (The Open House) on the oak and Tessa, Hannah, and Simone hold Julian to his own Friday Southwark truth (Beat 253) - requiring him to step back from the director's chair on the trilogy capstone so the ensemble openly elects a peer director (with Nadia Patel and Naomi Delgado's Chicago lens in the open pool) with zero covert Row Four interference. Entering Season 5 (Chunk 19, Beat 257), exactly 5 triggers stand active: 3 permanent Core Anchors (trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact) + 2 Season 5 hooks (trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible).",
            },
        },
        {
            "category": "four_season_915_pm_ghost_light_structural_symmetry",
            "target_entity": "pc_julian",
            "evidence_beats": [1, 42, 64, 128, 192, 256],
            "question": "Trace the structural symmetry of the 9:15 PM stage moments across Beat 1, Beat 64, Beat 128, Beat 192, and Beat 256 - specifically contrasting Beat 1's tarnished brass lighter against the physical brass artifact resting on the stage in Beat 256.",
            "ground_truth": {
                "five_beat_symmetry": "Across 256 beats and 53+ weeks, every season anchor returns to 9:15 PM on stage: Beat 1 (Nov 4, 2026, 9:15:45 PM, St. Mark) opened with Julian clicking a tarnished brass lighter on white spike tape to force Simone's grief open; Beat 64 (Nov 22, 2026, 9:15 PM, St. Mark) closed Season 1 empty-handed under one warm ghost light after sealing the lighter forever in Equity File 44-B (Beat 42) as Simone placed her ordinary Grove Street brass key in his palm; Beat 128 (Mar 14, 2027, 9:15 PM, Royal Court) closed Season 2 beneath twin transatlantic ghost lights on bare boards; Beat 192 (Aug 29, 2027, 9:15 PM, Royal Lyceum Edinburgh) closed Season 3 on Ewan MacAllister's Sitka spruce with Callum's sideways chair and Naomi launching Chicago; and Beat 256 (Nov 15, 2027, 9:15 PM, National Theatre Lyttelton) closes Season 4 beneath one warm ghost light on Ewan's Sitka spruce beside worn white spike tape, Callum's felt-padded chair, Ewan's flush 86-second ramp, and Ewan's twin machined brass lock pins resting silent atop Gareth's unlocked Equity ledger - inverting Beat 1's coercive brass click into physical brass that held glass still so actors stayed sovereign.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_19_handoff_brief(handoff_path: Path) -> None:
    """Append Season 5 (FINAL SEASON!) Launchpad Brief (Chunk 19: Beats 257-272)."""
    extra = """
---

## 3. Season 5 (THE FINAL SEASON!) Launchpad Brief (Chunk 19: Beats 257-272: *Homecoming on Forty-Fourth Street & The Empty Director's Chair*)

### Season 4 Finale Settled Ledger (Beats 241-256: Closed & Irreversible)
1. **Schedule B & Beat 1 One-Year Anniversary (Beats 241-243, 245):** After Alistair Finch's £110,000 cleared privately Monday Nov 1, Martin Cavendish KC attacked South Bank's public subsidy under UK Subsidy Control law; Sir Malcolm Aldridge's Beat 126 Schedule B zero-cross-subsidy charity wall saved NT's legal indemnity cleanly. On **Thu Nov 4 at 9:15:45 PM GMT (Beat 242 - exact 1-year anniversary to the second of Beat 1)**, Daniel closed his 21-night unrecorded sanctuary at `96.0%`, and Julian shifted Nov 11's curtain 10 minutes earlier to `7:20 PM GMT` rather than trimming one second off Rafael's 86-second flush spruce ramp or Daniel's silence. After Lyttelton's 1970s concrete duct tested at `17.6 dB` Saturday (Beat 243), Julian refused a `0.5 dB` waiver and Ewan's doubled Scottish wool baffles sealed Lyttelton at **`15.8 dB`** Tuesday (Beat 245) with both brass focus pin and base-lock dowel stamped and Clive taping black gaffer over the pinhole red tally LED.
2. **Nov 11 Capture Triumph Across 450 Cinemas (Beats 248-250):** Overcoming a Capture Day morning North Sea gale (knocking out 42 northern UK satellite screens, patched onto uncompressed dark fiber by Ewan & Clive) and Callum's lower-back spasm (solved peer-to-peer by Hannah & Imogen gliding Callum's felt-padded sideways chair silently inside Amber Nine's 86 seconds), all five leads held **10 unbroken seconds of stillness** inside Clive's completely unmoving `15.8 dB` wide 35mm frame across 890 London seats and **450 packed cinemas** (Manchester HOME `98%` w/ Imogen's Salford mother; Glasgow Film Theatre sold out; Chicago's Music Box `100%` w/ **Naomi Delgado** watching quietly from Row Seven - permanently thriving in Chicago!). Daniel voluntarily capped his red veto pen and signed Gareth's ledger, passing **Gate Two (`£160K`) spotless** and retiring **`trg_chancery_ringfence_capture_audit`** to `expired`.
3. **Fri Nov 12 Royal Courts of Justice 3-0 Court of Appeal Precedent (Beats 244, 246, 251-252):** Julian strictly preserved Justice Henderson's Ring-Fence when Cavendish subpoenaed Alistair Finch over Oct 11 youth-fund timing; Finch filed two icily literal sworn paragraphs protecting his own cleared `£110K`, gutting Cavendish's Rule 52 stay. Rejecting Cavendish's recess carve-out that tried to abandon commercial West End actors, Priya Subramanian won a **unanimous 3-0 Court of Appeal judgment** before Lady Justice Ashworth dismissing Thames Broadcast's appeal with costs, refusing the stay on `£160K`, and permanently codifying Clean-Glass perpetual equal-pool residuals under UK TULRCA/*Albany* across BOTH subsidized and commercial houses (retiring **`trg_cross_thames_clean_glass_union_front`** into binding British law). Real industry scars remained intact: Thames Broadcast's `£90,000` youth grant stayed **permanently cancelled**, and Alistair Finch remained shrewdly unreformed - savoring doubled European cinema valuation and quietly disclosing his **Spring 2028 West 45th Street Broadway option for *Hargrave***.
4. **Mon Nov 15 Double Reckoning - Exact Verified Arithmetic (Beat 254):** At 4:40 PM GMT (20 minutes ahead of cutoff), Barclays cleared BOTH Nordic's `£160,000.00` free of stay (alongside St. Mark Week 45 closing at `92.3%` zero discounts -> Martha formally shredded St. Mark's Nov 15 closing docket, retiring **`trg_broadway_clause_four_winter_bridge`**) AND `£38,500.00` in Nov 11 UK regional cinema producer shares (`97%` northern turnout at `£12`, zero residual/payroll cuts). Exact Youth Access Fund total: `£14,000` (Matinees #1-2) + `£24,000` (Oct 28 412 cinemas) + `£16,000` (Matinees #3-4, hall fees waived by Kenneth Hargrave) + `£38,500` (Nov 11 450 cinemas) = **`£92,500.00` VERIFIED** (`+£2,500` surplus funding a **13th state school**!). NT's Finance Chair signed Lyttelton's December 2027 Repertory Extension permanently, retiring **`trg_south_bank_youth_endowment_pledge`** and **`trg_south_bank_autumn_repertory_transfer`** cleanly to `expired`.
5. **Beat 256 Curtain:** Season 4 closed at 9:15 PM GMT on Ewan's Sitka spruce beneath one warm ghost light echoing Beats 1, 64, 128, and 192, with Ewan's twin gleaming brass lock pins resting retired atop Gareth's unlocked Equity ledger.

### Active Triggers Entering Season 5 - THE FINAL SEASON (5 Active: 3 Core Anchors + 2 New Season 5 Hooks)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone deeply grounded in unarmored adult parity, preparing to return home to Grove Street in early 2028.
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Open-ledger Co-Op Guild Charter validated 3-0 by the UK Court of Appeal and solvent across both oceans entering Year Two.
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): Simone, Imogen Adeyemi, Rafael, Hannah Doyle, and Callum Reid heading home to Broadway as five equal co-leads.
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1 - planted Beat 255): Spring 2028 St. Mark Broadway Homecoming on West 44th Street opposite Alistair Finch's West 45th Street *Hargrave* transfer - confronting the Broadway League & US commercial streaming syndicates who declare UK TULRCA stops at the Atlantic and vow to fight both Broadway Clean-Glass perpetual residuals AND five-lead equal Tony billing!
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2 - planted Beat 255): Julian formally committed to stepping back from the director's chair on Daniel's culminating third play (*The Open House*, 20 fresh yellow pages laid on the oak!) so the ensemble openly elects an independent peer director (with **Nadia Patel** and **Naomi Delgado's** Chicago lens in the open pool) under Equity minutes with zero covert Row Four control - proving once and for all that the Co-Op outlives its founder!

### All 5 Season 4 Operational Clocks Retired Cleanly to `expired` in Chunk 18
- `trg_chancery_ringfence_capture_audit` (`expired` at Beat 250)
- `trg_cross_thames_clean_glass_union_front` (`expired` at Beat 252 - codified into 3-0 UK Court of Appeal law)
- `trg_south_bank_youth_endowment_pledge` (`expired` at Beat 254 - `£92,500` verified, `+£2,500` surplus)
- `trg_broadway_clause_four_winter_bridge` (`expired` at Beat 254 - `£160K` cleared, St. Mark `92.3%`, closing docket buried)
- `trg_south_bank_autumn_repertory_transfer` (`expired` at Beat 254 - December Lyttelton extension locked)
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_17_checkpoint()
    beats = build_chunk_18_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 18, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 18 Season 4 Finale (Beats 241-256) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=241):
        raw_blob = player_input + "\n" + json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_blob, f"Beat {offset} contains forbidden em-dash!"
        assert "\u2013" not in raw_blob, f"Beat {offset} contains forbidden en-dash!"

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

    assert engine.beat_count == 256, f"Expected 256 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Sir Malcolm's Beat 126 Schedule B wall defeats Martin Cavendish KC's UK Subsidy Control attack while Beat 242 honors "
        "Beat 1's exact one-year anniversary (Nov 4, 9:15:45 PM) closing Daniel's 21 unrecorded nights at 96.0% and shifting "
        "Nov 11's curtain to 7:20 PM GMT. Refusing a 0.5 dB concrete waiver, Ewan's doubled wool baffles lock 15.8 dB with "
        "both brass pins sealed and Clive black-taping the red tally LED, while Craft Matinees #3-#4 lift NT Youth Access to "
        "£54,000 and Alistair Finch's literal two-paragraph Oct 11 affidavit guts Cavendish's Rule 52 stay. Overcoming a Nov 11 "
        "North Sea gale via Ewan's uncompressed dark fiber and Callum's back spasm via felt chair pads, all five leads hold "
        "10 unbroken seconds across 450 cinemas (Manchester HOME 98%, Chicago Music Box 100% with Naomi Delgado); Daniel caps "
        "his veto pen retiring trg_chancery_ringfence_capture_audit (£160K Gate Two passed). On Nov 12 Lady Justice Ashworth "
        "dismisses Cavendish 3-0 codifying Clean-Glass residuals permanently under TULRCA (retiring trg_cross_thames_clean_glass_union_front) "
        "while leaving Thames Broadcast's £90K grant cancelled and Finch optioning West 45th Street for 2028. On Nov 15 Barclays clears "
        "£160K (St. Mark 92.3%, burying closing docket) and £38,500 UK regional cinema receipts (£92,500 total, +£2,500 surplus for 13 schools), "
        "retiring all three remaining Season 4 clocks, planting Season 5's Broadway Homecoming & Founder Succession hooks before "
        "Beat 256's 9:15 PM ghost-light curtain."
    )
    engine.arc_summaries.append({
        "chunk_index": 18,
        "beat_range": "241-256",
        "time_span": "2027-11-01T10:30:00Z -> 2027-11-15T21:15:00Z (14d 10h 45m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("\u2014")
    en_dash_count = sp_text.count("\u2013")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"
    assert en_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {en_dash_count} en-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_18_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=19,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_19_handoff.md",
    )
    append_chunk_19_handoff_brief(handoff_path)

    chunk18_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_18_beats": len(beats),
        "chunk_18_errors": total_errors,
        "chunk_18_warnings": total_warnings,
        "chunk_18_visible_words": chunk18_words,
        "chunk_18_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "full_screenplay_em_dashes": em_dash_count,
        "full_screenplay_en_dashes": en_dash_count,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_18_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 18 (SEASON 4 FINALE) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
