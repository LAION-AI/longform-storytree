#!/usr/bin/env python3
"""Build Chunk 22 (Beats 305-320, GRAND SERIES FINALE - SEASON 5, ACT IV:
Tony Nominations & Ceremony, The 32-House Broadway Clean-Glass Ratification,
The Open House World Premiere & The Final Ghost Light)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 21 checkpoint (beat_count == 304,
running build_chunk_21.py first if needed), advances 16 sequential HBO-grade beats
(Beats 305-320) with strictly monotonic ISO timestamps (2028-05-02T12:30:00Z ->
2028-06-13T01:15:00Z, strictly honoring 2028 leap-year day-of-week math, US EDT
UTC-4, Chicago CDT UTC-5, and UK BST UTC+1!), validates every beat via
validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words, >=80%
dialogue discipline, zero em-dashes, zero en-dashes, and zero rolling lexical
tics, folds all inline W/M/N state changes, and executes the Grand Series Finale:
  - Tue May 2 8:30 AM EDT Tony Nominations with 100% honest 5-way Leading ballot
    splitting (7 nominations including Best Play, Best Revival, Best Direction,
    Lighting, Sound, plus ONLY 2 of 5 equal leads - Simone Baptiste & Callum Reid -
    honoring Rafael, Imogen, and Hannah's genuine sting & unshaken solidarity);
  - Fri May 5 32-House Broadway Master Contract Ratification Vote at 26 Federal
    Plaza before Commissioner Raymond Morales: hard-fought 19-13 ratification
    establishing Broadway's permanent Optional Clean-Glass Perpetual Residual Tier
    while Diane Kessler's 13 commercial houses remain on commercial streaming
    tiers (retiring trg_broadway_clean_glass_master_ratification_window and
    trg_broadway_clean_glass_homecoming_pact cleanly to expired);
  - Sat May 6 World Premiere of Daniel's complete 118-page The Open House under
    Co-Directors Nadia Patel & Devon Brooks with Julian sitting strictly as an
    invited peer guest in Row Ten beside Naomi Delgado (visiting from her thriving
    Chicago storefront), Tessa Byrne, Sir Malcolm, Gareth, Harriet, Priya, Ewan,
    Clive, Halvorsen, and Alistair Finch (retiring trg_open_house_tech_and_premiere_crucible,
    trg_shared_floor_co_directing_compact, and trg_coop_founder_succession_crucible);
  - Julian declining Evelyn Cho's lucrative autumn commercial revival offer to
    finish his brand-new 106-page handwritten original play (The Empty Table) on
    Grove Street beside Simone and submit it blind with zero founder privilege;
  - Two deeply earned consensual adult Grove Street sequences (50% non-graphic
    soft-erotic sensual prose / 50% crisp HBO fade-to-black);
  - Sun Jun 11 Tony Awards Evening (honest non-sweep: 3 wins - Best Play Daniel,
    Best Revival The Glass Porch, Best Leading Actress Simone Baptiste - while
    Peter Halvorsen wins Best Direction and Cortlandt's lead wins Leading Actor);
  - Mon Jun 12 final institutional codification (retiring remaining core vows
    into permanent lived Guild & personal life for 0 hanging clocks) and Beat 320
    9:15 PM EDT GRAND SERIES CURTAIN echoing Beats 1, 64, 128, 192, and 256.

Exports:
  - world_state.json (320 cumulative beats, 0 active triggers)
  - beats.jsonl (320 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 320 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (10 curated Beat 1->320 Series Finale cross-season QA items)
  - SERIES_COMPLETE_CHRONICLE.md & chunk_23_handoff.md (SERIES COMPLETE @ BEAT 320)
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

OUT_DIR = REPO_ROOT / "rpg_rollouts/02_broadway_avant_garde_director"
CHUNK21_SCRIPT = OUT_DIR / "build_chunk_21.py"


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


def ensure_chunk_21_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-304 Chunk 21 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 304:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 21 checkpoint (Beats 1-304) first...")
        subprocess.run([sys.executable, str(CHUNK21_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 304, f"Expected Chunk 21 checkpoint at beat_count==304, got {engine.beat_count}"
    return engine


def build_chunk_22_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 305-308: Eight-Thirty The Split Ballot, Fourteen Against Eighteen, Forty-Six Pages and Honest Sting, The Open House Invited Dress."""

    # =========================================================================
    # BEAT 305: Tue May 2, 2028 - 12:30:00Z (8:30 AM EDT / 1:30 PM BST / 7:30 AM CDT)
    # St. Mark Mezzanine Lounge. Tony Nominations Morning!
    # Honest 5-way Lead ballot splitting: 7 Tony Nominations (Best Play Daniel,
    # Best Revival The Glass Porch, Best Direction Julian, Lighting, Sound, plus
    # ONLY 2 of 5 equal leads: Simone Baptiste & Callum Reid). Rafael feels real
    # human sting and snaps sharply at Martha's silver-lining cheer; Imogen and
    # Hannah stand squarely beside him without resentment. Cortlandt earns 6!
    # =========================================================================
    p305 = (
        "Thirty-nine hours and fifteen minutes later on Tuesday morning, May 2, 2028 at eight-thirty AM EDT inside St. Mark's mezzanine lounge, "
        "I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya Subramanian "
        "while Tessa Byrne, Gareth Price, and Naomi Delgado join live on split screen as the Tony Nominations broadcast closes. "
        "Seven nominations land for West Forty-Fourth Street, Best Play for Winter Quarters, Best Revival for The Glass Porch, Direction, Lighting, Sound, "
        "and exactly two Leading Actor and Actress slots, Simone Baptiste and Callum Reid, while five-way ballot splitting knocks Rafael, Imogen, and Hannah clean off the list "
        "and Alistair Finch's Hargrave collects six nominations across Shubert Alley. When Martha jumps up cheering seven nominations and Rafael cuts her off sharp, "
        "admitting honestly that missing Lead stings like hell even though he signed the math wide awake, I do not dress the loss up as noble theatre and meet Rafael's eyes dead level: "
        "\"Let it sting, Rafael; nobody in this room owes Martha a polite smile at eight-thirty-seven in the morning. "
        "You named five-way Leading ballot math out loud in March when nobody else wanted to say it, and you still refused to shove three of your peers into Featured to buy yourself an easier slot. "
        "Simone and Callum carried two names through a five-way split because all five of you held a forty-two-second stage together, and Daniel's ink just won Best Play and Revival nominations off five cities of honest glass. "
        "Take ten quiet minutes before we head over to Evelyn Cho's lobby at one-fifteen; Diane Kessler still holds eighteen houses against us before Friday.\""
    )

    script305 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "8:30 AM EDT / 1:30 PM BST / 7:30 AM CDT. Morning sun crosses walnut and coffee mugs as the Tony Nominations broadcast wraps on the wall monitor. Julian, all five leads, Daniel, Claire, Martha, Greg, and Priya face Tessa, Gareth, and Naomi on split screen.",
        "",
        "MARTHA",
        f"""Seven Tony nominations, everybody! Best Play for Daniel's Winter Quarters, Best Revival for The Glass Porch, Direction for Julian, Lighting, Sound, plus Leading Actress for Simone and Leading Actor for Callum! Seven nominations straight past Diane Kessler's boycott, ahead of Cortlandt's six! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "seven_tony_nominations_earned_under_five_way_lead_split_simone_and_callum_nominated"}, "St. Mark earned 7 Tony nominations including 2 of 5 equal leads under honest 5-way ballot splitting")}""",
        "",
        "Rafael sets his paper coffee cup hard onto the walnut grain, cutting cleanly across Martha's cheer.",
        "",
        "RAFAEL",
        f"""Hold the champagne speech for thirty seconds, Martha! Do not pat me on the shoulder and tell me how noble five-way math is at eight-thirty-seven in the morning! I voted to stand equal with my eyes wide open, I am thrilled for Simone and Callum, AND watching my name miss that screen still stings like hell! {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "sober_eyes_open_solidarity -> raw_unvarnished_split_ballot_sting"}, "Rafael voiced honest personal sting over missing Lead nomination under five-way splitting")}""",
        "",
        "IMOGEN",
        f"""Damn straight it stings, Rafael! Three of us split the exact female vote straight down the middle so Simone squeaked through by skin and teeth, and I would still tear up a Featured petition tomorrow morning! Congrats, Simone and Callum; buy the first round tonight! {sc("M", "person_or_agent", "npc_imogen", 25, {"emotional": "fierce_manchester_pride -> bruised_yet_unyielding_ensemble_grit"}, "Imogen owned the honest three-way female Lead split without resenting Simone")}""",
        "",
        "HANNAH",
        "Six nominations for Alistair and Peter across Shubert Alley, seven here, and not one actor in this room traded a peer for a medal. Pour another pot, Martha.",
        "",
        "CALLUM",
        f"""Honestly, Rafael, my name sitting up there without yours feels half-stolen. We walked in five equals, we walk into Radio City five equals. {sc("M", "person_or_agent", "npc_callum", 25, {"emotional": "sharp_double_duty_burnout_flare -> sober_humbled_lead_nominee_solidarity"}, "Callum shared genuine humbled solidarity with Rafael after edging the two-way male Lead split")}""",
        "",
        "NAOMI (ON SCREEN)",
        "Seven-thirty-eight in Chicago: seven hundred sixty-eight voters saw honest wood, and every single one of those seven nods belongs to all five of you. My flight lands Thursday morning for Opening Night!",
        "",
        "JULIAN",
        f"""Let it sting, Rafael; nobody in this room owes Martha a polite smile at eight-thirty-seven in the morning. You named five-way Leading ballot math out loud in March when nobody else wanted to say it, and you still refused to shove three of your peers into Featured to buy yourself an easier slot. Simone and Callum carried two names through a five-way split because all five of you held a forty-two-second stage together, and Daniel's ink just won Best Play and Revival nominations off five cities of honest glass. Take ten quiet minutes before we head over to Evelyn Cho's lobby at one-fifteen; Diane Kessler still holds eighteen houses against us before Friday. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "incandescent_series_finale_threshold_poise -> grounded_unsentimental_nominations_clarity"}, "Julian validated Rafael's real human sting without false comfort and kept focus on Friday's vote")}""",
        "",
        "SIMONE",
        f"""Thank you for not dressing it up, Julian. And Rafael, Imogen, Hannah: you carry every inch of that stage with me every night. Now let me breathe two minutes before afternoon call. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "deeply_restored_intimate_peace -> complex_nominated_lead_gratitude_and_ache"}, "Simone felt real joy tempered by honest ache for her three un-nominated equal peers")}""",
    ])

    beat305 = {
        "turn_metadata": {
            "beat_id": 305,
            "scene_title": "Eight-Thirty: The Split Ballot",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-05-02T12:30:00Z",
            "in_world_day_label": "Tuesday, May 02, 2028 - 8:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "39 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 304 (Sun Apr 30 21:15:00Z) to Tue May 2, 2028 12:30:00Z (8:30 AM EDT / 1:30 PM BST / 7:30 AM CDT).",
            "why_cut_here": "Cuts right after Rafael names the real cost of five-way Leading vote splitting without fracturing ensemble trust, shifting immediately to the 1:15 PM Broadway League tally at Evelyn Cho's Astor Theatre.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rafael wants honest acknowledgment of his loss from Martha and the room rather than polite PR spin",
                    "what_if_they_fail": "Unspoken resentment festers inside the five-seat ensemble right before Saturday's Open House World Premiere",
                    "why_now": "Live 8:30 AM Tony Nominations broadcast just delivered real 5-way split consequences",
                },
                "value_charge_flip": "award_hope: anxious_anticipation -> earned_triumph_with_real_scars",
                "active_opposition_and_clock": "72 hours to Fri May 5 32-House Broadway Master Contract Ratification Vote; Cortlandt earned 6 nominations across Shubert Alley",
                "someone_behaves_badly": "Rafael cuts sharply across Martha Rosen's celebratory tally, refusing to perform noble grace three minutes after missing his first Tony nomination.",
            },
            "core_problem": "Principles honored in daylight still collect real personal invoices when finite ballots close.",
            "pressure_and_dilemma": "Can the five leads absorb an uneven 2-of-5 nominations split honestly without fracturing ahead of Friday's League vote and Saturday's World Premiere?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone's complex survivor ache will need unarmored Grove Street honesty tomorrow night."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Seven Tony nominations reinforce St. Mark's unsubsidized 97.6% commercial proof."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Faces its hardest human test as 5-way Leading splitting nominates Simone and Callum while leaving Rafael, Imogen, and Hannah off the ballot."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "768 independent voters delivered 7 nominations despite Victor Chen's 29-house blackout."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Four days to Saturday May 6 World Premiere of The Open House."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon hold final rehearsals cleanly inside Split-Deck union hours."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Seven nominations for St. Mark and six for Cortlandt boost Clean-Glass leverage 72 hours before Friday's 32-house ballot."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Final Invited Dress sits Thursday morning ahead of Saturday's premiere."},
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": ["St. Mark earned 7 Tony nominations", "Simone and Callum won Leading slots while he, Imogen, and Hannah missed under 5-way splitting", "Julian refused to sugarcoat the sting"],
                    "falsely_believes": ["His outburst might make Callum or Simone awkward during tonight's show"],
                    "hides": ["Genuine relief that nobody treated him like fragile glass for saying it hurt"],
                    "must_not_know": ["What commercial counter-offer Victor Chen is about to drop on Diane Kessler's 18 landlords at lunch"],
                    "nested_tom": ["Rafael believes Imogen respected him twice as much for refusing polite applause"],
                },
                "npc_simone": {
                    "knows": ["She won a Leading Actress Tony nomination while Imogen and Hannah split votes and missed", "Julian also earned Best Direction beside Cortlandt's Peter Halvorsen"],
                    "falsely_believes": ["She should hide her mixed feelings until after Friday's Broadway League vote"],
                    "hides": ["Sharp quiet survivor ache over taking one of only two actor nominations"],
                    "must_not_know": ["That Julian's handwritten Grove Street play has already crossed forty pages"],
                    "nested_tom": ["Simone believes Rafael's candor just cleared the air for Saturday's premiere"],
                },
            },
            "cause_and_effect": "Beat 304 stood 39 hours before May 2 Tony Nominations -> Because all five leads stood equally in Leading categories with zero Ensemble Shield, real 5-way vote splitting delivers 2 of 5 Lead nominations alongside 5 show/craft nods -> Irreversible consequence: the ensemble endures genuine human sting without breaking ranks, entering Friday's 32-house League vote with 13 combined Clean-Glass nominations across St. Mark and Cortlandt.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Smiles tearfully and says trophies never mattered to him anyway.",
                    "original_chosen_reaction": "Slams his paper cup down and snaps at Martha's premature victory speech, admitting openly that losing hurts even when he voted for the math.",
                    "new_light_reframe": "Makes the equal-cast compact feel genuinely costed rather than saints performing virtue.",
                    "voice_fingerprint_check": "Blunt, proud, fast-punching Newark candor belongs uniquely to Rafael.",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Gives a solemn lecture on theatrical solidarity.",
                    "original_chosen_reaction": "Backs Rafael's sting bluntly while teasing Simone and Callum that the nominees owe the first round.",
                    "new_light_reframe": "Uses Manchester humor to keep honesty from curding into bitterness.",
                    "voice_fingerprint_check": "Warm, tart working-class Manchester directness belongs only to Imogen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet surprise noticing his own Best Direction nomination barely moves his pulse compared to Daniel's Best Play nod and Rafael's honesty.",
                    "whole_life_pressure": "1:15 PM meeting at Evelyn Cho's Astor Theatre lobby with Alistair, Greg, and Priya.",
                    "sensory_perceptions": {
                        "sight": "Seven nominations scrolling past on the mezzanine screen beside Rafael's still hand on his paper cup.",
                        "hearing": "Naomi Delgado cheering clear from Chicago's Music Box speaker.",
                        "touch_and_kinesthetics": "Warm ceramic mug handle against his palm.",
                        "smell": "Fresh dark roast coffee and rain-damp May air.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 280 hearing Rafael warn the whole cast on Sitka spruce about 5-way splitting."],
                    "emotions": {"surface_emotion": "grounded_unsentimental_nominations_clarity", "hidden_underlying_emotion": "fierce_protective_respect_for_rafael_imogen_and_hannah"},
                    "needs": ["Honor Rafael's honesty cleanly and prepare for Evelyn Cho's 1:15 PM landlord tally"],
                    "intentions": "Meet Evelyn Cho, Alistair, Greg, and Priya at Astor Theatre at 1:15 PM to lock the final flips for Friday's vote.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Raw disappointment colliding straight into stubborn pride over never asking for Featured safety.",
                    "whole_life_pressure": "His cousin from Newark already texted three question marks after the Leading Actor list finished.",
                    "sensory_perceptions": {
                        "sight": "Callum's eyes looking genuinely stricken across the walnut table.",
                        "hearing": "Imogen's loud Manchester laugh breaking Martha's stiff quiet.",
                        "touch_and_kinesthetics": "Stiff right knee tucked flat beneath the walnut table.",
                        "smell": "Paper cup coffee and old wood polish.",
                        "taste": "Dry metallic disappointment.",
                    },
                    "triggered_memories": ["Beat 41 choosing equal co-lead solidarity over Arthur Lindholm's $150K solo trap."],
                    "emotions": {"surface_emotion": "raw_unvarnished_split_ballot_sting", "hidden_underlying_emotion": "fierce_pride_knowing_he_would_sign_the_exact_same_page_again"},
                    "needs": ["Refuse fake silver linings and get back onto Ewan's spruce to work"],
                    "intentions": "Text his cousin straight back and crush afternoon Open House rehearsal with zero sulking.",
                    "internal_monologue": "I knew the odds when I signed Claire's binder, and it still hits like a cold brick. Good thing Julian did not hand me a Hallmark card; I would have thrown it out the window.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Cold irritation watching St. Mark and Cortlandt harvest thirteen combined Tony nominations straight past his 29-house digital blackout.",
                    "whole_life_pressure": "Hudson Stream's board chair called at 9 AM demanding he stop Evelyn Cho from hitting 17 Broadway houses Friday.",
                    "sensory_perceptions": {"sight": "A crisp $18M 'Five-Year Hybrid Sunset Pool' counter-term sheet printing on his Midtown desk.", "hearing": "Diane Kessler confirming four wavering Broadway landlords just agreed to a 12:30 PM lunch.", "touch_and_kinesthetics": "Cool glass tablet screen beneath his thumb.", "smell": "Espresso and fresh laser toner.", "taste": "Sparkling lime water."},
                    "triggered_memories": ["Beat 303 watching Copenhagen's Nordic Art-House match his $2.4M revocation dollar for dollar."],
                    "emotions": {"surface_emotion": "surgical_corporate_counterstrike", "hidden_underlying_emotion": "sharp_urgency_protecting_hudson_stream_commercial_monopoly"},
                    "needs": ["Freeze Diane's 18 remaining houses at 18 so Evelyn and Alistair stall permanently at 14"],
                    "intentions": "Deliver an $18M / 60-month capped sunset commercial advance offer to Diane's wavering landlords before 1:15 PM.",
                    "internal_monologue": "Thirteen combined nominations prove Clean-Glass is not a fluke. Fine: if a 36-month sunset will not hold eighteen landlords, an eighteen-million-dollar five-year hybrid advance pool will freeze the floor dead at fourteen.",
                    "offscreen_activity": "Briefs Diane Kessler and four wavering commercial landlords over a closed Midtown lunch, unveiling Hudson Stream's $18M 60-month hybrid sunset counter-offer.",
                },
            ],
        },
        "screenplay_beat": {"script": script305},
        "player_handoff": {
            "active_dilemma": "Honest five-way ballot splitting gave St. Mark seven nominations with real human sting; at 1:15 PM Evelyn Cho and Alistair Finch report how many landlords actually flipped before Victor Chen drops his counter-offer.",
            "prompt": "Step forward four hours and forty-five minutes to 1:15 PM EDT inside Evelyn Cho's Astor Theatre lobby on West 45th Street.",
        },
    }

    # =========================================================================
    # BEAT 306: Tue May 2, 2028 - 17:15:00Z (1:15 PM EDT / 6:15 PM BST)
    # Astor Theatre Lobby, West 45th Street.
    # Evelyn Cho & Alistair Finch flipped 4 more houses (10 -> 14 vs 18, needing
    # 3 more for 17-15!). Then Victor Chen's lunch bomb drops: an $18M 60-month
    # Hybrid Sunset advance pool freezing the last 5 wavering landlords cold!
    # Julian & Priya pivot cleanly: stop trying to ban commercial streaming by
    # force - put an Optional Clean-Glass Perpetual Tier on Friday's ballot!
    # =========================================================================
    p306 = (
        "Four hours and forty-five minutes later on Tuesday afternoon, May 2, at one-fifteen PM EDT inside the Art Deco brass lobby of Evelyn Cho's "
        "Astor Theatre on West Forty-Fifth Street, I meet Evelyn Cho, Alistair Finch, Martha Rosen, Greg Okafor, Priya Subramanian, and Clive Henshaw "
        "beside an easel already stamped with Cortlandt's six and St. Mark's seven Tony nominations. Evelyn reports cleanly that four more commercial houses "
        "signed onto Copenhagen's Clean-Glass Cinema Bridge off this morning's nominations, climbing from ten houses to fourteen against Diane Kessler's eighteen, "
        "only three flips shy of a seventeen-to-fifteen Broadway majority on Friday, right before her phone flashes from three-house owner Samuel Roth: "
        "Victor Chen just dropped an eighteen-million-dollar, sixty-month Hybrid Sunset advance pool across Diane's lunch table, freezing the final four wavering landlords dead cold "
        "because they fear Equity US will outlaw Hudson Stream across their commercial musicals if perpetual Clean-Glass wins Friday. "
        "Looking straight at Greg Okafor and Priya without blinking at Victor's eighteen million, I name the exact trap and pivot straight through its center: "
        "\"Fourteen houses to eighteen puts us three votes from Broadway law, Evelyn, and thank you for telling us the exact fear Samuel Roth just texted instead of guessing. "
        "Listen to what Victor Chen just sold those eighteen landlords over lunch: he told them voting yes Friday forces Equity US to ban commercial streaming across their big tourist musicals overnight. "
        "So strip his fear straight off the table before Friday ten-thirty, Greg and Priya: stop fighting to make perpetual Clean-Glass compulsory across thirty-two theatres. "
        "Put a clean Dual-Tier Master Contract on Commissioner Morales's floor: commercial houses keep their existing streaming tier if they want it, while Clean-Glass becomes a permanent, federally protected Broadway option with zero League boycott or voter lockout for any cast and landlord who choose it. "
        "Send Samuel Roth that two-paragraph draft before five o'clock and watch Diane Kessler's eighteen-million-dollar scare evaporate.\""
    )

    script306 = "\n".join([
        "INT. ASTOR THEATRE, WEST 45TH STREET - MARBLE LOBBY - AFTERNOON",
        "",
        "1:15 PM EDT / 6:15 PM BST. Brass sconces gleam over velvet ropes. Evelyn Cho holds four newly executed Clean-Glass bridge riders beside Alistair Finch, Clive Henshaw, Martha Rosen, Greg Okafor, Priya Subramanian, and Julian.",
        "",
        "EVELYN CHO",
        f"""Four more independent houses signed our Nordic and Mayfair bridge off your thirteen combined nominations this morning! That moves us from ten to FOURTEEN Broadway houses against Diane Kessler's eighteen, three flips from a seventeen-to-fifteen majority Friday! {sc("W", "group_or_faction", "grp_production_equity", 50, {"external_stance": "fourteen_clean_glass_houses_vs_eighteen_diane_kessler_holdouts_needing_three_flips"}, "Four additional independent Broadway houses flipped onto the Clean-Glass bridge after Tony Nominations")}""",
        "",
        "ALISTAIR",
        "Fourteen houses, six Tony nominations across the street including Best Direction for Peter, and Diane Kessler's morning ruined before lunch. Quite the Tuesday!",
        "",
        "Evelyn's phone buzzes sharply in her palm. Her brisk smile flattens immediately as she reads a text from three-house owner Samuel Roth.",
        "",
        "EVELYN CHO",
        f"""Hold the toast, Alistair! Samuel Roth, who owns three crucial swing theatres, just texted straight from Diane Kessler's closed Midtown lunch! Victor Chen just slammed an EIGHTEEN-MILLION-DOLLAR, sixty-month Hybrid Sunset commercial advance pool onto the table! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "victor_chen_18m_60_month_hybrid_sunset_counteroffer_froze_wavering_landlords_at_14_vs_18"}, "Victor Chen unveiled an $18M 60-month Hybrid Sunset advance pool freezing swing landlords before Friday's vote")}""",
        "",
        "MARTHA",
        "Eighteen million dollars?! Clive, Copenhagen cannot match eighteen million in forty-eight hours! Read what Roth actually wrote, Evelyn!",
        "",
        "EVELYN CHO",
        "Roth says he hates Victor's monopoly, YET Diane convinced four swing owners that voting yes Friday lets Equity US outlaw commercial streaming across their big tourist musicals! Right now we are frozen dead at fourteen to eighteen!",
        "",
        "PRIYA",
        f"""Clever, ruthless lawyering by Diane! She turned an actors' choice clause into an imaginary ban on commercial musical advances! {sc("M", "person_or_agent", "npc_priya", 25, {"knowledge_gained": "Realized Diane Kessler is frightening swing landlords by claiming Clean-Glass forces compulsory bans on commercial musicals"}, "Priya diagnosed Diane's exact fear lever keeping the 32-house map stalled at 14 vs 18")}""",
        "",
        "JULIAN",
        f"""Fourteen houses to eighteen puts us three votes from Broadway law, Evelyn, and thank you for telling us the exact fear Samuel Roth just texted instead of guessing. Listen to what Victor Chen just sold those eighteen landlords over lunch: he told them voting yes Friday forces Equity US to ban commercial streaming across their big tourist musicals overnight. So strip his fear straight off the table before Friday ten-thirty, Greg and Priya: stop fighting to make perpetual Clean-Glass compulsory across thirty-two theatres. Put a clean Dual-Tier Master Contract on Commissioner Morales's floor: commercial houses keep their existing streaming tier if they want it, while Clean-Glass becomes a permanent, federally protected Broadway option with zero League boycott or voter lockout for any cast and landlord who choose it. Send Samuel Roth that two-paragraph draft before five o'clock and watch Diane Kessler's eighteen-million-dollar scare evaporate. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "grounded_unsentimental_nominations_clarity -> surgical_dual_tier_ratification_clarity"}, "Julian pivoted away from compulsory coercion toward a permanent Optional Clean-Glass Master Contract Tier")}""",
        "",
        "GREG",
        f"""An Optional Clean-Glass Perpetual Residual Tier codified permanently inside the five-year Broadway Master Contract, banning League boycotts without forcing mega-musicals off commercial streams?! Zero union concession, zero flat buyouts, AND Samuel Roth keeps his musical slate untouched! Priya, let us draft two airtight paragraphs right now! {sc("M", "person_or_agent", "npc_greg", 25, {"knowledge_gained": "Embraced drafting an Optional Clean-Glass Perpetual Residual Tier inside the 5-year Broadway Master Contract"}, "Greg Okafor saw how a voluntary federally protected tier neutralizes Victor Chen's $18M fear campaign")}""",
    ])

    beat306 = {
        "turn_metadata": {
            "beat_id": 306,
            "scene_title": "Fourteen Against Eighteen",
            "location_id": "loc_astor_theatre_lobby",
            "in_world_timestamp": "2028-05-02T17:15:00Z",
            "in_world_day_label": "Tuesday, May 02, 2028 - 1:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h45m on Tue May 2, 2028 to 17:15:00Z (1:15 PM EDT / 6:15 PM BST).",
            "why_cut_here": "Cuts right as Greg and Priya leave to draft the Dual-Tier Optional Clean-Glass Master Contract amendment ahead of Friday's 32-house floor fight.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Cho and Julian want 3 decisive swing Broadway houses from Samuel Roth's undecided bloc before Friday 10:30 AM",
                    "what_if_they_fail": "Diane Kessler holds 18-14 and locks Hudson Stream's 60-month sunset into Broadway's five-year master agreement",
                    "why_now": "Victor Chen just dropped an $18M counter-offer over lunch freezing the swing landlords at 14-18",
                },
                "value_charge_flip": "league_momentum: + (14 houses) -> stalled_at_14_vs_18 -> reframed_optional_tier",
                "active_opposition_and_clock": "Victor Chen's $18M 60-month Hybrid Sunset pool and Diane Kessler's 18-house wall 69 hours before Fri May 5 Assembly",
                "someone_behaves_badly": "Martha snaps in real panic at Clive Henshaw over matching $18M before reading what Samuel Roth actually feared.",
            },
            "core_problem": "Trying to defeat commercial coercion by imposing a uniform mandate hands Diane Kessler the exact scare story she needs to hold 18 landlords.",
            "pressure_and_dilemma": "Accepting a permanent Optional Clean-Glass Tier means Diane's commercial holdouts stay alive on Hudson Stream, yet forcing all-or-nothing loses Friday 14-18.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work hours remain strictly separated from Grove Street."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Unsubsidized Broadway proof continues anchoring independent owner confidence."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads prepare cleanly for tonight's evening Homecoming show."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Preserves zero buyouts and zero sunset while refusing to force compulsory rules onto unwilling houses."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia and Devon run afternoon Open House brush-up completely free of Julian."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Active downstairs at St. Mark with zero contact with Astor lobby."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Advances to 14 vs 18 before Victor's $18M lunch bomb triggers the Optional Clean-Glass Master Contract Tier strategy."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Thursday 11:30 AM Final Invited Dress stays cleanly on schedule."},
            ],
            "who_knows_what": {
                "npc_evelyn_cho": {
                    "knows": ["Four new houses signed raising Clean-Glass to 14 vs 18", "Victor Chen offered Diane's landlords an $18M 60-month hybrid sunset pool", "Greg and Priya are drafting a permanent Optional Clean-Glass Tier"],
                    "falsely_believes": ["Sending Samuel Roth the two-paragraph draft guarantees all three of his houses flip tonight"],
                    "hides": ["Sharp respect seeing Julian refuse ideological overkill to save the actual majority"],
                    "must_not_know": ["That Samuel Roth will still demand live guarantees on Commissioner Morales's floor Friday morning before committing"],
                    "nested_tom": ["Evelyn believes Alistair actually prefers an Optional Tier because scarcity raises Hargrave's European cinema premium"],
                },
                "npc_alistair": {
                    "knows": ["Hargrave earned 6 Tony nominations including Best Direction", "Clean-Glass climbed to 14 houses before Victor's $18M counter"],
                    "falsely_believes": ["Diane Kessler has spent her final bullet with Victor's $18M lunch pool"],
                    "hides": ["Quiet delight realizing an Optional Tier lets Mayfair dominate Clean-Glass while big musical houses stay clogged on Hudson Stream"],
                    "must_not_know": ["That his Hargrave lead will actually beat Callum Reid on Tony night"],
                    "nested_tom": ["Alistair believes Julian finally thinks like a seasoned institutional realist rather than a crusader"],
                },
            },
            "cause_and_effect": "Beat 305 delivered 13 combined Clean-Glass nominations -> Because those nominations flipped 4 more houses to 14-18, Victor Chen retaliates with an $18M 60-month Hybrid Sunset pool freezing swing owners -> Irreversible consequence: Julian, Greg, and Priya pivot to a permanent Optional Clean-Glass Master Contract Tier that strips Diane's fear weapon before Friday's vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_cho",
                    "obvious_cliche_reaction": "Despairs that $18M buys every landlord in New York.",
                    "original_chosen_reaction": "Reads Samuel Roth's exact commercial anxiety cleanly off her screen so Greg can solve the actual contract bottleneck.",
                    "new_light_reframe": "Grounds Broadway labor warfare in realistic theatre-owner economics instead of cartoon villains.",
                    "voice_fingerprint_check": "Crisp Midtown commercial clarity belongs uniquely to Evelyn Cho.",
                },
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Refuses any tier that lets holdout houses stay on Hudson Stream.",
                    "original_chosen_reaction": "Immediately recognizes that making Clean-Glass a permanent, boycott-proof Master Contract option wins the war without burning union leverage.",
                    "new_light_reframe": "Shows veteran union bargaining pragmatism winning lasting law.",
                    "voice_fingerprint_check": "Measured, statutory Equity US precision belongs only to Greg Okafor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old strategist enjoyment solving an institutional deadlock through choice rather than force.",
                    "whole_life_pressure": "Needs to be home at Grove Street tomorrow night completely off the clock before Thursday's Invited Dress.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho's four signed bridge sheets catching warm Art Deco brass sconce glow.",
                        "hearing": "West 45th Street delivery trucks rumbling past heavy lobby doors.",
                        "touch_and_kinesthetics": "Cool marble balustrade beneath his fingertips.",
                        "smell": "Polished brass and faint theatre carpet dust.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 296 hearing Commissioner Morales refuse to force perpetual residuals onto Diane's 22 houses by federal fiat."],
                    "emotions": {"surface_emotion": "surgical_dual_tier_ratification_clarity", "hidden_underlying_emotion": "quiet_amusement_seeing_choice_beat_coercion_again"},
                    "needs": ["Get Greg's two-paragraph Optional Clean-Glass Tier to Samuel Roth before 5 PM"],
                    "intentions": "Let Greg, Priya, and Evelyn work the swing landlords while keeping completely off Nadia and Devon's Open House rehearsal floor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Razor commercial satisfaction watching her Astor Theatre lobby become Broadway's decisive brokerage floor.",
                    "whole_life_pressure": "Mansfield Theatre's autumn lighting lease needs her signature before 6 PM.",
                    "sensory_perceptions": {
                        "sight": "Samuel Roth's terse text glowing beside her four freshly signed riders.",
                        "hearing": "Priya and Greg already dictating contract definitions beside the box office.",
                        "touch_and_kinesthetics": "Warm phone casing in her palm.",
                        "smell": "Fresh paint near the Astor marquee vestibule.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Beat 294 watching Julian refuse Martha's order to cross the stairwell during Nadia and Devon's rehearsal."],
                    "emotions": {"surface_emotion": "brisk_broker_focus", "hidden_underlying_emotion": "genuine_thrill_outmaneuvering_hudson_stream_on_pure_math"},
                    "needs": ["Get Samuel Roth into Friday's room open to flipping three seats"],
                    "intentions": "Forward Greg's Optional Clean-Glass Tier directly to Samuel Roth and two Midtown straight-play owners before 5 PM.",
                    "internal_monologue": "Diane thought eighteen million would lock the door at fourteen. Give Roth a voluntary Clean-Glass option that leaves his musical advances untouched, and Friday morning flips wide open.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Chilled confidence believing Victor's $18M lunch pool just sealed an 18-14 Friday victory.",
                    "whole_life_pressure": "Three major commercial musical producers demanded written assurances she will not yield perpetual residuals on musicals.",
                    "sensory_perceptions": {"sight": "Eighteen checkmarks aligned neatly down her Midtown legal pad.", "hearing": "Victor Chen confirming Hudson Stream's term sheet hits all 18 inboxes at 2 PM.", "touch_and_kinesthetics": "Smooth fountain pen barrel between her fingers.", "smell": "Steakhouse espresso and linen.", "taste": "Dry sparkling water."},
                    "triggered_memories": ["Beat 295 watching Evelyn Cho peel seven houses off her petition in Hearing Room 14B."],
                    "emotions": {"surface_emotion": "austere_litigator_control", "hidden_underlying_emotion": "watchful_unease_over_samuel_roth_staying_silent_during_dessert"},
                    "needs": ["Hold at least 17 of her 18 commercial houses through Friday's 10:30 AM roll call"],
                    "intentions": "Lock down her remaining swing landlords before Evelyn Cho answers lunch.",
                    "internal_monologue": "Fourteen is their ceiling once eighteen million hits the table. Hold Roth and two Midtown houses through Friday morning, and Broadway stays under commercial discipline for five more years.",
                    "offscreen_activity": "Calls two undecided straight-play theatre owners from her Midtown office to reinforce Victor Chen's $18M hybrid pool.",
                },
            ],
        },
        "screenplay_beat": {"script": script306},
        "player_handoff": {
            "active_dilemma": "Greg and Priya are sending Samuel Roth the Optional Clean-Glass Tier draft ahead of Friday's 32-house vote, while Simone carries quiet post-nominations ache back to Grove Street tomorrow night.",
            "prompt": "Step forward to Wednesday night, May 3, at 10:10 PM EDT inside Simone's Grove Street walk-up under trg_offstage_parity_vow.",
        },
    }

    # =========================================================================
    # BEAT 307: Thu May 4, 2028 - 02:10:00Z (Wed May 3 10:10 PM EDT / Thu May 4 3:10 AM BST)
    # Simone's Grove Street Walk-Up. Intimate Sequence #1 (50% soft-erotic / 50% FADE TO BLACK).
    # Phones dark beside Beat 64's brass key; Julian's yellow pads at 46 pages.
    # Simone names her honest survivor-ache over being 1 of 2 nominated leads;
    # Julian admits his Best Direction nod felt quieter than watching Nadia & Devon
    # run Cue 84. Unarmored adult intimacy -> crisp HBO FADE TO BLACK.
    # =========================================================================
    p307 = (
        "Thirty-two hours and fifty-five minutes later on Wednesday night, May 3, at ten-ten PM EDT inside Simone's fourth-floor Grove Street walk-up "
        "after a roaring ninety-eight-percent post-nominations curtain on West Forty-Fourth Street, I switch both our phones completely dark beside "
        "Beat Sixty-Four's lone brass key in the stoneware dish under one warm amber lamp where my plain yellow legal pads now stand forty-six penciled pages thick. "
        "Watching Simone lean against the open May casement in a soft charcoal silk slip dress, admitting softly under our Offstage Parity Rule how heavy it felt "
        "taking bows tonight holding one of only two Leading nominations while Rafael, Imogen, and Hannah stood beside her without an envelope, I cross the quiet oak boards "
        "without offering a single speech or fix and answer her completely unarmored: "
        "\"Both phones dark beside Beat Sixty-Four's key, zero Samuel Roth or Diane Kessler past that latch tonight. "
        "Hear the plainest truth I can give you, Simone: you do not owe anybody an apology for earning that nomination, and you do not have to pretend the split did not ache inside your ribs tonight either. "
        "When my own name flashed for Direction yesterday morning, I realized I felt half the heat I felt Friday watching Nadia Patel and Devon Brooks solve Cue Eighty-Four without me, "
        "and writing twelve more messy pages at dawn on that yellow pad felt truer than any nomination I ever chased. "
        "Leave Radio City outside in the May breeze and come close to me.\""
    )

    script307 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:10 PM EDT / 3:10 AM BST (Thu May 4). Warm May air lifts sheer curtains above quiet West Village brick. One amber reading lamp glows beside Beat 64's lone brass key, two dark phones, and a forty-six-page stack of yellow legal pads. Simone turns from the sill in soft charcoal silk.",
        "",
        "SIMONE",
        f"""Take my honest Offstage Parity truth before we say goodnight, Julian: taking bows at ninety-eight percent tonight felt glorious for five seconds, and then I looked down the line at Rafael, Imogen, and Hannah and felt this ugly guilty pinch wishing I could split my own name into five pieces. I hate wanting to apologize for work I earned, and I still ache for them. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "complex_nominated_lead_gratitude_and_ache -> unarmored_grove_street_release"}, "Simone voiced her raw post-nominations survivor ache cleanly under Offstage Parity")}""",
        "",
        "JULIAN",
        f"""Both phones dark beside Beat Sixty-Four's key, zero Samuel Roth or Diane Kessler past that latch tonight. Hear the plainest truth I can give you, Simone: you do not owe anybody an apology for earning that nomination, and you do not have to pretend the split did not ache inside your ribs tonight either. When my own name flashed for Direction yesterday morning, I realized I felt half the heat I felt Friday watching Nadia Patel and Devon Brooks solve Cue Eighty-Four without me, and writing twelve more messy pages at dawn on that yellow pad felt truer than any nomination I ever chased. Leave Radio City outside in the May breeze and come close to me. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "surgical_dual_tier_ratification_clarity -> deeply_unarmored_may_grove_street_peace"}, "Julian admitted his Direction nomination mattered less than his forty-six fresh pages and the ensemble's independence")}""",
        "",
        "Simone smiles slow and unguarded, crossing warm oak floorboards straight into his chest as both palms rest gently along his jawline.",
        "",
        "SIMONE",
        f"""Forty-six handwritten pages by my lamp, and the director who once needed a room to tremble finally likes the quiet better than the podium. Thank God you did not try to talk me out of aching tonight, Julian. Come here and kiss me slow. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 25, {"activation_status": "firing", "intensity_level": "forty_six_pages_unarmored_post_nominations_intimacy"}, "Offstage Parity held complete emotional and physical candor after Tony Nominations", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "Her lips part warm beneath his unhurried, deep kiss as Julian's hands glide gently down smooth charcoal silk along her waist and lower back, drawing her flush against him in the low amber light.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your mouth warm along my neck and your hands steady on me while May air moves through the window.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jaw to the pulse beneath her ear and across her smooth collarbone. Her fingertips slip open the top buttons of his dark linen shirt, gliding warm across his chest as quiet breath mingles close beside the lamp.",
        "",
        "SIMONE",
        "Right there, Julian. Zero envelopes, zero stopwatches, just your warmth holding me straight through to morning. Come inside with me now.",
        "",
        "Warm palms ease the slender charcoal strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the reading lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat307 = {
        "turn_metadata": {
            "beat_id": 307,
            "scene_title": "Forty-Six Pages and Honest Sting",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-05-04T02:10:00Z",
            "in_world_day_label": "Wednesday, May 03, 2028 - 10:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "32 hours 55 minutes",
            "calendar_check": "Advances monotonically from Beat 306 (Tue May 2 17:15:00Z) to Thu May 4 02:10:00Z (Wed May 3, 2028 10:10 PM EDT / Thu May 4 3:10 AM BST).",
            "why_cut_here": "Cuts cleanly on crisp HBO FADE TO BLACK after earned, non-graphic consensual adult intimacy under Offstage Parity ahead of Thursday's Final Invited Dress.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants unvarnished human listening from Julian rather than director encouragement over her complex post-nominations guilt",
                    "what_if_they_fail": "Unspoken emotional armor creeps back in right before Broadway's culminating weekend",
                    "why_now": "First quiet night off after May 2 Tony Nominations and 13 hours before Final Invited Dress of The Open House",
                },
                "value_charge_flip": "emotional_weight: knotted_survivor_ache -> deeply_restored_parity",
                "active_opposition_and_clock": "36 hours to Fri May 5 32-House Broadway Master Contract Ratification Vote and 70 hours to Sat May 6 World Premiere",
                "someone_behaves_badly": None,
            },
            "core_problem": "Honoring an equal ensemble when only two names survive a split ballot creates quiet private guilt that public bravado cannot touch.",
            "pressure_and_dilemma": "Can Julian and Simone protect unarmored human tenderness on Grove Street while standing at the crest of five seasons of public stakes?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly in complete candor beside Beat 64's brass key and Julian's 46 fresh handwritten pages."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "St. Mark hit 98.0% post-nominations pace tonight."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Ensemble solidarity holds steady despite the 2-of-5 nominations split."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Optional Clean-Glass Master Contract Tier now sits in Samuel Roth's inbox."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian feels genuine peace watching his own 46 pages grow instead of coveting Nadia and Devon's chair."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Co-directors prepare for Thursday 11:30 AM Invited Dress."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Paused strictly outside Grove Street's latch overnight."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Final Invited Dress runs tomorrow morning at 11:30 AM EDT."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian's handwritten manuscript reached 46 pages", "His Best Direction nomination moved him less than watching Nadia and Devon solve Cue 84", "He refuses to talk her out of feeling honest ache for Rafael, Imogen, and Hannah"],
                    "falsely_believes": ["Julian will keep those yellow pages private until autumn"],
                    "hides": ["Deep, radiant relief feeling completely met without armor"],
                    "must_not_know": ["What Samuel Roth will ask live on Commissioner Morales's floor Friday morning"],
                    "nested_tom": ["Simone believes Julian has finally outgrown needing applause to feel real"],
                },
            },
            "cause_and_effect": "Beat 305 left Simone carrying unspoken survivor ache from the 2-of-5 nominations split -> Because both honor Offstage Parity cleanly on Grove Street beside Beat 64's key and Julian's 46 fresh pages, that ache releases into deep restorative closeness -> Irreversible consequence: both enter Thursday's Invited Dress and Friday's 32-house Assembly grounded and completely unarmored.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Declares triumphantly that awards mean nothing and she only cares about art.",
                    "original_chosen_reaction": "Confesses the messy double truth of loving her earned nomination while hating the guilty pinch looking down the curtain-call line.",
                    "new_light_reframe": "Makes her adult emotional interiority unmistakably human and unperformed.",
                    "voice_fingerprint_check": "Sharp, candid, unsentimental warmth belongs uniquely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled gratitude noticing forty-six penciled pages resting quiet beside Beat 64's brass key.",
                    "whole_life_pressure": "Naomi Delgado's Chicago flight lands at LaGuardia tomorrow morning before 11:30 AM Invited Dress.",
                    "sensory_perceptions": {
                        "sight": "Charcoal silk catching low amber lamp glow beside the tall West Village casement.",
                        "hearing": "Soft May wind brushing the fire escape and quiet street hum below.",
                        "touch_and_kinesthetics": "Warm palms resting along his jaw and smooth silk beneath his fingers.",
                        "smell": "Warm skin, sandalwood soap, and spring rain air.",
                        "taste": "Warm breath and quiet wine from dinner.",
                    },
                    "triggered_memories": ["Beat 299 reading four unedited lines aloud from page twenty-eight by this exact lamp."],
                    "emotions": {"surface_emotion": "deeply_unarmored_may_grove_street_peace", "hidden_underlying_emotion": "quiet_certainty_that_this_room_is_home"},
                    "needs": ["Hold Simone without trying to fix her ache and let the night stay completely off-script"],
                    "intentions": "Switch the amber reading lamp dark and stay wholly present with Simone until morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Physical double-duty fatigue softening completely once she stops carrying brave lead-actress composure.",
                    "whole_life_pressure": "Her mother already booked a train down from Boston for June's Tony weekend.",
                    "sensory_perceptions": {
                        "sight": "Forty-six yellow pages stacked neatly beside the stoneware key dish.",
                        "hearing": "Julian's low, unhurried voice refusing to polish away her feelings.",
                        "touch_and_kinesthetics": "Heat of his mouth along her neck and steady palms over her lower back.",
                        "smell": "Clean linen and warm spring air through the open sash.",
                        "taste": "Soft warmth on his lips.",
                    },
                    "triggered_memories": ["Beat 22 telling Julian men who only live to pull strings never drop their coat at the door."],
                    "emotions": {"surface_emotion": "unarmored_grove_street_release", "hidden_underlying_emotion": "luminous_devotion_watching_him_write_from_zero"},
                    "needs": ["Release the weight of Tuesday's split ballot inside honest closeness"],
                    "intentions": "Draw Julian inside the bedroom with zero hurry and zero 44th Street noise until dawn.",
                    "internal_monologue": "He did not tell me to feel proud and he did not make my guilt about himself. Forty-six pages on yellow paper, zero strings in the house, and nowhere else I want to be.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Buzzing Chicago joy packing a light weekend bag for Manhattan while leaving her Lakeview storefront running under her own resident stage manager.",
                    "whole_life_pressure": "Needs to approve summer lighting rentals before her 7:15 AM O'Hare flight.",
                    "sensory_perceptions": {"sight": "Her framed Beat 190 Edinburgh profit-share voucher above her desk.", "hearing": "Late-evening CTA train rumbling down Southport Avenue.", "touch_and_kinesthetics": "Crisp boarding pass tucked inside her jacket pocket.", "smell": "Fresh Chicago coffee.", "taste": "Peppermint tea."},
                    "triggered_memories": ["Beat 265 leaving Julian his Chicago mirror before flying home in March."],
                    "emotions": {"surface_emotion": "bright_midwest_anticipation", "hidden_underlying_emotion": "fierce_affection_flying_east_strictly_as_a_peer_guest"},
                    "needs": ["Catch her early O'Hare flight so she makes Thursday 11:30 AM Invited Dress at St. Mark"],
                    "intentions": "Set her alarm for 5:15 AM CDT to fly cleanly to New York for Opening Night weekend.",
                    "internal_monologue": "My storefront is sold out through June, my understudies are solid, and I get to sit in Row Ten tomorrow watching two brand-new directors light up Beat One's spike tape.",
                    "offscreen_activity": "Finishes locking her Chicago storefront weekend schedule and packs for her Thursday morning flight to New York.",
                },
            ],
        },
        "screenplay_beat": {"script": script307},
        "player_handoff": {
            "active_dilemma": "Restored by an unarmored Grove Street night, you step into Thursday morning's Final Invited Dress of The Open House in Row Ten as Naomi Delgado arrives from Chicago.",
            "prompt": "Fade in thirteen hours and twenty minutes later on Thursday, May 4, at 11:30 AM EDT inside St. Mark Repertory's Row Ten.",
        },
    }

    # =========================================================================
    # BEAT 308: Thu May 4, 2028 - 15:30:00Z (11:30 AM EDT / 4:30 PM BST)
    # St. Mark Repertory, Mainstage (Row Ten!).
    # Final Invited Dress of Daniel's 118-page The Open House under Nadia Patel
    # & Devon Brooks! Naomi Delgado arrives fresh from her thriving Chicago
    # storefront sitting beside Julian in Row Ten. The half-clicked door swings
    # open two inches in Cue 84's cold amber draft -> 7 seconds of dead silence!
    # Zero director notes from Julian. Evelyn texts: Samuel Roth is coming
    # tomorrow with one blunt question on Morales's floor!
    # =========================================================================
    p308 = (
        "Thirteen hours and twenty minutes later past the fade-to-black on Thursday morning, May 4, at eleven-thirty AM EDT inside St. Mark's darkened auditorium, "
        "I sit completely quiet in Row Ten beside Daniel, Martha Rosen, and freshly arrived Naomi Delgado, straight off her O'Hare flight from Chicago with her storefront jacket draped over her knee, "
        "watching Nadia Patel and Devon Brooks run Final Invited Dress of Daniel's hundred-eighteen-page The Open House. "
        "Down on Ewan MacAllister's Sitka spruce deck and twenty-one-minute brass-spline wall, Callum glides his felt-padded chair flush beside Beat One's worn white spike tape, "
        "Rafael clears the eighty-six-second ramp dead level, and when that emergent half-clicked kitchen door swings open two inches on Cue Eighty-Four's cold amber draft, "
        "all five leads hold seven sharp, electric seconds of wholly original rhythm that belongs unmistakably to Nadia and Devon before blackout breaks into warm invited applause. "
        "Keeping my own hands resting calmly in my lap in Row Ten without offering a single directorial note as Nadia and Devon step up the aisle to greet Naomi and Claire locks Saturday night's opening cue book, "
        "I check Evelyn Cho's buzzing text confirming Samuel Roth will ask one blunt commercial question live on Commissioner Morales's floor tomorrow at ten-thirty and salute the room cleanly: "
        "\"Not a single note from Row Ten, Nadia and Devon; that half-clicked door swinging open across Cue Eighty-Four's amber wall stopped Naomi, Daniel, and me dead cold, "
        "and not one rhythm on that wood copied my habits. Claire, stamp Final Dress locked cleanly inside Split-Deck union rest hours for Saturday eight o'clock World Premiere. "
        "Welcome back to Forty-Fourth Street for seventy-two hours, Director Delgado; Chicago looks radiant on you. "
        "Martha, Greg, and Priya: Evelyn just texted that Samuel Roth read our Optional Clean-Glass Tier and is bringing two undecided straight-play owners straight onto Federal Plaza's floor at ten-thirty tomorrow morning. "
        "Thirty-two chairs, one roll call, and zero tricks left.\""
    )

    script308 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & ROW TEN - LATE MORNING",
        "",
        "FADE IN.",
        "",
        "11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT. Amber light slices past the half-clicked kitchen door as Ewan's brass-spline panel opens onto raw brick. In Row Ten sit Julian, Daniel, Martha, and NAOMI DELGADO fresh from Chicago. Seven breathless seconds hold before blackout erupts in invited applause.",
        "",
        "NAOMI",
        f"""God almighty, Nadia and Devon! That half-clicked door swinging two inches in a draft right past Callum's felt chair hit me straight in the sternum! Lakeview is going to hear about this dress rehearsal by supper! {sc("M", "person_or_agent", "npc_naomi", 25, {"location": "loc_st_mark_stage", "emotional": "fierce_midwest_voter_triumph -> electric_peer_delight_visiting_for_premiere"}, "Naomi Delgado flew in from Chicago strictly as a visiting peer guest and witnessed Final Invited Dress")}""",
        "",
        "Nadia Patel and Devon Brooks climb briskly up the center aisle from Claire's desk, grinning wide without losing an ounce of tech sharpness.",
        "",
        "NADIA PATEL",
        f"""Welcome east, Naomi! And check Claire's stopwatch: Ewan's brass-spline deck flipped back to Homecoming marks in twenty-one minutes thirty-five seconds flat, zero actor rest breaches! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "fierce_determination -> luminous_premiere_ready_command"}, "Nadia Patel locked Final Invited Dress spotless inside Split-Deck Equity limits")}""",
        "",
        "DEVON",
        "Wait till you hear the full five hundred seats react to Cue Eighty-Four Saturday night, Naomi! And Daniel, thank you for keeping your red pen zipped inside your jacket the whole second act!",
        "",
        "DANIEL",
        "Why touch a comma when two co-directors just turned my quietest page into lightning? Zero edits, Claire; lock the prompt-book for Saturday eight sharp.",
        "",
        "CLAIRE",
        f"""Final Invited Dress of The Open House stamped LOCKED at eleven-forty-four AM! Zero directorial floor intervention from Row Ten, full Split-Deck union cushion intact! {sc("N", "rule_or_effect", "trg_open_house_tech_and_premiere_crucible", 50, {"activation_status": "firing", "intensity_level": "final_invited_dress_locked_spotless_ahead_of_sat_may_6_world_premiere"}, "Final Invited Dress cleared spotless 56 hours before Saturday World Premiere", trigger_id="trg_open_house_tech_and_premiere_crucible")}""",
        "",
        "Julian's phone chimes once with Evelyn Cho's update. He reads it cleanly in Row Ten before answering the room.",
        "",
        "JULIAN",
        f"""Not a single note from Row Ten, Nadia and Devon; that half-clicked door swinging open across Cue Eighty-Four's amber wall stopped Naomi, Daniel, and me dead cold, and not one rhythm on that wood copied my habits. Claire, stamp Final Dress locked cleanly inside Split-Deck union rest hours for Saturday eight o'clock World Premiere. Welcome back to Forty-Fourth Street for seventy-two hours, Director Delgado; Chicago looks radiant on you. Martha, Greg, and Priya: Evelyn just texted that Samuel Roth read our Optional Clean-Glass Tier and is bringing two undecided straight-play owners straight onto Federal Plaza's floor at ten-thirty tomorrow morning. Thirty-two chairs, one roll call, and zero tricks left. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "deeply_unarmored_may_grove_street_peace -> serene_row_ten_peer_pride"}, "Julian honored Row Ten with zero notes and turned focus toward Friday's 32-house Assembly")}""",
        "",
        "MARTHA",
        "Samuel Roth plus two undecided straight-play owners equals five live swing seats! Ten-thirty sharp at Federal Plaza tomorrow morning, Julian!",
    ])

    beat308 = {
        "turn_metadata": {
            "beat_id": 308,
            "scene_title": "The Open House: Invited Dress",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-05-04T15:30:00Z",
            "in_world_day_label": "Thursday, May 04, 2028 - 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 20 minutes",
            "calendar_check": "Advances monotonically +13h20m past Beat 307's fade-to-black to Thu May 4, 2028 15:30:00Z (11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT).",
            "why_cut_here": "Cuts cleanly with The Open House locked for Saturday Opening Night and Samuel Roth plus two swing owners confirmed for Friday 10:30 AM at Federal Plaza.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel and Devon Brooks want a clean Final Invited Dress lock from Claire and Daniel inside Equity rest hours without founder interference",
                    "what_if_they_fail": "Tech instability or Equity overtime forces a last-minute Opening Night slip straight into Tony week",
                    "why_now": "Last scheduled dress rehearsal before Friday's 32-house Federal Plaza vote and Saturday May 6 World Premiere",
                },
                "value_charge_flip": "succession_proof: tech_promise -> dress_locked_distinct_art",
                "active_opposition_and_clock": "23 hours to Fri May 5 10:30 AM 32-House Broadway Master Contract Ratification Vote at 26 Federal Plaza",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving Nadia and Devon's production is genuinely distinct art rather than an imitation of Julian's directing style.",
            "pressure_and_dilemma": "Can the company balance opening a brand-new 118-page premiere Saturday while fighting Diane Kessler and Victor Chen for 17 of 32 Broadway houses Friday?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Both enter St. Mark restored off Wednesday's unarmored Grove Street night."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Split-deck repertory operation runs cleanly inside union hours."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads nail Cue 84's emergent silence in Final Invited Dress."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Ewan's 21m35s spline turnaround preserves Homecoming intact."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian sits silently in Row Ten giving zero notes as Nadia and Devon lock dress."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Co-directors complete final dress spotless with zero appeals to Julian."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Samuel Roth and two undecided straight-play owners confirm attendance at Friday 10:30 AM Federal Plaza vote."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Final Invited Dress stamped locked 56 hours before Saturday World Premiere."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["Nadia and Devon's Open House is wholly distinct from Julian's directing style", "Ewan's brass spline flips back to Homecoming in 21m35s", "Her Chicago storefront stays thriving while she visits 72 hours"],
                    "falsely_believes": ["Samuel Roth showing up tomorrow means Friday's Broadway vote is already an easy landslide"],
                    "hides": ["Warm pride realizing her March Chicago mirror helped Julian truly let go of Row Four"],
                    "must_not_know": ["How fiercely Diane Kessler will still fight to hold 13 big commercial houses tomorrow"],
                    "nested_tom": ["Naomi believes Julian looks happier in Row Ten than he ever did holding the office key"],
                },
                "npc_nadia_patel": {
                    "knows": ["Final Invited Dress locked clean with zero union rest breaches", "Daniel asked for zero edits across all 118 pages", "Julian offered zero director notes from Row Ten"],
                    "falsely_believes": ["Saturday night's biggest nerve will be Robert Gallagher sitting in Row Four"],
                    "hides": ["Quiet exhilaration hearing Naomi Delgado cheer Cue 84 out loud"],
                    "must_not_know": ["That Tessa Byrne and Sir Malcolm are already planning to ask her and Devon to take The Open House to London Royal Court in October"],
                    "nested_tom": ["Nadia believes Devon and she have forged a real long-term partnership"],
                },
            },
            "cause_and_effect": "Beat 306 sent Greg's Optional Clean-Glass Tier to swing landlords -> Because Nadia and Devon lock Final Invited Dress cleanly inside Split-Deck rest hours while Samuel Roth confirms for Friday, both final crucibles converge at peak force -> Irreversible consequence: The Open House is locked for Saturday May 6 as the coalition walks into Friday morning's 32-house Broadway Master Contract vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Wistfully says she misses living in New York.",
                    "original_chosen_reaction": "Cheers Cue 84 with fierce Chicago pride and immediately mentions taking the inspiration straight back to Lakeview.",
                    "new_light_reframe": "Honors Naomi's permanent Chicago home without ever shrinking her into a nostalgic visitor.",
                    "voice_fingerprint_check": "Direct, joyful Midwest artistic independence belongs uniquely to Naomi Delgado.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives a tearful monologue about completing his trilogy.",
                    "original_chosen_reaction": "Jokes dryly about keeping his red pen zipped inside his jacket because Nadia and Devon beat his own expectation.",
                    "new_light_reframe": "Pays off his Beat 1 red pen reflex with earned playwright humility.",
                    "voice_fingerprint_check": "Dry, self-aware writer's understatement belongs solely to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure artistic thrill watching a room breathe completely free of his fingerprints.",
                    "whole_life_pressure": "Needs to review Priya and Greg's final two-paragraph Optional Tier wording before 10:30 AM Federal Plaza tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Amber shaft slicing across Ewan's raw brick wall behind the half-clicked door.",
                        "hearing": "Naomi Delgado's bright laugh beside him in Row Ten.",
                        "touch_and_kinesthetics": "Empty hands resting calm against the velvet armrest.",
                        "smell": "Fresh Sitka spruce and warm stage lights.",
                        "taste": "Plain coffee from the corner cart.",
                    },
                    "triggered_memories": ["Beat 272 sliding his plain steel office key onto Claire's open ledger."],
                    "emotions": {"surface_emotion": "serene_row_ten_peer_pride", "hidden_underlying_emotion": "quiet_gratitude_seeing_the_house_truly_outlive_him"},
                    "needs": ["Keep Saturday's Opening Night clean while winning Friday's 32-house Master Contract roll call"],
                    "intentions": "Prepare cleanly with Greg, Priya, Evelyn, and Alistair for Friday 10:30 AM at 26 Federal Plaza.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Warm satisfaction realizing every brick she helped lay in Season 1 and Season 2 held firm.",
                    "whole_life_pressure": "Her Chicago stage manager texted that Thursday night matinee sold out 100%.",
                    "sensory_perceptions": {
                        "sight": "Beat 1's worn white spike tape still visible beneath Ewan's Scottish spruce.",
                        "hearing": "Devon and Nadia bantering briskly with Daniel in the aisle.",
                        "touch_and_kinesthetics": "Her Lakeview denim jacket folded across her knee.",
                        "smell": "Familiar West 44th Street pine and velvet dust.",
                        "taste": "Iced black coffee.",
                    },
                    "triggered_memories": ["Beat 78 locking her own diagonal across the porch during the December snowstorm."],
                    "emotions": {"surface_emotion": "electric_peer_delight_visiting_for_premiere", "hidden_underlying_emotion": "deep_pride_in_her_chicago_home_and_her_new_york_family_both"},
                    "needs": ["Hug Imogen, Rafael, Simone, Hannah, and Callum after dress clears"],
                    "intentions": "Catch up with Imogen backstage and take her Row Four seat Saturday night.",
                    "internal_monologue": "Watching Julian sit dead still in Row Ten without twitching once while Nadia and Devon own that wood is the finest curtain raiser I could have flown east for.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Razor calm assembling her final commercial numbers for tomorrow's 10:30 AM Assembly.",
                    "whole_life_pressure": "Her CPA is printing five clean copies of the Dual-Tier recoupment waterfall for Samuel Roth and two undecided straight-play owners.",
                    "sensory_perceptions": {"sight": "Samuel Roth's three underlined questions on Greg's two-paragraph draft.", "hearing": "Alistair Finch on speaker cheerfully checking off European theatrical cinema commitments.", "touch_and_kinesthetics": "Cool brass fountain pen balanced in her fingers.", "smell": "Freshly printed bond paper.", "taste": "Oolong tea."},
                    "triggered_memories": ["Beat 302 standing firm in Cortlandt's marble lobby when Victor Chen revoked $2.4M."],
                    "emotions": {"surface_emotion": "poised_pre_vote_command", "hidden_underlying_emotion": "fierce_excitement_knowing_19_houses_are_within_reach"},
                    "needs": ["Answer Samuel Roth's blunt floor question tomorrow with watertight commercial math"],
                    "intentions": "Meet Greg, Priya, Alistair, and Julian at 26 Federal Plaza at 10:15 AM sharp.",
                    "internal_monologue": "Roth is not looking for speeches; he wants to hear Greg Okafor and Commissioner Morales guarantee on the record that his musical houses stay untouched while straight plays get Clean-Glass freedom. Give him that ink tomorrow and we clear seventeen cleanly.",
                    "offscreen_activity": "Confirms Samuel Roth and two independent straight-play owners for Friday 10:30 AM FMCS floor attendance.",
                },
            ],
        },
        "screenplay_beat": {"script": script308},
        "player_handoff": {
            "active_dilemma": "The Open House is locked spotless for Saturday's World Premiere, and 32 Broadway theatre owners convene at 26 Federal Plaza tomorrow morning with Samuel Roth's swing bloc poised between Diane Kessler's $18M sunset pool and Equity US's Optional Clean-Glass Tier.",
            "prompt": "Step forward twenty-three hours to Friday morning, May 5, at 10:30 AM EDT inside 26 Federal Plaza's Grand Assembly Room.",
        },
    }

    return [(p305, beat305), (p306, beat306), (p307, beat307), (p308, beat308)]


def build_chunk_22_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 309-312: Thirty-Two Chairs at Federal Plaza, Nineteen to Thirteen Broadway Law, Row Ten Seat Four, The Open House World Premiere Curtain."""

    # =========================================================================
    # BEAT 309: Fri May 5, 2028 - 14:30:00Z (10:30 AM EDT / 3:30 PM BST)
    # 26 Federal Plaza - FMCS Grand Assembly Room.
    # All 32 Broadway theatre owners face Commissioner Raymond Morales.
    # Diane Kessler pitches Victor Chen's $18M / 60-month Hybrid Sunset pool.
    # Independent 3-house owner Samuel Roth (63) asks the blunt floor question:
    # does voting yes force his commercial musicals off Hudson Stream?
    # Julian, Greg, Priya, and Evelyn place the Permanent Optional Clean-Glass
    # Perpetual Residual Tier on the ballot with zero coercion & anti-boycott law!
    # =========================================================================
    p309 = (
        "Twenty-three hours later on Friday morning, May 5, 2028 at ten-thirty AM EDT inside the high-ceilinged Grand Assembly Room at 26 Federal Plaza, "
        "I sit beside Greg Okafor, Priya Subramanian, Martha Rosen, Alistair Finch, Evelyn Cho, Clive Henshaw, Ewan MacAllister, Daniel, and Simone "
        "facing thirty-two Broadway theatre owners, Diane Kessler, and Victor Chen beneath Senior Federal Commissioner Raymond Morales's gavel. "
        "Diane opens cold and razor-sharp, placing Hudson Stream's eighteen-million-dollar sixty-month Hybrid Sunset pool across the floor and warning every landlord "
        "that ratifying perpetual residuals will choke commercial musical capital across Midtown. Before Greg can rise, sixty-three-year-old independent three-house owner Samuel Roth "
        "leans straight into his floor microphone, cutting past both sides to ask one blunt question: if he votes yes today, does Equity US outlaw Hudson Stream on his musical stages tomorrow, "
        "or does each show choose its own contract tier? Meeting Samuel Roth's unblinking stare across the oak floor without a trace of crusade rhetoric, I answer him straight beside Greg and Evelyn: "
        "\"Nobody at this table is asking federal mediation to outlaw Hudson Stream across your commercial musicals, Mr. Roth, and Diane Kessler knows that because Greg Okafor put our two-paragraph Dual-Tier Master Amendment on every desk at nine AM. "
        "Read Clause B aloud straight into Commissioner Morales's record: holdout commercial houses keep their commercial streaming tier intact for five full years with zero union ambush. "
        "In exchange, our Optional Clean-Glass Perpetual Residual Tier, fixed brass-pinned lenses under sixteen decibels plus Evelyn Cho's recoupment-indexed perpetual equal-pool residuals, "
        "becomes a permanent, federally recognized Broadway Master Contract tier with an ironclad ban on League lockouts or Tony voter blackouts for any cast, playwright, and landlord who choose it. "
        "Vote no and Victor Chen owns every house on Broadway by sunset; vote yes and every theatre in this room gets real commercial choice.\""
    )

    script309 = "\n".join([
        "INT. 26 FEDERAL PLAZA - GRAND ASSEMBLY ROOM - MORNING",
        "",
        "10:30 AM EDT / 3:30 PM BST. Thirty-two Broadway theatre owners fill tiered oak rows before Senior Federal Mediator Raymond Morales. Diane Kessler stands beside Victor Chen's blue $18M term sheet opposite Julian, Greg, Priya, Martha, Alistair, Evelyn Cho, Clive, Ewan, Daniel, and Simone.",
        "",
        "MORALES",
        "Order on the floor! Both federal hardware audits cleared spotless: St. Mark at fifteen-point-seven decibels, Cortlandt at fifteen-point-six, both well clear of ninety-two percent box office. Miss Kessler, present the League's five-year commercial motion.",
        "",
        "DIANE",
        "Eighteen million dollars in immediate Hudson Stream commercial advances on a clean sixty-month Hybrid Sunset cap, ladies and gentlemen! Vote down uncapped perpetual tails today before foreign union templates scare musical investors off Broadway for a decade!",
        "",
        "In Row Three, independent three-house owner SAMUEL ROTH (63, plain navy blazer) taps his desk microphone sharp.",
        "",
        "SAMUEL ROTH",
        f"""Cut the speeches, both of you! I own three houses: two big musicals and one straight playhouse! Evelyn, Mr. Okafor, answer me in plain English before I touch a ballot: if I vote yes today, does Equity US force my musicals off Hudson Stream next season, or can each production choose its own tier? {sc("M", "person_or_agent", "npc_samuel_roth", 25, {"knowledge_gained": "Pressed both coalitions live on Federal Plaza's floor over whether Clean-Glass is compulsory or optional for commercial musicals"}, "Independent 3-house owner Samuel Roth crystallized the decisive swing-owner question on the assembly floor")}""",
        "",
        "EVELYN CHO",
        "Zero compulsion on your musical stages, Sam! Astor and Mansfield choose Clean-Glass because our recoupment-indexed ramp plus Nordic and Mayfair theatrical cinema prints more net cash than Victor's cap!",
        "",
        "VICTOR",
        "Do not be naive, Sam! Split the League into two streaming tiers and every cast on Broadway starts demanding perpetual tails inside twenty-four months!",
        "",
        "ALISTAIR",
        "Precisely why Hudson Stream is spending eighteen million dollars today to stop honest competition from existing at all, Sam! If your commercial tier truly beats Clean-Glass, why is Victor terrified of letting Broadway houses choose?",
        "",
        "JULIAN",
        f"""Nobody at this table is asking federal mediation to outlaw Hudson Stream across your commercial musicals, Mr. Roth, and Diane Kessler knows that because Greg Okafor put our two-paragraph Dual-Tier Master Amendment on every desk at nine AM. Read Clause B aloud straight into Commissioner Morales's record: holdout commercial houses keep their commercial streaming tier intact for five full years with zero union ambush. In exchange, our Optional Clean-Glass Perpetual Residual Tier, fixed brass-pinned lenses under sixteen decibels plus Evelyn Cho's recoupment-indexed perpetual equal-pool residuals, becomes a permanent, federally recognized Broadway Master Contract tier with an ironclad ban on League lockouts or Tony voter blackouts for any cast, playwright, and landlord who choose it. Vote no and Victor Chen owns every house on Broadway by sunset; vote yes and every theatre in this room gets real commercial choice. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "serene_row_ten_peer_pride -> razor_calm_assembly_clarity"}, "Julian placed the Dual-Tier Optional Clean-Glass choice squarely before all 32 Broadway landlords")}""",
        "",
        "GREG",
        "Equity US confirms Clause B under binding federal stipulation, Mr. Roth: commercial houses keep their negotiated streaming tier untouched; Clean-Glass becomes a permanent protected option with zero League retaliation!",
        "",
        "MORALES",
        "Both motions stand in ink. Two-hour caucus for all thirty-two landlords; roll call starts sharp at one-forty-five!",
    ])

    beat309 = {
        "turn_metadata": {
            "beat_id": 309,
            "scene_title": "Thirty-Two Chairs at Federal Plaza",
            "location_id": "loc_fmcs_hearing_room",
            "in_world_timestamp": "2028-05-05T14:30:00Z",
            "in_world_day_label": "Friday, May 05, 2028 - 10:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 0 minutes",
            "calendar_check": "Advances monotonically +23h00m from Beat 308 (Thu May 4 15:30:00Z) to Fri May 5, 2028 14:30:00Z (10:30 AM EDT / 3:30 PM BST).",
            "why_cut_here": "Cuts cleanly at Commissioner Morales's gavel calling a two-hour caucus before the binding 1:45 PM 32-house roll call.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both coalitions want at least 17 of 32 Broadway theatre owners to ratify their five-year streaming framework on the federal floor",
                    "what_if_they_fail": "Victor Chen's $18M 60-month Hybrid Sunset locks out perpetual Clean-Glass residuals across Broadway for five years",
                    "why_now": "Binding FMCS Master Contract Assembly opened with both April federal audits certified",
                },
                "value_charge_flip": "swing_bloc: frozen_by_18m_fear -> unlocked_by_dual_tier_choice",
                "active_opposition_and_clock": "Diane Kessler and Victor Chen's $18M Hybrid Sunset motion with 3 hours 15 minutes until 1:45 PM roll call",
                "someone_behaves_badly": "Victor Chen interrupts Evelyn Cho bluntly across the assembly floor to warn Samuel Roth that allowing any optional tier lets actors spread perpetual demands.",
            },
            "core_problem": "Commercial Broadway owners despise streaming monopolies yet fear ideological mandates that wreck big-budget musical capitalization.",
            "pressure_and_dilemma": "Win a durable 5-year Optional Clean-Glass Master Contract Tier leaving holdout commercial houses intact, or insist on uniformity and lose the roll call.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone sits quietly beside Daniel supporting Broadway's open record."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "St. Mark's unsubsidized 97.6% commercial books anchor Evelyn Cho's math."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Equal-pool residual principles anchor the proposed Optional Clean-Glass Tier."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Reaches its decisive federal ratification debate on the floor."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "33 hours remain until Saturday night's World Premiere of The Open House."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon oversee quiet dark-day prep back on West 44th Street."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "All 32 houses enter final two-hour caucus comparing Victor's $18M Hybrid Sunset against Equity US's Optional Clean-Glass Perpetual Tier."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Locked prompt-book holds steady ahead of Saturday 8:00 PM curtain."},
            ],
            "who_knows_what": {
                "npc_samuel_roth": {
                    "knows": ["Both St. Mark (15.7 dB) and Cortlandt (15.6 dB) cleared Morales's federal hardware audit", "Clause B preserves his two musical houses' existing streaming tier while creating a boycott-proof Clean-Glass option for straight plays"],
                    "falsely_believes": ["Diane Kessler might accept a unanimous floor compromise during caucus"],
                    "hides": ["Quiet relief realizing he can break Victor Chen's leverage without risking his autumn musical mortgages"],
                    "must_not_know": ["That Diane Kessler will refuse compromise and hold 13 big commercial houses hard against him at 1:45 PM"],
                    "nested_tom": ["Samuel Roth believes Alistair Finch's laugh just exposed why Hudson Stream fears choice"],
                },
                "npc_diane_kessler": {
                    "knows": ["Greg Okafor stipulated Clause B protecting commercial musical tiers on the federal record", "Samuel Roth and two Midtown straight-play owners just leaned forward reading Clause B"],
                    "falsely_believes": ["She can still hold at least 16 of her 18 landlords during caucus by invoking commercial discipline"],
                    "hides": ["Cold irritation that Julian refused the compulsory trap she laid Tuesday"],
                    "must_not_know": ["That 5 of her remaining 18 landlords will flip during caucus, finalizing the tally at 19-13"],
                    "nested_tom": ["Diane believes Victor Chen already realizes an Optional Tier is harder to fight in federal court than a forced mandate"],
                },
            },
            "cause_and_effect": "Beat 308 confirmed Samuel Roth's attendance -> Because Julian, Greg, and Evelyn place the boycott-proof Optional Clean-Glass Tier on Morales's record answering Roth's commercial musical concern directly, Victor Chen's $18M fear lever collapses -> Irreversible consequence: all 32 landlords head into a decisive two-hour caucus before the 1:45 PM roll call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_samuel_roth",
                    "obvious_cliche_reaction": "Gets swept away by an emotional speech about the soul of theatre.",
                    "original_chosen_reaction": "Demands plain-English contract terms on his two musicals versus his straight playhouse before touching a ballot.",
                    "new_light_reframe": "Grounds Broadway institutional victory in authentic commercial realism.",
                    "voice_fingerprint_check": "Blunt, impatient veteran Midtown landlord pragmatism belongs uniquely to Samuel Roth.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Speaks solemnly about worker solidarity.",
                    "original_chosen_reaction": "Gleefully skewers Hudson Stream on pure free-market competition logic.",
                    "new_light_reframe": "Keeps Alistair Finch 100% shrewdly self-interested to the very end.",
                    "voice_fingerprint_check": "Crisp, wicked Mayfair capitalist irony belongs solely to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet satisfaction noticing how completely freeing choice beats forcing compliance, onstage and in labor law alike.",
                    "whole_life_pressure": "Tessa Byrne, Sir Malcolm Aldridge, Gareth Price, and Harriet Benton land from Heathrow at JFK tonight ahead of Saturday's World Premiere.",
                    "sensory_perceptions": {
                        "sight": "Thirty-two Broadway owners leafing rapidly through Greg Okafor's crisp two-paragraph Clause B sheet.",
                        "hearing": "Commissioner Morales's dry gavel crack echoing across federal oak.",
                        "touch_and_kinesthetics": "Plain wool jacket cuff resting dry against the oak table.",
                        "smell": "Floor wax and stale municipal courtroom air.",
                        "taste": "Flat tap water from a paper cup.",
                    },
                    "triggered_memories": ["Beat 251 refusing Cavendish's hallway carve-out on the Strand to protect commercial actors."],
                    "emotions": {"surface_emotion": "razor_calm_assembly_clarity", "hidden_underlying_emotion": "steady_confidence_that_choice_will_clear_seventeen"},
                    "needs": ["Hold coalition unity during caucus so 1:45 PM roll call crosses 17 cleanly"],
                    "intentions": "Wait calmly through the two-hour caucus beside Evelyn, Greg, Priya, and Simone for Morales's 1:45 PM roll call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_samuel_roth",
                    "entity_type": "human",
                    "unconscious_effects": "Deep irritation with Victor Chen trying to tell a forty-year Broadway landlord how to license his own straight playhouse.",
                    "whole_life_pressure": "Needs to sign autumn marquee electricity renewals before 4 PM.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's plain two-paragraph Clause B guaranteeing musical streaming stays untouched.",
                        "hearing": "Two fellow straight-play owners whispering urgent agreement behind his shoulder.",
                        "touch_and_kinesthetics": "Cool red ballpoint pen tapping his knuckles.",
                        "smell": "Old oak paneling and Midtown wool.",
                        "taste": "Dry mint lozenge.",
                    },
                    "triggered_memories": ["Twenty years of commercial streaming syndicates steadily squeezing independent straight-play producers."],
                    "emotions": {"surface_emotion": "blunt_midtown_skepticism", "hidden_underlying_emotion": "sharp_decision_forming_to_flip_three_houses_yes"},
                    "needs": ["Verify two fellow straight-play owners join him so his flip locks the majority"],
                    "intentions": "Pull Evelyn Cho and two undecided straight-play owners into the west caucus room for twenty minutes.",
                    "internal_monologue": "Victor Chen actually admitted out loud he is terrified of letting actors choose. Keep my two musicals clean on commercial terms and give my straight house Clean-Glass freedom: I am voting yes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Warm anticipation flying west across the Atlantic beside Sir Malcolm Aldridge, Gareth Price, and Harriet Benton.",
                    "whole_life_pressure": "Finalizing Royal Court's October transfer draft for The Open House at 36,000 feet.",
                    "sensory_perceptions": {"sight": "Cloud deck gleaming pale white outside the Heathrow-to-JFK cabin window.", "hearing": "Gareth Price muttering cheerfully over crossword clues across the aisle.", "touch_and_kinesthetics": "Folded Royal Court autumn calendar tucked in her coat.", "smell": "Cabin coffee.", "taste": "Hot Earl Grey."},
                    "triggered_memories": ["Beat 255 challenging Julian in South Bank's River Boardroom to step out of the director's chair for Daniel's third play."],
                    "emotions": {"surface_emotion": "brisk_british_excitement", "hidden_underlying_emotion": "deep_pride_watching_her_transatlantic_charter_reach_broadway_law"},
                    "needs": ["Land cleanly at JFK tonight in time to greet Naomi Delgado and the full ensemble tomorrow"],
                    "intentions": "Check Greg Okafor's Federal Plaza verdict the second wheels touch down in New York.",
                    "internal_monologue": "Whatever Morales's tally reads when we land at JFK, tomorrow night we watch Nadia Patel and Devon Brooks open Daniel's play on Beat One's spike tape. Worth every mile of winter.",
                    "offscreen_activity": "Flies from Heathrow to JFK alongside Sir Malcolm Aldridge, Gareth Price, and Harriet Benton for Saturday's World Premiere of The Open House.",
                },
            ],
        },
        "screenplay_beat": {"script": script309},
        "player_handoff": {
            "active_dilemma": "All 32 Broadway landlords are locked in caucus weighing Victor Chen's $18M Hybrid Sunset against Equity US's Optional Clean-Glass Perpetual Residual Tier before Commissioner Morales calls the 1:45 PM roll.",
            "prompt": "Step forward three hours and fifteen minutes to 1:45 PM EDT inside 26 Federal Plaza's Grand Assembly Room for the final 32-house roll call.",
        },
    }

    # =========================================================================
    # BEAT 310: Fri May 5, 2028 - 17:45:00Z (1:45 PM EDT / 6:45 PM BST)
    # 26 Federal Plaza - FMCS Grand Assembly Room.
    # HARD-FOUGHT, REALISTIC 19-13 BROADWAY MASTER CONTRACT RATIFICATION!
    # Samuel Roth (3 houses) + 2 Midtown straight-play owners flip (14 + 5 = 19)!
    # Diane Kessler & Victor Chen hold 13 big commercial musical houses (zero
    # magical disappearance - Diane signs certification coldly promising to hold
    # her 13 commercial stages for 5 years!). Alistair Finch delights in profit.
    # CLEANLY RETIRES:
    #   1) trg_broadway_clean_glass_master_ratification_window -> expired
    #   2) trg_broadway_clean_glass_homecoming_pact -> expired
    # =========================================================================
    p310 = (
        "Three hours and fifteen minutes later at one-forty-five PM EDT inside 26 Federal Plaza's hushed Grand Assembly Room, "
        "Senior Federal Commissioner Raymond Morales completes the signed thirty-two-house Broadway Master Contract roll call: "
        "Samuel Roth's three theatres plus two independent Midtown straight-play houses break cleanly past Victor Chen's eighteen-million-dollar sunset pool "
        "to lift Evelyn Cho, Alistair Finch, and St. Mark to a hard-fought nineteen-to-thirteen ratification! "
        "Diane Kessler does not flinch or vanish; holding thirteen major commercial musical houses firmly on Hudson Stream's negotiated commercial tier, "
        "she signs Morales's federal certification with cold professionalism and warns Greg Okafor that her thirteen marquee houses still command sixty percent of tourist grosses for the next five years. "
        "Listening to Morales hammer the Optional Clean-Glass Perpetual Residual Tier permanently into Broadway's five-year Master Contract with zero League boycotts or voter-screening lockouts permitted, "
        "I countersign Greg Okafor's Equity US ledger beside Priya Subramanian, Martha Rosen, Evelyn Cho, Alistair Finch, Ewan MacAllister, Clive Henshaw, Daniel, and Simone to close Broadway's Homecoming war in daylight: "
        "\"Nineteen to thirteen on open federal ink, Commissioner Morales, and zero fairy-tale illusions on either side of the aisle. "
        "Diane Kessler keeps thirteen commercial houses on Hudson Stream's tier fair and square, while perpetual Clean-Glass, Ewan MacAllister's sixteen-decibel brass pins, "
        "and Evelyn Cho's recoupment-indexed equal-pool residuals now stand permanently inside Broadway's five-year Master Contract for any cast, playwright, and landlord who choose honest glass without fear of a boycott. "
        "Stamp BOTH our May Broadway Master Ratification Window and our Spring Twenty-Twenty-Eight Broadway Clean-Glass Homecoming Pact fulfilled in full and permanently retired on Equity US and Equity UK books, Greg and Priya. "
        "Good afternoon, Diane and Victor; tomorrow night at eight sharp I have a paid seat in Row Ten on West Forty-Fourth Street.\""
    )

    script310 = "\n".join([
        "INT. 26 FEDERAL PLAZA - GRAND ASSEMBLY ROOM - AFTERNOON",
        "",
        "1:45 PM EDT / 6:45 PM BST. Absolute quiet fills the tiered oak room as Commissioner Raymond Morales tallies the final signed ballot cards across all thirty-two Broadway theatres.",
        "",
        "MORALES",
        f"""Final certified FMCS roll call across all thirty-two Broadway League theatres: NINETEEN votes YES for the Dual-Tier Master Contract incorporating Equity US's Optional Clean-Glass Perpetual Residual Tier; THIRTEEN votes NO! Motion CARRIES nineteen to thirteen! {sc("W", "group_or_faction", "grp_production_equity", 100, {"external_stance": "broadway_master_contract_ratified_19_to_13_codifying_permanent_optional_clean_glass_tier", "alert_level": "federal_ratification_settled_19_clean_glass_majority_vs_13_commercial_holdout_houses"}, "Broadway ratified the Dual-Tier Master Contract 19-13 establishing a permanent Optional Clean-Glass Perpetual Residual Tier")}""",
        "",
        "Evelyn Cho exhales one crisp breath beside Samuel Roth, offering him a firm, unsentimental handshake across the oak rail.",
        "",
        "DIANE",
        f"""Put my certification signature on your ledger cleanly, Raymond, and spare me victory lectures, Greg. Thirteen flagship commercial musical houses remain squarely on Hudson Stream's negotiated commercial tier carrying sixty percent of Midtown tourist grosses. We honor your Optional Clean-Glass Tier to the letter, and we will see you across the table in five years. {sc("M", "person_or_agent", "npc_diane_kessler", 50, {"emotional": "chilled_litigator_control -> unsentimental_institutional_concession"}, "Diane Kessler signed federal certification cleanly while retaining 13 commercial houses on Hudson Stream")}""",
        "",
        "Victor Chen snaps his tablet cover shut without raising his voice, rising cleanly beside Diane.",
        "",
        "VICTOR",
        "Thirteen marquee stages remain Hudson Stream territory, Alistair. Enjoy competing against twenty-million-dollar musicals with your European art-house prints.",
        "",
        "ALISTAIR",
        f"""Nineteen to thirteen, Victor, and permanently boycott-proof on American soil! My accountants in Mayfair are going to frame Commissioner Morales's order in solid gold! {sc("M", "person_or_agent", "npc_alistair", 25, {"emotional": "razor_transatlantic_commercial_counterstrike -> gleeful_mayfair_commercial_vindication"}, "Alistair Finch celebrated permanent boycott-proof Broadway Clean-Glass access on pure profit math")}""",
        "",
        "PRIYA",
        "From London's Court of Appeal straight into Broadway's five-year Master Contract, Greg! Not a single flat buyout, not a single thirty-six-month sunset, and zero League retaliation ever again!",
        "",
        "JULIAN",
        f"""Nineteen to thirteen on open federal ink, Commissioner Morales, and zero fairy-tale illusions on either side of the aisle. Diane Kessler keeps thirteen commercial houses on Hudson Stream's tier fair and square, while perpetual Clean-Glass, Ewan MacAllister's sixteen-decibel brass pins, and Evelyn Cho's recoupment-indexed equal-pool residuals now stand permanently inside Broadway's five-year Master Contract for any cast, playwright, and landlord who choose honest glass without fear of a boycott. Stamp BOTH our May Broadway Master Ratification Window and our Spring Twenty-Twenty-Eight Broadway Clean-Glass Homecoming Pact fulfilled in full and permanently retired on Equity US and Equity UK books, Greg and Priya. Good afternoon, Diane and Victor; tomorrow night at eight sharp I have a paid seat in Row Ten on West Forty-Fourth Street. {sc("N", "rule_or_effect", "trg_broadway_clean_glass_master_ratification_window", 100, {"activation_status": "expired", "intensity_level": "fulfilled_19_to_13_optional_clean_glass_tier_codified_in_broadway_master_contract"}, "May 32-House Broadway Master Contract Ratification Window fulfilled 19-13 and permanently retired", trigger_id="trg_broadway_clean_glass_master_ratification_window")}""",
        "",
        "GREG",
        f"""Certified and sealed at one-fifty-two PM! Both the May Master Ratification Window AND our Spring Broadway Clean-Glass Homecoming Pact stand fulfilled in full and PERMANENTLY RETIRED! Go open The Open House tomorrow night, everybody! {sc("N", "rule_or_effect", "trg_broadway_clean_glass_homecoming_pact", 100, {"activation_status": "expired", "intensity_level": "spring_2028_broadway_homecoming_fulfilled_clean_glass_codified_permanently"}, "Spring 2028 Broadway Clean-Glass Homecoming Pact fulfilled in full and permanently retired", trigger_id="trg_broadway_clean_glass_homecoming_pact")}""",
    ])

    beat310 = {
        "turn_metadata": {
            "beat_id": 310,
            "scene_title": "Nineteen to Thirteen: Broadway Law",
            "location_id": "loc_fmcs_hearing_room",
            "in_world_timestamp": "2028-05-05T17:45:00Z",
            "in_world_day_label": "Friday, May 05, 2028 - 1:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h15m on Fri May 5, 2028 to 17:45:00Z (1:45 PM EDT / 6:45 PM BST).",
            "why_cut_here": "Cuts cleanly on Greg Okafor retiring both Broadway Clean-Glass ratification triggers into permanent five-year American theatre law ahead of Saturday's World Premiere.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Clean-Glass coalition wants 17+ of 32 signed federal ballots from Commissioner Morales's roll call",
                    "what_if_they_fail": "Broadway locks into Hudson Stream's 60-month sunset for five years",
                    "why_now": "Binding FMCS Master Contract roll call at 1:45 PM",
                },
                "value_charge_flip": "broadway_clean_glass_law: contested_rebellion -> codified_19_13_permanent_option",
                "active_opposition_and_clock": "Diane Kessler and Victor Chen still hold 13 commercial houses representing 60% of tourist grosses; zero cartoon wipeout",
                "someone_behaves_badly": "Diane Kessler cuts off any triumphalism coldly while signing certification, reminding Greg her 13 marquee commercial houses remain formidable rivals.",
            },
            "core_problem": "Real institutional victory leaves credible commercial opponents standing rather than vanquishing them off the board.",
            "pressure_and_dilemma": "Can Julian now pivot wholly from five-season union strategist into a quiet Row Ten peer guest for Nadia Patel and Devon Brooks's World Premiere tomorrow night?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone witnesses the 19-13 roll call calmly beside Daniel."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Transatlantic Co-Op principles now stand codified on both sides of the ocean."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Equal-pool residuals stand permanently protected under American Broadway Master Contract."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "expired_explicitly", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Fulfilled in full via 19-13 Broadway Master Contract ratification and retired cleanly to expired."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Only 30 hours left until Saturday 8:00 PM World Premiere of The Open House."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon carry the steel office key into tomorrow night's World Premiere."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "expired_explicitly", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Fulfilled 19-13 with Optional Clean-Glass Perpetual Residual Tier codified permanently; retired to expired."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Stands poised for Saturday May 6 8:00 PM World Premiere curtain."},
            ],
            "who_knows_what": {
                "npc_diane_kessler": {
                    "knows": ["The Dual-Tier Master Contract passed 19-13", "Her 13 commercial houses remain legally entitled to Hudson Stream's commercial tier", "Clean-Glass is now permanently boycott-proof on Broadway"],
                    "falsely_believes": ["Commercial musical capital will keep Clean-Glass confined to a small niche of straight plays"],
                    "hides": ["Grudging litigator respect for Priya Subramanian and Greg Okafor's Clause B pivot"],
                    "must_not_know": ["That Evelyn Cho's Astor Theatre will sign Broadway's third live Clean-Glass rider within five weeks"],
                    "nested_tom": ["Diane believes Samuel Roth flipped strictly on business math rather than affection for St. Mark"],
                },
                "npc_raymond_morales": {
                    "knows": ["All 32 houses signed certification without federal coercion", "Both sides left with durable legal ground for five years"],
                    "falsely_believes": ["He will never have to see another theatre director inside Hearing Room 14B"],
                    "hides": ["Dry Bronx pride finishing the cleanest multi-employer settlement of his career"],
                    "must_not_know": ["What reviews The Open House will pull next week"],
                    "nested_tom": ["Morales believes Evelyn Cho and Alistair Finch just reshaped Broadway economics for twenty years"],
                },
            },
            "cause_and_effect": "Beat 309 placed Clause B's Optional Clean-Glass Tier before 32 landlords -> Because Samuel Roth's 3 houses plus 2 Midtown straight-play houses flip to 19-13, Broadway permanently codifies Optional Clean-Glass perpetual residuals while Diane holds 13 commercial houses -> Irreversible consequence: both Broadway Clean-Glass triggers retire cleanly to expired, clearing the stage entirely for Saturday's World Premiere of The Open House.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kessler",
                    "obvious_cliche_reaction": "Storms out cursing Julian in defeat.",
                    "original_chosen_reaction": "Signs Morales's federal certification with chilled poise and reminds Greg her 13 commercial houses still command 60% of tourist grosses.",
                    "new_light_reframe": "Preserves real institutional dignity and keeps the ending grounded in HBO realism.",
                    "voice_fingerprint_check": "Ice-cold Midtown corporate litigator steel belongs solely to Diane Kessler.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Hugs Julian emotionally on the courthouse floor.",
                    "original_chosen_reaction": "Jests cheerfully about Mayfair accountants framing Morales's order in solid gold strictly for European profit.",
                    "new_light_reframe": "Maintains Alistair's unmistakable wicked charm without turning him soft.",
                    "voice_fingerprint_check": "Unrepentant Mayfair wit belongs only to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep exhale feeling two years of institutional siege finally settle into durable law.",
                    "whole_life_pressure": "Needs to pick up Tessa Byrne's note from St. Mark's lobby before Saturday night's 8:00 PM premiere.",
                    "sensory_perceptions": {
                        "sight": "Commissioner Morales stamping the 19-13 federal certification beside Diane Kessler's calm signature.",
                        "hearing": "Priya Subramanian exhaling sharply beside Greg Okafor's yellow clipboard.",
                        "touch_and_kinesthetics": "Beat 64's lone brass Grove Street key quiet in his coat pocket.",
                        "smell": "Fresh ink and rain clearing off Foley Square.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 252 standing on the wet Strand steps hearing Lady Justice Ashworth's 3-0 UK judgment."],
                    "emotions": {"surface_emotion": "steady_unsentimental_historic_vindication", "hidden_underlying_emotion": "quiet_anticipation_sitting_in_row_ten_tomorrow_night"},
                    "needs": ["Close both Broadway Clean-Glass triggers cleanly and turn full focus to Nadia and Devon's Opening Night"],
                    "intentions": "Walk out into May sunlight with Simone, Daniel, and Martha and rest ahead of tomorrow's 8:00 PM curtain.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Taut professional composure refusing to let nineteen landlords see a flicker of sting.",
                    "whole_life_pressure": "Three commercial musical producers are already pinging her phone demanding a 3 PM debrief.",
                    "sensory_perceptions": {
                        "sight": "Her neat black signature drying beside Morales's 19-13 certification.",
                        "hearing": "Alistair Finch chuckling wryly across the mahogany rail.",
                        "touch_and_kinesthetics": "Cold leather briefcase handle firmly gripped.",
                        "smell": "Federal building polish and expensive perfume.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 284 hearing Alistair Finch tore her blank 32-theatre Lockout Pledge down the center crease."],
                    "emotions": {"surface_emotion": "unsentimental_institutional_concession", "hidden_underlying_emotion": "sharp_determination_holding_her_13_commercial_houses_tight"},
                    "needs": ["Brief her 13 commercial owners before the evening press cycle runs"],
                    "intentions": "Exit Foley Square briskly beside Victor Chen to lock down autumn musical schedules.",
                    "internal_monologue": "Nineteen to thirteen stings, yet thirteen flagship houses still write Broadway's biggest checks. Let them run their straight plays on Clean-Glass; my clients keep their commercial tier intact.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Focused calm checking the half-clicked kitchen door hinge one last time beside Ewan's assistant before Opening Night eve.",
                    "whole_life_pressure": "Her parents just landed from London Heathrow and are waiting at a cafe on Ninth Avenue.",
                    "sensory_perceptions": {"sight": "Julian's surrendered plain steel office key resting neatly beside Devon's prompt script.", "hearing": "Claire cheering loud from the booth as Greg Okafor's '19-13 PASSED!' text lands.", "touch_and_kinesthetics": "Warm steel door latch clicking cleanly halfway home.", "smell": "Fresh Sitka spruce.", "taste": "Sweet cardamom chai."},
                    "triggered_memories": ["Beat 277 lifting the steel office key onto Claire's PATEL / BROOKS hook after the 6-0 vote."],
                    "emotions": {"surface_emotion": "electric_pre_premiere_focus", "hidden_underlying_emotion": "deep_gratitude_knowing_her_parents_will_sit_in_row_four_tomorrow"},
                    "needs": ["Walk over to Ninth Avenue to hug her parents and get eight full hours of sleep"],
                    "intentions": "Lock the upstairs office cleanly with Devon and head to dinner before tomorrow's Opening Night.",
                    "internal_monologue": "Nineteen to thirteen downtown, and tomorrow night all five seasons sit inside five hundred seats watching what Devon and I built. One half-clicked latch, zero shortcuts.",
                    "offscreen_activity": "Checks Ewan's brass-spline deck channel at St. Mark with Devon and Claire before meeting her parents from Leicester on Ninth Avenue.",
                },
            ],
        },
        "screenplay_beat": {"script": script310},
        "player_handoff": {
            "active_dilemma": "Broadway has ratified the Optional Clean-Glass Perpetual Residual Tier 19-13, retiring both Broadway homecoming clocks; tomorrow night at 8:00 PM Nadia Patel and Devon Brooks open Daniel's The Open House with all four cities seated in the house.",
            "prompt": "Step forward thirty hours and seven minutes to Saturday evening, May 6, at 7:52 PM EDT inside St. Mark Repertory's packed auditorium in Row Ten, Seat Four.",
        },
    }

    # =========================================================================
    # BEAT 311: Sat May 6, 2028 - 23:52:00Z (7:52 PM EDT / Sun May 7 12:52 AM BST)
    # St. Mark Repertory - Rear Auditorium & Row Ten, Seat Four!
    # World Premiere Opening Night of Daniel's 118-page The Open House!
    # Full 5-season tapestry in 500 crimson seats: Tessa Byrne, Sir Malcolm
    # Aldridge, Gareth Price, Harriet Benton, Priya Subramanian, Ewan MacAllister,
    # Clive Henshaw, Naomi Delgado (Row Four!), Peter Halvorsen, Alistair Finch
    # (paid Row Nine aisle seat echoing Lyttelton Beat 249!), Evelyn Cho, Robert
    # Gallagher, Nadia Osei, Owen Pritchard, Martha Rosen, Greg Okafor!
    # Julian sits strictly in ROW TEN, SEAT FOUR beside Daniel (red pen capped!).
    # Nadia Patel & Devon Brooks hold the steel key cleanly.
    # =========================================================================
    p311 = (
        "Thirty hours and seven minutes later on Saturday evening, May 6, 2028 at seven-fifty-two PM EDT inside St. Mark Repertory's packed crimson auditorium, "
        "eight minutes before World Premiere curtain of Daniel's hundred-eighteen-page The Open House, I sit quietly in Row Ten, Seat Four beside Daniel, "
        "whose red pen stays capped inside his jacket pocket, with completely empty hands and zero steel office key on my ring. "
        "Across five hundred buzzing seats every chapter of nineteen months sits in broad light: Naomi Delgado beaming in Row Four beside Tessa Byrne, Sir Malcolm Aldridge, "
        "Gareth Price, Harriet Benton, Priya Subramanian, Ewan MacAllister, Clive Henshaw, Robert Gallagher, Nadia Osei, Owen Pritchard, Evelyn Cho, Peter Halvorsen, "
        "and Alistair Finch calmly holding a paid aisle seat in Row Nine just like Lyttelton in November. "
        "When Martha pauses by our aisle whispering that Homecoming Week Nine closed at ninety-eight-point-one percent AND Nadia Patel and Devon Brooks stop briefly at Row Ten "
        "on their way to Claire's rear booth with my surrendered steel key tucked cleanly in Nadia's coat, reminding me warmly with a dry grin to keep zero notes in Row Ten, "
        "I answer both co-directors cleanly as the five-minute chime rings across West Forty-Fourth Street: "
        "\"Ninety-eight-point-one percent across Week Nine, Martha, and look down that aisle: Chicago, Sloane Square, South Bank, Glasgow, and Shubert Alley all sitting under one roof waiting for a play I never blocked a single line of. "
        "Zero notes from Row Ten, Seat Four tonight, Nadia and Devon; my hands stay off every switch, Daniel's red pen stays capped, and that steel office key belongs permanently where it sits. "
        "Go take your places by Claire's console and let five hundred New Yorkers hear what happens when an open house stops needing its founder.\""
    )

    script311 = "\n".join([
        "INT. ST. MARK REPERTORY - AUDITORIUM & ROW TEN - NIGHT",
        "",
        "7:52 PM EDT / 12:52 AM BST (Sun May 7) / 6:52 PM CDT. Five hundred seats buzz beneath warm chandeliers. In Row Four sit Naomi Delgado, Tessa Byrne, Sir Malcolm, Gareth, Harriet, Priya, Ewan, Clive, Halvorsen, Gallagher, Nadia Osei, Owen Pritchard, and Evelyn Cho; Alistair Finch sits alone in Row Nine aisle. Julian sits quietly in Row Ten, Seat Four beside Daniel.",
        "",
        "MARTHA",
        f"""Eight minutes to World Premiere curtain, boys! Box office just stamped Homecoming Week Nine at NINETY-EIGHT-POINT-ONE percent paid capacity, and all five hundred seats tonight scanned sold out clean! {sc("W", "group_or_faction", "grp_production_equity", 25, {"resources": "week_nine_homecoming_98_1pct_and_open_house_world_premiere_100pct_sold_out"}, "St. Mark hit 98.1% Homecoming pace alongside a sold-out World Premiere house for The Open House")}""",
        "",
        "Nadia Patel and Devon Brooks pause easily at Row Ten's aisle beside Julian, Nadia tapping her jacket pocket lightly over the plain steel office key.",
        "",
        "NADIA PATEL",
        "My mum and dad are sitting two rows ahead of Alistair Finch, Peter Halvorsen just wished us break-a-leg, and Ewan's brass spline tested dead silent at seven-thirty. Fair warning from management, Julian: zero director notes from Row Ten tonight!",
        "",
        "DEVON",
        "And Daniel, if you uncap that red pen during Act Two, Claire has strict orders to confiscate it at intermission!",
        "",
        "DANIEL",
        f"""Capped tight in my inside pocket, Devon! Sitting in Row Ten watching two other directors open my third play feels strange as hell, and honestly it feels like the cleanest night I have ever had on Forty-Fourth Street. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "quiet_historic_broadway_vindication -> deeply_settled_trilogy_completion_peace"}, "Daniel sat beside Julian in Row Ten with his red pen capped honoring Nadia and Devon's command")}""",
        "",
        "One row ahead, Alistair Finch tilts his Playbill slightly back toward Row Ten with dry Mayfair amusement.",
        "",
        "ALISTAIR",
        "Row Nine aisle again, Julian, paid at full Broadway tariff. Let us see whether Miss Patel and Mr. Brooks genuinely terrorize Robert Gallagher.",
        "",
        "JULIAN",
        f"""Ninety-eight-point-one percent across Week Nine, Martha, and look down that aisle: Chicago, Sloane Square, South Bank, Glasgow, and Shubert Alley all sitting under one roof waiting for a play I never blocked a single line of. Zero notes from Row Ten, Seat Four tonight, Nadia and Devon; my hands stay off every switch, Daniel's red pen stays capped, and that steel office key belongs permanently where it sits. Go take your places by Claire's console and let five hundred New Yorkers hear what happens when an open house stops needing its founder. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "steady_unsentimental_historic_vindication -> luminous_empty_handed_premiere_joy"}, "Julian honored Row Ten Seat Four completely empty-handed minutes before Opening Night curtain")}""",
        "",
        "CLAIRE (OVER HOUSE SPEAKERS)",
        "Ladies and gentlemen, please take your seats. Tonight's World Premiere performance of The Open House begins in three minutes. House lights to half.",
    ])

    beat311 = {
        "turn_metadata": {
            "beat_id": 311,
            "scene_title": "Row Ten, Seat Four",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-05-06T23:52:00Z",
            "in_world_day_label": "Saturday, May 06, 2028 - 7:52 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "30 hours 7 minutes",
            "calendar_check": "Advances monotonically +30h07m from Beat 310 (Fri May 5 17:45:00Z) to Sat May 6, 2028 23:52:00Z (7:52 PM EDT / Sun May 7 12:52 AM BST / 6:52 PM CDT).",
            "why_cut_here": "Cuts cleanly right as Claire brings St. Mark's chandeliers to half for the World Premiere of Daniel's The Open House.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel and Devon Brooks want an electric, wholly independent World Premiere launch before critics, London, Chicago, and Broadway",
                    "what_if_they_fail": "Critics dismiss the post-founder era as a pale echo of Julian's directing",
                    "why_now": "Three minutes to 8:00 PM World Premiere curtain with five seasons of witnesses in the seats",
                },
                "value_charge_flip": "founder_chair: relinquished_in_theory -> tested_live_in_500_seats",
                "active_opposition_and_clock": "Robert Gallagher, Nadia Osei, Owen Pritchard, and Alistair Finch judging live Opening Night craft under zero founder safety net",
                "someone_behaves_badly": None,
            },
            "core_problem": "Sitting completely powerless as an ordinary ticketed peer while the company you founded risks its future on an untried pair of co-directors.",
            "pressure_and_dilemma": "Can Nadia and Devon's distinct rhythmic vision truly captivate 500 opening-night witnesses and prove the ensemble permanently outlives Julian?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone prepares backstage on Ewan's spruce free of any directorial backstage cue."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "All four cities sit together under St. Mark's chandelier with Week Nine at 98.1%."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five equal leads take the World Premiere deck together."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian occupies Row Ten Seat Four completely empty-handed minutes before curtain."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon carry the surrendered steel office key directly to Claire's opening-night console."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "World Premiere curtain rises in three minutes inside full Split-Deck union compliance."},
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": ["Week Nine hit 98.1% and tonight is 100% sold out", "Julian is completely at ease beside him in Row Ten", "His red pen is staying capped for Opening Night"],
                    "falsely_believes": ["Julian has no new writing project of his own yet"],
                    "hides": ["Deep unsentimental emotion realizing his Beat 1 enemy became his truest peer"],
                    "must_not_know": ["That Julian already has 46 handwritten pages at Grove Street that will grow to 106 by June"],
                    "nested_tom": ["Daniel believes Tessa Byrne is watching tonight with an eye on Royal Court's autumn slate"],
                },
                "npc_alistair": {
                    "knows": ["Broadway ratified Clean-Glass 19-13 yesterday", "Nadia Patel's parents flew from Leicester to sit two rows ahead of him"],
                    "falsely_believes": ["The Open House will be intellectually admirable yet less commercially electric than Hargrave"],
                    "hides": ["Genuine sporting curiosity watching his former Associate Director take Broadway mainstage"],
                    "must_not_know": ["How devastatingly Cue 84's half-clicked door draft is about to strike Row Nine in two hours"],
                    "nested_tom": ["Alistair believes Julian genuinely stopped craving the director's chair"],
                },
            },
            "cause_and_effect": "Beat 310 codified Broadway Clean-Glass 19-13 -> Because Julian honored his surrendered steel office key 100% through tech and final dress, Nadia Patel and Devon Brooks step to Claire's console as Opening Night curtain rises before all four cities -> Irreversible consequence: the founder-exit crucible enters its live 2h36m test before 500 witnesses.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Weeps softly squeezing Julian's shoulder in the dark.",
                    "original_chosen_reaction": "Jokes dryly about keeping his red pen capped inside his pocket while admitting it feels strangely clean.",
                    "new_light_reframe": "Honors their thorny, earned Season 1-5 friendship with crisp restraint.",
                    "voice_fingerprint_check": "Dry, unsentimental playwright understatement belongs strictly to Daniel.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Sends flowers backstage with a sentimental card.",
                    "original_chosen_reaction": "Buys his own full-price Row Nine aisle seat just like Lyttelton and teases Julian dryly over his Playbill.",
                    "new_light_reframe": "Callback to Beat 249 keeping Alistair deliciously consistent.",
                    "voice_fingerprint_check": "Crisp Mayfair sporting cool belongs uniquely to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Remarkable stillness sitting in Row Ten with zero itch to lean forward toward Claire's booth.",
                    "whole_life_pressure": "Post-show gathering in the green room after curtain with Tessa, Naomi, and the full company.",
                    "sensory_perceptions": {
                        "sight": "Chandeliers dimming slowly over five hundred faces from four cities.",
                        "hearing": "The low pre-curtain hush settling over West 44th Street.",
                        "touch_and_kinesthetics": "Empty hands resting relaxed on his knees in Row Ten, Seat Four.",
                        "smell": "Velvet seats, spring rain outside, and faint pine drifting from behind the curtain.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on white spike tape eighteen months ago."],
                    "emotions": {"surface_emotion": "luminous_empty_handed_premiere_joy", "hidden_underlying_emotion": "deep_pride_watching_nadia_and_devon_own_the_room"},
                    "needs": ["Experience The Open House wholly as an audience member without steering a single beat"],
                    "intentions": "Sit back in Row Ten, Seat Four and watch the curtain rise.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Electric focus balancing her parents sitting in Row Seven against five hundred opening-night witnesses.",
                    "whole_life_pressure": "Checking her mental stopwatch once to confirm Claire's sound cue one aligns cleanly.",
                    "sensory_perceptions": {
                        "sight": "Julian sitting completely relaxed in Row Ten with both hands open on his knee.",
                        "hearing": "House chime ringing warm through the plaster dome.",
                        "touch_and_kinesthetics": "Cool plain steel office key sitting solid inside her coat pocket.",
                        "smell": "Old Broadway velvet and fresh spruce timber.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 214 turning down Alistair Finch's triple-salary West End trap to stand with Covent Garden's cast."],
                    "emotions": {"surface_emotion": "composed_opening_night_command", "hidden_underlying_emotion": "fierce_gratitude_sharing_this_console_with_devon"},
                    "needs": ["Reach Claire's rear booth before house goes to black"],
                    "intentions": "Take her place beside Devon and Claire and launch Act One cleanly.",
                    "internal_monologue": "Eighteen months ago I was asking a sharp question from Royal Court Row Five. Tonight my parents sit in Row Seven on Broadway and Devon and I hold the key. Go.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, crisp backstage focus standing beside Imogen, Hannah, Rafael, and Callum in the stage-left wings.",
                    "whole_life_pressure": "Her mother sent a three-word text from Boston: 'Breathe and fly.'",
                    "sensory_perceptions": {"sight": "Ewan's Sitka spruce bolted cleanly over Beat 1's worn white spike tape under blue work light.", "hearing": "Claire calling three minutes to places over the wing monitor.", "touch_and_kinesthetics": "Warm clasp of Imogen's hand beside her before stepping toward her opening mark.", "smell": "Fresh Sitka spruce and hot stage lamp dust.", "taste": "Warm lemon water."},
                    "triggered_memories": ["Beat 52 stepping onto center tape before Critics' Preview knowing nobody behind a console was steering her."],
                    "emotions": {"surface_emotion": "sovereign_opening_night_calm", "hidden_underlying_emotion": "joy_knowing_julian_sits_free_in_row_ten"},
                    "needs": ["Give Nadia, Devon, and Daniel an unforgettable World Premiere performance"],
                    "intentions": "Step cleanly onto Beat 1's white spike tape the second Claire calls places.",
                    "internal_monologue": "All five of us on Ewan's spruce, Naomi in Row Four, Tessa from London, and Julian sitting completely free in Row Ten. Let us open the house.",
                    "offscreen_activity": "Steps onto her opening mark in the stage-left wings beside Imogen, Hannah, Rafael, and Callum as Claire calls places.",
                },
            ],
        },
        "screenplay_beat": {"script": script311},
        "player_handoff": {
            "active_dilemma": "House lights fade to black as Nadia Patel and Devon Brooks open Daniel's 118-page The Open House before 500 witnesses from four cities.",
            "prompt": "Step forward two hours and thirty-six minutes to 10:28 PM EDT as Act Two reaches Cue 84's unlatched door and final World Premiere curtain.",
        },
    }

    # =========================================================================
    # BEAT 312: Sun May 7, 2028 - 02:28:00Z (Sat May 6 10:28 PM EDT / Sun May 7 3:28 AM BST)
    # St. Mark Repertory - Mainstage & Row Ten!
    # CLIMAX OF THE SUCCESSION ARC: World Premiere Curtain of The Open House!
    # Cue 84: Ewan's brass-spline wall unlatches onto raw brick, Callum's felt
    # chair glides dead silent, Rafael clears the flush 86s ramp, and the
    # half-clicked kitchen door swings open two inches in a cold draft!
    # 8 seconds of scorching original silence -> 500-seat standing roar!
    # Nadia Patel & Devon Brooks take the stage hand in hand with Daniel & all
    # 5 leads while Julian applauds standing in Row Ten completely empty-handed!
    # CLEANLY RETIRES ALL 3 SUCCESSION/OPEN-HOUSE TRIGGERS TO expired:
    #   1) trg_open_house_tech_and_premiere_crucible -> expired
    #   2) trg_shared_floor_co_directing_compact -> expired
    #   3) trg_coop_founder_succession_crucible -> expired
    # =========================================================================
    p312 = (
        "Two hours and thirty-six minutes later at ten-twenty-eight PM EDT inside St. Mark Repertory, Act Two of Daniel's The Open House hits its final turn "
        "in front of five hundred dead-still strangers. On Ewan MacAllister's Sitka spruce deck bolted over Beat One's worn white spike tape, "
        "Rafael glides level across the flush eighty-six-second ramp, Callum sets his felt-padded chair silently beside the unlatched brass-spline brick wall, "
        "and right on Cue Eighty-Four's cold amber shaft, that emergent half-clicked kitchen door swings open two inches in a live draft while Simone, Imogen, and Hannah "
        "hold eight electrifying seconds of wholly distinct, faster, fiercer silence that belongs one hundred percent to Nadia Patel and Devon Brooks before blackout detonates "
        "into a thunderous standing ovation across all five hundred crimson seats. Watching Robert Gallagher climb straight to his feet beside Naomi Delgado and Tessa Byrne "
        "while Simone pulls Nadia Patel, Devon Brooks, and Daniel onstage beside all five equal leads, I stand applauding quietly in Row Ten, Seat Four with empty hands "
        "as Greg Okafor and Claire step down the aisle beside me, and retire all three succession and premiere compacts cleanly into permanent history: "
        "\"Eight unbroken seconds off a half-clicked door neither I nor Daniel ever imagined, five hundred strangers on their feet, and not one fingerprint of mine anywhere on that wood. "
        "Listen to Robert Gallagher down in Row Four and watch Nadia Patel and Devon Brooks holding that stage beside all five equals: this house no longer needs a founder to breathe. "
        "Stamp all three remaining succession and premiere clocks fulfilled in full and permanently expired on both Equity ledgers, Claire, Greg, and Gareth: "
        "the Open House Tech-Week and Premiere Crucible, the Shared-Floor Co-Directing Compact, and our Twenty-Twenty-Eight Founder Succession Crucible. "
        "This theatre officially outlived me tonight, and I have never stood taller in my life.\""
    )

    script312 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & ROW TEN - NIGHT",
        "",
        "10:28 PM EDT / 3:28 AM BST (Sun May 7) / 9:28 PM CDT. Ewan's brass-spline panel opens to raw brick; Cue 84's amber shaft catches the half-clicked kitchen door swinging open two inches in a live draft. Eight electric seconds hold dead still before blackout explodes into a 500-seat standing ovation.",
        "",
        "GALLAGHER",
        "Eight seconds off an unlatched door swinging into raw brick! Not a single imitation of Julian Kaczmarek's cadence anywhere on that stage! That is a brand-new Broadway generation, Tessa!",
        "",
        "NAOMI",
        "Look at Simone and Callum pulling Nadia Patel, Devon Brooks, and Daniel straight into center bow beside all five equals! Lakeview needs to see this!",
        "",
        "TESSA",
        f"""And Royal Court wants Nadia Patel and Devon Brooks bringing The Open House straight onto Sloane Square's boards this October, Malcolm! {sc("M", "person_or_agent", "npc_tessa", 25, {"knowledge_gained": "Witnessed Nadia Patel and Devon Brooks's triumphant Opening Night and decided to bring The Open House to Royal Court London in October"}, "Tessa Byrne witnessed the World Premiere triumph and committed to an autumn London transfer under Patel and Brooks")}""",
        "",
        "In Row Ten, Seat Four, Julian stands applauding empty-handed beside Claire, Greg Okafor, and Gareth Price.",
        "",
        "CLAIRE",
        f"""Ten-thirty-one PM! World Premiere curtain of The Open House achieved spotless inside Split-Deck union limits, zero founder floor intervention across twenty-seven days! Open House Tech-Week and Premiere Crucible fulfilled in full and PERMANENTLY EXPIRED! {sc("N", "rule_or_effect", "trg_open_house_tech_and_premiere_crucible", 100, {"activation_status": "expired", "intensity_level": "world_premiere_curtain_triumphant_zero_founder_override"}, "The Open House World Premiere Curtain achieved spotless and crucible permanently retired", trigger_id="trg_open_house_tech_and_premiere_crucible")}""",
        "",
        "GREG",
        f"""And Nadia Patel and Devon Brooks carried their Shared-Floor Co-Directing Compact straight through Opening Night with zero appeals back to Row Four! Shared-Floor Co-Directing Compact fulfilled into permanent governance and RETIRED! {sc("N", "rule_or_effect", "trg_shared_floor_co_directing_compact", 100, {"activation_status": "expired", "intensity_level": "patel_brooks_co_directing_proven_through_world_premiere_zero_founder_appeals"}, "Shared-Floor Co-Directing Compact fulfilled cleanly through Opening Night and retired", trigger_id="trg_shared_floor_co_directing_compact")}""",
        "",
        "JULIAN",
        f"""Eight unbroken seconds off a half-clicked door neither I nor Daniel ever imagined, five hundred strangers on their feet, and not one fingerprint of mine anywhere on that wood. Listen to Robert Gallagher down in Row Four and watch Nadia Patel and Devon Brooks holding that stage beside all five equals: this house no longer needs a founder to breathe. Stamp all three remaining succession and premiere clocks fulfilled in full and permanently expired on both Equity ledgers, Claire, Greg, and Gareth: the Open House Tech-Week and Premiere Crucible, the Shared-Floor Co-Directing Compact, and our Twenty-Twenty-Eight Founder Succession Crucible. This theatre officially outlived me tonight, and I have never stood taller in my life. {sc("N", "rule_or_effect", "trg_coop_founder_succession_crucible", 100, {"activation_status": "expired", "intensity_level": "ensemble_permanently_outlived_founder_at_world_premiere_curtain"}, "2028 Ensemble Succession and Founder-Exit Crucible permanently fulfilled and retired", trigger_id="trg_coop_founder_succession_crucible")}""",
        "",
        "GARETH",
        "Countersigned in Equity UK ink beside Greg at ten-thirty-three PM! Three clocks buried cleanly tonight, Julian. Come backstage; four cities are waiting in the green room!",
    ])

    beat312 = {
        "turn_metadata": {
            "beat_id": 312,
            "scene_title": "The Open House: World Premiere Curtain",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-05-07T02:28:00Z",
            "in_world_day_label": "Saturday, May 06, 2028 - 10:28 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 36 minutes",
            "calendar_check": "Advances monotonically +2h36m from Beat 311 (Sat May 6 23:52:00Z) to Sun May 7, 2028 02:28:00Z (Sat May 6 10:28 PM EDT / Sun May 7 3:28 AM BST / 9:28 PM CDT).",
            "why_cut_here": "Cuts at peak triumph right after all three succession and World Premiere triggers retire cleanly to expired while Julian stands empty-handed in Row Ten.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel, Devon Brooks, and all five leads want indisputable independent artistic life from 500 opening-night witnesses",
                    "what_if_they_fail": "The company stays bound in public memory to Julian Kaczmarek's personal shadow",
                    "why_now": "Live Cue 84 World Premiere climax before four cities and senior critics",
                },
                "value_charge_flip": "legacy_anxiety: founder_dependence -> permanent_ensemble_sovereignty",
                "active_opposition_and_clock": "Live Opening Night silence test before Robert Gallagher and Alistair Finch with zero directorial safety net",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving an institution founded by a brilliant former manipulator can generate even sharper living art once he steps completely off the floor.",
            "pressure_and_dilemma": "With Broadway Clean-Glass ratified 19-13 and Founder Succession fulfilled permanently, what honest creative life does Julian choose next?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone bows luminous onstage meeting Julian's calm gaze back in Row Ten."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Tessa immediately commits Royal Court London to hosting The Open House in October."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads share one flat center bow pulling Nadia, Devon, and Daniel onstage beside them."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "expired_explicitly", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Fulfilled permanently at World Premiere Curtain and cleanly retired to expired."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "expired_explicitly", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Fulfilled through Opening Night with zero founder appeals and cleanly retired to expired."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "expired_explicitly", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "World Premiere achieved spotless inside Split-Deck union limits and cleanly retired to expired."},
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": ["Nadia Patel and Devon Brooks delivered an original Broadway triumph completely free of Julian", "Robert Gallagher stood immediately applauding Cue 84"],
                    "falsely_believes": ["Julian will probably take a lucrative commercial directing offer on West 46th Street next autumn"],
                    "hides": ["Fierce transatlantic pride seeing her Beat 255 challenge blossom into Broadway lightning"],
                    "must_not_know": ["That Julian is writing his own brand-new original play on Grove Street to submit blind"],
                    "nested_tom": ["Tessa believes Sir Malcolm is already calculating Royal Court's October transfer dates"],
                },
                "npc_claire": {
                    "knows": ["All three succession and Open House triggers closed spotless at 10:33 PM", "Zero director notes left Row Ten across 27 days"],
                    "falsely_believes": ["Her hardest stage-management challenge of the year is finished"],
                    "hides": ["Rare misty warmth looking down at Nadia and Devon bowing onstage"],
                    "must_not_know": ["That Julian will drop an unmarked blind manuscript onto her reading tray in June"],
                    "nested_tom": ["Claire believes Julian finally looks completely unburdened"],
                },
            },
            "cause_and_effect": "Beat 311 launched World Premiere curtain with Julian seated empty-handed in Row Ten -> Because Nadia Patel and Devon Brooks's emergent Cue 84 half-clicked door captivates 500 witnesses on wholly distinct rhythm, the ensemble proves permanently it outlives its founder -> Irreversible consequence: all three succession and premiere triggers retire cleanly to expired, leaving only the three foundational Series vows.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gallagher",
                    "obvious_cliche_reaction": "Turns back to Row Ten to praise Julian's mentoring genius.",
                    "original_chosen_reaction": "Explicitly celebrates that zero imitation of Julian Kaczmarek's cadence exists onstage, crowning a brand-new generation.",
                    "new_light_reframe": "Gives Nadia and Devon total artistic authorship in front of the entire theatre world.",
                    "voice_fingerprint_check": "Sharp, unsentimental critical acuity belongs uniquely to Robert Gallagher.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected lightness standing in Row Ten realizing his ego took zero bruise from not being needed onstage.",
                    "whole_life_pressure": "Four cities of friends are heading backstage into the green room in five minutes.",
                    "sensory_perceptions": {
                        "sight": "Nadia Patel, Devon Brooks, Daniel, and all five leads linked in one bright line across Ewan's spruce.",
                        "hearing": "Five hundred people roaring straight through St. Mark's plaster ceiling.",
                        "touch_and_kinesthetics": "Warm applause stinging his empty palms cleanly.",
                        "smell": "Warm amber stage lamps and pine dust.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 48 unplugging the row-ten god-mic for the first time in November 2026."],
                    "emotions": {"surface_emotion": "radiant_founder_release_pride", "hidden_underlying_emotion": "quiet_thrill_knowing_his_own_new_pages_wait_at_grove_street"},
                    "needs": ["Celebrate Nadia, Devon, Daniel, and the full ensemble backstage without stealing a second of spotlight"],
                    "intentions": "Walk backstage beside Claire, Greg, and Gareth to toast four cities in the green room.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Pure artistic exhilaration planning Royal Court's October transfer before curtain applause even fades.",
                    "whole_life_pressure": "Needs to email Royal Court's autumn scheduling desk before her Monday return flight.",
                    "sensory_perceptions": {
                        "sight": "Robert Gallagher standing instantly beside Naomi Delgado in Row Four.",
                        "hearing": "Sir Malcolm laughing aloud over the ovation.",
                        "touch_and_kinesthetics": "Playbill gripped warm against her wool sleeve.",
                        "smell": "Broadway velvet and spring air.",
                        "taste": "Dry champagne waiting backstage.",
                    },
                    "triggered_memories": ["Beat 128 standing beneath Royal Court's ghost light launching the Co-Op Charter."],
                    "emotions": {"surface_emotion": "fierce_transatlantic_delight", "hidden_underlying_emotion": "deep_affection_for_julian_honoring_his_word_to_the_letter"},
                    "needs": ["Tell Nadia Patel and Devon Brooks tonight that Sloane Square wants them in October"],
                    "intentions": "Head backstage with Sir Malcolm, Harriet, and Naomi Delgado to toast the new co-directors.",
                    "internal_monologue": "That half-clicked door nearly lifted me off my velvet chair. Put Nadia Patel and Devon Brooks on Sloane Square's boards this October and London will talk about nothing else all winter.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_devon_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Pure stunned Brooklyn adrenaline taking his first Broadway Opening Night bow beside Nadia Patel.",
                    "whole_life_pressure": "His sister and nephews from Bed-Stuy are cheering loud from the balcony.",
                    "sensory_perceptions": {"sight": "Five hundred standing silhouettes glowing beneath rising house chandeliers.", "hearing": "Simone squeezing his fingers beside Callum and Imogen.", "touch_and_kinesthetics": "Warm Sitka spruce solid beneath his boots.", "smell": "Stage wood and hot gel warmth.", "taste": "Dry adrenaline."},
                    "triggered_memories": ["Beat 263 refusing to step into St. Mark unless Julian stayed out of the room."],
                    "emotions": {"surface_emotion": "blazing_earned_triumph", "hidden_underlying_emotion": "quiet_respect_spotting_julian_standing_empty_handed_in_row_ten"},
                    "needs": ["Hug Nadia, his family, and all five leads in the green room"],
                    "intentions": "Walk offstage hand in hand with Nadia Patel straight into the green room.",
                    "internal_monologue": "Five hundred people stood up off our half-clicked door, and Julian never stepped past Row Ten once. Damn right Clause Four worked.",
                    "offscreen_activity": "Takes the final World Premiere bow onstage beside Nadia Patel, Daniel, and all five equal leads.",
                },
            ],
        },
        "screenplay_beat": {"script": script312},
        "player_handoff": {
            "active_dilemma": "All three succession and premiere triggers are permanently retired; four cities of artists, union leaders, and rivals gather backstage in St. Mark's green room to toast the new generation.",
            "prompt": "Step forward one hour and seven minutes to 11:35 PM EDT inside St. Mark Repertory's green room.",
        },
    }

    return [(p309, beat309), (p310, beat310), (p311, beat311), (p312, beat312)]


def build_chunk_22_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 313-316: Four Cities in the Green Room, Eighty-Two Pages and an Autumn Offer, Grove Street One Hundred Six Pages, Before the Envelopes."""

    # =========================================================================
    # BEAT 313: Sun May 7, 2028 - 03:35:00Z (Sat May 6 11:35 PM EDT / Sun May 7 4:35 AM BST)
    # St. Mark Repertory - Green Room.
    # Unsentimental HBO post-premiere gathering uniting the full 5-season
    # ensemble: Naomi Delgado (affirming her thriving Chicago storefront flight
    # home tomorrow evening, hugging Imogen as true equals!), Tessa & Sir
    # Malcolm & Gareth locking Royal Court October transfer for Nadia & Devon,
    # Ewan MacAllister setting his twin 15.7/15.6 dB brass pins beside Claire's
    # ledger, Peter Halvorsen saluting Nadia, and Alistair Finch pausing at the
    # doorway offering Evelyn a sharp June Tony wager before walking back across
    # Shubert Alley wholly unreformed!
    # =========================================================================
    p313 = (
        "One hour and seven minutes later at eleven-thirty-five PM EDT inside St. Mark's crowded, paper-cup green room, "
        "every face from five seasons gathers without a shred of glossy Broadway pretense: Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, "
        "Daniel, Claire, Martha Rosen, Greg Okafor, Nadia Patel, Devon Brooks, Ewan MacAllister, Clive Henshaw, Priya Subramanian, Tessa Byrne, "
        "Sir Malcolm Aldridge, Gareth Price, Harriet Benton, Peter Halvorsen, and Naomi Delgado clinking paper cups of cider with Imogen before tomorrow night's flight back to her thriving Chicago storefront. "
        "Listening warmly as Tessa and Sir Malcolm invite Nadia and Devon to bring The Open House straight onto Royal Court's Sloane Square stage in October, "
        "Peter Halvorsen salutes his former Associate Director cleanly, Ewan lays his twin brass focus pins silent beside Claire's ledger, and Alistair Finch pauses dryly "
        "in the doorway admitting that Cue Eighty-Four's unlatched door genuinely unsettled Row Nine before challenging Martha and Evelyn to a sporting June Tony wager across Shubert Alley, "
        "I raise a plain paper cup from the corner without stepping into center floor: "
        "\"Save your Mayfair champagne wager for Radio City, Alistair; watching you admit a twenty-six-year-old's unlatched kitchen door startled Row Nine is worth twice a bottle. "
        "Naomi, fly home safe to Lakeview tomorrow evening knowing Chicago built half the spine inside this building; Tessa, Sir Malcolm, Harriet, and Gareth, "
        "putting Nadia Patel and Devon Brooks onto Sloane Square's boards this October proves our Charter belongs to the next decade, not to me. "
        "Ewan, leave those twin brass pins right beside Claire's unlocked ledger where everyone sees what honest metal actually builds. "
        "Drink up, everybody; tomorrow is Sunday dark-day eve and June waits right around the corner.\""
    )

    script313 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - NIGHT",
        "",
        "11:35 PM EDT / 4:35 AM BST (Sun May 7) / 10:35 PM CDT. Warm bulbs light paper cider cups and battered couches. Ewan MacAllister sets his twin 15.7 and 15.6 dB brass lock pins silent beside Claire's unlocked ledger as Naomi Delgado links arms with Imogen Adeyemi.",
        "",
        "NAOMI",
        "My return flight back to O'Hare leaves tomorrow at six-forty, Imogen: summer tech opens at my Chicago storefront Tuesday morning! Still, watching you, Simone, Hannah, Rafael, and Callum tear the roof off Beat One's spike tape tonight will keep Lakeview warm all year!",
        "",
        "IMOGEN",
        "Next time we bring The Open House west to Chicago, Director Delgado, you better save us five chairs on Southport Avenue!",
        "",
        "Tessa Byrne raises a paper cup squarely toward Nadia Patel and Devon Brooks beside Sir Malcolm, Harriet Benton, and Gareth Price.",
        "",
        "TESSA",
        "Official transatlantic offer on open Equity minutes, Nadia and Devon: Royal Court Downstairs wants The Open House for ten weeks starting this October, followed by Harriet's South Bank transfer, with full Clean-Glass cinema rights under Ewan's brass pins!",
        "",
        "HALVORSEN",
        f"""Take it, Nadia! Watching my former Associate Director open on Broadway and book Sloane Square in the same evening beats any review I have ever read! {sc("M", "person_or_agent", "npc_halvorsen", 25, {"emotional": "fierce_historic_trans_thames_solidarity -> warm_generous_mentor_pride"}, "Peter Halvorsen warmly celebrated Nadia Patel's Broadway Opening Night and London transfer offer")}""",
        "",
        "At the brick doorway, Alistair Finch leans lightly in his dark cashmere coat beside Evelyn Cho, wicked Mayfair glint intact.",
        "",
        "ALISTAIR",
        "Credit where due, Miss Patel and Mr. Brooks: that unlatched door swinging into raw brick actually stopped my pulse in Row Nine. Do not get comfortable, Martha; come June eleventh at Radio City, Hargrave still intends to take Best Direction and Leading Actor straight across Forty-Fifth Street!",
        "",
        "EWAN",
        "Fair fight on Tony night, Alistair! Two Scottish brass pins locked both your houses clean under sixteen decibels, and not one click of old vanity left anywhere on the deck!",
        "",
        "JULIAN",
        f"""Save your Mayfair champagne wager for Radio City, Alistair; watching you admit a twenty-six-year-old's unlatched kitchen door startled Row Nine is worth twice a bottle. Naomi, fly home safe to Lakeview tomorrow evening knowing Chicago built half the spine inside this building; Tessa, Sir Malcolm, Harriet, and Gareth, putting Nadia Patel and Devon Brooks onto Sloane Square's boards this October proves our Charter belongs to the next decade, not to me. Ewan, leave those twin brass pins right beside Claire's unlocked ledger where everyone sees what honest metal actually builds. Drink up, everybody; tomorrow is Sunday dark-day eve and June waits right around the corner. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "radiant_founder_release_pride -> deeply_settled_four_city_belonging"}, "Julian toasted four cities from the corner without claiming center floor")}""",
        "",
        "RAFAEL",
        "To Nadia, Devon, Daniel, and four cities! And Alistair, Callum is still beating your guy in June!",
    ])

    beat313 = {
        "turn_metadata": {
            "beat_id": 313,
            "scene_title": "Four Cities in the Green Room",
            "location_id": "loc_st_mark_green_room",
            "in_world_timestamp": "2028-05-07T03:35:00Z",
            "in_world_day_label": "Saturday, May 06, 2028 - 11:35 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 7 minutes",
            "calendar_check": "Advances monotonically +1h07m from Beat 312 (Sun May 7 02:28:00Z) to Sun May 7, 2028 03:35:00Z (Sat May 6 11:35 PM EDT / Sun May 7 4:35 AM BST / 10:35 PM CDT).",
            "why_cut_here": "Cuts on Rafael's laughing Radio City wager with Alistair Finch, bridging cleanly across one week of reviews into Sunday May 14.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa Byrne wants Nadia Patel and Devon Brooks to commit The Open House to Royal Court London in October while Naomi protects her Chicago home",
                    "what_if_they_fail": "The transatlantic Co-Op becomes a one-season nostalgia act instead of a living multi-generational bridge",
                    "why_now": "All four cities are physically in one room for 24 hours right after World Premiere bows",
                },
                "value_charge_flip": "transatlantic_coalition: crisis_alliance -> living_multi_generational_guild",
                "active_opposition_and_clock": "Alistair Finch's sharp June 11 Radio City rivalry across Shubert Alley keeping competitive edge alive",
                "someone_behaves_badly": "Alistair Finch uses Opening Night's green-room toast to playfully remind Martha that Hargrave still expects to beat St. Mark in Direction and Leading Actor at Radio City.",
            },
            "core_problem": "Honoring every ally's separate home (Chicago, London, Glasgow, Brooklyn) without pulling everyone into one founder's orbit.",
            "pressure_and_dilemma": "Now that the company has its own directors and autumn transfer, what happens when Broadway producers come knocking on Julian's door next week?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone shares warm glances with Julian across the crowded room without stage games."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Tessa offers Royal Court October transfer to Nadia Patel and Devon Brooks under open Charter bylaws."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Naomi Delgado and Imogen Adeyemi toast as complete artistic peers while Rafael backs Callum for June."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["She flies back to her thriving Chicago storefront tomorrow at 6:40 PM", "Royal Court offered Nadia and Devon October transfer", "Imogen invited her to host future Chicago exchanges"],
                    "falsely_believes": ["Julian will probably announce a new London directing project next month"],
                    "hides": ["Full-hearted warmth seeing both her Chicago life and her Broadway family thriving side by side"],
                    "must_not_know": ["That Julian is writing an original play to submit blind to her and Nadia's reading pool"],
                    "nested_tom": ["Naomi believes Imogen truly loved hearing she never tried to reclaim her old seat"],
                },
                "npc_halvorsen": {
                    "knows": ["Nadia Patel won a Broadway triumph and an immediate Royal Court offer", "Alistair just wagered on Hargrave beating St. Mark for Best Direction in June"],
                    "falsely_believes": ["Julian still secretly wants to win Best Direction on June 11"],
                    "hides": ["Genuine, ungrudging admiration for both Julian and Nadia"],
                    "must_not_know": ["That Peter himself will actually win Best Direction over Julian at Radio City"],
                    "nested_tom": ["Halvorsen believes Alistair had the best night of his life sitting in Row Nine"],
                },
            },
            "cause_and_effect": "Beat 312 proved The Open House stands independently -> Because all four cities gather backstage right after curtain, Royal Court books Nadia and Devon for October while Naomi affirms her permanent Chicago storefront -> Irreversible consequence: the Transatlantic Co-Op enters Year Two's autumn horizon completely free of Julian's chair.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Offers to move back to New York to join the next season.",
                    "original_chosen_reaction": "Happily cites her 6:40 PM flight home for Tuesday tech at her thriving Lakeview storefront while inviting Imogen west.",
                    "new_light_reframe": "Protects Naomi's permanent Chicago triumph with zero erasure.",
                    "voice_fingerprint_check": "Grounded, radiant Chicago storefront pride belongs solely to Naomi Delgado.",
                },
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Gives a poetic speech about craftsmanship.",
                    "original_chosen_reaction": "Sets his twin brass lock pins down dryly beside Claire's ledger contrasting honest brass against Beat 1's old vanity.",
                    "new_light_reframe": "Pays off the entire brass motif across 313 beats in one crisp Scottish sentence.",
                    "voice_fingerprint_check": "Blunt, salty Clydeside craftsmanship belongs uniquely to Ewan MacAllister.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet contentment standing at the edge of the room watching four cities talk across each other without looking to him once.",
                    "whole_life_pressure": "Quiet Sunday morning coffee on Grove Street waits in ten hours before heading back to page forty-seven.",
                    "sensory_perceptions": {
                        "sight": "Ewan's twin gleaming brass pins resting silent beside Claire's open Equity ledger.",
                        "hearing": "Imogen and Naomi's overlapping Manchester and Chicago laughter.",
                        "touch_and_kinesthetics": "Cool paper cider cup in his hand.",
                        "smell": "Apple cider, backstage timber, and rain off West 44th Street.",
                        "taste": "Crisp dry cider.",
                    },
                    "triggered_memories": ["Beat 4 letting the tarnished brass lighter clink onto the freight-elevator steel shelf."],
                    "emotions": {"surface_emotion": "deeply_settled_four_city_belonging", "hidden_underlying_emotion": "quiet_amusement_realizing_he_is_no_longer_the_sun_of_this_room"},
                    "needs": ["Enjoy the evening quietly and walk Simone home to Grove Street once the crowd thins"],
                    "intentions": "Toast Nadia, Devon, Naomi, and London cleanly without making a farewell speech.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely delighted competitive streak sparked by both 19-13 Clean-Glass profit and Cue 84's craft.",
                    "whole_life_pressure": "His car to the Carlyle is idling outside Shubert Alley.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho laughing coolly beside Martha Rosen over paper cups.",
                        "hearing": "Rafael teasing him straight across the room about Callum winning June.",
                        "touch_and_kinesthetics": "Warm cashmere collar upturned against May mist.",
                        "smell": "Stage dust and cider.",
                        "taste": "Nothing yet; saving his claret for the Carlyle.",
                    },
                    "triggered_memories": ["Beat 70 waiting beside St. Mark's freight elevator offering $300K to kill Hannah's charter."],
                    "emotions": {"surface_emotion": "wicked_sporting_rivalry", "hidden_underlying_emotion": "rare_ungrudging_admiration_for_nadia_and_julian"},
                    "needs": ["Keep his Mayfair edge intact while saluting an extraordinary night"],
                    "intentions": "Walk back across Shubert Alley with Evelyn Cho planning June's campaign.",
                    "internal_monologue": "I tried to buy them out beside that freight lift eighteen months ago, and instead they dragged me into making twice the money on Clean-Glass. Still, Peter is taking Best Direction in June.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp journalist momentum typing her Sunday Arts feature at her desk while Robert Gallagher files his five-star rave.",
                    "whole_life_pressure": "Copy desk locks Sunday Arts front page at 1:00 AM sharp.",
                    "sensory_perceptions": {"sight": "Her headline glowing crisp: 'Nineteen to Thirteen: How Clean-Glass Rewrote Broadway.'", "hearing": "Keyboard clatter in a quiet Midtown newsroom.", "touch_and_kinesthetics": "Warm coffee mug beside her left elbow.", "smell": "Newsroom paper and stale coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 34 sitting across four chairs in St. Mark's mezzanine watching Julian admit vanity on tape."],
                    "emotions": {"surface_emotion": "energized_investigative_clarity", "hidden_underlying_emotion": "quiet_respect_covering_an_arc_that_actually_stayed_honest"},
                    "needs": ["File her 2,200-word Sunday Arts feature before the 1:00 AM lock"],
                    "intentions": "Pair her 19-13 Broadway Master Contract piece directly beside Robert Gallagher's five-star Open House review.",
                    "internal_monologue": "Eighteen months ago I walked into St. Mark expecting a tidy Svengali takedown. Tonight I am filing the biggest Broadway labor shift in fifty years beside a premiere the founder watched from Row Ten.",
                    "offscreen_activity": "Files her front-page New York Times Sunday Arts feature on Broadway's 19-13 Clean-Glass ratification.",
                },
            ],
        },
        "screenplay_beat": {"script": script313},
        "player_handoff": {
            "active_dilemma": "One week later, five-star reviews and booming box office bring a lucrative commercial Broadway directing offer straight onto St. Mark's walnut mezzanine table while your own handwritten pages pass eighty.",
            "prompt": "Step forward one week to Sunday afternoon, May 14, at 2:30 PM EDT inside St. Mark's mezzanine lounge.",
        },
    }

    # =========================================================================
    # BEAT 314: Sun May 14, 2028 - 18:30:00Z (2:30 PM EDT / 7:30 PM BST / 1:30 PM CDT)
    # St. Mark Mezzanine Lounge.
    # One week post-premiere! Robert Gallagher's 5-star rave ("A Company That
    # Outlived Its Architect") and Nadia Osei's 19-13 Clean-Glass feature sit on
    # the walnut table beside Martha's Week Ten ledger (98.4% Homecoming + 97.9%
    # Open House repertory, zero debt!).
    # Genuine choice/friction: Martha & Evelyn Cho pitch Julian a massive autumn
    # commercial revival directing contract at Astor Theatre (Clean-Glass terms,
    # huge fee!). Daniel watches Julian closely. Julian declines politely in
    # daylight and reveals his own brand-new handwritten play (82 pages!) to
    # submit blind to Nadia, Devon, Tessa, and Naomi's open reading pool!
    # =========================================================================
    p314 = (
        "Seven days and fourteen hours and fifty-five minutes later on Sunday afternoon, May 14, 2028 at two-thirty PM EDT inside St. Mark's sunlit mezzanine lounge, "
        "Robert Gallagher's five-star New York Times rave titled 'A Company That Outlived Its Architect' lies beside Nadia Osei's front-page nineteen-to-thirteen Clean-Glass feature "
        "and Martha Rosen's audited Week Ten ledger showing Homecoming at ninety-eight-point-four percent and The Open House at ninety-seven-point-nine percent with zero debt. "
        "Right as Martha slides an embossed autumn directing offer from Evelyn Cho's Astor Theatre across the walnut grain, full Clean-Glass residuals, top commercial fee, "
        "inviting me straight back into a Broadway director's chair for October, Daniel glances across the coffee mugs reading my stillness before I speak a single word, "
        "and Martha snaps mildly annoyed asking why on earth a Tony-nominated director would turn down a clean commercial flagship house. "
        "Setting Evelyn's embossed folder politely back beside Martha's teacup without vanity or mystery, I tell Martha, Daniel, and Simone straight what is growing on Grove Street: "
        "\"Thank Evelyn Cho personally for me, Martha, because an Astor Theatre Clean-Glass revival is the highest compliment a landlord on Forty-Fifth Street can pay. "
        "I am turning it down cleanly today, and not out of noble modesty either. "
        "Since April tenth I have been waking up at six AM on Grove Street writing my own original play from scratch with zero psychological tricks and zero shortcuts; "
        "it hit eighty-two penciled pages this morning, and I am finishing the draft before Radio City next month. "
        "Once it is finished, I am stripping my name off the cover and dropping it blind into Nadia, Devon, Tessa, and Naomi's open autumn reading pool like any ordinary beginner. "
        "If it holds water, it earns a table; if it falls flat, I rewrite page one.\""
    )

    script314 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "2:30 PM EDT / 7:30 PM BST / 1:30 PM CDT. Sunday sun brightens Robert Gallagher's five-star review ('A Company That Outlived Its Architect'), Nadia Osei's 19-13 feature, and Martha's Week Ten ledger before Julian, Simone, Daniel, and Martha.",
        "",
        "MARTHA",
        f"""Week Ten audited clean, everybody: Homecoming ninety-eight-point-four percent, The Open House ninety-seven-point-nine percent off Gallagher's five stars, zero debt, Year Two Charter roaring! Now open this cream folder, Julian: Evelyn Cho wants you directing an October revival at Astor Theatre under full Clean-Glass terms, top Broadway commercial fee, zero League strings! {sc("W", "group_or_faction", "grp_production_equity", 25, {"resources": "week_ten_98_4pct_homecoming_and_97_9pct_open_house_repertory_zero_debt"}, "St. Mark hit 98.4% Homecoming and 97.9% Open House repertory off Gallagher's five-star review")}""",
        "",
        "Julian leaves the cream folder closed on the walnut grain. Daniel studies Julian's calm face, a slow, dry grin tugging the corner of his mouth.",
        "",
        "DANIEL",
        "Wait a second, Martha. Look at his hands: he is not even reading Evelyn's fee page. Something else is sitting on his table downtown, is it not, Simone?",
        "",
        "MARTHA",
        "Oh, do not play mysterious at two-thirty on a Sunday, Julian! You just earned a Tony nomination for Direction, Evelyn Cho handed you the cleanest commercial house on Forty-Fifth Street, and you are staring at a closed folder! Tell me you are not turning down Astor Theatre out of guilt!",
        "",
        "JULIAN",
        f"""Thank Evelyn Cho personally for me, Martha, because an Astor Theatre Clean-Glass revival is the highest compliment a landlord on Forty-Fifth Street can pay. I am turning it down cleanly today, and not out of noble modesty either. Since April tenth I have been waking up at six AM on Grove Street writing my own original play from scratch with zero psychological tricks and zero shortcuts; it hit eighty-two penciled pages this morning, and I am finishing the draft before Radio City next month. Once it is finished, I am stripping my name off the cover and dropping it blind into Nadia, Devon, Tessa, and Naomi's open autumn reading pool like any ordinary beginner. If it holds water, it earns a table; if it falls flat, I rewrite page one. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "deeply_settled_four_city_belonging -> serene_beginner_playwright_clarity"}, "Julian declined Evelyn Cho's lucrative Astor Theatre directing offer to finish his 82-page original play for blind submission")}""",
        "",
        "Silence holds for three sharp beats. Then Daniel lets out a genuine, startled bark of laughter, pulling his red pen out purely to tap it once against Julian's coffee saucer.",
        "",
        "DANIEL",
        f"""Eighty-two handwritten pages submitted blind to Nadia, Devon, Tessa, and Naomi?! God help you, Kaczmarek: welcome to the wrong side of Row Four! When you hit page ninety and want to throw it down an air shaft, buy me black coffee! {sc("M", "person_or_agent", "npc_daniel", 25, {"knowledge_gained": "Learned Julian wrote 82 pages of a brand-new original play to submit blind to the Co-Op reading pool"}, "Daniel welcomed Julian warmly into playwright vulnerability with dry humor")}""",
        "",
        "MARTHA",
        "Fine! Keep your eighty-two yellow pages, you stubborn madman! I will tell Evelyn Cho to call Peter Halvorsen or Nadia Patel's shortlist instead. Honestly, Simone, look what you did to my former Svengali!",
        "",
        "SIMONE",
        "I did not write a single syllable of those eighty-two pages, Martha. He finally stopped needing to own the room, and the lines just walked in on their own.",
    ])

    beat314 = {
        "turn_metadata": {
            "beat_id": 314,
            "scene_title": "Eighty-Two Pages and an Autumn Offer",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-05-14T18:30:00Z",
            "in_world_day_label": "Sunday, May 14, 2028 - 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "7 days 14 hours 55 minutes",
            "calendar_check": "Advances monotonically +7d14h55m from Beat 313 (Sun May 7 03:35:00Z) to Sun May 14, 2028 18:30:00Z (2:30 PM EDT / 7:30 PM BST / 1:30 PM CDT).",
            "why_cut_here": "Cuts cleanly on Simone's quiet recognition after Julian turns down commercial directing prestige in daylight to become a blind-submission beginner playwright.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha Rosen wants Julian to accept Evelyn Cho's prestigious Clean-Glass directing contract at Astor Theatre",
                    "what_if_they_fail": "Martha loses a guaranteed autumn hit director; Julian risks his old status reflex pulling him right back into the chair",
                    "why_now": "One week post-premiere off Gallagher's five-star rave as autumn Broadway slots lock",
                },
                "value_charge_flip": "vocation: former_svengali_director -> unarmored_beginner_playwright",
                "active_opposition_and_clock": "Real temptation of an easy, clean commercial payday vs. finishing his raw original manuscript before June 11 Tony Sunday",
                "someone_behaves_badly": "Martha snaps impatiently accusing Julian of playing noble martyr before hearing the real creative reason he is saying no.",
            },
            "core_problem": "Letting go of a mastered high-status identity even when the world offers it back on ethically clean terms.",
            "pressure_and_dilemma": "Take a guaranteed lucrative Broadway directing return at Astor Theatre, or stay vulnerable on page 82 with zero guarantee anyone picks up a blind manuscript?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone honors Julian's creative privacy until he names his 82 pages aloud himself."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week Ten dual repertory hits 98.4% and 97.9% completely debt-free."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads thrive in balanced dual-bill repertory heading toward June 11 Tonys."},
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": ["Julian turned down Evelyn Cho's Astor Theatre directing contract", "Julian has written 82 penciled pages of an original play to submit blind to Nadia, Devon, Tessa, and Naomi"],
                    "falsely_believes": ["Julian will ask him to edit the draft before submitting it blind"],
                    "hides": ["Genuine brotherly warmth realizing Beat 1's adversary chose the hardest, humblest chair in theatre"],
                    "must_not_know": ["What Julian's play is titled (The Empty Table) or that it will finish at 106 pages on June 10"],
                    "nested_tom": ["Daniel believes Martha secretly admires Julian twice as much for turning down easy money"],
                },
                "npc_martha": {
                    "knows": ["Homecoming hit 98.4% and The Open House hit 97.9%", "Julian declined Evelyn Cho's autumn Astor Theatre offer to write from scratch"],
                    "falsely_believes": ["Evelyn Cho will stay disappointed when Julian passes"],
                    "hides": ["Unexpected tenderness seeing Julian choose authentic craft over status"],
                    "must_not_know": ["That Evelyn Cho will execute Broadway's third Clean-Glass rider at Astor Theatre anyway before Tony night"],
                    "nested_tom": ["Martha believes Daniel is genuinely thrilled to watch Julian sweat over page ninety"],
                },
            },
            "cause_and_effect": "Beat 313 established multi-generational succession -> Because Gallagher's rave brings Evelyn Cho's lucrative directing offer, Julian faces one final test of whether he truly outgrew the director's chair and chooses his 82-page original play -> Irreversible consequence: Julian enters June's Tony weekend fully committed to his new vocation as an unprivileged blind-submission writer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Offers solemn mentoring advice about the craft of playwriting.",
                    "original_chosen_reaction": "Laughs aloud welcoming Julian to the wrong side of Row Four and warns him about wanting to throw page ninety down an air shaft.",
                    "new_light_reframe": "Turns their Beat 1 rivalry into the series' warmest full-circle peer bond.",
                    "voice_fingerprint_check": "Wry, battle-tested playwright gallows humor belongs uniquely to Daniel.",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Piously praises Julian's artistic purity.",
                    "original_chosen_reaction": "Groans like a real Broadway producer watching a surefire commercial fee walk away, then immediately pivots to Evelyn's shortlist.",
                    "new_light_reframe": "Keeps Martha 100% crisp, practical, and authentic.",
                    "voice_fingerprint_check": "Brisk, unsentimental Broadway producer practicality belongs solely to Martha Rosen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected calm feeling zero pull when Evelyn Cho's prestigious directing folder sat right under his fingers.",
                    "whole_life_pressure": "Twenty-eight days until Tony Awards Sunday; wants the first complete draft finished before June 11.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's five-star headline glowing in Sunday light beside Daniel's amused grin.",
                        "hearing": "Martha's blunt laugh snapping across walnut.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting steady against his palm.",
                        "smell": "Newsprint, hot tea, and warm May rain outside West 44th.",
                        "taste": "Clean black tea.",
                    },
                    "triggered_memories": ["Beat 292 staring at four penciled pages at dawn terrified they might be terrible."],
                    "emotions": {"surface_emotion": "serene_beginner_playwright_clarity", "hidden_underlying_emotion": "quiet_delight_hearing_daniel_tap_his_red_pen_in_solidarity"},
                    "needs": ["Finish the first complete handwritten draft cleanly over the next four weeks"],
                    "intentions": "Walk downtown with Simone after tea and keep his 6 AM Grove Street writing hours sacred.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, surprised fondness realizing how far both of them have traveled since November 2026.",
                    "whole_life_pressure": "Needs to pick up his Tony suit from the Brooklyn tailor before Memorial Day.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty fingers resting beside Evelyn Cho's unopened cream folder.",
                        "hearing": "Simone's quiet, luminous voice explaining how the lines walked in on their own.",
                        "touch_and_kinesthetics": "Familiar red pen balanced lightly between two fingers.",
                        "smell": "Sunday newsprint and black coffee.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Beat 1 snapping his red pen onto his legal pad furious at Julian's brass lighter."],
                    "emotions": {"surface_emotion": "amused_peer_solidarity", "hidden_underlying_emotion": "profound_respect_for_a_former_rival_starting_from_zero"},
                    "needs": ["Celebrate Week Ten and let Julian wrestle with page ninety honestly"],
                    "intentions": "Finish his coffee and check in briefly with Nadia and Devon before Sunday matinee.",
                    "internal_monologue": "Eighty-two pages submitted blind with his name stripped off. Nineteen months ago I would have bet my Brooklyn mortgage he would never let go of a single spotlight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Brisk commercial energy finalizing Astor Theatre's own autumn Clean-Glass rider with Greg Okafor and Clive Henshaw.",
                    "whole_life_pressure": "Closing autumn booking calendars across both Astor and Mansfield before June.",
                    "sensory_perceptions": {"sight": "Draft Clean-Glass Rider #3 sitting clean on her Astor desk.", "hearing": "Midtown Sunday traffic humming past her office glass.", "touch_and_kinesthetics": "Warm fountain pen rolling across her desk pad.", "smell": "Fresh bond paper and green tea.", "taste": "Warm oolong."},
                    "triggered_memories": ["Beat 310 shaking Samuel Roth's hand as 19-13 carried Federal Plaza."],
                    "emotions": {"surface_emotion": "focused_commercial_momentum", "hidden_underlying_emotion": "quiet_pride_making_astor_broadways_third_clean_glass_house"},
                    "needs": ["Execute Astor Theatre's live Clean-Glass rider cleanly before June 11 Tony night"],
                    "intentions": "Finalize her Clean-Glass terms with Equity US regardless of who directs her October revival.",
                    "internal_monologue": "If Julian passes on Astor, I still have Nadia Patel's shortlist and full Clean-Glass cinema financing. Astor signs its rider before Tony Sunday either way.",
                    "offscreen_activity": "Prepares Astor Theatre's Clean-Glass contract rider with Equity US counsel to become Broadway's third Clean-Glass house.",
                },
            ],
        },
        "screenplay_beat": {"script": script314},
        "player_handoff": {
            "active_dilemma": "Four weeks later on the eve of the 2028 Tony Awards, your handwritten first draft reaches page 106 beside Beat 64's brass key on Grove Street.",
            "prompt": "Step forward four weeks to Saturday night, June 10, at 10:15 PM EDT inside Simone's Grove Street walk-up on Tony Awards Eve.",
        },
    }

    # =========================================================================
    # BEAT 315: Sun Jun 11, 2028 - 02:15:00Z (Sat Jun 10 10:15 PM EDT / Sun Jun 11 3:15 AM BST)
    # Simone's Grove Street Walk-Up - TONY AWARDS EVE!
    # Intimate Sequence #2 (50% non-graphic soft-erotic / 50% crisp HBO FADE TO BLACK).
    # Phones dark beside Beat 64's lone brass key in the stoneware dish AND
    # Julian's finished 106-page handwritten first draft titled in pencil:
    # 'THE EMPTY TABLE' (echoing Beat 299's raw lines!).
    # Simone honors it without peeking; confesses her calm peace walking into
    # Radio City tomorrow knowing her worth does not live inside an envelope.
    # Unhurried, deeply earned adult intimacy -> crisp HBO FADE TO BLACK.
    # =========================================================================
    p315 = (
        "Twenty-seven days and seven hours and forty-five minutes later on Saturday night, June 10, 2028 at ten-fifteen PM EDT inside Simone's fourth-floor "
        "Grove Street walk-up on the eve of the Tony Awards, I switch both our phones completely dark beside Beat Sixty-Four's lone brass key in the stoneware dish "
        "under one low amber lamp where my finished hundred-six-page handwritten draft now rests bound with plain twine, titled simply in pencil on the cover sheet: "
        "THE EMPTY TABLE. Watching Simone step out from the open June window in a warm ivory silk slip dress, resting her fingertips softly against the twine without lifting a single page "
        "as she tells me quietly how strangely steady she feels walking into Radio City tomorrow beside Rafael, Imogen, Hannah, and Callum whether her name leaves an envelope or not, "
        "I cross the worn oak boards completely unarmored under our Offstage Parity Rule and answer her straight: "
        "\"Both phones dark beside Beat Sixty-Four's key, zero Radio City odds or seating charts past that latch tonight. "
        "One hundred six penciled pages finished at seven-forty this morning, Simone, zero brass clicks, zero borrowed wounds, and zero illusion that a title guarantees a single production. "
        "And listen to what you just said out loud on Tony Eve: nineteen months ago you told me on my Hell's Kitchen floor you wanted to know whether I could survive ordinary quiet when nobody was performing. "
        "Standing in this yellow lamplight beside you tonight, Radio City tomorrow feels like weather outside the glass. "
        "Leave the envelopes in Midtown and stay right here with me until sunrise.\""
    )

    script315 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:15 PM EDT / 3:15 AM BST (Sun Jun 11). Warm June breeze moves sheer curtains over West Village brick. One amber lamp glows beside Beat 64's lone brass key, two dark phones, and Julian's twine-bound 106-page handwritten draft penciled 'THE EMPTY TABLE.' Simone touches the twine lightly in warm ivory silk.",
        "",
        "SIMONE",
        f"""One hundred six pages tied with kitchen twine, Julian, and I will not peek at page one until you hand it over yourself. Take my Tony Eve truth straight under our rule: walking into Radio City tomorrow beside Rafael, Imogen, Hannah, and Callum feels completely steady inside my chest. Win or lose an envelope tomorrow night, my voice belongs to me, and this quiet room belongs to us. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "unarmored_grove_street_release -> serene_tony_eve_sovereignty"}, "Simone entered Tony Awards Eve completely grounded in intrinsic worth rather than envelopes")}""",
        "",
        "JULIAN",
        f"""Both phones dark beside Beat Sixty-Four's key, zero Radio City odds or seating charts past that latch tonight. One hundred six penciled pages finished at seven-forty this morning, Simone, zero brass clicks, zero borrowed wounds, and zero illusion that a title guarantees a single production. And listen to what you just said out loud on Tony Eve: nineteen months ago you told me on my Hell's Kitchen floor you wanted to know whether I could survive ordinary quiet when nobody was performing. Standing in this yellow lamplight beside you tonight, Radio City tomorrow feels like weather outside the glass. Leave the envelopes in Midtown and stay right here with me until sunrise. {sc("W", "object", "obj_julian_manuscript", 75, {"physical_condition": "completed_106_page_handwritten_first_draft_titled_the_empty_table", "spatial_location": "simone_grove_street_table_beside_beat_64_brass_key"}, "Julian completed his 106-page handwritten original play The Empty Table from scratch on Grove Street")}""",
        "",
        "Simone exhales one luminous, quiet laugh, crossing the warm oak floorboards straight into his chest as both hands cup his face with complete unhurried certainty.",
        "",
        "SIMONE",
        f"""'The Empty Table.' Nineteen months from tarnished brass to one hundred six honest pages by my reading lamp. Stop talking about Midtown weather and come kiss me slow, Julian. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 25, {"activation_status": "firing", "intensity_level": "tony_eve_106_pages_complete_deepest_unarmored_parity"}, "Offstage Parity reached its fullest adult serenity on Tony Awards Eve", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "Her mouth meets his in a deep, unhurried kiss, lips parting warm beneath his steady breath as Julian's palms glide gently down smooth ivory silk along her waist and lower back, drawing her flush against him.",
        "",
        "SIMONE",
        "Stay right here with me. Let me feel your mouth warm along my neck and your hands steady on me while June hums outside the window.",
        "",
        "His lips trace slowly from the corner of her mouth along her heated jawline to the pulse beneath her ear and across her smooth collarbone. Her fingertips unfasten his linen collar, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there, Julian. Zero armor, zero clocks, just us straight through to morning. Come inside with me now.",
        "",
        "Warm palms ease the slender ivory strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the reading lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat315 = {
        "turn_metadata": {
            "beat_id": 315,
            "scene_title": "Grove Street: One Hundred Six Pages",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-06-11T02:15:00Z",
            "in_world_day_label": "Saturday, Jun 10, 2028 - 10:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "27 days 7 hours 45 minutes",
            "calendar_check": "Advances monotonically +27d7h45m from Beat 314 (Sun May 14 18:30:00Z) to Sun Jun 11, 2028 02:15:00Z (Sat Jun 10 10:15 PM EDT / Sun Jun 11 3:15 AM BST).",
            "why_cut_here": "Cuts cleanly on crisp HBO FADE TO BLACK on Tony Awards Eve beside Julian's finished 106-page manuscript and Beat 64's lone brass key.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unguarded, envelope-free night together before Tony Sunday pulls them into Radio City's glare",
                    "what_if_they_fail": "Awards anxiety steals their peace before the final curtain even rises",
                    "why_now": "Night before Sunday June 11 Tony Awards and exact morning Julian finished page 106 of The Empty Table",
                },
                "value_charge_flip": "creative_identity: unfinished_beginner_fear -> completed_106_page_peace",
                "active_opposition_and_clock": "22 hours until Radio City Tony Awards live envelopes",
                "someone_behaves_badly": None,
            },
            "core_problem": "Measuring human worth and creative aliveness by what lives inside an honest room rather than inside a gold envelope.",
            "pressure_and_dilemma": "Can both walk into Radio City tomorrow genuinely free of needing validation regardless of who wins?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Reaches deepest serene maturity beside Beat 64's key and The Empty Table's 106 finished pages."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Year Two Charter approaches Monday's final seasonal certification completely solvent."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five equals prepare to walk into Radio City together tomorrow evening."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian finished his 106-page handwritten original play titled The Empty Table at 7:40 AM", "She respects his blind submission boundary without peeking at a page", "Both feel calm heading into Radio City tomorrow"],
                    "falsely_believes": ["She might still need the Offstage Parity rule on the counter for old habit's sake"],
                    "hides": ["Quiet realization that they no longer need a conditional defensive rule to stay honest"],
                    "must_not_know": ["That she will win Best Performance by an Actress in a Leading Role tomorrow night while Callum and Julian lose cleanly"],
                    "nested_tom": ["Simone believes Julian is genuinely prouder of those 106 pages than of his Best Direction nomination"],
                },
            },
            "cause_and_effect": "Beat 314 saw Julian decline Astor Theatre to finish his raw play -> Because he finishes page 106 of The Empty Table on Tony Eve beside Simone under Offstage Parity, both shed every trace of awards-night armor -> Irreversible consequence: both walk into Sunday's Radio City ceremony completely whole regardless of the envelopes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Begs Julian to let her read his new play right now.",
                    "original_chosen_reaction": "Touches the kitchen twine gently and refuses to peek until he hands it over on his own clock.",
                    "new_light_reframe": "Demonstrates total reciprocal adult respect mirroring Julian's surrender of Row Four.",
                    "voice_fingerprint_check": "Grounded, disciplined, deeply tender candor belongs uniquely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical calm feeling the exact weight of 106 finished pages finally sitting off his chest.",
                    "whole_life_pressure": "Pre-ceremony gathering at St. Mark's green room starts at 6:10 PM tomorrow before walking to Radio City.",
                    "sensory_perceptions": {
                        "sight": "Ivory silk catching low amber lamp glow beside Beat 64's brass key and the twine-bound manuscript.",
                        "hearing": "Warm June breeze stirring fire-escape leaves outside on Grove Street.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms framing his jaw and smooth silk beneath his fingers.",
                        "smell": "June night air, pencil cedar, and warm skin.",
                        "taste": "Soft warmth on her mouth.",
                    },
                    "triggered_memories": ["Beat 13 hearing Simone ask in Hell's Kitchen whether he actually liked ordinary quiet when nobody was performing."],
                    "emotions": {"surface_emotion": "deeply_settled_tony_eve_devotion", "hidden_underlying_emotion": "quiet_awe_realizing_he_finally_answered_beat_13"},
                    "needs": ["Hold Simone without hurry and let the whole city wait until morning"],
                    "intentions": "Click the reading lamp dark and stay wholly present inside Grove Street until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant quiet realizing nineteen months of fierce honesty turned this apartment into an unshakeable home.",
                    "whole_life_pressure": "Her mother arrives at Penn Station at 2:00 PM tomorrow wearing a brand-new navy dress.",
                    "sensory_perceptions": {
                        "sight": "Penciled letters 'THE EMPTY TABLE' neat across the top yellow sheet.",
                        "hearing": "Julian's low, steady voice naming Radio City as mere weather outside glass.",
                        "touch_and_kinesthetics": "Heat of his lips tracing her jaw and collarbone.",
                        "smell": "Clean linen and warm summer air.",
                        "taste": "Quiet wine from dinner.",
                    },
                    "triggered_memories": ["Beat 64 pressing her ordinary brass spare key into Julian's open palm on white spike tape."],
                    "emotions": {"surface_emotion": "serene_tony_eve_sovereignty", "hidden_underlying_emotion": "deep_unconditional_love_no_longer_needing_a_defensive_rule"},
                    "needs": ["Draw Julian out of the lamplight with zero hurry before Tony Sunday begins"],
                    "intentions": "Lead Julian cleanly into the quiet bedroom and let Midtown sleep.",
                    "internal_monologue": "He actually finished it before Tony night, zero tricks and zero borrowed scars. Tomorrow we walk into Radio City side by side, and Monday I am throwing the rulebook off my counter for good.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet union pride tucking Evelyn Cho's freshly countersigned Astor Theatre Clean-Glass Rider #3 inside his suit breast pocket.",
                    "whole_life_pressure": "His wife Denise is pressing his tuxedo shirt for Radio City tomorrow.",
                    "sensory_perceptions": {"sight": "Signed Astor Theatre Clean-Glass Rider #3 stamped under the 19-13 Master Contract.", "hearing": "Brooklyn evening crickets outside his porch.", "touch_and_kinesthetics": "Crisp embossed Equity US seal.", "smell": "Fresh steam iron and summer rain.", "taste": "Ginger tea."},
                    "triggered_memories": ["Beat 10 issuing Julian his first written Equity warning in St. Mark's loft nineteen months ago."],
                    "emotions": {"surface_emotion": "warm_off_duty_satisfaction", "hidden_underlying_emotion": "deep_pride_watching_clean_glass_spread_to_broadways_third_house"},
                    "needs": ["Share Evelyn Cho's signed Astor rider quietly in the green room tomorrow at 6:10 PM"],
                    "intentions": "Bring Rider #3 to St. Mark's pre-ceremony toast tomorrow before walking to Radio City.",
                    "internal_monologue": "St. Mark, Cortlandt, and now Evelyn Cho's Astor Theatre signed under the new 19-13 Master Contract before Tony curtains even rise. Best surprise I can bring to the green room tomorrow.",
                    "offscreen_activity": "Countersigns Evelyn Cho's Astor Theatre Clean-Glass Rider #3 under Equity US's 19-13 Master Contract ahead of Tony Sunday.",
                },
            ],
        },
        "screenplay_beat": {"script": script315},
        "player_handoff": {
            "active_dilemma": "Morning breaks on Tony Awards Sunday; at 6:10 PM the entire company gathers in St. Mark's green room before walking uptown to Radio City Music Hall.",
            "prompt": "Fade in nineteen hours and fifty-five minutes later on Sunday evening, June 11, at 6:10 PM EDT inside St. Mark's green room.",
        },
    }

    # =========================================================================
    # BEAT 316: Sun Jun 11, 2028 - 22:10:00Z (6:10 PM EDT / 11:10 PM BST / 5:10 PM CDT)
    # St. Mark Repertory - Green Room.
    # FADE IN! Pre-Tony Ceremony gathering before walking uptown to Radio City!
    # All 5 equal leads (Simone, Callum, Rafael, Imogen, Hannah), Daniel, Claire,
    # Martha, Greg, Priya, Nadia Patel, Devon Brooks, Ewan, Clive, Julian +
    # Naomi Delgado on Chicago watch-party video + Tessa & Gareth from London!
    # Rafael straightens Callum's bow tie with dry Newark grit; Greg drops news
    # that Evelyn Cho's Astor Theatre just signed Broadway's 3rd live Clean-Glass
    # rider under the 19-13 Master Contract!
    # =========================================================================
    p316 = (
        "Nineteen hours and fifty-five minutes later past the fade-to-black on Sunday evening, June 11, 2028 at six-ten PM EDT inside St. Mark's green room, "
        "all five equal leads, Simone, Callum Reid, Rafael, Imogen Adeyemi, and Hannah Doyle, stand dressed in sharp dark evening wear beside Daniel, Claire, Martha Rosen, "
        "Greg Okafor, Priya Subramanian, Nadia Patel, Devon Brooks, Ewan MacAllister, and Clive Henshaw while Naomi Delgado waves from her packed Chicago Music Box watch party "
        "and Tessa Byrne and Gareth Price raise late-night pints from Royal Court London on Claire's split screen. "
        "Watching Rafael straighten Callum's crooked bow tie with dry Newark edge, warning Glasgow bluntly that he better bring the statue home so Rafael does not have to hear "
        "about split ballots till Christmas, right as Greg Okafor pulls Evelyn Cho's freshly countersigned Astor Theatre Clean-Glass Rider Number Three out of his tuxedo pocket, "
        "proving our nineteen-to-thirteen Master Contract is already spreading across Midtown before Radio City even opens its doors, I pick up my dark coat beside Simone "
        "and send the whole company out onto West Forty-Fourth Street cleanly: "
        "\"Three Broadway houses already signed onto Clean-Glass before the first envelope even tears open tonight, Greg and Priya: St. Mark, Cortlandt, and now Evelyn Cho's Astor Theatre. "
        "Whatever names get read inside Radio City in two hours, remember nobody in this room walked in on a discount or left a peer behind to climb a podium. "
        "Callum and Simone, walk up Sixth Avenue carrying all five leads with you; Daniel, save room in your coat pocket because Winter Quarters earned every inch of that ballot; "
        "and Chicago and London, keep the line open after curtain. Let us go take our seats.\""
    )

    script316 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - EARLY EVENING",
        "",
        "FADE IN.",
        "",
        "6:10 PM EDT / 11:10 PM BST / 5:10 PM CDT. Dark evening coats fill the brick green room. On Claire's split screen, Naomi Delgado waves from Chicago's Music Box watch party beside Tessa Byrne and Gareth Price at Royal Court London. Rafael tweaks Callum Reid's crooked bow tie briskly.",
        "",
        "RAFAEL",
        "Hold still, Glasgow! Your bow tie looks like a broken lighting clamp! And hear me straight before we hit Sixth Avenue: you better win that statue tonight so I do not have to listen to reporters ask me about five-way split ballots till Christmas!",
        "",
        "CALLUM",
        "Fair warning taken, Newark! And if Alistair Finch's guy beats me across Forty-Fifth Street, I am buying you the double scotch myself!",
        "",
        "IMOGEN",
        "My mum is watching live in Manchester beside Hannah's sister! Knock them dead, Simone, and if you trip on those stairs I am laughing from Row Eight!",
        "",
        "GREG",
        f"""One quick gift before everybody walks uptown to Radio City! Countersigned at four PM today under our nineteen-to-thirteen Master Contract: Evelyn Cho's Astor Theatre just executed Broadway's THIRD live Clean-Glass Perpetual Residual Rider! St. Mark, Cortlandt, and now Astor! {sc("W", "group_or_faction", "grp_production_equity", 50, {"external_stance": "three_broadway_houses_active_on_clean_glass_st_mark_cortlandt_and_evelyn_cho_astor_theatre"}, "Evelyn Cho's Astor Theatre became the third live Broadway Clean-Glass house under the 19-13 Master Contract")}""",
        "",
        "NAOMI (ON SCREEN)",
        "Five-twelve in Chicago: three hundred Lakeview folks are packing Music Box with popcorn waiting for the broadcast! Break legs, all five of you!",
        "",
        "TESSA (ON SCREEN)",
        "Eleven-twelve in Sloane Square: Gareth already has the whiskey uncorked! Go represent both sides of the pond, Daniel and Simone!",
        "",
        "NADIA PATEL",
        "Devon and I are holding down St. Mark's Sunday matinee strike right here with Ewan and Claire until we meet you at the late-night diner! Bring home Daniel's trophy!",
        "",
        "JULIAN",
        f"""Three Broadway houses already signed onto Clean-Glass before the first envelope even tears open tonight, Greg and Priya: St. Mark, Cortlandt, and now Evelyn Cho's Astor Theatre. Whatever names get read inside Radio City in two hours, remember nobody in this room walked in on a discount or left a peer behind to climb a podium. Callum and Simone, walk up Sixth Avenue carrying all five leads with you; Daniel, save room in your coat pocket because Winter Quarters earned every inch of that ballot; and Chicago and London, keep the line open after curtain. Let us go take our seats. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "deeply_settled_tony_eve_devotion -> poised_unhurried_tony_night_grace"}, "Julian led the ensemble toward Radio City celebrating Astor Theatre's Clean-Glass rider without awards ego")}""",
        "",
        "SIMONE",
        "Sixth Avenue is waiting, everybody. Five equals walking in together, zero armor.",
    ])

    beat316 = {
        "turn_metadata": {
            "beat_id": 316,
            "scene_title": "Before the Envelopes",
            "location_id": "loc_st_mark_green_room",
            "in_world_timestamp": "2028-06-11T22:10:00Z",
            "in_world_day_label": "Sunday, Jun 11, 2028 - 6:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 55 minutes",
            "calendar_check": "Advances monotonically +19h55m past Beat 315's fade-to-black to Sun Jun 11, 2028 22:10:00Z (6:10 PM EDT / 11:10 PM BST / 5:10 PM CDT).",
            "why_cut_here": "Cuts cleanly right as the ensemble steps out onto West 44th Street headed for Radio City Music Hall.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The ensemble wants to enter Radio City wholly intact as five equals regardless of who holds a nomination",
                    "what_if_they_fail": "Awards-night hierarchy reintroduces the exact star division they fought 5 seasons to dismantle",
                    "why_now": "Two hours before live Tony Awards broadcast with Chicago and London watching",
                },
                "value_charge_flip": "pre_ceremony_nerves: tense_anticipation -> buoyant_four_city_solidarity",
                "active_opposition_and_clock": "Live Tony Awards envelopes at Radio City opposite Alistair Finch and Peter Halvorsen's 6-nomination Hargrave",
                "someone_behaves_badly": None,
            },
            "core_problem": "Walking into Broadway's biggest individual-awards shrine while preserving five-seat collective parity.",
            "pressure_and_dilemma": "How will Julian, Callum, Simone, Daniel, and the ensemble handle real wins AND real losses across Shubert Alley in four hours?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Julian and Simone step out cleanly aligned after Tony Eve's unarmored Grove Street night."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Astor Theatre becomes the third live Clean-Glass Broadway house under the 19-13 Master Contract."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Rafael straightens Callum's bow tie and Imogen cheers Simone with zero bitterness."},
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": ["Evelyn Cho's Astor Theatre just signed Broadway's third live Clean-Glass rider", "All five leads are entering Radio City completely unified"],
                    "falsely_believes": ["Julian might feel a flicker of disappointment if Peter Halvorsen beats him for Best Direction"],
                    "hides": ["Deep career satisfaction watching Clean-Glass take root organically beyond St. Mark"],
                    "must_not_know": ["Which exact three awards St. Mark will win tonight versus Cortlandt's two"],
                    "nested_tom": ["Greg believes Priya Subramanian is going to frame Astor's Rider #3 beside her Court of Appeal judgment"],
                },
                "npc_rafael": {
                    "knows": ["Astor Theatre just signed Rider #3", "Naomi has 300 Chicago fans watching live at Music Box"],
                    "falsely_believes": ["Callum is going to edge Hargrave's lead cleanly tonight"],
                    "hides": ["Genuine lightness realizing May 2's sharp sting healed clean into real pride"],
                    "must_not_know": ["That Hargrave's lead will win Leading Actor tonight while Simone, Daniel, and The Glass Porch win three major Tonys"],
                    "nested_tom": ["Rafael believes Callum actually appreciated his rough humor over polite reassurance"],
                },
            },
            "cause_and_effect": "Beat 315 anchored Julian and Simone completely off-script -> Because Greg unveils Astor Theatre's Clean-Glass Rider #3 right before departure while Rafael and Imogen rally behind Callum and Simone, the company walks into Radio City already whole -> Irreversible consequence: the final ceremony tests their real grace across both victory and defeat.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gives a tearful speech telling Callum he deserves to win for both of them.",
                    "original_chosen_reaction": "Yanks Callum's crooked bow tie straight like a lighting clamp and teases him bluntly about reporters.",
                    "new_light_reframe": "Pays off Rafael's Beat 305 sting with authentic brotherly warmth.",
                    "voice_fingerprint_check": "Quick, unsentimental Newark banter belongs uniquely to Rafael.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine delight hearing Astor Theatre became Clean-Glass house number three while caring almost nothing about his own Best Direction envelope.",
                    "whole_life_pressure": "Tomorrow morning at 11:30 AM the four-city governance wrap closes the final seasonal ledger.",
                    "sensory_perceptions": {
                        "sight": "Rafael's quick fingers fixing Callum's bow tie under warm backstage bulbs.",
                        "hearing": "Naomi Delgado cheering clear from Chicago's Music Box watch party.",
                        "touch_and_kinesthetics": "Crisp dark tuxedo lapel resting light across his shoulders.",
                        "smell": "Fresh evening wool and June rain drying on West 44th.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 27 walking out of this exact green room after final dress with Nadia Osei's cream envelope in his pocket."],
                    "emotions": {"surface_emotion": "poised_unhurried_tony_night_grace", "hidden_underlying_emotion": "deep_pride_watching_greg_pull_astor_rider_three_from_his_coat"},
                    "needs": ["Walk up Sixth Avenue beside Simone and witness Tony Night cleanly"],
                    "intentions": "Lead the ensemble calmly out the stage door toward Radio City Music Hall.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Dry Glasgow amusement keeping Tony-night nerves solidly under control.",
                    "whole_life_pressure": "His dad in Glasgow stayed up past 11 PM BST to watch on a choppy transatlantic stream.",
                    "sensory_perceptions": {
                        "sight": "Rafael grinning dead square in front of his collar.",
                        "hearing": "Gareth Price rattling ice in a whiskey glass over London video.",
                        "touch_and_kinesthetics": "Stiff tuxedo collar easing slightly once Rafael adjusts the knot.",
                        "smell": "Backstage pine and dry-cleaned wool.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Beat 184 pushing through an Edinburgh fever on Ewan's Sitka spruce."],
                    "emotions": {"surface_emotion": "wry_glasgow_steadiness", "hidden_underlying_emotion": "warm_gratitude_knowing_rafael_has_his_back_win_or_lose"},
                    "needs": ["Get through two hours of tuxedo seating without fidgeting"],
                    "intentions": "Walk up Sixth Avenue beside Rafael, Hannah, Imogen, and Simone.",
                    "internal_monologue": "Win or lose to Alistair's chap across the alley, walking up Sixth Avenue with Rafael fixing my tie is already the finest night of my career.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Mayfair anticipation stepping out of a black sedan onto Sixth Avenue beside Peter Halvorsen and Evelyn Cho.",
                    "whole_life_pressure": "Booked a private late supper at the Grill for Cortlandt's fourteen actors regardless of tonight's count.",
                    "sensory_perceptions": {"sight": "Radio City's neon marquee glowing gold across Sixth Avenue.", "hearing": "Flashbulbs popping beside velvet barricades.", "touch_and_kinesthetics": "Silk pocket square tucked crisp against cashmere.", "smell": "Warm summer asphalt and rain.", "taste": "Dry champagne."},
                    "triggered_memories": ["Beat 313 warning Martha that Hargrave intends to take Direction and Leading Actor tonight."],
                    "emotions": {"surface_emotion": "urbane_mayfair_expectation", "hidden_underlying_emotion": "genuine_relish_sharing_broadway_center_stage_with_st_mark"},
                    "needs": ["Watch Hargrave claim real commercial and artistic honors tonight"],
                    "intentions": "Take his orchestra aisle seat beside Peter Halvorsen and Evelyn Cho.",
                    "internal_monologue": "Let forty-fourth street take Revival if they must; Peter directed the finest staging of his life at Cortlandt, and tonight Mayfair collects its share in full daylight.",
                    "offscreen_activity": "Arrives on Radio City Music Hall's red carpet beside Peter Halvorsen, Cortlandt's lead, and Evelyn Cho.",
                },
            ],
        },
        "screenplay_beat": {"script": script316},
        "player_handoff": {
            "active_dilemma": "Four hours later inside Radio City Music Hall's press corridor after the final envelope opens, real wins AND real losses sit side by side across Shubert Alley.",
            "prompt": "Step forward four hours and thirty minutes to Sunday night, June 11, at 10:40 PM EDT inside Radio City Music Hall's backstage press corridor.",
        },
    }

    return [(p313, beat313), (p314, beat314), (p315, beat315), (p316, beat316)]


def build_chunk_22_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 317-320: Radio City Three Trophies and Five Equals, The Open Ledger Closes Clean, The Empty Table Blind Submission, Ghost Light Open House (GRAND SERIES CURTAIN)."""

    # =========================================================================
    # BEAT 317: Mon Jun 12, 2028 - 02:40:00Z (Sun Jun 11 10:40 PM EDT / Mon Jun 12 3:40 AM BST)
    # Radio City Music Hall - Backstage Press Corridor.
    # 100% HONEST, REALISTIC TONY NIGHT - ZERO FAIRY-TALE SWEEP!
    # St. Mark WINS 3 major Tonys:
    #   1) Best Play - Daniel (Winter Quarters)
    #   2) Best Revival of a Play - The Glass Porch (Martha brings all 5 equal
    #      leads, Claire, Ewan, & Greg onstage together!)
    #   3) Best Leading Actress - Simone Baptiste (names Imogen, Hannah, Rafael,
    #      Callum, and Naomi Delgado in Chicago onstage in 45 crisp seconds!)
    # St. Mark LOSES honestly to Alistair Finch's Cortlandt Hargrave:
    #   - Peter Halvorsen BEATS Julian for Best Direction!
    #   - Cortlandt's lead BEATS Callum Reid for Leading Actor!
    # Peter Halvorsen & Alistair Finch meet Julian in the press corridor with
    # genuine collegial fire; Julian feels ZERO bitterness losing Direction!
    # =========================================================================
    p317 = (
        "Four hours and thirty minutes later on Sunday night, June 11, at ten-forty PM EDT inside Radio City Music Hall's bright, chaotic backstage press corridor, "
        "every envelope sits open in honest Broadway balance with zero fairy-tale sweep. St. Mark claims three historic Tonys: "
        "Best Play for Daniel's Winter Quarters, Best Revival for The Glass Porch with Martha Rosen pulling all five equal leads, Claire, Ewan, and Greg Okafor onstage together, "
        "and Best Leading Actress for Simone Baptiste, who spent her forty-five televised seconds naming Imogen Adeyemi, Hannah Doyle, Rafael Vega, Callum Reid, and Naomi Delgado in Chicago as the five rooms inside one house. "
        "Meanwhile Cortlandt Theatre across Shubert Alley takes two hard-earned statues right out of our hands: Hargrave's lead beats Callum Reid cleanly for Leading Actor, "
        "and Peter Halvorsen beats me straight up for Best Direction! Watching Callum laugh wryly buying Rafael his promised double scotch before Peter Halvorsen steps through the velvet rope "
        "holding his Best Direction Tony beside an unabashedly delighted Alistair Finch, admitting straight that our nineteen months forced him to stop directing perfume commercials and direct honestly again, "
        "I shake Peter's hand feeling not a single flicker of my old Beat One envy: "
        "\"You earned every ounce of that statue on West Forty-Fifth Street, Peter; watching you stand beside fourteen Cortlandt actors and drop the polish for bare truth beat me fair and square. "
        "Civilized stalemate accepted cleanly, Alistair: Best Play, Revival, and Leading Actress to Forty-Fourth Street, Direction and Leading Actor to Forty-Fifth Street, "
        "and Clean-Glass residuals paying both our casts forever. "
        "Daniel, hold that Best Play weight straight; Simone, naming all five peers plus Chicago on national television beat every trophy in this hallway. "
        "Eleven-thirty tomorrow morning in St. Mark's mezzanine, everybody, to close our final Year Two ledger clean.\""
    )

    script317 = "\n".join([
        "INT. RADIO CITY MUSIC HALL - BACKSTAGE PRESS CORRIDOR - NIGHT",
        "",
        "10:40 PM EDT / 3:40 AM BST (Mon Jun 12) / 9:40 PM CDT. Flashbulbs pop beyond velvet ropes. Simone holds her Leading Actress Tony beside Daniel's Best Play statue and Martha's Best Revival award as Callum, Rafael, Imogen, Hannah, Claire, and Greg crowd close. Peter Halvorsen approaches holding Best Direction beside Alistair Finch.",
        "",
        "HALVORSEN",
        f"""No scraping chair legs tonight, Julian, and zero perfume-commercial varnish either. Eighteen months ago I flew in from Chicago ready to take your play off your hands; instead you, Daniel, and Nadia forced me to remember how to direct an honest room again. Thank you for the fight. {sc("M", "person_or_agent", "npc_halvorsen", 50, {"emotional": "warm_generous_mentor_pride -> deeply_earned_tony_winning_collegial_peace"}, "Peter Halvorsen won Best Direction cleanly over Julian and saluted their honest rivalry")}""",
        "",
        "ALISTAIR",
        "Three statues to Forty-Fourth Street, two statues to Forty-Fifth Street, and Clean-Glass cinema money lining both our pockets for the next decade! Admit it, Kaczmarek: neither of us could have scripted a more civilized Broadway stalemate!",
        "",
        "Callum claps Rafael's shoulder hard with a broad Glasgow grin, zero trace of sourness.",
        "",
        "CALLUM",
        "Alright, Alistair, your guy earned Leading Actor clean! Rafael, I owe you one double scotch at the diner on Ninth Avenue, and Simone, hearing you call out all five of us plus Naomi in Chicago nearly wrecked my stoic Scottish reputation!",
        "",
        "DANIEL",
        f"""Best Play for a story written on yellow legal pads in Chelsea drizzle, Martha! And Julian, look at your face losing Best Direction: you do not even look mildly annoyed! {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "deeply_settled_trilogy_completion_peace -> radiant_tony_winning_gratitude"}, "Daniel won Best Play for Winter Quarters and noticed Julian's complete freedom from ego")}""",
        "",
        "SIMONE",
        f"""Because his name was never supposed to live inside an envelope tonight, Daniel. Best Actress belongs to Imogen, Hannah, Rafael, Callum, and Naomi just as much as me, and I meant every syllable onstage. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "serene_tony_eve_sovereignty -> luminous_unarmored_tony_winner_grace"}, "Simone won Leading Actress and shared credit openly with all five equal peers and Naomi in Chicago")}""",
        "",
        "JULIAN",
        f"""You earned every ounce of that statue on West Forty-Fifth Street, Peter; watching you stand beside fourteen Cortlandt actors and drop the polish for bare truth beat me fair and square. Civilized stalemate accepted cleanly, Alistair: Best Play, Revival, and Leading Actress to Forty-Fourth Street, Direction and Leading Actor to Forty-Fifth Street, and Clean-Glass residuals paying both our casts forever. Daniel, hold that Best Play weight straight; Simone, naming all five peers plus Chicago on national television beat every trophy in this hallway. Eleven-thirty tomorrow morning in St. Mark's mezzanine, everybody, to close our final Year Two ledger clean. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "poised_unhurried_tony_night_grace -> completely_unburdened_post_ego_peace"}, "Julian lost Best Direction cleanly to Peter Halvorsen with zero envy and celebrated his ensemble's three wins")}""",
        "",
        "MARTHA",
        "Three Tonys, nineteen to thirteen in permanent law, and a sold-out World Premiere downstairs! Eleven-thirty sharp tomorrow, boys; tonight we toast on Ninth Avenue!",
    ])

    beat317 = {
        "turn_metadata": {
            "beat_id": 317,
            "scene_title": "Radio City: Three Trophies and Five Equals",
            "location_id": "loc_radio_city_backstage",
            "in_world_timestamp": "2028-06-12T02:40:00Z",
            "in_world_day_label": "Sunday, Jun 11, 2028 - 10:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h30m from Beat 316 (Sun Jun 11 22:10:00Z) to Mon Jun 12, 2028 02:40:00Z (Sun Jun 11 10:40 PM EDT / Mon Jun 12 3:40 AM BST / 9:40 PM CDT).",
            "why_cut_here": "Cuts on Martha's cheerful Ninth Avenue toast after Peter Halvorsen and Alistair Finch close Broadway's rivalry cleanly with honest wins on both sides.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Peter Halvorsen wants honest professional closure with Julian after beating him cleanly for Best Direction",
                    "what_if_they_fail": "Old Season 1 rivalry lingers as unresolved bitterness across Shubert Alley",
                    "why_now": "Immediate backstage aftermath of the 2028 Tony Awards envelopes",
                },
                "value_charge_flip": "rivalry_and_ego: competitive_vanity -> authentic_peer_closure",
                "active_opposition_and_clock": "Cortlandt Theatre legitimately takes Best Direction and Leading Actor proving zero fairy-tale sweep",
                "someone_behaves_badly": None,
            },
            "core_problem": "Discovering whether Julian truly outgrew Beat 1's vanity when a rival legitimately takes his category on national television.",
            "pressure_and_dilemma": "With Tony night balanced honestly between West 44th and West 45th Streets, can the Co-Op lock its final Year Two governance into permanent self-sustaining custom tomorrow?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone radiates total unarmored calm sharing her Best Actress spotlight with all five peers."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Three major Tonys cement the Transatlantic Co-Op's unsubsidized Broadway credibility permanently."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Simone names all five equals plus Naomi Delgado onstage; Callum loses with dry Glasgow grace."},
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": ["He won Best Direction cleanly over Julian", "Julian's handshake held zero bitterness", "Nadia Patel is already taking The Open House to London in October"],
                    "falsely_believes": ["Julian will direct another Broadway play in 2029"],
                    "hides": ["Deep professional relief that his late-career turn back to honest craft worked"],
                    "must_not_know": ["That Julian finished a 106-page original play to submit blind tomorrow"],
                    "nested_tom": ["Halvorsen believes Daniel truly treasures seeing Julian unbothered by losing Direction"],
                },
                "npc_simone": {
                    "knows": ["She won Best Leading Actress and named Imogen, Hannah, Rafael, Callum, and Naomi on national television", "Daniel won Best Play and The Glass Porch won Best Revival", "Callum and Julian took their losses with zero bitterness"],
                    "falsely_believes": ["Her mother is going to insist on putting the Tony on a velvet shelf tomorrow"],
                    "hides": ["Quiet eagerness to put the trophy next to her salt cellar and retire their old conditional rule tomorrow evening"],
                    "must_not_know": ["What Nadia and Devon will say when they eventually read an unmarked blind manuscript in autumn"],
                    "nested_tom": ["Simone believes Rafael's smile during her speech meant more than the medal itself"],
                },
            },
            "cause_and_effect": "Beat 316 walked all five equals into Radio City -> Because real Tony ballots award St. Mark three major wins while giving Cortlandt Direction and Leading Actor, Julian discovers zero trace of Beat 1's ego left inside him -> Irreversible consequence: Broadway's rivalry closes in mutual peer respect ahead of Monday's final Year Two governance settlement.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Apologizes humbly and says Julian should have won.",
                    "original_chosen_reaction": "Owns his Best Direction victory proudly while crediting Julian, Daniel, and Nadia for forcing him to ditch perfume-commercial polish.",
                    "new_light_reframe": "Gives Season 1's slick antagonist a genuinely earned multi-season redemption arc.",
                    "voice_fingerprint_check": "Urbane, dry, self-aware veteran director candor belongs uniquely to Peter Halvorsen.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives a grand speech about art conquering commerce.",
                    "original_chosen_reaction": "Points straight at Julian's calm face and marvels aloud that losing Direction did not even mildly annoy him.",
                    "new_light_reframe": "Highlights Julian's 317-beat inner transformation through his sharpest witness.",
                    "voice_fingerprint_check": "Observant, dry New York writer's wit belongs solely to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely amused astonishment realizing Daniel is right: losing Best Direction left zero sting in his chest.",
                    "whole_life_pressure": "Tomorrow morning at 11:30 AM closes the final four-city seasonal ledger before evening dark-night wrap.",
                    "sensory_perceptions": {
                        "sight": "Simone holding her Tony lightly beside Daniel's grinning relief and Peter's firm handshake.",
                        "hearing": "Callum already negotiating double-scotch brands with Rafael across the press rail.",
                        "touch_and_kinesthetics": "Warm, solid grip of Peter Halvorsen's hand.",
                        "smell": "Camera ozone, summer rain outside Sixth Avenue, and wool tuxedo cloth.",
                        "taste": "Plain soda water.",
                    },
                    "triggered_memories": ["Beat 21 meeting Peter Halvorsen beside the blue-lit dimmer rack in Season 1."],
                    "emotions": {"surface_emotion": "completely_unburdened_post_ego_peace", "hidden_underlying_emotion": "warm_pride_for_simone_daniel_and_all_five_equals"},
                    "needs": ["Celebrate tonight cleanly on Ninth Avenue and close the Year Two institutional books tomorrow"],
                    "intentions": "Step out to Ninth Avenue beside Simone, Daniel, and the full ensemble.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep luminous warmth feeling the statue cool in her left hand while her five peers grin right beside her.",
                    "whole_life_pressure": "Her mother is waving wildly from the family vestibule twenty feet down the hall.",
                    "sensory_perceptions": {
                        "sight": "Julian smiling completely unbothered beside Peter Halvorsen's Best Direction statue.",
                        "hearing": "Imogen teasing Callum over Alistair Finch's beaming champagne toast.",
                        "touch_and_kinesthetics": "Heavy cool silver-and-black trophy weight resting easy against her hip.",
                        "smell": "Roses from the lobby and warm summer air.",
                        "taste": "Dry champagne.",
                    },
                    "triggered_memories": ["Beat 12 turning down the Vermont streaming pilot on St. Mark's fire stairs."],
                    "emotions": {"surface_emotion": "luminous_unarmored_tony_winner_grace", "hidden_underlying_emotion": "quiet_certainty_that_tomorrow_night_they_retire_the_rulebook_for_good"},
                    "needs": ["Hug her mother in the vestibule and get out of heels onto Ninth Avenue"],
                    "intentions": "Slip her free hand through Julian's arm once press clears and walk to the diner.",
                    "internal_monologue": "Wait until my mother hears I am putting this next to the salt cellar tomorrow. Look at Julian laughing with Peter Halvorsen; not a single wire left anywhere in that man.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming Chicago joy wiping a quick laugh off her cheek as three hundred Music Box patrons cheer hearing Simone call out her name on live TV.",
                    "whole_life_pressure": "Locking up Music Box's lobby before midnight CDT so her staff gets sleep ahead of Tuesday rehearsal.",
                    "sensory_perceptions": {"sight": "Three hundred Lakeview theatregoers on their feet cheering Simone's speech on the wide screen.", "hearing": "Roaring Midwest applause bouncing off Southport Avenue brick.", "touch_and_kinesthetics": "Warm brass lobby keys in her palm.", "smell": "Buttered popcorn and cool lake breeze.", "taste": "Sparkling cider."},
                    "triggered_memories": ["Beat 190 handing off Broadway and Edinburgh cleanly to open her own Chicago home."],
                    "emotions": {"surface_emotion": "radiant_chicago_homecoming_joy", "hidden_underlying_emotion": "profound_gratitude_being_named_on_broadway_without_ever_leaving_lakeview"},
                    "needs": ["Join tomorrow morning's 10:30 AM CDT four-city governance call cleanly"],
                    "intentions": "Send Simone a crisp five-word Chicago text and lock up Music Box for the night.",
                    "internal_monologue": "Simone Baptiste actually said my name and Chicago out loud from Radio City Music Hall! Lakeview just blew the roof off Southport Avenue.",
                    "offscreen_activity": "Celebrates Simone's televised shout-out with three hundred Lakeview theatregoers at Chicago's Music Box watch party.",
                },
            ],
        },
        "screenplay_beat": {"script": script317},
        "player_handoff": {
            "active_dilemma": "After an honest, balanced Tony Night, all four cities convene in St. Mark's mezzanine at 11:30 AM Monday to codify the Transatlantic Co-Op Charter and Five-Seat Repertory into permanent self-sustaining Guild custom.",
            "prompt": "Step forward twelve hours and fifty minutes to Monday morning, June 12, at 11:30 AM EDT inside St. Mark's mezzanine lounge.",
        },
    }

    # =========================================================================
    # BEAT 318: Mon Jun 12, 2028 - 15:30:00Z (11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT)
    # St. Mark Repertory - Mezzanine Lounge.
    # Final Four-City Institutional Governance Wrap!
    # NYC (Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire,
    # Martha, Greg, Priya, Nadia Patel, Devon Brooks, Ewan, Clive) + London
    # (Tessa Byrne, Sir Malcolm Aldridge, Gareth Price, Harriet Benton) +
    # Chicago (Naomi Delgado)!
    # Year Two Charter audited completely debt-free, 13 UK schools endowed
    # permanently, 3 live Broadway Clean-Glass houses active under 19-13 Master
    # Contract, The Open House booked for Royal Court London in October under
    # Patel & Brooks, all 5 equal leads locked into permanent Guild custom!
    # CLEANLY RETIRES INTO PERMANENT LIVED BYLAWS (leaving 0 institutional clocks):
    #   1) trg_transatlantic_coop_guild_charter -> expired
    #   2) trg_five_seat_repertory_equal_cast_pact -> expired
    # =========================================================================
    p318 = (
        "Twelve hours and fifty minutes later on Monday morning, June 12, 2028 at eleven-thirty AM EDT inside St. Mark's sunlit mezzanine lounge, "
        "all four cities convene around the walnut table for the final seasonal ledger close: Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, "
        "Daniel, Claire, Martha Rosen, Greg Okafor, Priya Subramanian, Nadia Patel, Devon Brooks, Ewan MacAllister, and Clive Henshaw in Manhattan "
        "linked live to Tessa Byrne, Sir Malcolm Aldridge, Gareth Price, and Harriet Benton in London alongside Naomi Delgado at her thriving Chicago storefront. "
        "Hearing Sir Malcolm and Martha certify Year Two of the Transatlantic Co-Op completely debt-free with thirteen UK state schools permanently endowed, "
        "three Broadway Clean-Glass houses already active under our nineteen-to-thirteen Master Contract, and Nadia Patel and Devon Brooks formally signing October's Royal Court "
        "London transfer of The Open House with all five equal leads rotating cleanly on permanent equal-cast custom, I set my pen down beside Greg and Gareth's unlocked ledgers "
        "and retire both founding institutional compacts cleanly out of emergency countdowns into permanent self-sustaining Guild bylaws: "
        "\"Zero debt across two oceans, thirteen state schools permanently endowed, three Broadway houses already running honest glass under nineteen-to-thirteen law, "
        "and Nadia Patel and Devon Brooks signing Royal Court's October transfer while Naomi Delgado leads her own sold-out summer season in Chicago. "
        "Emergency charters exist for companies still fighting to prove they deserve to survive; what sits across this screen today is permanent, self-sustaining Guild law. "
        "Stamp BOTH our Transatlantic Co-Op Guild Charter countdown and our Five-Seat Rotating Repertory Compact fulfilled in full and formally retired into standing dual-union bylaws, Greg and Gareth. "
        "Nadia and Devon hold the steel key, five equals hold the deck, and tonight at nine-fifteen sharp I am walking onto West Forty-Fourth Street one last dark night to say goodnight to the ghost light.\""
    )

    script318 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - LATE MORNING",
        "",
        "11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT. Bright June sun warms the walnut table. Manhattan's full company faces Tessa Byrne, Sir Malcolm Aldridge, Gareth Price, and Harriet Benton in London beside Naomi Delgado in Chicago.",
        "",
        "SIR MALCOLM (ON SCREEN)",
        "Four-thirty PM London close, Martha: Schedule B Year Two audited spotless across Sloane Square and South Bank! Zero cross-subsidy, zero debt, and Harriet's thirteen state schools permanently endowed off regional Clean-Glass cinema receipts!",
        "",
        "MARTHA",
        "Matched clean on West Forty-Fourth Street, Malcolm: three Tony statues on the shelf, ninety-eight percent spring average across both plays, and Astor Theatre already active beside St. Mark and Cortlandt under permanent nineteen-to-thirteen Master Contract law!",
        "",
        "NADIA PATEL",
        "Devon and I just countersigned Tessa's October Royal Court contract for The Open House on open Equity minutes, zero founder override, Ewan's Sitka spruce crated for September freight!",
        "",
        "NAOMI (ON SCREEN)",
        "Ten-thirty-two in Chicago: my Lakeview storefront is fully funded through twenty-twenty-nine, and thank you again for that Radio City shout-out last night, Simone! I will be on speaker tonight at nine-fifteen sharp!",
        "",
        "HARRIET (ON SCREEN)",
        "Thirteen schools, permanent UK appellate law, and Broadway Master Contract parity in eighteen months! Not bad for bare timber and plain wool felt, Ewan!",
        "",
        "JULIAN",
        f"""Zero debt across two oceans, thirteen state schools permanently endowed, three Broadway houses already running honest glass under nineteen-to-thirteen law, and Nadia Patel and Devon Brooks signing Royal Court's October transfer while Naomi Delgado leads her own sold-out summer season in Chicago. Emergency charters exist for companies still fighting to prove they deserve to survive; what sits across this screen today is permanent, self-sustaining Guild law. Stamp BOTH our Transatlantic Co-Op Guild Charter countdown and our Five-Seat Rotating Repertory Compact fulfilled in full and formally retired into standing dual-union bylaws, Greg and Gareth. Nadia and Devon hold the steel key, five equals hold the deck, and tonight at nine-fifteen sharp I am walking onto West Forty-Fourth Street one last dark night to say goodnight to the ghost light. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 100, {"activation_status": "expired", "intensity_level": "codified_permanently_into_self_sustaining_dual_union_transatlantic_bylaws"}, "Transatlantic Co-Op Guild Charter graduated permanently from active countdown into standing dual-union bylaws", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "GREG",
        f"""Stamped and codified at eleven-forty AM beside Gareth Price in London! Both the Transatlantic Co-Op Charter AND the Five-Seat Equal-Cast Repertory Compact graduate cleanly into permanent standing Guild custom with ZERO active emergency clocks remaining! {sc("N", "rule_or_effect", "trg_five_seat_repertory_equal_cast_pact", 100, {"activation_status": "expired", "intensity_level": "equal_cast_repertory_permanently_codified_as_standing_guild_custom"}, "Five-Seat Repertory Equal-Cast Compact fulfilled permanently into standing Guild custom", trigger_id="trg_five_seat_repertory_equal_cast_pact")}""",
        "",
        "SIMONE",
        "See every one of you tonight at nine-fifteen on Ewan's spruce. Right now I am taking Julian downtown to Grove Street for a quiet afternoon off the clock.",
    ])

    beat318 = {
        "turn_metadata": {
            "beat_id": 318,
            "scene_title": "The Open Ledger Closes Clean",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-06-12T15:30:00Z",
            "in_world_day_label": "Monday, Jun 12, 2028 - 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 50 minutes",
            "calendar_check": "Advances monotonically +12h50m from Beat 317 (Mon Jun 12 02:40:00Z) to Mon Jun 12, 2028 15:30:00Z (11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT).",
            "why_cut_here": "Cuts cleanly after both founding institutional charters graduate from active clocks into permanent standing dual-union bylaws, leaving only Grove Street's Offstage Parity Vow ahead of dark-night curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Greg, and Gareth want all four cities to ratify the graduation from crisis compacts into permanent self-sustaining Guild bylaws",
                    "what_if_they_fail": "The company stays trapped in founder-era emergency rules instead of ordinary lasting institutional life",
                    "why_now": "Monday morning post-Tony governance close uniting London, Chicago, and Manhattan",
                },
                "value_charge_flip": "institutional_structure: provisional_survival_compacts -> permanent_standing_bylaws",
                "active_opposition_and_clock": "Zero external siege left; final institutional wrap closing all operational clocks cleanly",
                "someone_behaves_badly": None,
            },
            "core_problem": "Knowing when an emergency survival compact has done its work and deserves to graduate into quiet, ordinary lasting bylaws.",
            "pressure_and_dilemma": "With every institutional clock retired cleanly, only one personal threshold remains on Grove Street before tonight's 9:15 PM dark-night ghost light.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Only remaining active trigger heading into Monday evening on Grove Street."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "expired_explicitly", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Graduated cleanly from crisis countdown into permanent standing dual-union transatlantic bylaws."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "expired_explicitly", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Graduated permanently into standing equal-cast Guild custom across all four cities."},
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": ["Both founding institutional compacts graduated cleanly into permanent standing bylaws", "Zero emergency clocks remain on Equity US or UK ledgers", "Nadia and Devon signed Royal Court's October transfer"],
                    "falsely_believes": ["Julian is retiring quietly from writing or directing for a year"],
                    "hides": ["Profound pride remembering Beat 10's written warning nineteen months ago"],
                    "must_not_know": ["That Julian is sealing his blind 106-page manuscript The Empty Table this evening"],
                    "nested_tom": ["Greg believes Gareth Price is going to keep that unlocked ledger on Sloane Square's shelf forever"],
                },
                "npc_sir_malcolm": {
                    "knows": ["Year Two Schedule B closed spotless with zero cross-subsidy and 13 endowed state schools", "The Open House transfers to Royal Court in October under Nadia and Devon"],
                    "falsely_believes": ["Julian's greatest legacy is strictly institutional reform"],
                    "hides": ["Rare, unvarnished British warmth knowing he judged Julian rightly after January 2027"],
                    "must_not_know": ["That Julian is about to drop a blind manuscript into Tessa's autumn reading pool"],
                    "nested_tom": ["Sir Malcolm believes Harriet Benton will partner with Royal Court for the next decade"],
                },
            },
            "cause_and_effect": "Beat 317 closed Broadway's Tony Night in peer respect -> Because all four cities verify zero debt, 13 endowed schools, 3 live Clean-Glass Broadway houses, and October's London transfer, both founding institutional compacts graduate cleanly into standing bylaws -> Irreversible consequence: only Grove Street's Offstage Parity Vow remains ahead of Beat 320's final ghost light.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Gives a tearful transatlantic speech praising Julian's soul.",
                    "original_chosen_reaction": "Delivers a crisp, dry City-solicitor audit sign-off verifying zero cross-subsidy and thirteen endowed schools.",
                    "new_light_reframe": "Honors Sir Malcolm's exact Season 2-4 institutional voice right to the finish.",
                    "voice_fingerprint_check": "Crisp, precise retired City-solicitor accounting prose belongs solely to Sir Malcolm Aldridge.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Remarkable stillness watching two years of emergency ledgers close into ordinary living institutions.",
                    "whole_life_pressure": "Needs to stop by the stationery shop on Seventh Avenue for a plain unmarked manila envelope before heading to Grove Street.",
                    "sensory_perceptions": {
                        "sight": "Four cities framed bright across Claire's screen beside Nadia and Devon's freshly signed Royal Court contract.",
                        "hearing": "Greg Okafor snapping his battered yellow union clipboard closed cleanly.",
                        "touch_and_kinesthetics": "Warm June sunlight slanting across his wrists on the walnut table.",
                        "smell": "Fresh summer breeze drifting through St. Mark's open mezzanine window.",
                        "taste": "Plain iced coffee.",
                    },
                    "triggered_memories": ["Beat 126 co-founding the Transatlantic Co-Op Charter on Royal Court's bare timber."],
                    "emotions": {"surface_emotion": "serene_institutional_completion", "hidden_underlying_emotion": "quiet_eagerness_sealing_the_empty_table_blind_tonight"},
                    "needs": ["Walk downtown to Grove Street with Simone before tonight's 9:15 PM dark-night walk-through"],
                    "intentions": "Pick up a plain manila envelope on Seventh Avenue and spend a quiet afternoon on Grove Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet career fulfillment stamping the final graduation entry beside Gareth Price.",
                    "whole_life_pressure": "Heading home to Brooklyn early to take Denise out for crabs.",
                    "sensory_perceptions": {
                        "sight": "Zero open emergency flags on his Equity US sheet for the first time since November 2026.",
                        "hearing": "Harriet Benton teasing Ewan MacAllister across the Atlantic speaker.",
                        "touch_and_kinesthetics": "Familiar worn brass clip of his yellow union board.",
                        "smell": "Walnut polish and summer air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 42 notarizing File 44-B to lock Julian's tarnished brass lighter away permanently."],
                    "emotions": {"surface_emotion": "deep_unsentimental_union_pride", "hidden_underlying_emotion": "genuine_fondness_for_the_whole_four_city_company"},
                    "needs": ["Deliver his closing stamp cleanly and see everyone onstage at 9:15 PM"],
                    "intentions": "Log the final graduation into Equity US's permanent register and step into the sunshine.",
                    "internal_monologue": "Started nineteen months ago issuing a workplace warning over a pocket lighter. Ended today codifying nineteen-to-thirteen Broadway Clean-Glass law with zero emergency clocks left on the board.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Bright Chicago energy turning straight from the laptop screen back to her Lakeview rehearsal table.",
                    "whole_life_pressure": "Her Chicago actors arrive at 11:00 AM CDT for summer season table work.",
                    "sensory_perceptions": {"sight": "Sunlight pouring across her Lakeview storefront's white spike tape.", "hearing": "Her Chicago stage manager setting out fresh scripts.", "touch_and_kinesthetics": "Warm ceramic mug in her hand.", "smell": "Fresh Chicago coffee and warm timber.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 67 signing Martha's Standby Sovereignty Clause insisting on her own full name on the lobby board."],
                    "emotions": {"surface_emotion": "grounded_chicago_artistic_director_joy", "hidden_underlying_emotion": "warm_anticipation_for_tonights_8_15_cdt_speakerphone_goodbye"},
                    "needs": ["Lead her 11 AM Chicago table read cleanly and join St. Mark's speaker at 8:15 PM CDT tonight"],
                    "intentions": "Close her laptop lid with a grin and welcome her own Chicago ensemble through the door.",
                    "internal_monologue": "Funded through twenty-twenty-nine on Southport Avenue, and tonight at eight-fifteen we close St. Mark's chapter right over speaker. What a ride.",
                    "offscreen_activity": "Closes the four-city video call and opens her 11:00 AM CDT summer rehearsal at her thriving Chicago storefront.",
                },
            ],
        },
        "screenplay_beat": {"script": script318},
        "player_handoff": {
            "active_dilemma": "With all institutional clocks graduated into permanent standing bylaws, golden Monday evening settles over Grove Street beside Simone's Tony, Beat 64's lone brass key, and your finished 106-page manuscript.",
            "prompt": "Step forward seven hours and fifteen minutes to Monday evening, June 12, at 6:45 PM EDT inside Simone's Grove Street walk-up.",
        },
    }

    # =========================================================================
    # BEAT 319: Mon Jun 12, 2028 - 22:45:00Z (6:45 PM EDT / 11:45 PM BST)
    # Simone's Grove Street Walk-Up - Golden Monday Evening!
    # Simone's Best Actress Tony sits casually beside a cracked stoneware salt
    # cellar on the kitchen shelf (zero shrine!). Beside Beat 64's lone brass key
    # sits Julian's finished 106-page handwritten play (THE EMPTY TABLE), now
    # neatly typed/bound inside a plain unmarked manila envelope with his name
    # stripped off the cover, addressed strictly to Nadia, Devon, Tessa, and
    # Naomi's blind autumn reading pool!
    # Simone retires trg_offstage_parity_vow cleanly to expired: no longer a
    # conditional defensive rule against a brass lighter, now simply unconditional
    # lived adult life! Leaving 0 active triggers entering Beat 320!
    # =========================================================================
    p319 = (
        "Seven hours and fifteen minutes later on Monday evening, June 12, at six-forty-five PM EDT inside Simone's sunlit Grove Street walk-up, "
        "golden June light slants across the kitchen shelf where Simone's silver-and-black Best Actress Tony rests casually right beside a chipped stoneware salt cellar with zero velvet shrine. "
        "On the oak table beside Beat Sixty-Four's lone brass key sits a plain unmarked manila envelope holding all hundred six pages of my finished original play, "
        "THE EMPTY TABLE, with my name stripped clean off the title page and addressed solely to Nadia Patel, Devon Brooks, Tessa Byrne, and Naomi Delgado's blind autumn reading pool. "
        "Watching Simone lift Beat Sixty-Four's key off the dish, look once at my empty key ring carrying zero director's steel, and tell me quietly with dry, luminous tenderness "
        "that nineteen months ago she laid a conditional rule on an oak table because she did not know whether the director would stay in the hallway, "
        "and tonight she is retiring our conditional rulebook off the kitchen counter for good because honesty here no longer needs a guard rail, "
        "I seal the unmarked manila clasp cleanly and answer her without a single piece of armor left: "
        "\"A Tony statue beside the salt cellar, zero name on the cover sheet of The Empty Table, and one ordinary brass Grove Street key sitting alone on my ring. "
        "Nineteen months ago you drew a line across an oak table so I could not hide behind a lighter or a director's voice when we closed the front door. "
        "Retiring our Offstage Parity Rule tonight does not loosen a single inch between us, Simone; it simply admits we stopped needing a fence to keep me honest a long time ago. "
        "Leave the rulebook retired in daylight, grab your light summer jacket, and walk me up to West Forty-Fourth Street before Claire rolls the ghost light out at nine-fifteen.\""
    )

    script319 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - EARLY EVENING",
        "",
        "6:45 PM EDT / 11:45 PM BST. Golden June light warms the oak table and the kitchen shelf where Simone's Best Actress Tony sits casually beside a chipped stoneware salt cellar. Julian slips all 106 pages of 'THE EMPTY TABLE' (author name stripped blank) into a plain unmarked manila envelope beside Beat 64's lone brass key.",
        "",
        "SIMONE",
        "Wait till Martha hears where I parked Radio City's finest silver: right between the kosher salt and the olive oil so it never starts acting important. And look at that plain manila envelope, Julian: zero author name, zero founder letter, going straight into Nadia, Devon, Tessa, and Naomi's blind reading stack tonight.",
        "",
        "She picks up Beat 64's ordinary brass Grove Street key from the stoneware dish, setting it gently into his open palm with quiet, luminous amusement.",
        "",
        "SIMONE",
        f"""Nineteen months ago in Hell's Kitchen rain I laid a conditional rule straight across your oak table because I did not know whether the man behind the brass lighter would stay in the hallway when the lights dimmed. Look at your key ring tonight: zero office steel, zero lighter, one hundred six raw pages inside an unmarked envelope. We do not need a defensive rulebook sitting on my kitchen counter anymore, Julian. Offstage Parity is officially retired into ordinary lived life. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 100, {"activation_status": "expired", "intensity_level": "graduated_from_conditional_defensive_rule_into_unconditional_lived_adult_life"}, "Simone retired the conditional Offstage Parity Rule into unconditional lived life on Grove Street", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "JULIAN",
        f"""A Tony statue beside the salt cellar, zero name on the cover sheet of The Empty Table, and one ordinary brass Grove Street key sitting alone on my ring. Nineteen months ago you drew a line across an oak table so I could not hide behind a lighter or a director's voice when we closed the front door. Retiring our Offstage Parity Rule tonight does not loosen a single inch between us, Simone; it simply admits we stopped needing a fence to keep me honest a long time ago. Leave the rulebook retired in daylight, grab your light summer jacket, and walk me up to West Forty-Fourth Street before Claire rolls the ghost light out at nine-fifteen. {sc("W", "object", "obj_julian_manuscript", 100, {"physical_condition": "sealed_inside_unmarked_manila_envelope_for_blind_submission", "ownership_possession": "addressed_blind_to_nadia_devon_tessa_and_naomi_reading_pool"}, "Julian sealed his 106-page manuscript The Empty Table anonymously for blind submission")}""",
        "",
        "Simone slips a light linen jacket over her shoulders, rising briefly on her toes to brush one warm, unhurried kiss across his mouth.",
        "",
        "SIMONE",
        f"""Zero rules left on the counter, zero emergency clocks left on either ocean. Let us stop for sourdough down on Bleecker and walk slow up to Forty-Fourth Street; we have two and a half hours before nine-fifteen. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "luminous_unarmored_tony_winner_grace -> deeply_peaceful_unconditional_home"}, "Simone felt complete unconditional ease walking beside Julian toward St. Mark's final dark night")}""",
    ])

    beat319 = {
        "turn_metadata": {
            "beat_id": 319,
            "scene_title": "The Empty Table: Blind Submission",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-06-12T22:45:00Z",
            "in_world_day_label": "Monday, Jun 12, 2028 - 6:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 15 minutes",
            "calendar_check": "Advances monotonically +7h15m from Beat 318 (Mon Jun 12 15:30:00Z) to Mon Jun 12, 2028 22:45:00Z (6:45 PM EDT / 11:45 PM BST).",
            "why_cut_here": "Cuts cleanly with every single Series trigger now retired into permanent lived law (0 active clocks!) as Julian and Simone walk uptown toward Beat 320's 9:15 PM ghost light.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to hear aloud that their defensive conditional rule is no longer needed because trust is now lived reality",
                    "what_if_they_fail": "They cling to an old crisis-era boundary out of habit rather than stepping freely into ordinary shared life",
                    "why_now": "Evening before the final 9:15 PM dark-night gathering at St. Mark, right as Julian seals his blind manuscript",
                },
                "value_charge_flip": "relationship_rule: conditional_guardrail -> unconditional_lived_home",
                "active_opposition_and_clock": "Zero external opposition remaining; final quiet personal threshold before Beat 320's 9:15 PM series curtain",
                "someone_behaves_badly": None,
            },
            "core_problem": "Recognizing the quiet moment when a protective boundary built against an old self has fulfilled its purpose completely.",
            "pressure_and_dilemma": "Entering Beat 320's final 9:15 PM curtain with zero strings, zero office steel, zero tarnished brass, and zero active clocks.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "expired_explicitly", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Graduated cleanly from a conditional defensive rule into unconditional lived life on Grove Street, retiring the final active trigger of the entire series."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian sealed all 106 pages of The Empty Table anonymously with zero author name for blind submission", "Every single institutional and personal conditional clock from 5 seasons is now cleanly retired", "They are walking slowly up to St. Mark for 9:15 PM"],
                    "falsely_believes": ["Nadia Patel will have zero clue who wrote The Empty Table until at least Act Two"],
                    "hides": ["Deep, radiant joy realizing this ordinary June walk is the exact life she chose in Beat 12"],
                    "must_not_know": ["What Nadia and Devon's faces will look like next autumn reading an unmarked play about an empty table"],
                    "nested_tom": ["Simone believes Julian's quiet laugh over the salt cellar meant he finally shed every ounce of showroom vanity"],
                },
            },
            "cause_and_effect": "Beat 318 retired the final institutional compacts -> Because Julian seals his 106-page blind submission beside Beat 64's lone brass key and Simone retires Offstage Parity from conditional guardrail into unconditional lived life, zero active triggers remain -> Irreversible consequence: both walk empty-handed and wholly free toward Beat 320's 9:15 PM Grand Series Finale Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a grand romantic monologue proclaiming eternal love.",
                    "original_chosen_reaction": "Jokes about parking her Tony between kosher salt and olive oil, then crisply retires her Beat 13 rulebook off the kitchen counter.",
                    "new_light_reframe": "Pays off Beat 13, Beat 22, Beat 50, and Beat 64 with unmistakable HBO restraint and wit.",
                    "voice_fingerprint_check": "Grounded, unsentimental, deeply affectionate West Village clarity belongs solely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Light, unhurried ease tucking the plain manila envelope beneath his arm with only Beat 64's brass key in his pocket.",
                    "whole_life_pressure": "Warm June stroll up Seventh Avenue to St. Mark before 9:15 PM dark-night call.",
                    "sensory_perceptions": {
                        "sight": "Best Actress Tony gleaming quietly beside chipped stoneware salt in late-afternoon sun.",
                        "hearing": "The clean click of the brass clasp folding shut on his unmarked manila envelope.",
                        "touch_and_kinesthetics": "Warmth of Simone's brief kiss and Beat 64's lone brass key resting familiar in his palm.",
                        "smell": "Olive oil, warm brick, and June evening air off Grove Street.",
                        "taste": "Clean air and lemon water.",
                    },
                    "triggered_memories": ["Beat 13 hearing Simone slide the unclicked brass lighter three inches aside across his oak table."],
                    "emotions": {"surface_emotion": "deeply_peaceful_unburdened_wholeness", "hidden_underlying_emotion": "quiet_gratitude_walking_into_beat_320_with_zero_armor"},
                    "needs": ["Walk slowly uptown with Simone and honor Beat 1's exact 9:15 PM hour one final time"],
                    "intentions": "Drop the unmarked envelope onto St. Mark's open reading tray and stand beneath the ghost light at 9:15 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless warmth closing the apartment deadbolt behind them with zero hurry.",
                    "whole_life_pressure": "Remembering to pick up a loaf of sourdough on Bleecker for tomorrow's breakfast.",
                    "sensory_perceptions": {
                        "sight": "Julian carrying an unmarked manila envelope with completely relaxed shoulders.",
                        "hearing": "The quiet latch of her Grove Street door clicking shut.",
                        "touch_and_kinesthetics": "Light summer linen over her arms and Julian's hand warm around hers.",
                        "smell": "Warm West Village trees and bakery air down the block.",
                        "taste": "Soft warmth from his kiss.",
                    },
                    "triggered_memories": ["Beat 64 handing Julian her spare brass key under St. Mark's ghost light."],
                    "emotions": {"surface_emotion": "deeply_peaceful_unconditional_home", "hidden_underlying_emotion": "tender_wonder_at_how_completely_they_both_grew"},
                    "needs": ["Walk slow up to Forty-Fourth Street and close the curtain beside their whole chosen family"],
                    "intentions": "Link fingers with Julian down the stairs and head toward St. Mark for 9:15 PM.",
                    "internal_monologue": "Between the kosher salt and the olive oil, zero rulebook left on the counter, and two and a half hours of warm June air before nine-fifteen. We actually made it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, quiet affection wheeling St. Mark's single warm ghost light smoothly toward Beat 1's worn white spike tape.",
                    "whole_life_pressure": "Setting up the speakerphone bridge for Naomi Delgado in Chicago and sleepless Tessa and Gareth in London.",
                    "sensory_perceptions": {"sight": "Ewan's Sitka spruce bolted clean over Beat 1's worn white spike tape and Callum's felt-padded sideways chair.", "hearing": "Nadia Patel and Devon Brooks laughing quietly by the PATEL / BROOKS key hook.", "touch_and_kinesthetics": "Cool steel ghost-light stand rolling smoothly across spruce.", "smell": "Pine wood and warm June air drifting from the propped stage door.", "taste": "Iced tea."},
                    "triggered_memories": ["Beat 1 snapping onto the booth mic at 9:16 PM calling Equity hard out."],
                    "emotions": {"surface_emotion": "crisp_unsentimental_steadiness", "hidden_underlying_emotion": "quiet_pride_holding_this_house_straight_for_nineteen_months"},
                    "needs": ["Get the speakerphone linked clean and roll the ghost light dead center at 9:15 PM sharp"],
                    "intentions": "Welcome Julian and Simone onto the dark-night deck at 9:15 PM sharp.",
                    "internal_monologue": "Nineteen months from one brass click to an open house that runs itself. Ghost light dead center, white spike tape still holding, and zero tricks left on my deck.",
                    "offscreen_activity": "Rolls the single warm ghost light onto Ewan's Sitka spruce over Beat 1's worn white spike tape and checks the Chicago and London speaker lines.",
                },
            ],
        },
        "screenplay_beat": {"script": script319},
        "player_handoff": {
            "active_dilemma": "Every clock is retired cleanly into permanent lived law; at 9:15 PM EDT on West 44th Street, one warm ghost light burns over Ewan's Sitka spruce and Beat 1's worn white spike tape for the final series curtain.",
            "prompt": "Step forward two hours and thirty minutes to Monday night, June 12, 2028 at 9:15 PM EDT on St. Mark Repertory's quiet mainstage for Beat 320: GRAND SERIES FINALE CURTAIN.",
        },
    }

    # =========================================================================
    # BEAT 320: Tue Jun 13, 2028 - 01:15:00Z (Mon Jun 12 9:15 PM EDT / Tue Jun 13 2:15 AM BST / 8:15 PM CDT)
    # GRAND SERIES FINALE CURTAIN: "Ghost Light, Open House"
    # Full-circle prestige-HBO ending echoing Beats 1, 64, 128, 192, and 256!
    # Ewan's bare Sitka spruce deck bolted over Beat 1's worn white spike tape,
    # Callum's felt-padded sideways chair, Rafael's flush 86-second ramp,
    # Ewan's 21m40s brass-spline channel, the half-clicked kitchen door standing
    # ajar two inches in warm June breeze, Ewan's twin 15.7/15.6 dB brass pins
    # silent beside Claire's unlocked ledger, Julian's surrendered steel office
    # key hanging clean on Claire's PATEL / BROOKS hook!
    # Zero tarnished File 44-B brass lighter (sealed forever in Equity vault),
    # zero director's steel key on Julian's ring (only Beat 64's lone brass
    # Grove Street key!), zero strings pulled, 0 active triggers!
    # Julian drops his unmarked blind-submission envelope (THE EMPTY TABLE) onto
    # the open script tray, answers Beat 1's 9:15 PM question one final time
    # across 320 beats, 5 seasons, 19 months, and 4 cities, and walks quietly
    # out through the stage door hand in hand with Simone as Nadia Patel clicks
    # off the last house work-lamp leaving one warm ghost light burning over a
    # living house that no longer needs a puppetmaster!
    # =========================================================================
    p320 = (
        "Two hours and thirty minutes later on Monday dark night, June 12, 2028 at nine-fifteen PM EDT, nineteen months and eight days to the exact minute "
        "after one tarnished brass click on worn white spike tape started everything, I step empty-handed onto Ewan MacAllister's bare Sitka spruce deck inside St. Mark Repertory "
        "where Claire wheels one warm naked ghost light dead center right beside Beat One's scuffed white tape, Callum Reid's felt-padded sideways chair, "
        "Rafael's flush eighty-six-second ramp, Ewan's twenty-one-minute brass-spline wall, and Nadia and Devon's half-clicked kitchen door standing ajar two inches in a warm June breeze. "
        "Setting my plain unmarked manila envelope quietly onto the open script reading tray by Claire's booth where my surrendered steel office key hangs clean on PATEL slash BROOKS "
        "beside Ewan's twin brass focus pins and Claire's unlocked Equity ledger, I stand easy in my light jacket among Simone, Daniel, Rafael, Imogen Adeyemi, Hannah Doyle, Callum, "
        "Martha Rosen, Greg Okafor, Nadia Patel, Devon Brooks, Ewan, and Claire while Naomi Delgado hums warm from her Chicago storefront at eight-fifteen Central "
        "and sleepless Tessa Byrne and Gareth Price raise one late glass from Royal Court London on Claire's speakerphone. "
        "Resting one calm thumb once over Beat Sixty-Four's lone brass Grove Street key inside my pocket with zero tarnished lighter, zero director's key, and zero strings left anywhere in the house, "
        "I answer Beat One's nine-fifteen question one final time before taking Simone's hand toward the open stage door: "
        "\"Nine-fifteen on West Forty-Fourth Street, eight-fifteen in Chicago, two-fifteen in Sloane Square, and one warm ghost light burning over bare Sitka spruce nobody owns behind closed doors. "
        "Nineteen months ago on this exact worn white spike tape at nine-fifteen, Simone asked whether I clicked tarnished brass to save a scene or just prove I still could. "
        "File Forty-Four-B stays sealed in Equity's vault forever, Ewan's honest brass locked two continents into permanent Clean-Glass law, three Tonys sit beside ordinary salt, "
        "Naomi holds Lakeview, Tessa holds London, and Nadia Patel and Devon Brooks hold that steel key on an open house that will never need a puppetmaster again. "
        "Goodnight, Chicago; goodnight, Sloane Square; goodnight, Forty-Fourth Street. Leave the door half-latched to the breeze, Nadia; Simone, walk me home to Grove Street.\""
    )

    script320 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT",
        "",
        "9:15 PM EDT / 2:15 AM BST (Tue Jun 13) / 8:15 PM CDT. One warm ghost light glows center stage over Ewan's bare Sitka spruce, Beat 1's worn white spike tape, Callum's felt chair, the flush 86-second ramp, Ewan's twin brass pins, the PATEL / BROOKS key hook, and the half-clicked kitchen door ajar in June air. Julian lays his unmarked manila envelope on Claire's open script tray.",
        "",
        "JULIAN",
        f"""Nine-fifteen on West Forty-Fourth Street, eight-fifteen in Chicago, two-fifteen in Sloane Square, and one warm ghost light burning over bare Sitka spruce nobody owns behind closed doors. Nineteen months ago on this exact worn white spike tape at nine-fifteen, Simone asked whether I clicked tarnished brass to save a scene or just prove I still could. File Forty-Four-B stays sealed in Equity's vault forever, Ewan's honest brass locked two continents into permanent Clean-Glass law, three Tonys sit beside ordinary salt, Naomi holds Lakeview, Tessa holds London, and Nadia Patel and Devon Brooks hold that steel key on an open house that will never need a puppetmaster again. Goodnight, Chicago; goodnight, Sloane Square; goodnight, Forty-Fourth Street. Leave the door half-latched to the breeze, Nadia; Simone, walk me home to Grove Street. {sc("M", "person_or_agent", "pc_julian", 100, {"location": "loc_st_mark_stage", "emotional": "deeply_peaceful_unburdened_wholeness -> transcendent_series_finale_completion_grace"}, "Julian answered Beat 1's 9:15 PM question across five seasons with empty hands and zero strings")}""",
        "",
        "CLAIRE",
        f"""Nine-sixteen PM! House clear, zero active emergency clocks, zero brass tricks on my stage, and one unmarked autumn script logged cleanly in the open reading tray. Goodnight, St. Mark. {sc("W", "location", "loc_rehearsal_stage", 100, {"lighting": "warm_single_ghost_light_over_bare_sitka_spruce_and_white_spike_tape", "atmosphere": "luminous_open_house_permanently_free_of_puppetmasters"}, "St. Mark closed Series Curtain at 9:16 PM under one warm ghost light on Ewan's Sitka spruce")}""",
        "",
        "NAOMI (V.O.)",
        "Eight-sixteen on Southport Avenue! Goodnight, Broadway! Keep white spike tape honest till autumn!",
        "",
        "TESSA (V.O.)",
        "Two-sixteen in Sloane Square, Gareth raising his glass right beside me: goodnight, Julian, goodnight, Simone, see Nadia and Devon in October!",
        "",
        "DANIEL",
        "Zero red pens in my pocket tonight, Kaczmarek. Walk home slow.",
        "",
        "RAFAEL",
        "All five of us on open wood, zero cages. Goodnight, boss... scratch that. Goodnight, Julian.",
        "",
        "NADIA PATEL",
        "Door stays half-latched to the June breeze, Julian. Devon and I will read that mystery envelope on your tray come September.",
        "",
        "Nadia clicks off the last work-lamp; only the warm ghost light burns across bare spruce and white tape. Simone takes Julian's empty hand.",
        "",
        "SIMONE",
        f"""Empty hands, one ordinary Grove Street key, and a living house breathing on its own behind us. Come home, Julian. {sc("M", "person_or_agent", "npc_simone", 100, {"emotional": "deeply_peaceful_unconditional_home -> radiant_series_finale_belonging"}, "Simone took Julian's empty hand beneath the ghost light and walked him home to Grove Street")}""",
        "",
        "Julian and Simone step out into the warm June night as the half-clicked door stirs gently beneath the ghost light.",
        "",
        "FADE OUT.",
    ])

    beat320 = {
        "turn_metadata": {
            "beat_id": 320,
            "scene_title": "Ghost Light, Open House",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-06-13T01:15:00Z",
            "in_world_day_label": "Monday, Jun 12, 2028 - 9:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h30m from Beat 319 (Mon Jun 12 22:45:00Z) to Tue Jun 13, 2028 01:15:00Z (Mon Jun 12 9:15 PM EDT / Tue Jun 13 2:15 AM BST / 8:15 PM CDT) - exact 9:15 PM full-circle echo of Beats 1, 64, 128, 192, and 256.",
            "why_cut_here": "GRAND SERIES FINALE CURTAIN (Beat 320): cuts on FADE OUT as Julian and Simone step empty-handed into warm June night while one naked ghost light illuminates Ewan's Sitka spruce, Beat 1's worn white spike tape, and Nadia and Devon's gently stirring half-clicked door.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to answer Beat 1's 9:15 PM question honestly one final time and walk out empty-handed leaving a truly self-governing house behind",
                    "what_if_they_fail": "The series ends clinging to founder gravity rather than genuine liberation",
                    "why_now": "Exact 9:15 PM dark-night curtain closing 5 seasons, 19 months, and 320 beats",
                },
                "value_charge_flip": "series_arc_beat_1_to_320: tarnished_brass_control -> warm_ghost_light_open_house",
                "active_opposition_and_clock": "0 active clocks remaining; all 5-season institutional and personal vows fulfilled and graduated into permanent lived life",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing a five-season journey from covert psychological control to authentic sovereign craft and unarmored human love.",
            "pressure_and_dilemma": "None remaining - every dramatic clock resolved honestly with earned scars, enduring allies, and a brand-new unwritten chapter waiting in the open reading tray.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": ["Julian and Simone left empty-handed with zero director's steel on Julian's ring", "An unmarked manila script sits in the autumn blind reading tray", "She and Devon take The Open House to Royal Court London in October"],
                    "falsely_believes": ["The unmarked envelope on the tray came from an ordinary downtown playwright"],
                    "hides": ["Deep, steady pride clicking off the work-lamp over her own theatre"],
                    "must_not_know": ["That the unmarked envelope holds Julian's 106-page original play The Empty Table"],
                    "nested_tom": ["Nadia believes Julian truly left the room without looking back once"],
                },
                "npc_daniel": {
                    "knows": ["The unmarked envelope on Claire's reading tray holds Julian's finished play", "All five seasons closed without a single stolen breath", "Zero red pens were needed tonight"],
                    "falsely_believes": ["He will manage to keep his mouth shut until September when Nadia and Devon open that envelope"],
                    "hides": ["Quiet, full-hearted amusement watching his Beat 1 adversary join the blind reading stack"],
                    "must_not_know": ["Whether Nadia, Devon, Tessa, and Naomi will choose to stage The Empty Table next spring"],
                    "nested_tom": ["Daniel believes Rafael catching himself before saying 'boss' was the truest tribute of the night"],
                },
            },
            "cause_and_effect": "Beat 319 retired the final active rule on Grove Street and sealed The Empty Table blind -> Because every city, artist, and union witness gathers at 9:15 PM over Beat 1's worn white spike tape and Ewan's Sitka spruce, Julian answers Beat 1's question with empty hands and walks out beside Simone -> Irreversible series finale: a living open house stands permanently free of its founder beneath one warm ghost light.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gives a tearful farewell monologue calling Julian his mentor.",
                    "original_chosen_reaction": "Starts to say 'Goodnight, boss', catches himself cleanly, and corrects it to 'Goodnight, Julian.'",
                    "new_light_reframe": "Captures the exact Beat 1 -> Beat 320 transformation from hierarchy to equality in four spoken words.",
                    "voice_fingerprint_check": "Quick, self-catching, unsentimental Newark honesty belongs solely to Rafael.",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Cries shutting down the console.",
                    "original_chosen_reaction": "Calls 9:16 PM crisp as Beat 1's booth mic, logging zero emergency clocks and one unmarked script on the tray.",
                    "new_light_reframe": "Bookends Beat 1's exact 9:16 PM stage-manager timestamp with effortless poetic precision.",
                    "voice_fingerprint_check": "Crisp, unsentimental stopwatch authority belongs uniquely to Claire.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total unhurried stillness stepping off Beat 1's worn white spike tape with zero desire to look back at Row Four.",
                    "whole_life_pressure": "A warm loaf of Bleecker sourdough and an ordinary Tuesday morning waiting on Grove Street.",
                    "sensory_perceptions": {
                        "sight": "One warm ghost light glowing across bare Sitka spruce, worn white spike tape, and the half-clicked kitchen door stirring gently.",
                        "hearing": "Naomi in Chicago, Tessa in London, and Rafael correcting 'boss' to 'Julian.'",
                        "touch_and_kinesthetics": "Simone's warm fingers closing easily around his empty palm; Beat 64's lone brass key quiet in his pocket.",
                        "smell": "Fresh Sitka spruce and warm June breeze off West 44th Street.",
                        "taste": "Clean Manhattan summer night air.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass at 9:15:45 PM; Beat 64 receiving Grove Street's brass key; Beat 128 two ghost lights; Beat 192 Scottish spruce; Beat 256 South Bank ghost light."],
                    "emotions": {"surface_emotion": "transcendent_series_finale_completion_grace", "hidden_underlying_emotion": "deep_quiet_joy_becoming_an_ordinary_free_man"},
                    "needs": ["Walk home to Grove Street beside Simone"],
                    "intentions": "Step quietly out through the stage door into the warm June night.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant quiet looking once back at the half-latched door glowing under the ghost light before stepping outside.",
                    "whole_life_pressure": "Her mother takes the morning train back to Boston after breakfast.",
                    "sensory_perceptions": {
                        "sight": "Nadia Patel clicking off the work-lamps so only the ghost light warms Ewan's spruce.",
                        "hearing": "Claire calling 9:16 PM sharp across the quiet auditorium.",
                        "touch_and_kinesthetics": "Julian's empty hand warm and steady inside hers.",
                        "smell": "Warm pine wood and June night air through the stage door.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1 asking Julian on this exact white spike tape whether he clicked tarnished brass to save Act Two or just prove he still could."],
                    "emotions": {"surface_emotion": "radiant_series_finale_belonging", "hidden_underlying_emotion": "complete_peace_knowing_his_answer_lived_in_every_step"},
                    "needs": ["Walk home to Grove Street with Julian"],
                    "intentions": "Step out onto West 44th Street hand in hand into their open future.",
                    "internal_monologue": "Nineteen months ago I asked him why he clicked that brass lighter on this exact white tape. Tonight his hands are empty, the house breathes without him, and he is walking home beside me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, amused Mayfair satisfaction sipping a late single malt across Shubert Alley after Cortlandt's dark-night wrap.",
                    "whole_life_pressure": "Boarding an afternoon Concord-style return flight to Heathrow tomorrow to launch Hargrave's European Clean-Glass cinema tour.",
                    "sensory_perceptions": {"sight": "West 45th Street's marquee dimmed over Cortlandt Theatre's Best Direction banner.", "hearing": "Midtown summer cabs humming along Eighth Avenue.", "touch_and_kinesthetics": "Heavy crystal tumbler cool against his fingers.", "smell": "Peat smoke and warm June rain.", "taste": "Aged Islay single malt."},
                    "triggered_memories": ["Beat 70 waiting beside St. Mark's steel freight elevator thinking Julian Kaczmarek could be bought for £300K."],
                    "emotions": {"surface_emotion": "urbane_mayfair_satisfaction", "hidden_underlying_emotion": "genuine_sporting_admiration_for_broadways_finest_adversary"},
                    "needs": ["Toast a historic spring and prepare for Heathrow tomorrow"],
                    "intentions": "Raise his glass quietly toward West 44th Street across the alley.",
                    "internal_monologue": "Nineteen to thirteen, two Tonys on Forty-Fifth Street, three on Forty-Fourth, and Clean-Glass paying dividends from Manchester to Manhattan. Well played, Kaczmarek; well played indeed.",
                    "offscreen_activity": "Raises a quiet single malt across Shubert Alley inside Cortlandt's dark lobby ahead of his Heathrow return.",
                },
            ],
        },
        "screenplay_beat": {"script": script320},
        "player_handoff": {
            "active_dilemma": "SERIES COMPLETE AT BEAT 320: All five seasons, 320 sequential beats, and every institutional and personal compact have reached their permanent, earned resolution.",
            "prompt": "END OF SERIES - THE FOURTH WALL REHEARSAL (BEATS 1-320 COMPLETE).",
        },
    }

    return [(p317, beat317), (p318, beat318), (p319, beat319), (p320, beat320)]


def build_chunk_22_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential beats (305-320) of Season 5 Act IV (GRAND SERIES FINALE)."""
    return (
        build_chunk_22_part_a()
        + build_chunk_22_part_b()
        + build_chunk_22_part_c()
        + build_chunk_22_part_d()
    )


def append_curated_chunk_22_qa(qa_path: Path) -> int:
    """Append 10 curated grand Beat 1->320 Series Finale cross-season multi-hop QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated = [
        {
            "category": "series_finale_brass_motif_beat_1_to_320",
            "target_entity": "obj_brass_lighter",
            "evidence_beats": [1, 4, 28, 42, 64, 203, 245, 272, 289, 301, 302, 313, 319, 320],
            "question": "Trace the complete five-season material transformation of brass and metal keys across Beats 1 through 320, distinguishing Julian's Beat 1 tarnished brass lighter, Beat 64's brass Grove Street key, Julian's plain steel director's office key, and Ewan MacAllister's twin machined brass lock pins.",
            "ground_truth": {
                "metal_and_key_arc": "The series opens at 9:15:45 PM in Beat 1 with Julian clicking a tarnished brass lighter to manipulate Simone's pacing on white spike tape; after handing it unclicked to Simone in Beat 4 and retiring it to Claire's drawer in Beat 28, Julian permanently deeds the lighter into Actors' Equity Archive Vault under notarized File 44-B (Beat 42), where it remains sealed forever through Beat 320. In Beat 64, Simone places an ordinary brass Grove Street spare key into Julian's open palm; by Season 5, after Julian removes his plain steel St. Mark director's office key and transfers it permanently onto Claire's PATEL / BROOKS callboard hook (Beats 272, 277, lifted by Nadia Patel and Devon Brooks in Beat 289), Beat 64's Grove Street key sits completely alone on Julian's key ring (Beats 289, 319, 320). Meanwhile, Clydeside carpenter Ewan MacAllister transforms brass from a tool of coercion into a safeguard of artistic honesty by machining twin physical brass focus-lock and base-dowel pins (Beats 203, 245) that immobilize Clive Henshaw's 35mm wide lens below 16.0 dB across Lyttelton (15.8 dB, Beat 250), St. Mark (15.7 dB, Beat 301), and Cortlandt Theatre (15.6 dB, Beat 302), resting silently beside Claire's unlocked Equity ledger at Series Curtain (Beats 313, 320)."
            },
        },
        {
            "category": "honest_five_way_tony_nominations_split_and_radio_city_non_sweep",
            "target_entity": "trg_five_seat_repertory_equal_cast_pact",
            "evidence_beats": [280, 282, 304, 305, 307, 316, 317],
            "question": "Detail the exact May 2, 2028 Tony Nominations results (Beat 305) and June 11, 2028 Radio City Tony Awards outcomes (Beat 317) across both St. Mark and Alistair Finch's Cortlandt Theatre, explaining how 5-way Leading ballot splitting played out honestly without a fairy-tale sweep.",
            "ground_truth": {
                "tony_nominations_and_ceremony": "Following Helen Brennan's 9-3 ruling granting all five equal leads Leading eligibility with zero Ensemble Shield (Beat 282) and 768 of 800 Tony voters reached across five independent cities (Beat 304), Tue May 2 Nominations morning (Beat 305) delivered 7 nominations for St. Mark (Best Play for Daniel's Winter Quarters, Best Revival for The Glass Porch, Best Direction for Julian, Lighting, Sound, and ONLY 2 of 5 equal leads: Simone Baptiste in Leading Actress and Callum Reid in Leading Actor) while 5-way splitting knocked Rafael, Imogen Adeyemi, and Hannah Doyle off the ballot, opposite 6 nominations for Alistair Finch's Hargrave at Cortlandt (including Direction for Peter Halvorsen and Leading Actor). Rafael voiced raw honest sting at 8:37 AM without breaking ranks, and Simone processed private survivor ache on Grove Street (Beat 307). On Tony Sunday Jun 11 (Beat 317), St. Mark won 3 major Tonys (Best Play for Daniel, Best Revival for The Glass Porch bringing all 5 leads, Claire, Ewan, and Greg onstage together, and Best Leading Actress for Simone Baptiste, who named Imogen, Hannah, Rafael, Callum, and Naomi Delgado in Chicago onstage), while Cortlandt won 2 major Tonys cleanly: Hargrave's lead beat Callum Reid for Leading Actor, and Peter Halvorsen beat Julian Kaczmarek for Best Direction, leaving Julian completely free of envy in collegial peer closure."
            },
        },
        {
            "category": "broadway_32_house_master_contract_19_13_ratification_and_dual_tier_law",
            "target_entity": "trg_broadway_clean_glass_master_ratification_window",
            "evidence_beats": [290, 295, 296, 302, 303, 306, 309, 310, 316, 318],
            "question": "Trace the complete 32-house Broadway Master Contract vote progression from 3-vs-29 (Beat 288) through 10-vs-22 (Beat 295), 14-vs-18 (Beat 306), and the final May 5 19-13 ratification (Beat 310), naming Victor Chen's counter-offer, Samuel Roth's swing question, the Clause B Dual-Tier solution, Diane Kessler's post-vote position, and Broadway's third live Clean-Glass house.",
            "ground_truth": {
                "ratification_arc": "After Evelyn Cho (Astor & Mansfield) peeled 7 houses off Diane Kessler's 29-house wall on Apr 12 (moving Broadway to 10 vs. 22, Beat 295) and Nordic Art-House + Alistair's European partners matched Victor Chen's $2.4M advance revocation (Beat 303), 4 more houses flipped off May 2's 13 combined Clean-Glass Tony nominations, raising the tally to 14 vs. 18 (Beat 306). Victor Chen counter-struck immediately over lunch with an $18M / 60-month Hybrid Sunset commercial advance pool, freezing swing landlords who feared Equity US would ban commercial streaming on tourist musicals. Julian, Greg Okafor, Priya Subramanian, and Evelyn Cho pivoted away from compulsion to Clause B: a permanent Dual-Tier Master Contract establishing an Optional Clean-Glass Perpetual Residual Tier (<= 16.0 dB fixed brass-pinned glass + recoupment-indexed equal-pool perpetual residuals + ironclad ban on League lockouts/voter blackouts) while allowing holdout commercial houses to keep their negotiated commercial streaming tier. On Fri May 5 at 26 Federal Plaza (Beats 309-310), answering independent 3-house owner Samuel Roth's blunt floor question unlocked Roth's 3 houses plus 2 Midtown straight-play owners (14 + 5 = 19), carrying ratification 19-13 before Commissioner Raymond Morales and retiring both trg_broadway_clean_glass_master_ratification_window and trg_broadway_clean_glass_homecoming_pact to expired. Diane Kessler signed certification coldly while holding 13 major commercial musical houses (60% of tourist grosses) on Hudson Stream; by Tony Sunday Jun 11 (Beat 316), Evelyn Cho's Astor Theatre executed Broadway's third live Clean-Glass rider beside St. Mark and Cortlandt."
            },
        },
        {
            "category": "nadia_patel_devon_brooks_open_house_world_premiere_and_founder_succession",
            "target_entity": "trg_coop_founder_succession_crucible",
            "evidence_beats": [255, 263, 272, 277, 286, 289, 294, 300, 303, 308, 311, 312, 313, 318],
            "question": "Trace Nadia Patel and Devon Brooks's co-directing journey on Daniel's 118-page The Open House through Final Invited Dress (Beat 308), Opening Night Curtain (Beats 311-312), and autumn London transfer (Beats 313, 318), specifying where Julian sat, what emergent stage moment defined their production, and which three triggers retired on May 6.",
            "ground_truth": {
                "succession_and_premiere": "Elected 6-0 under Clause Four's zero-founder-appeals Shared-Floor Co-Directing Compact (Beat 277), Nadia Patel and Devon Brooks took active custody of Julian's surrendered plain steel director's office key on Apr 10 (Beat 289), solved Act Two turnaround via Ewan's 21m35s-21m40s flush brass-spline deck channel (Beats 294, 308) and Split-Deck union rest scheduling (Beat 300), and solved Cue 84 via Clause Four on Apr 28 (Beat 303). Through Final Invited Dress on Thu May 4 (Beat 308) and World Premiere Opening Night on Sat May 6 (Beats 311-312), Julian honored his surrendered steel key 100%, sitting strictly empty-handed as an invited peer guest in Row Ten, Seat Four (never Row Four!) beside Daniel (red pen capped) while Naomi Delgado, Tessa Byrne, Sir Malcolm Aldridge, Gareth Price, Harriet Benton, Robert Gallagher, Peter Halvorsen, and Alistair Finch (paid Row Nine aisle seat) filled the 500-seat house. Their signature emergent moment - Cue 84's cold amber light slicing across Ewan's unlatched brick wall as the half-clicked kitchen door swung open two inches in a live draft - held 8 electrifying seconds of wholly original rhythm earning a 500-seat standing ovation, Gallagher's 5-star review ('A Company That Outlived Its Architect'), and Tessa Byrne's October Royal Court London transfer offer (signed Beat 318). At Beat 312, all three remaining succession/premiere triggers retired cleanly to expired: trg_open_house_tech_and_premiere_crucible, trg_shared_floor_co_directing_compact, and trg_coop_founder_succession_crucible."
            },
        },
        {
            "category": "julian_creative_rebirth_the_empty_table_106_pages_blind_submission",
            "target_entity": "obj_julian_manuscript",
            "evidence_beats": [283, 292, 299, 304, 307, 314, 315, 319, 320],
            "question": "Trace the complete page-by-page evolution of Julian Kaczmarek's brand-new original handwritten play from Beat 283 through Beat 320, including its title, exact page milestones, the commercial Broadway directing offer he turned down to finish it, and how he submitted it on June 12.",
            "ground_truth": {
                "manuscript_progression": "After surrendering St. Mark's steel director's office key and feeling new creative space open after Helen Brennan's 9-3 ruling (Beat 283), Julian began writing raw penciled pages from scratch at 6 AM on Grove Street with zero psychological tricks or shortcuts: 4 pages on Mon Apr 10 (Beat 292, admitting beginner fear to Simone), 28 pages on Tue Apr 18 (Beat 299, reading four unedited lines aloud to Simone about an empty table), 34 pages on Sun Apr 30 (Beat 304), 46 pages on Wed May 3 (Beat 307), and 82 pages on Sun May 14 (Beat 314), when Julian politely declined Evelyn Cho's lucrative October Clean-Glass commercial revival directing offer at Astor Theatre in front of Martha and Daniel so he could finish writing honestly. On Tony Awards Eve, Sat Jun 10 (Beat 315), Julian completed his 106-page handwritten first draft tied with kitchen twine and titled in pencil 'THE EMPTY TABLE.' On Mon Jun 12 (Beats 319-320), Julian stripped his name completely off the cover page, sealed all 106 pages inside a plain unmarked manila envelope addressed blind to Nadia Patel, Devon Brooks, Tessa Byrne, and Naomi Delgado's autumn reading pool with zero founder privilege, and laid it quietly onto St. Mark's open script tray before walking out beneath Beat 320's ghost light."
            },
        },
        {
            "category": "naomi_delgado_permanent_chicago_home_arc_beat_67_to_320",
            "target_entity": "npc_naomi",
            "evidence_beats": [67, 78, 95, 190, 199, 250, 262, 265, 293, 304, 308, 311, 313, 316, 317, 318, 320],
            "question": "Track Naomi Delgado's multi-season trajectory from St. Mark Equity standby (Beat 67) through her permanent Chicago storefront residency (Beats 190-320), explaining how the Series Finale honors her Chicago home without erasing it.",
            "ground_truth": {
                "naomi_chicago_permanence": "Hired as St. Mark's Equity standby under the Standby Sovereignty Clause (Beat 67), Naomi saved Broadway during December's blizzard (Beat 78) and January's 92.8% Cure Matinee (Beat 95), earned an equal £4,800 Edinburgh profit-share voucher, and executed her clean August 25 handoff (Beat 190) to open her own thriving storefront directing-and-starring artistic home in Chicago's Lakeview neighborhood. Across Seasons 4 and 5, she never abandons Chicago: she cheers Imogen Adeyemi as her equal fifth-seat successor (Beats 199, 262), hosts Chicago's sold-out Music Box screenings for both Lyttelton's Nov 11 capture (Beat 250) and 148 Midwest Tony voters countering Victor Chen's blackout (Beats 293, 304), flies east strictly for a 72-hour peer visit to cheer Nadia and Devon's Final Invited Dress and World Premiere of The Open House (Beats 308, 311, 313) before boarding her 6:40 PM Sunday flight straight back to Lakeview for summer tech, hosts 300 Chicago fans at Music Box's Tony watch party where Simone names her onstage at Radio City (Beats 316-317), confirms her storefront is funded through 2029 (Beat 318), and joins St. Mark's 9:15 PM Beat 320 Series Curtain live on speaker at 8:15 PM CDT from Southport Avenue."
            },
        },
        {
            "category": "complete_retirement_of_all_eight_season_5_triggers_to_zero_active",
            "target_entity": "grp_production_equity",
            "evidence_beats": [304, 310, 312, 318, 319, 320],
            "question": "List all eight triggers active entering Chunk 22 at Beat 304 and identify the exact beat and in-world resolution by which every single trigger retired cleanly to expired so 0 active clocks remained at Beat 320.",
            "ground_truth": {
                "complete_trigger_retirement_ledger": "Entering Beat 305, 8 triggers were active: (1) trg_broadway_clean_glass_master_ratification_window and (2) trg_broadway_clean_glass_homecoming_pact BOTH retired cleanly to expired in Beat 310 (Fri May 5, 1:45 PM EDT) upon Commissioner Morales's certified 19-13 Broadway Master Contract ratification of the Optional Clean-Glass Perpetual Residual Tier; (3) trg_open_house_tech_and_premiere_crucible, (4) trg_shared_floor_co_directing_compact, and (5) trg_coop_founder_succession_crucible ALL THREE retired cleanly to expired in Beat 312 (Sat May 6, 10:28 PM EDT) upon Nadia Patel and Devon Brooks's triumphant World Premiere Curtain of The Open House with zero founder floor intervention; (6) trg_transatlantic_coop_guild_charter and (7) trg_five_seat_repertory_equal_cast_pact BOTH graduated cleanly to expired in Beat 318 (Mon Jun 12, 11:30 AM EDT) as Year Two closed debt-free across four cities and equal-cast repertory became permanent standing dual-union Guild bylaws; and (8) trg_offstage_parity_vow retired cleanly to expired in Beat 319 (Mon Jun 12, 6:45 PM EDT) when Simone retired their conditional defensive rulebook off the kitchen counter into unconditional lived adult life on Grove Street - leaving exactly 0 active triggers at Beat 320."
            },
        },
        {
            "category": "offstage_parity_arc_hell_s_kitchen_to_grove_street_beat_13_to_319",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 22, 50, 64, 74, 200, 253, 292, 299, 307, 315, 319, 320],
            "question": "Trace the evolution of Julian and Simone's Offstage Parity Rule from its founding in Hell's Kitchen (Beat 13) through its retirement on Grove Street (Beat 319), showing how both emotional candor and physical intimacy evolved once Julian stopped hiding behind director armor.",
            "ground_truth": {
                "offstage_parity_evolution": "Simone originally established Offstage Parity in Beat 13 inside Julian's Hell's Kitchen loft as a strict defensive guardrail forbidding Julian from touching his brass lighter, quoting the play, or narrating her motives like a director behind glass. Tested through Beat 22, broken and earned back on Simone's clock in Beat 50, and anchored by Beat 64's ordinary brass Grove Street spare key, the rule matured across Seasons 2-5 into a sanctuary of mutual unarmored truth across Grove Street, Edinburgh, and Southwark. In Chunk 22, Simone openly voiced her post-nominations survivor ache in Beat 307 beside Julian's 46 fresh pages and her Tony Eve sovereignty beside his twine-bound 106-page manuscript The Empty Table in Beat 315. On Mon Jun 12 evening (Beat 319), after parking her Best Actress Tony casually between kosher salt and olive oil and watching Julian seal his blind submission with only Beat 64's lone brass key on his ring, Simone retired trg_offstage_parity_vow cleanly off the kitchen counter into unconditional lived adult life before walking him up to West 44th Street for Beat 320's final curtain."
            },
        },
        {
            "category": "six_curtain_nine_fifteen_pm_structural_symmetry_beat_1_to_320",
            "target_entity": "loc_rehearsal_stage",
            "evidence_beats": [1, 64, 128, 192, 256, 320],
            "question": "Compare the exact six structural 9:15 PM milestones anchoring the entire 320-beat five-season series (Beats 1, 64, 128, 192, 256, and 320), tracing location, lighting, brass/metal object state, and how Julian answers Simone's Beat 1 question at Series Curtain.",
            "ground_truth": {
                "six_915_milestones": "Every major season threshold locks onto 9:15 PM local time: (1) Beat 1 (Wed Nov 4, 2026, 9:15:45 PM EST, St. Mark loft): harsh overhead work-lights, Julian clicks a tarnished brass lighter on white spike tape while Simone asks whether he clicked it to save Act Two or just prove he still could; (2) Beat 64 (Sun Nov 22, 2026, 9:15 PM EST, St. Mark): single warm ghost light over white spike tape, File 44-B lighter sealed in Equity vault, Simone gives Julian Beat 64's Grove Street brass key; (3) Beat 128 (Sun Mar 14, 2027, 9:15 PM GMT, Royal Court London): two ghost lights across London and St. Mark launching the Transatlantic Co-Op Charter; (4) Beat 192 (Sun Aug 29, 2027, 9:15 PM BST, Royal Lyceum Edinburgh): single ghost light over Ewan's Sitka spruce closing 98.7% Edinburgh and Naomi's Chicago handoff; (5) Beat 256 (Mon Nov 15, 2027, 9:15 PM GMT, NT Lyttelton South Bank): ghost light beside Ewan's twin 15.8 dB brass lock pins closing 3-0 UK appellate Clean-Glass law and launching Season 5's Homecoming and Founder Succession; and (6) Beat 320 (Mon Jun 12, 2028, 9:15 PM EDT / Tue Jun 13 2:15 AM BST / 8:15 PM CDT, St. Mark Repertory): Ewan's Sitka spruce bolted straight over Beat 1's worn white spike tape, Callum's felt chair, Rafael's flush 86-second ramp, Ewan's twin 15.7/15.6 dB brass pins, the PATEL / BROOKS steel key hook, and Nadia and Devon's half-clicked kitchen door ajar in the June breeze - Julian drops his unmarked blind script on Claire's tray, holds only Beat 64's Grove Street key, answers Beat 1's question with empty hands, and walks out beside Simone as Nadia clicks off the last work-lamp leaving one steady ghost light over an open house."
            },
        },
        {
            "category": "series_finale_exact_may_june_2028_calendar_and_three_city_timezones",
            "target_entity": "pc_julian",
            "evidence_beats": [304, 305, 307, 309, 310, 311, 312, 314, 315, 317, 318, 320],
            "question": "Verify the exact monotonic May-June 2028 leap-year timestamps, days of the week, and three-city timezone offsets (EDT UTC-4, CDT UTC-5, BST UTC+1) spanning Chunk 22 from Beat 305 through Beat 320.",
            "ground_truth": {
                "finale_calendar_verification": "Chunk 22 advances strictly monotonically from Beat 304 (Sun Apr 30, 2028 21:15:00Z / 5:15 PM EDT) across 42 days and 4 hours to Beat 320 (Tue Jun 13, 2028 01:15:00Z = Mon Jun 12, 2028 9:15 PM EDT / Tue Jun 13 2:15 AM BST / Mon Jun 12 8:15 PM CDT), honoring exact 2028 leap-year calendar days throughout: Tue May 2 Tony Nominations (8:30 AM EDT = 12:30Z, Beat 305), Wed May 3 Grove Street night (10:10 PM EDT = Thu May 4 02:10Z, Beat 307), Thu May 4 Final Invited Dress (11:30 AM EDT = 15:30Z, Beat 308), Fri May 5 32-House FMCS Assembly & 19-13 Ratification (10:30 AM & 1:45 PM EDT = 14:30Z & 17:45Z, Beats 309-310), Sat May 6 World Premiere Opening Night of The Open House (7:52 PM & 10:28 PM EDT = 23:52Z & Sun May 7 02:28Z, Beats 311-312), Sun May 14 Week Ten & Astor offer (2:30 PM EDT = 18:30Z, Beat 314), Sat Jun 10 Tony Eve (10:15 PM EDT = Sun Jun 11 02:15Z, Beat 315), Sun Jun 11 Tony Awards Evening (6:10 PM & 10:40 PM EDT = 22:10Z & Mon Jun 12 02:40Z, Beats 316-317), and Mon Jun 12 Final Ledger, Grove Street retirement, and 9:15 PM Grand Series Curtain (11:30 AM, 6:45 PM, and 9:15 PM EDT = 15:30Z, 22:45Z, and Tue Jun 13 01:15Z, Beats 318-320)."
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def write_series_complete_chronicle(
    out_dir: Path,
    summary: dict[str, Any],
) -> tuple[Path, Path]:
    """Emit SERIES_COMPLETE_CHRONICLE.md and chunk_23_handoff.md marked SERIES COMPLETE @ BEAT 320."""
    chronicle_text = f"""# SERIES COMPLETE CHRONICLE: THE FOURTH WALL REHEARSAL (BEATS 1-320)

- **Scenario:** `broadway_avant_garde_director` - *The Fourth Wall Rehearsal*
- **Status:** **SERIES COMPLETE @ BEAT 320** (5 Seasons, 22 Chunks, 19 Months & 8 Days In-World)
- **In-World Timeline:** `2026-11-04T21:15:45Z` (Wed Nov 4, 2026, 9:15:45 PM EST) -> `2028-06-13T01:15:00Z` (Mon Jun 12, 2028, 9:15 PM EDT / Tue Jun 13 2:15 AM BST / Mon Jun 12 8:15 PM CDT)
- **Final Cumulative Beat Count:** `{summary['cumulative_beats']}` beats
- **Cumulative Visible Words (`FULL_SCREENPLAY.fountain`):** `{summary['cumulative_visible_words']:,}` words
- **Cumulative Total Words (with full simulation notes):** `{summary['cumulative_total_words_with_notes']:,}` words
- **Benchmark Multi-Hop QA Items:** `{summary['benchmark_qa']['total_qa_items']}` items
- **Active Hanging Triggers at Series Curtain:** `{summary['active_triggers_count']}` (`0` unresolved clocks; all `{summary['all_triggers_tracked_count']}` series triggers cleanly retired into permanent lived law!)
- **Mechanical Audit:** `{summary['chunk_22_errors']}` errors, `{summary['chunk_22_warnings']}` warnings, `{summary['full_screenplay_em_dashes']}` em-dashes, `{summary['full_screenplay_en_dashes']}` en-dashes, `rolling_lexicon_counts: {{}}`

---

## Grand Five-Season Structural Tapestry (Beats 1-320)

1. **Season 1 (Beats 1-64, Nov 4 - Nov 22, 2026 - West 44th Street, New York):** From one tarnished brass lighter click on worn white spike tape at 9:15:45 PM (Beat 1) through Actors' Equity File 44-B permanently vaulting the lighter (Beat 42), unplugging the row-ten god-mic (Beat 48), surviving Robert Gallagher and Hannah Doyle's Critics' Preview (Beats 52-57), and closing Beat 64 at 9:15 PM beneath one ghost light as Simone places Beat 64's ordinary brass Grove Street spare key in Julian's palm.
2. **Season 2 (Beats 65-128, Dec 8, 2026 - Mar 14, 2027 - New York & Royal Court London):** Naomi Delgado holds Broadway's winter floor under the Standby Sovereignty Clause (Beats 67, 78, 95) while Julian faces Hannah Doyle's Sloane Square Open-Minutes Charter, exposes trustee leak sabotage cleanly on the record with Owen Pritchard (Beats 99-102), stakes his £35K personal savings, co-founds the Transatlantic Co-Op Guild Charter (Beat 126), and closes Beat 128 beneath two transatlantic ghost lights.
3. **Season 3 (Beats 129-192, Apr 6 - Aug 29, 2027 - New York, London & Royal Lyceum Edinburgh):** Enduring Clause Four's automatic fee freeze, Graham Whitaker's September charity subordination deed, Julian's own logged 72-hour floor suspension before Dr. Fiona Campbell (Beat 153), and Alistair Finch's King's Theatre rivalry with Peter Halvorsen, Ewan MacAllister builds the Sitka spruce deck for Edinburgh's 98.7% triumph, Naomi completes her Aug 25 handoff to her thriving Chicago storefront home, £75K returns via Exception Two, and Beat 192 closes at 9:15 PM on Scottish spruce.
4. **Season 4 (Beats 193-256, Sep 20 - Nov 15, 2027 - National Theatre South Bank, London):** Manchester veteran Imogen Adeyemi joins as equal fifth lead; Clive Henshaw's 15.8 dB wool-baffled Blind-Lens Test inspires Ewan MacAllister's twin machined brass focus-lock pins; Associate Director Nadia Patel leads Covent Garden's 13-to-1 Equity stand; 450 cinemas witness Nov 11's unmoving wide frame (with Callum's felt chair and Rafael's 86-second flush spruce ramp); Lady Justice Ashworth codifies Clean-Glass perpetual residuals 3-0 under UK TULRCA law (Beat 252); regional screens fund 13 state schools (£92,500); and Beat 256 launches Season 5's Broadway Homecoming & Founder Succession beneath Lyttelton's 9:15 PM ghost light.
5. **Season 5 - THE FINAL SEASON (Beats 257-320, Feb 28 - Jun 12, 2028 - West 44th & 45th Streets, Foley Square & Grove Street):**
   - **Act I-II (Beats 257-288):** Ewan bolts Sitka spruce over Beat 1's worn white spike tape; all 5 leads win Helen Brennan's 9-3 Leading Eligibility ruling (facing real 5-way splitting); Alistair Finch tears Diane Kessler's 32-theatre Lockout Pledge in half strictly for Broadway Clean-Glass profit; Nadia Patel and Brooklyn Obie-winner Devon Brooks win 6-0 ratification of Clause Four's Shared-Floor Co-Directing Compact taking permanent possession of Julian's plain steel director's office key.
   - **Act III (Beats 289-304):** Commissioner Raymond Morales denies Diane Kessler's 29-house FMCS standstill after Evelyn Cho (Astor & Mansfield) cracks Broadway 10 vs. 22 on recoupment-indexed perpetual residuals; NYC/Chicago/London/LA/SF independent screenings reach 768 of 800 Tony voters; BOTH St. Mark (`15.7 dB` through a West 44th siren) and Cortlandt (`15.6 dB`) pass federal hardware audits; Nordic Art-House & Alistair's European partners replace Victor Chen's revoked $2.4M advance dollar for dollar; Nadia & Devon pass Cue 84 First Tech cleanly via Clause Four while Julian writes his first 34 raw pages on Grove Street.
   - **Act IV - GRAND SERIES FINALE (Beats 305-320):**
     - **Tue May 2 Tony Nominations (Beat 305):** 100% honest 5-way splitting awards St. Mark 7 nominations (Best Play, Best Revival, Direction, Lighting, Sound, plus ONLY 2 of 5 leads: Simone Baptiste & Callum Reid) vs. Cortlandt's 6; Rafael names the real human sting without fracturing ensemble loyalty.
     - **Fri May 5 32-House Broadway Master Contract Ratification (Beats 306, 309-310):** Answering Victor Chen's $18M 60-month Hybrid Sunset lunch counter-offer and 3-house owner Samuel Roth's blunt floor question with Clause B's boycott-proof **Optional Clean-Glass Perpetual Residual Tier**, Broadway ratifies **19-13** before Commissioner Morales (Diane Kessler retaining 13 commercial houses on Hudson Stream; Evelyn Cho's Astor Theatre signing Broadway's 3rd live Clean-Glass rider by June 11!), retiring `trg_broadway_clean_glass_master_ratification_window` and `trg_broadway_clean_glass_homecoming_pact`.
     - **Sat May 6 World Premiere of *The Open House* (Beats 308, 311-313):** Sitting empty-handed as a peer guest in **Row Ten, Seat Four** beside Daniel, Naomi Delgado (visiting 72 hours from her thriving Chicago storefront), Tessa Byrne, Sir Malcolm, Gareth, Harriet, Halvorsen, and Alistair Finch (Row Nine aisle), Julian watches Nadia Patel and Devon Brooks's emergent Cue 84 half-clicked door draft earn a 500-seat standing ovation, Gallagher's 5-star review, and Royal Court's October transfer, retiring `trg_open_house_tech_and_premiere_crucible`, `trg_shared_floor_co_directing_compact`, and `trg_coop_founder_succession_crucible`.
     - **Creative Rebirth & Honest Tony Night (Beats 314-319):** Declining Evelyn Cho's lucrative October Astor Theatre directing offer (Beat 314), Julian finishes his 106-page handwritten original play ***The Empty Table*** on Grove Street beside Simone (Beat 315) and seals it anonymously for blind submission (Beat 319). On Sun Jun 11 at Radio City (Beat 317), St. Mark wins 3 Tonys (**Best Play** Daniel, **Best Revival** *The Glass Porch*, **Best Leading Actress** Simone naming all 5 peers + Naomi in Chicago), while Cortlandt cleanly wins **Best Direction** (Peter Halvorsen over Julian, zero envy!) and **Leading Actor** (over Callum). On Mon Jun 12 (Beats 318-319), the final three vows (`trg_transatlantic_coop_guild_charter`, `trg_five_seat_repertory_equal_cast_pact`, `trg_offstage_parity_vow`) graduate cleanly into permanent standing Guild bylaws and unconditional lived life (`0` active triggers!).
     - **Beat 320 GRAND SERIES CURTAIN (*Ghost Light, Open House*):** At `9:15 PM EDT` on West 44th Street, Julian drops his unmarked blind script onto Claire's open reading tray, holds only Beat 64's lone brass Grove Street key, answers Beat 1's question with empty hands across NYC, Chicago, and London, and walks quietly out into the warm June night beside Simone as Nadia Patel clicks off the last work-lamp leaving one warm ghost light burning over Ewan's Sitka spruce, Beat 1's worn white spike tape, and a gently stirring half-clicked door. **END OF SERIES.**
"""
    assert "\u2014" not in chronicle_text, "SERIES_COMPLETE_CHRONICLE.md contains em-dash!"
    assert "\u2013" not in chronicle_text, "SERIES_COMPLETE_CHRONICLE.md contains en-dash!"

    chronicle_path = out_dir / "SERIES_COMPLETE_CHRONICLE.md"
    chronicle_path.write_text(chronicle_text, encoding="utf-8")

    handoff_23_path = out_dir / "chunk_23_handoff.md"
    handoff_23_text = (
        "# SERIES COMPLETE @ BEAT 320 - NO FURTHER CHUNKS REQUIRED\n\n"
        "- **Scenario:** `broadway_avant_garde_director` - *The Fourth Wall Rehearsal*\n"
        "- **Completion Status:** **GRAND SERIES FINALE COMPLETE AT BEAT 320** (`2028-06-13T01:15:00Z` / Mon Jun 12, 2028 9:15 PM EDT)\n"
        "- **Active Triggers Remaining:** `0`\n"
        "- **Full Series Chronicle:** See `SERIES_COMPLETE_CHRONICLE.md`.\n"
    )
    handoff_23_path.write_text(handoff_23_text, encoding="utf-8")
    return chronicle_path, handoff_23_path


def main() -> None:
    engine = ensure_chunk_21_checkpoint()
    beats = build_chunk_22_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 22, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 22 GRAND SERIES FINALE - Season 5 Act IV (Beats 305-320) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=305):
        raw_blob = player_input + "\n" + json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_blob, f"Beat {offset} contains forbidden em-dash!"
        assert "\u2013" not in raw_blob, f"Beat {offset} contains forbidden en-dash!"
        assert not re.search(r"\bPERMA\b", raw_blob), f"Beat {offset} mentions forbidden framework term!"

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
        assert engine.rolling_lexicon_counts == {}, (
            f"Beat {offset} triggered rolling lexicon counts: {engine.rolling_lexicon_counts}"
        )
        beat_metrics.append({
            "beat_id": offset,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "clean_words": clean_words,
            "dialogue_ratio": d_ratio,
            "inline_state_changes": v.metrics.get("inline_state_changes"),
        })

    assert engine.beat_count == 320, f"Expected 320 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Across the Grand Series Finale - Season 5 Act IV (May 2 - Jun 12, 2028, Beats 305-320), Tue May 2 Tony Nominations honored 100% honest "
        "5-way Leading ballot splitting: St. Mark earned 7 nominations (Best Play Daniel, Best Revival The Glass Porch, Direction Julian, Lighting, Sound, "
        "plus ONLY 2 of 5 leads: Simone Baptiste and Callum Reid) vs. Cortlandt's 6, with Rafael naming real sting without breaking ensemble solidarity. "
        "When Victor Chen countered Evelyn Cho's 14-vs-18 Clean-Glass momentum with an $18M 60-month Hybrid Sunset lunch pool, Julian, Greg Okafor, "
        "Priya Subramanian, and Evelyn pivoted to Clause B's boycott-proof Optional Clean-Glass Perpetual Residual Tier, answering 3-house swing owner "
        "Samuel Roth on Fri May 5 to ratify Broadway's five-year Master Contract 19-13 before Commissioner Raymond Morales (Diane Kessler holding 13 "
        "commercial houses; Evelyn's Astor Theatre signing Broadway's 3rd live Clean-Glass rider by June 11), cleanly retiring "
        "trg_broadway_clean_glass_master_ratification_window and trg_broadway_clean_glass_homecoming_pact. On Sat May 6, sitting empty-handed in Row Ten "
        "beside Daniel, Naomi Delgado (visiting 72 hours from her thriving Chicago storefront), Tessa Byrne, Sir Malcolm, Gareth, Harriet, Halvorsen, "
        "and Alistair Finch (Row Nine aisle), Julian watched Nadia Patel and Devon Brooks's emergent Cue 84 half-clicked door draft earn a 500-seat "
        "standing ovation, Gallagher's 5-star rave, and Royal Court's October transfer, retiring trg_open_house_tech_and_premiere_crucible, "
        "trg_shared_floor_co_directing_compact, and trg_coop_founder_succession_crucible. Declining Evelyn Cho's lucrative October Astor Theatre directing "
        "offer, Julian finished his 106-page handwritten original play The Empty Table beside Simone on Grove Street and sealed it blind with zero founder "
        "privilege. On Sun Jun 11 at Radio City, St. Mark won 3 Tonys (Best Play Daniel, Best Revival The Glass Porch, Best Leading Actress Simone naming "
        "all 5 peers plus Naomi in Chicago) while Peter Halvorsen won Best Direction over Julian (zero envy) and Cortlandt won Leading Actor. On Mon Jun 12, "
        "the final three core vows graduated cleanly into permanent standing Guild bylaws and unconditional Grove Street life (0 active triggers), closing "
        "Beat 320 at 9:15 PM EDT beneath one warm ghost light over Ewan's Sitka spruce, Beat 1's worn white spike tape, and a gently stirring half-clicked door."
    )
    engine.arc_summaries.append({
        "chunk_index": 22,
        "beat_range": "305-320",
        "time_span": "2028-05-02T12:30:00Z -> 2028-06-13T01:15:00Z (41d 12h 45m across 16 sequential beats - SERIES COMPLETE)",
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
    total_qa_with_curated = append_curated_chunk_22_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    # Verify zero em-dashes or en-dashes in all Chunk 22 beats in beats.jsonl
    chunk22_lines = (OUT_DIR / "beats.jsonl").read_text(encoding="utf-8").splitlines()[-16:]
    assert len(chunk22_lines) == 16
    for idx_c, ln_c in enumerate(chunk22_lines, start=305):
        assert "\u2014" not in ln_c, f"beats.jsonl Beat {idx_c} contains em-dash!"
        assert "\u2013" not in ln_c, f"beats.jsonl Beat {idx_c} contains en-dash!"

    chunk22_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    assert len(active_triggers) == 0, f"Expected 0 active triggers at Series Curtain, found: {active_triggers}"
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "series_status": "SERIES COMPLETE @ BEAT 320",
        "cumulative_beats": engine.beat_count,
        "chunk_22_beats": len(beats),
        "chunk_22_errors": total_errors,
        "chunk_22_warnings": total_warnings,
        "chunk_22_visible_words": chunk22_words,
        "chunk_22_avg_dialogue_ratio": round(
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
        "retired_series_finale_triggers": [
            "trg_broadway_clean_glass_master_ratification_window (Beat 310 -> expired)",
            "trg_broadway_clean_glass_homecoming_pact (Beat 310 -> expired)",
            "trg_open_house_tech_and_premiere_crucible (Beat 312 -> expired)",
            "trg_shared_floor_co_directing_compact (Beat 312 -> expired)",
            "trg_coop_founder_succession_crucible (Beat 312 -> expired)",
            "trg_transatlantic_coop_guild_charter (Beat 318 -> expired)",
            "trg_five_seat_repertory_equal_cast_pact (Beat 318 -> expired)",
            "trg_offstage_parity_vow (Beat 319 -> expired)",
        ],
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_22_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }

    chronicle_path, handoff_23_path = write_series_complete_chronicle(OUT_DIR, summary)
    summary["series_chronicle_path"] = str(chronicle_path)
    summary["chunk_23_handoff_path"] = str(handoff_23_path)

    print("\n=== CHUNK 22 (GRAND SERIES FINALE - SEASON 5 ACT IV) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
