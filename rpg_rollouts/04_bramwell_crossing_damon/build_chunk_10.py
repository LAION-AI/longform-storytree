"""Build Chunk 10 -- Season 2 Finale: Midnight of December Seventh (Beats 113-128)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 9 Season 2 Act III checkpoint
(`beat_count == 112` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 9 if needed), advances 16 sequential beats
(Beats 113-128) from Monday, Dec 7, 2026 (12:15 AM) through Tuesday, Dec 8, 2026 (10:45 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, retires all
8 completed Season 2 triggers cleanly while preserving the 3 enduring core world rules and
planting 2 crisp Season 3 hooks/triggers, appends a ~150-word Season 2 Finale chronicle
summary to `engine.arc_summaries`, and exports:
  - world_state.json (128 cumulative beats)
  - beats.jsonl (128 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 128 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6/7/8/9/10 cross-season QA items)
  - chunk_11_handoff.md (Season 3 Launchpad handoff brief for Beats 129-144)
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


def _build_chunk_10_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 113-116 (Snow on the Marshal Vans, Before the Glass Breaks, Palmetto Snow and Velvet Subpoenas, The Three-Judge Panel)."""

    # =========================================================================
    # BEAT 113: Snow on the Marshal Vans (Monday, Dec 7, 2026 | 12:15 AM)
    # =========================================================================
    move_113 = (
        "One hour and five minutes later at twelve-fifteen Monday morning as heavy mountain "
        "snow settles over Bramwell Courthouse square, I walk unhurriedly up the plowed "
        "brick curb beside unshielded Clara, Investigator Galloway, and Eleanor Marsh with "
        "my hands tucked warm inside my dark coat pockets and zero compulsion anywhere near "
        "the federal line. Watching Acting Sheriff Cole Harlan log two unmarked U.S. Marshal "
        "transport vans unloading the steel-strapped Fourth Seal escrow case onto the Annex "
        "ramp while Clerk Walter Hollis hurries out beneath the sodium lights waving a fresh "
        "faxed midnight order from Baltimore's three-judge appellate panel, I stop cleanly "
        "behind the yellow county sawhorse and ask Hollis calmly what ambush Hannah Greer "
        "just slipped onto the docket before dawn."
    )
    beat_113 = {
        "turn_metadata": {
            "beat_id": 113,
            "scene_title": "Snow on the Marshal Vans",
            "location_id": "loc_courthouse_square_exterior",
            "in_world_timestamp": "2026-12-07T00:15:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 12:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +1h 5m from Sunday 2026-12-06T23:10:00Z (Beat 112) to Monday 2026-12-07T00:15:00Z; grounded on snowbound Bramwell Courthouse Square.",
            "why_cut_here": "Pays off Beat 112's Marshal van arrival immediately while delivering a sharp procedural ambush: Baltimore's three-judge emergency panel moved opening gavel up to 8:30 AM and barred outside private demonstration equipment (targeting Julian Brooks's portable UV lamp), before Clerk Walter Hollis volunteers Bramwell County's own certified Virginia State Archival 365nm conservation lamp locked in Vault Two.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh and Clara want immediate verification of the federal panel's midnight courtroom rules before Julian Brooks's UV demonstration gets barred on a technicality; Hannah Greer's midnight order wants to lock outside optics out of Hearing Room One.",
                    "what_if_they_fail": "If Brooks cannot place ultraviolet light onto the Fourth Seal box's brass underside in open court, Horace Whitaker's 1864 fifth seal waiver stays invisible under dark lacquer while Delacroix bleeds the clock toward midnight.",
                    "why_now": "12:15 AM Monday, December 7: 23 hours and 45 minutes left until midnight sunset, and the panel just accelerated opening gavel to 8:30 AM.",
                },
                "value_charge_flip": "uv_trump_card: airtight -> procedurally_ambushed_then_rearmed",
                "active_opposition_and_clock": "23h 45m to Dec 7 midnight sunset; 8h 15m to accelerated 8:30 AM three-judge federal sitting; U.S. Marshals securing the Fourth Seal escrow case.",
                "someone_behaves_badly": "Investigator Galloway snaps sharply at Eleanor Marsh for letting federal clerks accept a midnight equipment bar without calling Magistrate Fletcher first, before catching himself and crediting Hollis's county vault solution.",
            },
            "core_problem": "Horace Whitaker's 1864 waiver sits physically ten feet away inside a steel Marshal case, yet Hannah Greer's midnight procedural order tries to blind the courtroom by barring private forensic lamps from Hearing Room One.",
            "pressure_and_dilemma": "Smuggling an unauthorized UV lamp risks immediate federal contempt and destroys admissibility; trusting only digital scans invites Greer's authenticity delay straight past midnight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded by free choice in snow beside vervain-steeped Marsh and Galloway.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere near U.S. Marshals, county deputies, or Clerk Hollis.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault Two's county archival inventory holds Bramwell's certified state conservation lamp lawfully under Clara's municipal custody.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway confirms Richmond's 98.4% handwriting seal lifts strictly at 9:00 AM, thirty minutes after the panel's accelerated 8:30 AM gavel.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Baltimore's three-judge appellate panel (Senior Judge Arthur Halstead, Judge Miriam Osei, Judge Dennis Callahan) just took formal winter jurisdiction at Bramwell Courthouse.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The steel-strapped mahogany Fourth Seal box crosses the Annex ramp under U.S. Marshal guard with Horace Whitaker's concealed 1864 fifth seal plate intact underneath.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Monday, December 7 has begun; exactly 23 hours and 45 minutes remain before midnight forfeiture.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Hannah Greer's midnight courtroom-equipment stipulation attempts to keep ultraviolet light off the box while buying 30 minutes ahead of Richmond's 9:00 AM warrant unsealing.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Four-Charter Seaboard Amicus Standing Order awaits formal clerk intake at 8:00 AM.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Halvorsen Manor's $1.8M liquid chancery escrow bond remains active and at full forfeiture risk through Monday's verdict.",
                },
            ],
            "who_knows_what": {
                "npc_clerk_hollis": {
                    "knows": [
                        "Senior Judge Arthur Halstead signed an emergency midnight administrative order advancing opening gavel to 8:30 AM and barring private outside laboratory devices from Hearing Room One",
                        "Bramwell County owns a state-certified 365-nanometer archival conservation inspection lamp logged on county property rolls inside Vault Two, which falls squarely under official courthouse equipment",
                    ],
                    "falsely_believes": [
                        "Hannah Greer only barred outside lab gear to slow down Julian Brooks's M-19 arson testimony"
                    ],
                    "hides": [
                        "Quiet small-county glee outfoxing Richmond appellate counsel using a 2018 Virginia Library preservation inventory ledger"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen or the coastal custodians"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Two unmarked U.S. Marshal vans just secured the steel Fourth Seal escrow case inside Annex Vault B under dual federal padlock",
                        "Senior Judge Halstead and two Maryland appellate judges checked into the County Judge's Chambers wing twenty minutes ago",
                    ],
                    "falsely_believes": [
                        "Federal Marshals are strictly neutral escorts who will enforce whichever warrant lands first at 9:00 AM"
                    ],
                    "hides": [
                        "Cold fatigue from standing snow watch since dusk, balanced by rock-steady pride in his county badge"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the Halvorsen brothers"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Senior Judge Arthur Halstead is austere, procedural, and allergic to private theatrics yet ruthlessly faithful to authenticated primary parchment",
                        "Using Bramwell County's own certified archival UV lamp bypasses Greer's outside-equipment bar completely",
                    ],
                    "falsely_believes": [
                        "None; she spots Greer's 8:30 AM timing trick immediately"
                    ],
                    "hides": [
                        "Sharp appreciation for Clerk Walter Hollis's completely voluntary institutional spine"
                    ],
                    "must_not_know": [
                        "That Victor Delacroix already signed Greer's emergency motion questioning Clara's unshielded custody standing"
                    ],
                },
            },
            "cause_and_effect": "Beat 112 (Brooks uncovered Horace Whitaker's hidden 1864 fifth seal waiver right as federal vans entered Bramwell County) -> Because Hannah Greer slips through a midnight order moving gavel to 8:30 AM and barring private outside forensic devices -> Clerk Walter Hollis voluntarily counters by equipping Hearing Room One with Bramwell County's own certified state-seal archival UV inspection lamp from Vault Two.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Panic over federal judges arriving in the middle of the night.",
                    "original_chosen_reaction": "Pull his wool muffler higher against the snow, hand Marsh the midnight fax with dry county practicality, and point straight to County Asset Tag 409: a state-certified 365nm archival UV lamp already authorized inside Bramwell Courthouse.",
                    "new_light_reframe": "Pays off Walter Hollis's Season 1->2 arc: completely uncompelled, outsmarting elite Richmond appellate counsel through pure clerk craft.",
                    "voice_fingerprint_check": "Dry, meticulous rural Virginia courthouse clerk cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Praise Hollis sentimentally right away.",
                    "original_chosen_reaction": "Snap irritably at Marsh over the thirty-minute gap between an 8:30 AM gavel and Richmond's 9:00 AM warrant unsealing, then grunt grudging approval when Hollis checks Greer's lamp trap.",
                    "new_light_reframe": "Keeps genuine *The Wire* friction alive even among allies under extreme clock pressure.",
                    "voice_fingerprint_check": "Gruff, realistic state-investigator impatience.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant structural focus reading Greer's 8:30 AM advance as a thirty-minute race ahead of Richmond's 9:00 AM handwriting unsealing.",
                    "whole_life_pressure": "23 hours and 45 minutes until midnight December 7, and $1.8M liquid reserve sitting on Fletcher's chancery bench.",
                    "sensory_perceptions": {
                        "sight": "White snow swirling under orange sodium lamps, steel-strapped Marshal cases rolling up the concrete Annex ramp, and Walter Hollis's spectacles fogging in the cold.",
                        "hearing": "Boot leather crunching packed snow, van rear doors slamming shut, and Harlan's radio humming steady on Channel One.",
                        "touch_and_kinesthetics": "Cold flakes melting cleanly against his collar while his hands stay warm inside wool pockets.",
                        "smell": "Diesel exhaust, fresh pine snow, and wet granite.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": [
                        "Remembering Clerk Hollis terrified behind his mahogany counter back in Season 1 Beat 32 before free will took root."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-calm alertness",
                        "hidden_underlying_emotion": "Quiet respect watching an ordinary county clerk dismantle a federal procedural ambush without a shred of magic",
                    },
                    "needs": ["Confirm Hollis's county UV lamp chain and return to the manor to settle 1864 honestly with Vivienne before dawn"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn forty-year county pride flaring crisp whenever Richmond lawyers try to bypass local courthouse inventory rules.",
                    "whole_life_pressure": "His wife left hot tomato soup in a thermos on his kitchen table and he has been awake since five yesterday morning.",
                    "sensory_perceptions": {
                        "sight": "Two blue-coated Deputy U.S. Marshals wheeling the steel evidence trunk inside Annex Vault B.",
                        "hearing": "Galloway grumbling low about Richmond's nine AM seal.",
                        "touch_and_kinesthetics": "Chilled fingers pinching the damp federal fax paper neatly.",
                        "smell": "Cold snow and fax toner.",
                        "taste": "Peppermint cough drop.",
                    },
                    "triggered_memories": ["Certifying Vault One's 1864 stamps cleanly last Friday morning."],
                    "emotions": {
                        "surface_emotion": "Dry, methodical composure",
                        "hidden_underlying_emotion": "Fierce quiet satisfaction outmaneuvering Hannah Greer cleanly by the county book",
                    },
                    "needs": ["Hand Marsh the exact midnight docket fax and log County Asset Tag 409 onto Hearing Room One's bench before sunrise"],
                    "intentions": "Deliver the ambush news briskly and offer Bramwell County's own certified archival UV lamp.",
                    "internal_monologue": "Ms. Greer thinks barring private laboratory lamps keeps daylight out of my courtroom. She forgot Virginia paid for a certified three-sixty-five nanometer archival conservation lamp in Vault Two back in twenty-eighteen, and my clerk stamp owns every outlet in Hearing Room One.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Protective state-police suspicion bristling at any midnight federal schedule change.",
                    "whole_life_pressure": "Stiff right knee throbbing in sub-freezing snow after two hundred forty miles on winter roads yesterday.",
                    "sensory_perceptions": {
                        "sight": "Three federal judges' dark Maryland sedan parked right beside the snow-dusted courthouse steps.",
                        "hearing": "Harlan logging the Marshal seal numbers cleanly onto Channel One.",
                        "touch_and_kinesthetics": "Heavy service coat stiff with damp sleet.",
                        "smell": "Wet wool, snow, and diesel.",
                        "taste": "Stale thermos coffee.",
                    },
                    "triggered_memories": ["Richmond's Chief Deputy stalling his handwriting arrest warrant last Thursday."],
                    "emotions": {
                        "surface_emotion": "Clipped, testy grit",
                        "hidden_underlying_emotion": "Steady relief seeing Hollis and Marsh close Greer's trap in ten seconds flat",
                    },
                    "needs": ["Ensure Richmond's 9:00 AM unsealing warrant lands live inside Hearing Room One without delay"],
                    "intentions": "Flag the 30-minute gap between 8:30 AM gavel and 9:00 AM warrant release and lock Harlan's morning handoff.",
                    "internal_monologue": "Eight-thirty gavel means Greer gets thirty free minutes before Richmond's supervisory seal lifts off my handwriting warrant at nine. Fine. Let Marsh and Hollis light up Horace Whitaker's underside ink first, and at nine-oh-one sharp I walk down that aisle with cuffs.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Instant appellate pattern-recognition reading Senior Judge Arthur Halstead's signature style at a glance.",
                    "whole_life_pressure": "Three hours of sleep since Friday and her entire twenty-two-year Baltimore Registry career riding on tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Judge Halstead's crisp cursive signature across the wet midnight fax.",
                        "hearing": "Snow hissing softly against the warm sodium streetlamps.",
                        "touch_and_kinesthetics": "Leather gloves steady over her clasped portfolio.",
                        "smell": "Cold pine and crisp snow.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Arguing an interstate maritime charter before Arthur Halstead in Baltimore nine years ago."],
                    "emotions": {
                        "surface_emotion": "Glacial appellate poise",
                        "hidden_underlying_emotion": "Sharp pleasure realizing Arthur Halstead hates procedural games once primary evidence proves genuine",
                    },
                    "needs": ["File the Four-Charter Amicus Order at 8:00 AM and enter Hollis's county conservation lamp onto the official bench roll"],
                    "intentions": "Acknowledge Galloway's frustration without flinching and turn Hollis's Vault Two lamp into tomorrow's courtroom blade.",
                    "internal_monologue": "Hannah Greer played clever and moved gavel thirty minutes ahead of Richmond's arrest unsealing while barring private gear. Thank heaven for honest county clerks; Arthur Halstead cannot bar Virginia's own state-sealed courthouse conservation lamp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp appellate calculation working past midnight in a quiet Blue Ridge Inn suite while Grant Whitaker pours bourbon by the fire.",
                    "whole_life_pressure": "Uneasy awareness that Dean Carver's sealed 2019 notarized paper puts her personal Virginia Bar license at risk once Richmond's 9:00 AM seal lifts.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix's signed emergency standing affidavit drying beside her laptop screen.",
                        "hearing": "Snow tapping softly against the Inn's brass-framed window.",
                        "touch_and_kinesthetics": "Cool porcelain teacup warming her fingers.",
                        "smell": "Woodsmoke and clean paper.",
                        "taste": "Bitter green tea.",
                    },
                    "triggered_memories": ["Drafting Edmund Hargrave's 2019 collateral rider believing nobody would ever pull Horace's 1864 ledger."],
                    "emotions": {
                        "surface_emotion": "Polished legal precision",
                        "hidden_underlying_emotion": "Cold self-protective readiness to cut Grant Whitaker loose the instant federal handcuffs appear",
                    },
                    "needs": ["File Delacroix's emergency motion attacking Clara's unshielded custody at 8:30 AM sharp"],
                    "intentions": "Stretch Monday's appellate examination cleanly toward midnight while keeping her personal exit ramp open.",
                    "internal_monologue": "Bar outside forensic devices at midnight, open with Delacroix attacking Clara Reid's unshielded custody at eight-thirty, and if Galloway's handwriting warrant still explodes at nine, withdraw cleanly before the bench touches my bar card.",
                    "offscreen_activity": "Finalizes Victor Delacroix's emergency voir dire motion challenging Clara Reid's unshielded custody standing inside Suite Four of the Blue Ridge Inn.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. COURTHOUSE SQUARE - NIGHT\n\n"
                "Heavy snow drifts under orange sodium lamps. Deputy U.S. Marshals wheel the steel-strapped Fourth Seal case up the Annex ramp past ACTING SHERIFF HARLAN as CLERK WALTER HOLLIS hurries to the yellow sawhorse beside Damian, CLARA, ELEANOR MARSH, and INVESTIGATOR GALLOWAY.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Both federal vans logged clean on Channel One, steel escrow trunk locked inside Annex Vault B under dual Marshal padlock. Senior Circuit Judge Arthur Halstead and two Maryland appellate judges settled into chambers twenty minutes ago.\n\n"
                "CLERK WALTER HOLLIS shakes snow off his spectacles, handing a damp fax straight to Eleanor Marsh with dry county precision. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clerk_hollis",
                    25,
                    {
                        "location": "courthouse_square_exterior",
                        "emotional": "quiet_old_school_pride -> sharp_procedural_command",
                        "knowledge_gained": "judge_halstead_moved_gavel_to_0830_and_barred_private_lab_devices",
                    },
                    "Clerk Walter Hollis intercepts Judge Halstead's midnight administrative order advancing opening gavel to 8:30 AM and barring private external forensic lamps",
                )
                + "\n\n"
                "CLERK WALTER HOLLIS\n"
                "Hannah Greer slipped an emergency midnight administrative order past the appellate clerk ten minutes ago, Miss Marsh. Opening gavel moves up thirty minutes to eight-thirty sharp, and private external laboratory devices are barred from Hearing Room One without forty-eight hours notice. She is trying to lock Julian Brooks's portable ultraviolet lamp out in the hallway.\n\n"
                "INVESTIGATOR GALLOWAY snaps sharp toward Marsh, snow melting down his coat collar.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Eight-thirty puts Greer on the floor thirty full minutes before Richmond's supervisory seal lifts off my handwriting arrest warrant at nine, Eleanor! Why did nobody wake Magistrate Fletcher before federal clerks signed an equipment bar at midnight?\n\n"
                "ELEANOR MARSH reads Judge Halstead's crisp signature without flinching once.\n\n"
                "ELEANOR MARSH\n"
                "Calm down, Martin; Magistrate Fletcher does not outrank a three-judge federal appellate panel on courtroom security, and Arthur Halstead hates procedural tricks once real ink hits his bench. Wait. Walter, why are you smiling underneath that wool scarf?\n\n"
                "CLERK WALTER HOLLIS taps his county ledger key cleanly against his gloved palm.\n\n"
                "CLERK WALTER HOLLIS\n"
                "Because Judge Halstead's order bars private external devices, Miss Marsh, not official Bramwell County Courthouse equipment. Under County Asset Tag four-oh-nine inside Vault Two sits a state-certified three-sixty-five nanometer Virginia Archival Conservation ultraviolet inspection lamp. Miss Reid and I roll it straight onto the evidence rail at seven-thirty sharp as standard courthouse inventory.\n\n"
                "INVESTIGATOR GALLOWAY lets out one short, grudging laugh into the falling snow.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Well damn, Walter. Remind me never to argue county property rolls with you. Eight-thirty they try to blind the box; nine-oh-one sharp I walk down that aisle with Richmond's unsealed warrant.\n\n"
                "CLARA meets Damian's gaze steadily beneath the falling snow, utterly unshielded.\n\n"
                "CLARA\n"
                "Twenty-three hours and forty-five minutes left until midnight December seventh, and Greer just missed our county lamp. Let us get back up the hill to Vivienne and Henrik before sunrise; there is one ledger left inside Halvorsen Manor we settle before any judge touches a gavel."
            )
        },
        "player_handoff": {
            "active_dilemma": "Judge Halstead's midnight order advances opening gavel to 8:30 AM (30 minutes before Richmond's 9:00 AM warrant unsealing) and bars private forensic gear—countered cleanly by Clerk Hollis's state-certified county archival UV lamp from Vault Two. Before dawn breaks, Clara wants to settle the 1864 blood-debt reckoning honestly with Vivienne Hargrave and Henrik at Halvorsen Manor.",
            "prompt": "Fast-forward one hour and fifty-five minutes to 2:10 AM inside Halvorsen Manor's firelit library and sit down without armor opposite Vivienne Hargrave, Henrik, and unshielded Clara to settle Nathaniel Hargrave's 1864 debt and Alderbrook's permanent future on honest, irrevocable terms before morning court.",
        },
    }

    # =========================================================================
    # BEAT 114: Before the Glass Breaks (Monday, Dec 7, 2026 | 2:10 AM)
    # =========================================================================
    move_114 = (
        "One hour and fifty-five minutes later at two-ten Monday morning inside Halvorsen "
        "Manor's firelit library while snow banks deep against the tall glass panes, I set "
        "four mugs of hot black tea cleanly on the oak table beside Evelyn Reid's eighteen "
        "sixty-five sunset addendum and sit down opposite Dr. Vivienne Hargrave, Henrik, "
        "and unshielded Clara with open hands and zero polished excuses. Looking straight "
        "across the lamp light at Vivienne, I tell her quietly that whatever Judge Halstead "
        "rules at sunrise, Nathaniel Hargrave's December eighteen sixty-four drowning stays "
        "on our house ledger permanently, and ask her plainly what concrete, permanent "
        "restitution she demands before she puts her ink beside Clara's before midnight."
    )
    beat_114 = {
        "turn_metadata": {
            "beat_id": 114,
            "scene_title": "Before the Glass Breaks",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-07T02:10:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 2:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from 2026-12-07T00:15:00Z to 2026-12-07T02:10:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Delivers Season 2's deep pre-climax moral reckoning with zero cheap resets: Henrik confesses bluntly why he hid Thomas Hargrave's foundry bill for a century, Vivienne refuses sentimental forgiveness and sets a real permanent financial and institutional price (a $450,000 irrevocable public Bramwell-Tidewater Botanical & Archival Conservation Endowment with zero private lien, while she shoulders rebuilding Alderbrook's burnt east glasshouse and restructuring Edmund's honest 2019 principal herself), and Clara anchors all four adults for Monday's battle.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Henrik want to face Nathaniel Hargrave's 1864 debt honestly before Vivienne rather than merely winning a courtroom technicality; Vivienne wants a permanent public institutional commitment that neither buys her gratitude nor pretends 1864 or 2019 never happened.",
                    "what_if_they_fail": "If Vivienne senses hollow courtroom sentiment or patronizing charity, she withholds her uncoerced signature under Evelyn Reid's 1865 sunset compact even if Dominion loses.",
                    "why_now": "2:10 AM Monday: six hours before federal court opens, the last quiet hour before snowbound Main Street erupts.",
                },
                "value_charge_flip": "1864_blood_debt: unhealed_feud -> hard_won_permanent_compact",
                "active_opposition_and_clock": "6h 20m to 8:30 AM federal court; 21h 50m to midnight Dec 7 sunset; permanent costs of Alderbrook's burnt east wing and Edmund's real debt.",
                "someone_behaves_badly": "Vivienne refuses Henrik's careful offer to send Halvorsen carpenters east to rebuild her burnt glasshouse, snapping crisply that she will not look up at Halvorsen timber over her winter beds—she will rebuild her own glass, while Halvorsen Manor pays public permanent restitution into shared municipal and tidewater conservation.",
            },
            "core_problem": "Winning tomorrow's court ruling voids Dominion's fraud, yet legal victory alone cannot erase Nathaniel Hargrave's 1864 drowning, Henrik's century of silence, or Alderbrook's charred glasshouse.",
            "pressure_and_dilemma": "Offering private charity insults Vivienne's fierce autonomy; refusing permanent sacrifice leaves 1864 settled only on paper.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne drinks bitter red-vervain tea openly across the table while Clara sits wholly unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Total honesty and zero compulsion upheld during the most vulnerable 1864 confession of Season 2.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "True reciprocity between living human bloodlines and immortal stewards is negotiated face-to-face without coercion.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Vivienne explicitly commits to registering Alderbrook's winter cultivar lawfully inside the shared botanical trust once criminal charges clear.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Shared Reid-Hargrave public endowment terms will sit directly on Eleanor Marsh's federal court record tomorrow.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Fourth Seal box awaits live 365nm courtroom UV demonstration in six hours.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Vivienne names her exact uncoerced terms for co-signing the Restitution & Stewardship Accord alongside Clara before midnight Dec 7.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Targeted for dismissal tomorrow morning via Horace Whitaker's hidden 1864 fifth seal waiver.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Four-Charter Amicus bloc backs Bramwell heading into 8:30 AM.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Even if the $1.8M liquid bond returns cleanly tomorrow, Damian commits an irreversible $450,000 permanent public conservation endowment out of Halvorsen reserves so Season 2 carries real permanent financial cost.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Henrik finally stopped hiding behind solemn duty and admitted flatly he buried Thomas Hargrave's foundry bill out of fear of losing his brother's fragile home",
                        "Even after stripping Dominion's fraudulent collateral forfeiture rider, Edmund Hargrave's genuine 2019 commercial balance still requires years of honest Tidewater work to restructure, and her east glasshouse stays charred until she rebuilds it herself",
                    ],
                    "falsely_believes": [
                        "None; she sees both Halvorsen brothers with total unsparing clarity"
                    ],
                    "hides": [
                        "Deep quiet steadiness realizing she no longer carries her grandfather's 1864 grief as a poisoned blade"
                    ],
                    "must_not_know": [
                        "What offshore cipher sits beside Horace Whitaker's hidden 1864 signature under the Fourth Seal box"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His permanent silver-vervain left shoulder scar aches sharply in the snow",
                        "Vivienne rejects private carpentry charity yet respects transparent permanent public restitution",
                    ],
                    "falsely_believes": [
                        "None; laying down 162 years of protective secrecy leaves him bruised yet finally honest"
                    ],
                    "hides": [
                        "Quiet fraternal awe watching Damian absorb a permanent $450,000 public cost without a hint of old cynicism"
                    ],
                    "must_not_know": [
                        "That Victor Delacroix will attack Clara's unshielded standing directly in Hearing Room One at 8:30 AM"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vivienne's permanent $450,000 Bramwell-Tidewater Botanical & Archival Conservation Endowment mirrors Season 1's 312-acre waterworks deed: irrevocable public craft with zero strings",
                        "She and Vivienne now stand on genuine equal footing heading into 8:30 AM court",
                    ],
                    "falsely_believes": [
                        "None; her mind is clear and anchored"
                    ],
                    "hides": [
                        "Warm fierce love watching Damian choose load-bearing honesty over smooth rhetoric at two in the morning"
                    ],
                    "must_not_know": [
                        "Hannah Greer's exact opening voir dire attack on her personal standing"
                    ],
                },
            },
            "cause_and_effect": "Beat 113 (County UV lamp armed against Greer's midnight order) -> Because Damian and Henrik face Nathaniel Hargrave's 1864 drowning without armor before Vivienne -> Vivienne rejects private charity, accepts rebuilding Alderbrook's burnt east glasshouse and Edmund's honest debt on her own feet, and locks in an irreversible $450,000 permanent public conservation endowment as the honest price of co-signing Evelyn Reid's 1865 Accord.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Tearfully forgive Damian and Henrik and accept their offer to rebuild her glasshouse.",
                    "original_chosen_reaction": "Cut off Henrik's carpentry offer sharply, refuse any private Halvorsen dollar on Alderbrook soil, and name an irrevocable $450,000 public Bramwell-Tidewater Botanical & Archival Endowment paid strictly into municipal and university stewardship with zero private lien.",
                    "new_light_reframe": "Honors Vivienne's fierce pride while locking a real, irreversible Season 2 financial sacrifice onto Halvorsen Manor.",
                    "voice_fingerprint_check": "Crisp, unsentimental Tidewater botanical scholar cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a grand melodramatic monologue begging forgiveness.",
                    "original_chosen_reaction": "Rub his scarred left shoulder once against the winter chill, admit in two plain sentences he hid Thomas's foundry bill out of fear rather than nobility, and pour Vivienne fresh tea without asking for absolution.",
                    "new_light_reframe": "Completes Henrik's Season 2 shift from secretive keeper to grounded, unvarnished equal.",
                    "voice_fingerprint_check": "Spare, restrained, deeply candid fraternal voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete stillness as 162 years of buried river guilt meet daylight without a single clever dodge.",
                    "whole_life_pressure": "Committing $450,000 permanently out of Halvorsen liquid reserves on top of Season 1's 312 ceded timber acres narrows the estate cleanly to ordinary stewardship scale.",
                    "sensory_perceptions": {
                        "sight": "Oak hearth firelight catching Vivienne's crisp grey eyes, Henrik's bandaged shoulder seam beneath dark wool, and Clara's calm unshielded hand beside Evelyn's parchment.",
                        "hearing": "Wind brushing snow off the porch eaves and cedar wood snapping softly in the grate.",
                        "touch_and_kinesthetics": "Warm stoneware mug steady against his palm.",
                        "smell": "Black tea, bitter winter vervain, woodsmoke, and old rag paper.",
                        "taste": "Clean roasted tea.",
                    },
                    "triggered_memories": [
                        "Hearing the cold James River ferry bell toll in December 1864 and spending a century pretending charm could outrun a ledger."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, unarmored candor",
                        "hidden_underlying_emotion": "Deep quiet relief paying an honest price in open daylight rather than hoarding ancient vaults",
                    },
                    "needs": ["Honor Vivienne's terms cleanly and step into 8:30 AM court united without a single coerced mind"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Generational Tidewater self-reliance refusing to owe her burnt glasshouse to any outsider, least of all the brothers who drowned Nathaniel.",
                    "whole_life_pressure": "Three charred steel ribs left standing in Alderbrook's east conservatory and two decades of soil notes waiting for spring.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady hands laid flat beside Evelyn Reid's 1865 addendum without a trace of theatrical charm.",
                        "hearing": "Henrik speaking quietly about burying Thomas's foundry bill.",
                        "touch_and_kinesthetics": "Warm mug pressed gently between both palms.",
                        "smell": "Cedar ash and sharp vervain leaf.",
                        "taste": "Bitter crimson vervain tisane.",
                    },
                    "triggered_memories": ["Standing over Thomas Hargrave's brass safe tin while firefighters soaked her east lawn."],
                    "emotions": {
                        "surface_emotion": "Cool, exacting steel",
                        "hidden_underlying_emotion": "Quiet earned respect realizing neither brother tried to buy her off or hide behind lawyers",
                    },
                    "needs": ["Set irrevocable public restitution terms that leave Alderbrook 100% independent and honor Nathaniel's memory cleanly"],
                    "intentions": "Refuse Henrik's private construction offer, name the $450,000 permanent public endowment, and lock her uncoerced pact with Clara.",
                    "internal_monologue": "Keep your carpenters on Mill Creek, Henrik. I will rebuild Alderbrook's burnt east wing with my own hands and pay down my father's lawful principal over five honest years. Put four hundred fifty thousand permanently into a public botanical and archival endowment nobody can ever revoke, and my ink goes beside Clara's before sunset.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old silver-vervain scar pulsing dull in sub-freezing snow, reminding him every honest boundary costs blood and work.",
                    "whole_life_pressure": "Drafting the clean accounting transfer from Halvorsen Manor's remaining reserve once Fletcher releases the $1.8M bond.",
                    "sensory_perceptions": {
                        "sight": "Vivienne setting her mug down sharply the moment he mentions sending timber crew east.",
                        "hearing": "Snow tapping steadily along the library glass.",
                        "touch_and_kinesthetics": "Warm oak armrest beneath his uninjured right forearm.",
                        "smell": "Woodsmoke, vervain, and winter cold.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Locking Thomas Hargrave's December 1864 foundry receipt inside a tin drawer hoping time would erase it."],
                    "emotions": {
                        "surface_emotion": "Quiet, humbled candor",
                        "hidden_underlying_emotion": "Genuine peace accepting Vivienne's refusal without bruised ego",
                    },
                    "needs": ["State his own 1864 cowardice plainly and second Damian's permanent public endowment commitment"],
                    "intentions": "Speak without excuses and back Vivienne's exact institutional price.",
                    "internal_monologue": "She is right to throw my carpenters off her lawn. For a hundred and sixty-two years I told myself hiding Thomas's receipt kept the peace; all it did was keep the wound sealed shut until it rotted. Four hundred fifty thousand straight into public conservation is an honest price.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded calm holding the entire room together like balanced archival binding.",
                    "whole_life_pressure": "Six hours until she walks before three federal appellate judges with zero vervain in her blood.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's crisp 1865 cursive resting evenly between Vivienne's vervain cup and Damian's open hand.",
                        "hearing": "Vivienne naming an irrevocable public endowment that echoes Bramwell's 312 timber acres.",
                        "touch_and_kinesthetics": "Warm hearth glow against her sweater sleeves.",
                        "smell": "Cedar smoke and black tea.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Watching Evelyn Reid's 312-acre deed sign over to Bramwell's waterworks in Season 1 Beat 58."],
                    "emotions": {
                        "surface_emotion": "Clear-eyed, grounded warmth",
                        "hidden_underlying_emotion": "Quiet awe watching a century-old blood feud become a living public trust",
                    },
                    "needs": ["Record Vivienne's exact endowment clauses cleanly into tomorrow's Restitution & Stewardship Accord"],
                    "intentions": "Draft the exact joint clause now so Marsh enters it straight onto the federal record once Dominion breaks.",
                    "internal_monologue": "No private favors, no patronizing loans, no erasing the charred east glasshouse or Edmund's real note. Just four hundred fifty thousand permanent public dollars standing right beside three hundred twelve acres of Mill Creek timber. Evelyn Reid and Thomas Hargrave would sign this in a heartbeat.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Snow banks high against tall dark panes while cedar firelight warms the oak table. VIVIENNE HARGRAVE wraps gloved fingers around a mug of bitter crimson vervain tea opposite Damian, HENRIK, and unshielded CLARA.\n\n"
                "HENRIK shifts his scarred left shoulder slightly against the winter ache, speaking wholly without ceremony.\n\n"
                "HENRIK\n"
                "Before you name a single term, Dr. Hargrave, put my half on the table too. I did not hide Thomas Hargrave's December eighteen sixty-four foundry bill out of noble duty; I buried it because I was terrified that opening Nathaniel's ferry ledger would burn down the only quiet roof Damian and I ever built. If you let me send our timber crew east in March to reframe your burnt east glasshouse, I will haul every beam myself.\n\n"
                "VIVIENNE HARGRAVE sets her mug down crisp on the oak, dry-eyed and unyielding. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "fierce_equal_clarity -> unsentimental_restitution_terms",
                        "social_relational": "equal_non_debtor_compact_forged",
                    },
                    "Vivienne Hargrave refuses private Halvorsen charity for Alderbrook's burnt east glasshouse and names permanent public conservation restitution as her honest price for co-signing the 1865 Accord",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Keep your carpenters on Mill Creek, Henrik Halvorsen. I will not look up at Halvorsen timber over my winter beds, and I will not pretend my father's twenty-nineteen commercial principal vanishes just because we strip Dominion's fraudulent forfeiture clause tomorrow. I will clear charred glass out of Alderbrook's east wing with my own hands and pay down Edmund's lawful note over five honest years.\n\n"
                "She pours Henrik a fresh cup of black tea with steady precision, meeting Damian's dark eyes cleanly across the lamp.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Here is my real price for co-signing Evelyn Reid's Accord beside Clara before midnight: once Magistrate Fletcher releases your one-point-eight-million-dollar escrow bond out of forfeiture, Halvorsen Manor irrevocably deeds four hundred fifty thousand dollars into a permanent public Bramwell-Tidewater Botanical and Archival Conservation Endowment, zero private lien, zero revocation right, plus full signed admission of Nathaniel Hargrave's eighteen sixty-four river death on the permanent Chesapeake record. Pay history publicly, not privately, and my ink dries beside Clara's before sunset.\n\n"
                "CLARA lifts her fountain pen cleanly over the fresh parchment draft, completely unshielded. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_equitable_redemption_bond",
                    50,
                    {
                        "intensity_level": "permanent_450k_public_conservation_endowment_pledged_on_bond_release",
                    },
                    "Halvorsen Manor commits an irreversible $450,000 permanent public Bramwell-Tidewater Botanical & Archival Conservation Endowment contingent on Monday's bond release",
                    trigger_id="trg_alderbrook_equitable_redemption_bond",
                )
                + "\n\n"
                "CLARA\n"
                "Four hundred fifty thousand permanent public dollars standing right beside Bramwell's three hundred twelve waterworks acres, with Alderbrook Hall staying wholly yours and zero favors owed between houses. Write it into Clause Three right now, Henrik. At eight-thirty sharp we walk into Hearing Room One with our own house completely clean."
            )
        },
        "player_handoff": {
            "active_dilemma": "Nathaniel Hargrave's 1864 debt is settled honestly without private charity: Vivienne shoulders rebuilding Alderbrook's burnt east glasshouse and Edmund's genuine 2019 principal on her own feet, while Halvorsen Manor commits an irreversible $450,000 permanent public conservation endowment alongside full historical admission. Dawn arrives with 8:30 AM federal court looming.",
            "prompt": "Fast-forward five hours and thirty-five minutes to 7:45 AM Monday morning in the crowded marble corridor outside Hearing Room One as Isabel arrives with breaking Charleston Palmetto Exchange Bank news and Victor Delacroix steps forward with Hannah Greer to serve an emergency appellate motion attacking Clara's unshielded custody.",
        },
    }

    # =========================================================================
    # BEAT 115: Palmetto Snow and Velvet Subpoenas (Monday, Dec 7, 2026 | 7:45 AM)
    # =========================================================================
    move_115 = (
        "Five hours and thirty-five minutes later at seven-forty-five Monday morning inside "
        "the crowded marble corridor outside Bramwell Courthouse Hearing Room One, I stand "
        "quietly beside Henrik, unshielded Clara, and Vivienne while Clerk Walter Hollis "
        "wheels Bramwell County's brass-tagged archival ultraviolet inspection lamp cleanly "
        "through the double oak doors under Acting Sheriff Harlan's watch. Stepping evenly "
        "forward as Isabel hurries up the marble stairs clutching fresh South Carolina wire "
        "printouts right as Charleston's Victor Delacroix and Hannah Greer intercept Clara "
        "outside the courtroom rail with a blue-backed emergency appellate motion, I keep "
        "my hands visible at my sides with zero compulsion and listen coolly to Greer's opening move."
    )
    beat_115 = {
        "turn_metadata": {
            "beat_id": 115,
            "scene_title": "Palmetto Snow and Velvet Subpoenas",
            "location_id": "loc_courthouse_corridor",
            "in_world_timestamp": "2026-12-07T07:45:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h 35m from 2026-12-07T02:10:00Z to 2026-12-07T07:45:00Z; grounded in Bramwell Courthouse corridor.",
            "why_cut_here": "Escalates directly into the 8:30 AM federal confrontation: Isabel drops breaking South Carolina banking news proving her Sunday Extra triggered an official Charleston Palmetto Exchange Bank audit, Greer and Delacroix serve an emergency voir dire motion attacking Clara's unshielded custody to bleed the clock toward midnight, and the Four-Charter Seaboard Amicus bloc (Fenwick, Okafor, Brennan) flanks Eleanor Marsh solidly.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah Greer and Victor Delacroix want to rattle Clara publicly and trigger a multi-hour appellate competency hearing over her unshielded blood that pushes Monday past midnight; Isabel, Clara, and Marsh want Charleston's Palmetto Exchange Bank conflict locked into the appellate record before Delacroix opens his mouth.",
                    "what_if_they_fail": "If Clara lets Delacroix's personal insinuations provoke her or Damian into a hallway misstep, Judge Halstead grants Greer's extended voir dire and the midnight clock runs out.",
                    "why_now": "7:45 AM Monday: 45 minutes before the three-judge appellate panel bangs the opening gavel.",
                },
                "value_charge_flip": "corridor_momentum: confident -> sharpest_personal_attack",
                "active_opposition_and_clock": "45 minutes to 8:30 AM gavel; 75 minutes to 9:00 AM warrant unsealing; 16h 15m to midnight sunset; Greer + Delacroix's emergency voir dire ambush.",
                "someone_behaves_badly": "Victor Delacroix looks straight at Clara's bare collarbone with patrician venom and tells her aloud in front of reporters that a twenty-five-year-old woman sleeping under a vampire's roof without vervain cannot legally certify her own signature, let alone a 1864 charter.",
            },
            "core_problem": "Delacroix weaponizes Clara's proudest free-will choice—dropping her vervain shield—as a courtroom smear designed to stretch federal questioning past midnight.",
            "pressure_and_dilemma": "Putting vervain back on concedes Delacroix's premise and betrays Beat 18's unshielded threshold; walking in unshielded means surviving hostile federal cross-examination under oath.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Victor Delacroix directly targets Clara's unshielded choice (`vervain_protected: false`) in his federal voir dire affidavit, while Fenwick, Okafor, Brennan, Marsh, and Delacroix all carry verified hereditary vervain.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised despite Delacroix's deliberate personal insult in a packed hallway.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara's lawful municipal stewardship stands directly on trial under Delacroix's motion.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway holds Goochland's sealed State Police M-19 arson binder waiting for 9:00 AM unsealing.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Annapolis's Margaret Fenwick, Cape May's Thomas Okafor, and Savannah's Lydia Brennan escort Eleanor Marsh straight to the appellate clerk's rail with their Four-Charter Amicus filing.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Clerk Hollis rolls Bramwell County's state-certified 365nm UV lamp cleanly into Hearing Room One ahead of the Marshals' box.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Greer's voir dire motion explicitly attempts to stall Clara's standing past midnight Dec 7.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Isabel's breaking South Carolina wire confirms Palmetto Exchange Bank's offshore trust records are now under state banking review, shaking Delacroix's coastal flank.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Margaret Fenwick confronts Delacroix publicly in the corridor over Charleston's $14M offshore refinancing tie to Palmetto Exchange Bank.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Greer needles Clara knowing a midnight sunset forfeits Halvorsen Manor's $1.8M chancery bond straight to Dominion.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her Sunday Special Edition triggered an emergency South Carolina Department of Banking inquiry at 6:30 AM into Palmetto Exchange Bank of Charleston's offshore marine trust successor",
                        "A Charleston financial source tipped her that Delacroix's coastal trust carries a $14M silent harbor refinancing note tied directly to that successor bank",
                    ],
                    "falsely_believes": [
                        "Delacroix's hostility is strictly about protecting Charleston's old maritime banking privileges"
                    ],
                    "hides": [
                        "Razor-bright journalistic adrenaline noticing Delacroix's complexion pale slightly at the phrase 'South Carolina Banking Commissioner'"
                    ],
                    "must_not_know": [
                        "Supernatural nature behind Delacroix's coded jab about 'herbal safeguards'"
                    ],
                },
                "npc_victor_delacroix": {
                    "knows": [
                        "He just served an emergency appellate voir dire affidavit challenging Clara Reid's unshielded custody standing",
                        "Isabel Morales's Sunday Extra just drew South Carolina banking examiners straight onto Palmetto Exchange Bank's successor ledger",
                    ],
                    "falsely_believes": [
                        "Nobody inside Bramwell Courthouse knows the exact $14M refinancing balance tying Charleston Wharf 14 to Palmetto's offshore successor"
                    ],
                    "hides": [
                        "Sharp cold sweat beneath his cashmere collar realizing Isabel's wire is already circulating in Charleston"
                    ],
                    "must_not_know": [
                        "That Margaret Fenwick's Annapolis financial clerk already confirmed the $14M Charleston refinancing tie, AND that Horace Whitaker's 1864 waiver sits under the Marshals' box"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Four Eastern Seaboard charters signed the Amicus Standing Order reinstating Eleanor Marsh and demanding full inspection of the Fourth Seal box",
                        "Clerk Walter Hollis just rolled Bramwell County's own certified archival UV lamp right past Hannah Greer's nose",
                    ],
                    "falsely_believes": [
                        "None; she is thoroughly enjoying watching Greer discover her midnight lamp order just misfired"
                    ],
                    "hides": [
                        "Wry respect watching Clara Reid answer Delacroix's personal smear without dropping her eyes an inch"
                    ],
                    "must_not_know": [
                        "What offshore Bahamian cipher sits beside Horace Whitaker's hidden 1864 signature"
                    ],
                },
            },
            "cause_and_effect": "Beat 114 (Reid-Hargrave permanent public restitution terms locked at 2:10 AM) -> Because Victor Delacroix and Hannah Greer ambush Clara in the marble corridor with an emergency voir dire motion attacking her unshielded custody while Isabel breaks South Carolina's Palmetto Exchange Bank inquiry -> Clara refuses to flinch, Margaret Fenwick locks the Four-Charter Amicus bloc beside Eleanor Marsh, and Greer spots Clerk Hollis wheeling Bramwell's county archival UV lamp straight into Hearing Room One.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Shout back defensively about love and free will in front of the corridor crowd.",
                    "original_chosen_reaction": "Take Delacroix's blue motion folder with one calm gloved hand, tuck it neatly beneath her arm, and tell him mildly that she welcomes his sworn testimony on the stand—especially right after the panel hears South Carolina's banking examiner.",
                    "new_light_reframe": "Turns Delacroix's sleazy personal smear into a quiet trap for his own perjury risk.",
                    "voice_fingerprint_check": "Crisp, archivist-sharp poise with zero wasted heat.",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Lose her cool and yell at Clerk Hollis over the county UV lamp.",
                    "original_chosen_reaction": "Clock County Asset Tag 409 rolling past the oak doors with one tight silent flicker of calculation, smooth her charcoal lapel, and remind Marsh frostily that federal Rule 403 still applies to rural show-and-tell.",
                    "new_light_reframe": "Keeps Greer razor-smart and dangerous right up until the lamp actually flips on.",
                    "voice_fingerprint_check": "Ice-smooth Richmond appellate litigator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old lethal temper flashing half a heartbeat at Delacroix's condescending glance toward Clara's throat, instantly mastered into icy amusement.",
                    "whole_life_pressure": "Forty-five minutes to opening gavel; zero compulsion permitted across the entire county.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's manicured fingers thrusting a blue legal folder toward Clara, Isabel waving damp Charleston wire copy, and Hollis rolling the hooded county UV lamp smoothly inside.",
                        "hearing": "Leather heels echoing across wet marble and Mayor Odom keeping regional cameras cleanly behind the brass stanchion.",
                        "touch_and_kinesthetics": "Warm brass hallway rail solid behind his hip.",
                        "smell": "Wet wool, pine snow, hot corridor coffee, and faint bitter vervain off Delacroix's silk scarf.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": [
                        "Remembering Beat 18 when Clara set her brass locket down on his library desk and proved she never needed armor to outthink anyone in this town."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, lethal composure",
                        "hidden_underlying_emotion": "Fierce pride watching Clara slice straight through Delacroix's insult without needing him to lift a finger",
                    },
                    "needs": ["Keep his hands clean and let Clara, Marsh, and Brooks walk into Hearing Room One holding every card"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded Charleston pride masking real fear that Palmetto Exchange Bank's offshore ledger will drag his family's harbor trust into federal receivership.",
                    "whole_life_pressure": "Two missed calls from Charleston's trust board chairman since 6:45 AM after Isabel's Sunday Extra hit South Carolina desks.",
                    "sensory_perceptions": {
                        "sight": "Clara's steady dark eyes refusing to blink, and Margaret Fenwick walking down the corridor right behind Eleanor Marsh like an approaching frigate.",
                        "hearing": "Isabel announcing South Carolina's banking inquiry loud enough for three regional reporters to catch.",
                        "touch_and_kinesthetics": "Chilled silk scarf tight beneath his coat collar.",
                        "smell": "Wet marble, coffee, and crisp vervain.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing Charleston's quiet 2017 marine refinancing rider through Palmetto's offshore branch."],
                    "emotions": {
                        "surface_emotion": "Patrician disdain",
                        "hidden_underlying_emotion": "Cold alarm hearing Isabel mention Palmetto Exchange Bank's offshore trust successor aloud",
                    },
                    "needs": ["Force a six-hour appellate examination of Clara Reid's custody standing and collect Whitaker's bilateral harbor carve-out"],
                    "intentions": "Serve the voir dire motion publicly and rattle Clara before Judge Halstead takes the bench.",
                    "internal_monologue": "A mountain archivist without vervain and a small-town newspaper reporter poking at Charleston's harbor books. Keep your voice silky, Victor. Once Judge Halstead puts Miss Reid under six hours of voir dire, midnight settles Bramwell Crossing permanently.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless front-page instinct spotting Delacroix's subtle flinch the instant she names South Carolina's Banking Commissioner.",
                    "whole_life_pressure": "Her Chronicle press crew needs Monday afternoon's verdict copy by 4:30 PM sharp for tomorrow's regional edition.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's fingers tightening a fraction on his leather briefcase handle.",
                        "hearing": "Courthouse bailiff calling attorneys to clear the main corridor.",
                        "touch_and_kinesthetics": "Warm thermal wire printout folded neat in her mittened hand.",
                        "smell": "Newsprint ink, snow damp, and strong coffee.",
                        "taste": "Black diner roast.",
                    },
                    "triggered_memories": ["Standing on this exact marble floor in Season 1 Beat 38 defying Catherine Caldwell's subpoena."],
                    "emotions": {
                        "surface_emotion": "Sharp, electric reporter's poise",
                        "hidden_underlying_emotion": "Pure professional exhilaration smelling a multi-state financial story cracking wide open",
                    },
                    "needs": ["Get Delacroix on the record regarding Palmetto Exchange Bank and take her front-row press seat before 8:30 AM"],
                    "intentions": "Drop the breaking Charleston banking wire squarely in Delacroix's path and note every word he refuses to answer.",
                    "internal_monologue": "Look at that Charleston silk suit stiffen the second I mention Palmetto Exchange Bank's offshore successor. Whatever Grant Whitaker promised him at sherry on Friday just caught fire in South Carolina.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded sovereignty refusing to let any coastal patriarch turn her free choice into a legal smear.",
                    "whole_life_pressure": "Zero vervain in her blood and forty-five minutes before facing three federal circuit judges.",
                    "sensory_perceptions": {
                        "sight": "Greer's eyes flicking once toward Clerk Hollis's brass-tagged county conservation lamp rolling smoothly through the oak doors.",
                        "hearing": "Margaret Fenwick's crisp Annapolis boots striding solidly up beside Eleanor Marsh.",
                        "touch_and_kinesthetics": "Cool blue paper binder resting easily in her gloved hand.",
                        "smell": "Polished oak, wet wool, and winter air.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Walking into Halvorsen Manor's unlocked library back in Season 1 Beat 5 on her own terms."],
                    "emotions": {
                        "surface_emotion": "Ice-clear, poised amusement",
                        "hidden_underlying_emotion": "Steady fearless resolve ready to face Delacroix under federal oath",
                    },
                    "needs": ["Accept service cleanly without handing Greer a single second of emotional drama"],
                    "intentions": "Invite Delacroix straight onto the witness stand where perjury rules cut both ways.",
                    "internal_monologue": "Go right ahead and question my unshielded standing in open court, Mr. Delacroix. Just make sure your own Charleston harbor books are clean before Judge Osei asks why you flew up here to carry Grant Whitaker's water.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE CORRIDOR - MORNING\n\n"
                "Crowded marble echoes with winter boots. CLERK WALTER HOLLIS wheels Bramwell County's brass-tagged archival ultraviolet lamp past ACTING SHERIFF HARLAN into Hearing Room One as VICTOR DELACROIX and HANNAH GREER block CLARA, Damian, HENRIK, and VIVIENNE HARGRAVE right as ISABEL hurries up the stairs waving South Carolina wire copy.\n\n"
                "VICTOR DELACROIX presses a blue-backed federal motion sharply toward Clara's gloved palm, his gaze lingering coldly on her bare collar.\n\n"
                "VICTOR DELACROIX\n"
                "Emergency appellate voir dire notice, Miss Reid. Before this panel credits a single eighteen sixty-four signature from Bramwell County, three circuit judges deserve sworn cross-examination on how a twenty-five-year-old woman living unguarded beneath a Halvorsen roof certifies her own free will without standard hereditary safeguards. Thorough questioning takes hours, of course, and December seventh closes promptly at midnight.\n\n"
                "ISABEL steps cleanly alongside Clara, holding her damp Charleston wire sheet right at Delacroix's eye level. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "courthouse_corridor",
                        "emotional": "fearless_shield_law_resolve -> electric_coastwide_breakthrough",
                        "knowledge_gained": "south_carolina_banking_commissioner_opened_palmetto_exchange_offshore_audit",
                    },
                    "Isabel breaks news that her Sunday Special Edition triggered an emergency South Carolina Banking Commissioner audit into Palmetto Exchange Bank of Charleston's offshore successor",
                )
                + "\n\n"
                "ISABEL\n"
                "Speaking of sworn testimony, Mr. Delacroix: South Carolina's Banking Commissioner just opened an emergency dawn inquiry into Palmetto Exchange Bank of Charleston's offshore marine trust successor after reading my Sunday Extra. Care to comment on the record before eight-thirty about whether Charleston Wharf Fourteen still carries a silent fourteen-million-dollar note with them?\n\n"
                "MARGARET FENWICK strides solidly up beside ELEANOR MARSH, THOMAS OKAFOR, and LYDIA BRENNAN, blocking the far marble rail.\n\n"
                "MARGARET FENWICK\n"
                "Save your breath, Miss Morales; Victor only discusses harbor refinancing over private Richmond sherry. Our Four-Charter Seaboard Amicus Standing Order just hit the appellate clerk's stamp, Victor, reinstating Eleanor Marsh's full coastal authority before Judge Halstead even lifts his gavel.\n\n"
                "HANNAH GREER glances once toward Clerk Hollis rolling County Asset Tag 409 through the open oak doors, smoothing her charcoal lapel with icy composure. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_hannah_greer",
                    25,
                    {
                        "location": "courthouse_corridor",
                        "emotional": "taut_midnight_clock_bleed_calculus -> cold_alert_recalculation",
                        "knowledge_gained": "bramwell_county_rolled_state_certified_uv_lamp_into_hearing_room_one",
                    },
                    "Hannah Greer spots Clerk Walter Hollis lawfully bypassing her midnight private-device bar with Bramwell County's own certified archival UV inspection lamp",
                )
                + "\n\n"
                "HANNAH GREER\n"
                "Clever county inventory work, Miss Marsh, though Federal Rule four-oh-three still bars speculative parlor lighting inside an appellate hearing. See you inside at eight-thirty sharp.\n\n"
                "CLARA tucks Delacroix's blue motion calmly beneath her arm, wholly unshielded and utterly unruffled.\n\n"
                "CLARA\n"
                "Put me under oath all morning if Judge Halstead pleases, Mr. Delacroix. Just make sure your own hands are clean before you swear to tell the whole truth about Charleston."
            )
        },
        "player_handoff": {
            "active_dilemma": "Opening gavel drops at 8:30 AM inside Hearing Room One—thirty minutes before Richmond's 9:00 AM handwriting warrant unseals. Hannah Greer is ready to invoke Federal Rule 403 against Hollis's county UV lamp and put Victor Delacroix on the stand to bleed the clock past midnight.",
            "prompt": "Fast-forward forty-five minutes to 8:30 AM inside packed Bramwell Courthouse Hearing Room One as Senior Circuit Judge Arthur Halstead, Judge Miriam Osei, and Judge Dennis Callahan convene the emergency federal appellate panel over the U.S. Marshals' sealed Fourth Seal case.",
        },
    }

    # =========================================================================
    # BEAT 116: The Three-Judge Panel (Monday, Dec 7, 2026 | 8:30 AM)
    # =========================================================================
    move_116 = (
        "Forty-five minutes later at eight-thirty Monday morning inside packed Bramwell "
        "Courthouse Hearing Room One with heavy snow falling steadily outside the tall "
        "arched windows, I take my seat calmly in the front wooden gallery beside Henrik "
        "and Vivienne with both hands resting open on my knees and zero compulsion anywhere "
        "in the courtroom. Watching Senior Circuit Judge Arthur Halstead, Judge Miriam Osei, "
        "and Judge Dennis Callahan take the elevated oak bench above Magistrate Fletcher "
        "while two armed U.S. Marshals guard the steel-strapped Fourth Seal escrow case and "
        "Grant Whitaker settles immaculate beside Hannah Greer with his silver vervain "
        "thermos visible inside his open valise, I hold completely still as Judge Halstead "
        "calls the December seventh emergency appellate docket to order."
    )
    beat_116 = {
        "turn_metadata": {
            "beat_id": 116,
            "scene_title": "The Three-Judge Panel",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-07T08:30:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from 2026-12-07T07:45:00Z to 2026-12-07T08:30:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Launches the centerpiece courtroom sequence cleanly: Judge Halstead enforces austere federal neutrality, Hannah Greer moves immediately for extended voir dire on Clara Reid and calls Victor Delacroix to the stand to run out the clock, and Eleanor Marsh counters sharply under Federal Rule 106 (Rule of Completeness) demanding open-court physical inspection of every exterior and interior surface of the Fourth Seal box—locking Judge Halstead into ordering BOTH Delacroix's sworn examination AND immediate unsealing of the Marshal escrow case right afterward.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah Greer wants Judge Halstead to lock the morning into endless custody voir dire on Clara Reid and block inspection of the Fourth Seal box; Eleanor Marsh wants the panel to recognize the Four-Charter Amicus Order and put the physical mahogany box under county conservation light on the record.",
                    "what_if_they_fail": "If Judge Halstead refuses physical box inspection or seals the morning inside procedural challenges, midnight arrives before Clara and Vivienne can sign.",
                    "why_now": "8:30 AM sharp: 30 minutes before Galloway's 9:00 AM handwriting warrant unseals; every minute on the appellate clock is blood.",
                },
                "value_charge_flip": "federal_bench: whitaker_home_court -> austere_neutral_crucible",
                "active_opposition_and_clock": "Three-judge federal appellate panel; Grant Whitaker & Hannah Greer live at counsel table; 30 minutes to 9:00 AM warrant unsealing; 15h 30m to midnight sunset.",
                "someone_behaves_badly": "Senior Judge Arthur Halstead cuts Hannah Greer off mid-sentence with frostbitten federal austerity when she tries to lecture him on Chesapeake Registry bylaws, yet equally warns Eleanor Marsh that he will hold anyone playing courtroom theater in immediate contempt.",
            },
            "core_problem": "Whitaker convened a three-judge federal panel expecting institutional deference, yet austere circuit judges care only about admissible primary instruments and sworn testimony.",
            "pressure_and_dilemma": "Marsh must let Victor Delacroix take the stand first to satisfy Judge Halstead's procedural sequence—risking a brutal public attack on Clara—in order to lock the panel's binding order to unseal and flip the Fourth Seal box immediately after.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Grant Whitaker's silver vervain thermos sits visibly inside his open leather valise while Clara sits completely unshielded at counsel table beside Eleanor Marsh.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised inside the federal courtroom; Clause Four intact.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "1864 Charter standing and Clara's municipal custody enter live federal appellate review.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Galloway sits in the rear bench beside Acting Sheriff Harlan watching the brass wall clock tick toward 9:00 AM.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Judge Halstead formally accepts the Four-Charter Seaboard Amicus Standing Order into the appellate record, restoring Marsh's courtroom standing for today's argument.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Judge Halstead grants Marsh's Rule 106 Rule of Completeness motion: immediately following Delacroix's testimony, U.S. Marshals will unseal the mahogany Fourth Seal box for full exterior and interior inspection under Bramwell's certified county lamp!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Judge Osei explicitly notes December 7 midnight on the bench docket and refuses open-ended delay tactics.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Dominion's 1871 preemption claim enters decisive oral argument with Whitaker still unaware of Horace Whitaker's hidden 1864 waiver on the box's underside.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Four coastal custodians sit in the front bench backing Marsh while dissenting Charleston's Delacroix steps up to be sworn.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Magistrate Fletcher's $1.8M chancery escrow certificate sits formally bundled on Judge Callahan's bench stack.",
                },
            ],
            "who_knows_what": {
                "npc_judge_halstead": {
                    "knows": [
                        "Four Eastern Seaboard charters filed a verified Amicus Standing Order challenging Dominion Clearinghouse's 1871 federal preemption receivership",
                        "Eleanor Marsh invoked Federal Rule 106 demanding complete physical examination of every exterior and interior surface of the impounded mahogany Fourth Seal box using Bramwell County's own certified archival lamp",
                    ],
                    "falsely_believes": [
                        "This is strictly a high-stakes historic watershed, maritime trust, and interstate banking conflict"
                    ],
                    "hides": [
                        "Austere judicial irritation at Richmond lobbyists assuming an emergency winter panel exists to rubber-stamp a clock-bleed stall"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen, Henrik, or vervain"
                    ],
                },
                "npc_grant_whitaker": {
                    "knows": [
                        "Judge Halstead just admitted the Four-Charter Amicus Order AND ruled that U.S. Marshals will open the Fourth Seal case right after Victor Delacroix testifies",
                        "Hannah Greer got Delacroix onto the witness stand first at 8:35 AM",
                    ],
                    "falsely_believes": [
                        "Opening the mahogany box will only expose Evelyn Reid's 1865 midnight sunset lining—reinforcing his clock-bleed leverage rather than destroying Dominion"
                    ],
                    "hides": [
                        "Brief chilly annoyance that Judge Osei explicitly refused to allow an open-ended multi-day postponement past midnight"
                    ],
                    "must_not_know": [
                        "That his grandfather Horace Whitaker's 1864 non-interference waiver sits right under the box's exterior brass underside"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Judge Halstead just locked in open-court physical inspection of the entire mahogany box under County Asset Tag 409 immediately after Delacroix's cross-examination",
                        "Clara Reid has formal co-custodian cross-examination leave to confront Delacroix straight on Charleston's Palmetto Exchange Bank conflict",
                    ],
                    "falsely_believes": [
                        "None; the courtroom chessboard just snapped cleanly into her exact sequence"
                    ],
                    "hides": [
                        "Razor-sharp appellate satisfaction hearing Arthur Halstead shut down Greer's delay gamble in ninety seconds flat"
                    ],
                    "must_not_know": [
                        "That an offshore Bahamian wax cipher sits right beside Horace Whitaker's hidden 1864 waiver"
                    ],
                },
            },
            "cause_and_effect": "Beat 115 (Delacroix and Greer served the voir dire ambush while Hollis wheeled in County Asset Tag 409) -> Because Judge Halstead admits the Four-Charter Amicus Order, rejects open-ended midnight delay, and grants Marsh's Rule 106 motion to inspect every surface of the Fourth Seal box right after Delacroix's testimony -> Greer's clock-bleed shield narrows to a single witness, sending Victor Delacroix straight into Clara Reid's waiting cross-examination.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_judge_halstead",
                    "obvious_cliche_reaction": "Act either corruptly biased for Whitaker or cartoonishly sympathetic to the heroes.",
                    "original_chosen_reaction": "Slice cleanly through both sides' rhetoric with dry federal appellate austerity—giving Greer her witness on a strict twenty-minute leash while granting Marsh Rule 106 inspection of the entire box using Bramwell's certified county lamp.",
                    "new_light_reframe": "Makes the courtroom feel unmistakably real, high-stakes, and earned.",
                    "voice_fingerprint_check": "Clipped, formidable senior federal appellate judge cadence.",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "obvious_cliche_reaction": "Glare angrily when Marsh wins Rule 106 inspection.",
                    "original_chosen_reaction": "Incline his silver-templed head gracefully toward Judge Halstead as if welcoming the unsealing of the box—confident the velvet sunset lining inside only tightens his midnight noose.",
                    "new_light_reframe": "Sharpens the dramatic irony right before Beat 118 flips the mahogany box upside down.",
                    "voice_fingerprint_check": "Urbane, patrician Richmond clearinghouse poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cool predatory stillness watching Grant Whitaker nod serenely toward the sealed Marshal box with zero idea his own grandfather signed Dominion's death warrant on its underside.",
                    "whole_life_pressure": "Twenty-five minutes until Richmond's 9:00 AM handwriting warrant unseals in Galloway's coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Three black-robed circuit judges elevated above snow-lit arched windows, two Deputy Marshals flanking the steel escrow trunk, and Whitaker's brushed silver thermos gleaming inside his open valise.",
                        "hearing": "Judge Halstead's crisp gavel cracking once across the hushed oak room.",
                        "touch_and_kinesthetics": "Polished oak bench cool beneath his steady open palms.",
                        "smell": "Floor wax, damp winter wool, old legal buckram, and faint distant vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Sitting behind this exact oak rail in Season 1 Beat 44 watching Clara dismantle Catherine Caldwell with Evelyn's margin codicil."
                    ],
                    "emotions": {
                        "surface_emotion": "Immaculate, unhurried calm",
                        "hidden_underlying_emotion": "Sharp wry anticipation watching Whitaker welcome the very box about to bury him",
                    },
                    "needs": ["Watch Clara dismantle Delacroix cleanly on free will and wait for Brooks's UV lamp"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_judge_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years on the federal bench creating zero tolerance for midnight scheduling games from well-connected Richmond counsel.",
                    "whole_life_pressure": "Three inches of snow already coating Route 29 back toward Baltimore.",
                    "sensory_perceptions": {
                        "sight": "Hannah Greer rising with a three-inch stack of procedural objections while Eleanor Marsh holds a single crisp Rule 106 sheet.",
                        "hearing": "Judge Miriam Osei murmuring quiet concurrence beside his right shoulder.",
                        "touch_and_kinesthetics": "Cool brass gavel steady in his right palm.",
                        "smell": "Polished oak and winter wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Hearing a three-day maritime lien stall in Baltimore ten years ago and swearing never again."],
                    "emotions": {
                        "surface_emotion": "Austere, impartial command",
                        "hidden_underlying_emotion": "Dry amusement noticing Clerk Hollis's state-certified county conservation lamp parked squarely by the evidence rail",
                    },
                    "needs": ["Run a disciplined, irreversible record before midnight so no party manipulates the calendar"],
                    "intentions": "Cap Delacroix's examination sharply and order full physical inspection of the Fourth Seal box immediately afterward.",
                    "internal_monologue": "Counselor Greer did not drag three circuit judges through mountain snow to play procedural hopscotch past midnight. Give her twenty strict minutes with Charleston's witness, let Miss Reid cross-examine under co-custodian leave, and then unseal that mahogany box cleanly under county conservation light.",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Instant appellate recalculation hearing Judge Halstead cap her witness examination at twenty minutes.",
                    "whole_life_pressure": "Twenty-five minutes until Richmond's supervisory seal lifts off Galloway's handwriting warrant.",
                    "sensory_perceptions": {
                        "sight": "Judge Osei tapping the December 7 date on her yellow legal pad.",
                        "hearing": "Judge Halstead citing Federal Rule 106 cleanly in Marsh's favor.",
                        "touch_and_kinesthetics": "Crisp legal pad stiff under her fingertips.",
                        "smell": "Floor wax and wool.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Losing her first appellate motion in Richmond by underestimating a senior circuit judge's impatience."],
                    "emotions": {
                        "surface_emotion": "Razor-smooth deference",
                        "hidden_underlying_emotion": "Tight professional alarm realizing the midnight clock-bleed gambit just lost half its runway",
                    },
                    "needs": ["Use Delacroix's twenty minutes to shatter Clara Reid's standing before 9:00 AM hits"],
                    "intentions": "Call Victor Delacroix straight to the stand and hammer Clara's unshielded custody.",
                    "internal_monologue": "Twenty minutes strict, and Halstead is letting Marsh open the mahogany box afterward. Fine. Grant swears nothing sits inside that box except Evelyn's sunset lining, so let Victor burn Clara Reid's credibility down to ash right now.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Pure veteran command feeling the entire courtroom hinge swing cleanly onto primary evidence.",
                    "whole_life_pressure": "Her twenty-two-year Chesapeake Registry badge sits locked in Baltimore until this panel signs its ruling.",
                    "sensory_perceptions": {
                        "sight": "Grant Whitaker nodding politely at Judge Halstead's box-inspection order, wholly unsuspecting.",
                        "hearing": "Bailiff calling Victor Delacroix forward to take the federal oath.",
                        "touch_and_kinesthetics": "Warm brass clasp of her leather portfolio steady beneath her palm.",
                        "smell": "Old courtroom oak and snow damp.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Standing in Halvorsen Manor's library nine hours ago reading Julian Brooks's glowing UV print."],
                    "emotions": {
                        "surface_emotion": "Immaculate formal command",
                        "hidden_underlying_emotion": "Fierce quiet triumph knowing Grant Whitaker just agreed to open his own grandfather's trap",
                    },
                    "needs": ["Keep Clara sharp for Delacroix's cross-examination and cue Julian Brooks for 9:40 AM"],
                    "intentions": "Accept Halstead's twenty-minute clock cleanly and seat Clara as co-custodian cross-examiner.",
                    "internal_monologue": "Grant Whitaker actually smiled when Arthur Halstead ordered the Fourth Seal box unsealed under Rule one-oh-six. He thinks Evelyn's sunset lining wins the morning. Let Victor Delacroix take his oath first, Clara; then we turn that box upside down.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Snow falls past tall arched windows. SENIOR JUDGE ARTHUR HALSTEAD, JUDGE MIRIAM OSEI, and JUDGE DENNIS CALLAHAN sit elevated above MAGISTRATE FLETCHER. Armed Deputy U.S. Marshals guard the steel Fourth Seal case beside Clerk Hollis's hooded county UV lamp as HANNAH GREER rises beside GRANT WHITAKER opposite ELEANOR MARSH and CLARA, while Damian, HENRIK, and VIVIENNE HARGRAVE hold the front gallery.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "This emergency appellate panel did not drive through six inches of Blue Ridge snow to entertain calendar games, Counselor Greer. We admit the Four-Charter Seaboard Amicus Standing Order from Annapolis, Savannah, Cape May, and Wilmington, recognizing Miss Marsh's standing for today's record. State your opening motion concisely.\n\n"
                "HANNAH GREER\n"
                "Your Honors, under the eighteen seventy-one Rivers and Historic Trusts Act, Dominion Clearinghouse moves for immediate federal receivership and full evidentiary voir dire into Archivist Clara Reid's compromised local custody. We call Charleston Sanctuary Custodian Victor Delacroix to establish why an unguarded signatory living under Halvorsen Manor's roof invalidates Bramwell's eighteen sixty-four Charter before midnight expires.\n\n"
                "JUDGE MIRIAM OSEI taps December seventh cleanly on her bench docket.\n\n"
                "JUDGE MIRIAM OSEI\n"
                "Noted, Counselor, and understand one ground rule immediately: this panel intends to decide the statutory merits before noon, not drag procedural voir dire across midnight to trigger an automatic forfeiture on a one-point-eight-million-dollar chancery bond. Miss Marsh, your response?\n\n"
                "ELEANOR MARSH rises with crisp Baltimore authority. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_chesapeake_charter_audit",
                    50,
                    {
                        "intensity_level": "four_charter_amicus_admitted_rule_106_box_inspection_ordered",
                    },
                    "Judge Halstead formally admits the Four-Charter Seaboard Amicus Order and grants Eleanor Marsh's Rule 106 motion for full open-court physical inspection of the impounded Fourth Seal box",
                    trigger_id="trg_chesapeake_charter_audit",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "We welcome Mr. Delacroix under federal perjury oath, Your Honors, with Miss Reid granted co-custodian leave to cross-examine. In return, under Federal Rule one-oh-six, the Rule of Completeness, we move that immediately following Mr. Delacroix's testimony, U.S. Marshals unseal the impounded mahogany Fourth Seal box for full open-court physical inspection of every interior and exterior surface under Bramwell County's own certified archival conservation lamp.\n\n"
                "GRANT WHITAKER leans slightly forward, inclining his silver-templed head with urbane calm.\n\n"
                "GRANT WHITAKER\n"
                "Dominion welcomes full inspection of the box, Your Honors; every lining inside only confirms our statutory claim.\n\n"
                "SENIOR JUDGE HALSTEAD strikes his gavel once, crisp and final.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Granted on both counts. Twenty strict minutes for Mr. Delacroix, followed immediately by full Rule one-oh-six inspection of the Fourth Seal box. Bailiff, swear Charleston's witness."
            )
        },
        "player_handoff": {
            "active_dilemma": "Judge Halstead shut down Greer's open-ended midnight delay, admitted the Four-Charter Amicus Order, and ordered full physical inspection of the Fourth Seal box right after Victor Delacroix's 20-minute witness turn. Delacroix steps to the witness stand ready to smear Clara's unshielded custody under oath.",
            "prompt": "Fast-forward forty-five minutes to 9:15 AM inside Hearing Room One as Clara Reid steps up wholly unshielded to cross-examine Charleston custodian Victor Delacroix under federal perjury oath—armed with Cape May's restraint audit, Harlan's dashcam, Thomas Hargrave's 1865 Charleston letter, and Palmetto Exchange Bank's silent $14M harbor note.",
        },
    }

    return [
        (move_113, beat_113),
        (move_114, beat_114),
        (move_115, beat_115),
        (move_116, beat_116),
    ]


def _build_chunk_10_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 117-120 (Delacroix on the Stand, The Fifth Seal Under Ultraviolet, Nine-Oh-Five Unsealing, Verdict on the Bench)."""

    # =========================================================================
    # BEAT 117: Delacroix on the Stand (Monday, Dec 7, 2026 | 9:15 AM)
    # =========================================================================
    move_117 = (
        "Forty-five minutes later at nine-fifteen Monday morning inside Hearing Room One as "
        "Charleston custodian Victor Delacroix finishes his silky direct testimony for Hannah "
        "Greer impugning Clara's unshielded custody, I stay motionless in the front gallery "
        "beside Henrik and Vivienne with open hands and zero compulsion while Clara rises "
        "calmly under Eleanor Marsh's co-custodian leave. Watching Clara walk unhurriedly to "
        "the oak lectern holding Acting Sheriff Harlan's Channel One flash drive, Cape May's "
        "signed restraint certificate, and Thomas Hargrave's eighteen sixty-five Palmetto "
        "Exchange Bank letter straight toward Delacroix's witness box, I keep my face still "
        "as she begins her cross-examination under federal perjury oath."
    )
    beat_117 = {
        "turn_metadata": {
            "beat_id": 117,
            "scene_title": "Delacroix on the Stand",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-07T09:15:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from 2026-12-07T08:30:00Z to 2026-12-07T09:15:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Pays off Clara's sovereign unshielded courage and Isabel's Charleston reporting in live federal court: instead of defending her private life emotionally, Clara cross-examines Victor Delacroix with ice-cold archival proof (Harlan's dashcam, Cape May's live restraint certificate, and Thomas Hargrave's 1865 letter), prompting Judge Miriam Osei to pin Delacroix under federal perjury oath until he admits Charleston Wharf 14's undisclosed $14M refinancing tie to Palmetto Exchange Bank's offshore successor!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to expose Victor Delacroix's concealed $14M Charleston financial conflict under federal perjury oath rather than let him turn her unshielded choice into a midnight stall; Delacroix wants to discredit Clara smoothly without perjuring himself before three federal judges.",
                    "what_if_they_fail": "If Delacroix dodges the Palmetto Exchange Bank conflict cleanly, Judge Halstead may order an afternoon competency continuance pushing the docket perilously close to midnight.",
                    "why_now": "9:15 AM Monday: Delacroix's twenty-minute leash is nearly up, and U.S. Marshals stand ready beside the sealed Fourth Seal box.",
                },
                "value_charge_flip": "witness_credibility: delacroix_patrician_authority -> impeached_under_federal_oath",
                "active_opposition_and_clock": "Hostile federal witness backed by Hannah Greer's objections; 14h 45m to midnight sunset; U.S. Marshals waiting to open the box next.",
                "someone_behaves_badly": "Victor Delacroix tries to evade Clara's question with aristocratic sarcasm about 'mountain bookkeeping,' until Judge Miriam Osei leans forward over the bench and reminds him sharply that evading a direct conflict-of-interest question in federal appellate court carries five years for perjury.",
            },
            "core_problem": "Delacroix took the stand claiming impartial coastal stewardship while concealing a $14M offshore refinancing chain tying his own Charleston harbor trust directly to Horace Whitaker's historic banking syndicate.",
            "pressure_and_dilemma": "Lying under federal oath risks immediate felony perjury once South Carolina banking examiners pull Charleston's files; telling the truth destroys Whitaker's star witness on the spot.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands wholly unshielded before three federal judges and dismantles a vervain-steeped coastal custodian solely through verified evidence and sharp intellect.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Cape May's Thomas Okafor sits visible in the front bench backing Clara's sworn restraint record.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara invokes Evelyn Reid's Season 1 Beat 44 fidei commissum commercial self-dealing rule straight against Charleston's $14M Palmetto refinancing conflict.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "In the rear row, Martin Galloway's phone vibrates quietly: Richmond's 9:00 AM supervisory seal just lifted and his federal courier is clearing the courthouse stairs.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Delacroix's impeachment under oath demolishes the last institutional challenge to Eleanor Marsh's Four-Charter standing.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Marshals stand two feet from the steel Fourth Seal trunk, queued immediately behind Delacroix's dismissal from the stand.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Judge Halstead rejects Greer's request for extended afternoon voir dire on Clara once Delacroix's bias enters the record.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Dominion's key coastal witness cracks publicly over Palmetto Exchange Bank's offshore successor.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Margaret Fenwick and Lydia Brennan watch coldly as Delacroix concedes Charleston's undisclosed $14M maritime indenture under oath.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Halvorsen Manor's $1.8M chancery bond holds firm as Whitaker's clock-bleed strategy fractures.",
                },
            ],
            "who_knows_what": {
                "npc_victor_delacroix": {
                    "knows": [
                        "Judge Miriam Osei just backed Clara Reid's Palmetto Exchange Bank cross-examination with an explicit federal perjury warning",
                        "Forced to choose between prison and public exposure, he just admitted on the federal record that Charleston Wharf 14 carries an undisclosed $14M refinancing indenture tied to Palmetto Exchange Bank's offshore successor",
                    ],
                    "falsely_believes": [
                        "Charleston's separate maritime counsel can still firewall Wharf 14 once he gets back south before Baltimore audits his books"
                    ],
                    "hides": [
                        "Bitter, cold fury at Grant Whitaker for assuring him Friday night that Palmetto Exchange Bank would never surface in Virginia"
                    ],
                    "must_not_know": [
                        "That Julian Brooks is about to expose an offshore Bahamian cipher right beside Horace Whitaker's hidden 1864 fifth seal waiver in twenty-five minutes"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Judge Halstead just denied Hannah Greer's afternoon voir dire motion on her standing completely",
                        "Delacroix's forced confession of Charleston's $14M Palmetto indenture shattered Whitaker's entire witness flank",
                    ],
                    "falsely_believes": [
                        "None; she steps cleanly back to counsel table while Marshals unlock the Fourth Seal case"
                    ],
                    "hides": [
                        "Luminous quiet vindication proving unshielded free will beats silk cynicism in open court"
                    ],
                    "must_not_know": [
                        "That Martin Galloway just received Richmond's unsealed 9:00 AM handwriting arrest packet in the rear bench"
                    ],
                },
                "npc_judge_osei": {
                    "knows": [
                        "Charleston's witness concealed a $14M financial entanglement with the exact historic banking house tied to Dominion's predecessor",
                        "Cape May's live restraint certificate and County Sheriff dashcam logs show zero evidentiary basis for questioning Archivist Reid's competence",
                    ],
                    "falsely_believes": [
                        "Standard federal maritime banking conflict explains Delacroix's hostility toward Bramwell Crossing"
                    ],
                    "hides": [
                        "Crisp judicial contempt for any witness who tries to waste an appellate court's snowbound morning hiding a fourteen-million-dollar conflict"
                    ],
                    "must_not_know": [
                        "Anything supernatural about vervain or the Halvorsens"
                    ],
                },
            },
            "cause_and_effect": "Beat 116 (Judge Halstead granted twenty strict minutes on Delacroix followed by Rule 106 box inspection) -> Because Clara cross-examines Delacroix unshielded using Harlan's dashcam, Cape May's restraint audit, and Thomas Hargrave's 1865 Palmetto letter until Judge Osei compels him under perjury oath to admit Charleston Wharf 14's undisclosed $14M offshore refinancing note -> Judge Halstead denies Greer's afternoon voir dire stall completely and orders U.S. Marshals to unseal the mahogany Fourth Seal box right now.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Confess dramatically to a grand conspiracy and break down crying.",
                    "original_chosen_reaction": "Try one icy aristocratic deflection about 'mountain bookkeeping,' then when Judge Osei cites federal perjury statute 18 U.S.C. 1621, give a clipped, razor-cold concession admitting the $14M Charleston indenture while glaring straight at Grant Whitaker for burning his cover.",
                    "new_light_reframe": "Plants the exact bitter Charleston fracture that drives Season 3's coastal schism.",
                    "voice_fingerprint_check": "Clipped, patrician Charleston maritime counsel cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Give a soaring speech about love and trust.",
                    "original_chosen_reaction": "Skip emotional defense altogether: lay down Cape May's restraint certificate, Harlan's dashcam log, and Thomas Hargrave's 1865 letter like museum receipts, and let Judge Osei squeeze the $14M admission out of Delacroix herself.",
                    "new_light_reframe": "Proves Clara's mastery of institutional craft matches Damian's strategic coolness.",
                    "voice_fingerprint_check": "Surgical, unhurried archivist clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pure electric pride watching Clara turn Delacroix's sleazy custody attack into his own impeachment in twelve minutes flat.",
                    "whole_life_pressure": "Watching Martin Galloway slip quietly toward the rear mahogany doors as 9:15 AM ticks past Richmond's supervisory seal.",
                    "sensory_perceptions": {
                        "sight": "Clara's calm shoulders at the oak lectern, Delacroix's gloved knuckles stiff on the witness rail, and Grant Whitaker sitting motionless beside Hannah Greer.",
                        "hearing": "Judge Miriam Osei reading the federal perjury statute cleanly over the hushed courtroom.",
                        "touch_and_kinesthetics": "Warm oak gallery pew solid under his palm.",
                        "smell": "Floor polish, winter wool, and faint distant coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Remembering Beat 1 on the rainy Archive steps when Clara first punctured his bluff with deadpan precision."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, amused stillness",
                        "hidden_underlying_emotion": "Deep fierce admiration watching unshielded Clara dismantle a seasoned maritime lawyer cleanly",
                    },
                    "needs": ["Watch Judge Halstead dismiss Greer's delay motion and order the Marshals to unseal the Fourth Seal box"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete scholarly composure turning years of municipal archiving into razor courtroom timing.",
                    "whole_life_pressure": "Zero vervain in her blood and three federal judges weighing every syllable she utters.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's cold gaze darting sideways once toward Isabel's furiously moving shorthand pen on the press rail.",
                        "hearing": "Hannah Greer firing a half-second-late relevance objection that Judge Halstead overrules flatly.",
                        "touch_and_kinesthetics": "Crisp archival folders cool beneath her bare fingertips.",
                        "smell": "Old oak varnish and snow-chilled drafts.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Pulling Evelyn Reid's margin codicil out of Vault One back in Season 1."],
                    "emotions": {
                        "surface_emotion": "Razor-clear scholarly poise",
                        "hidden_underlying_emotion": "Quiet steel refusing to let any outsider rewrite her free choice as weakness",
                    },
                    "needs": ["Establish Delacroix's concealed $14M Charleston conflict on the record and shut down Greer's afternoon voir dire motion"],
                    "intentions": "Finish impeachment cleanly and hand the floor back to Eleanor Marsh and Julian Brooks.",
                    "internal_monologue": "You wanted to put my private life under a microscope to run out the clock, Mr. Delacroix. Let us put Charleston Wharf Fourteen's fourteen-million-dollar note under federal oath instead.",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Cold institutional self-preservation snapping into place the moment Judge Osei invokes 18 U.S.C. 1621.",
                    "whole_life_pressure": "South Carolina banking examiners are already knocking on his Charleston partner's office door this morning.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick staring dead into his face from the front row beside Savannah's Lydia Brennan.",
                        "hearing": "Judge Osei repeating her question with glacial slowness.",
                        "touch_and_kinesthetics": "Warm witness box oak hard beneath his palms.",
                        "smell": "Polished wood and bitter vervain from his own silk handkerchief.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Grant Whitaker swirling dry oloroso sherry Friday night swearing Charleston's books would stay buried."],
                    "emotions": {
                        "surface_emotion": "Frostbitten aristocratic dignity",
                        "hidden_underlying_emotion": "Scalding fury at Grant Whitaker and cold urgency to retreat south and lock Charleston's vault",
                    },
                    "needs": ["Avoid federal perjury while minimizing admissions on Charleston's offshore indenture"],
                    "intentions": "Concede the bare refinancing existence cleanly and step off this cursed stand.",
                    "internal_monologue": "Grant Whitaker swore Friday night nobody in these mountains would ever touch Palmetto Exchange Bank. I am not eating a federal perjury indictment for Richmond's clearinghouse. Answer the bare minimum and get back to Charleston before Margaret Fenwick moves on my charter.",
                },
                {
                    "character_id": "npc_judge_osei",
                    "entity_type": "human",
                    "unconscious_effects": "Former federal banking prosecutor instincts waking instantly at the sound of an undisclosed $14M offshore marine note.",
                    "whole_life_pressure": "Zero patience for coastal trust barons pretending financial conflicts are lofty constitutional principles.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's mouth tightening a fraction before conceding the refinancing indenture.",
                        "hearing": "Court stenographer keys clicking briskly across the silence.",
                        "touch_and_kinesthetics": "Montblanc fountain pen poised steady over her yellow bench pad.",
                        "smell": "Old oak and faint winter cold.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Cross-examining shipping-trust executives in Baltimore federal court fifteen years ago."],
                    "emotions": {
                        "surface_emotion": "Incisive, unsmiling authority",
                        "hidden_underlying_emotion": "Dry professional satisfaction puncturing a dishonest witness cleanly",
                    },
                    "needs": ["Put Delacroix's financial bias straight into the record and proceed directly to the physical Fourth Seal box"],
                    "intentions": "Press Delacroix into a clean yes-or-no answer and signal Halstead to deny Greer's delay motion.",
                    "internal_monologue": "Fourteen million dollars through Palmetto Exchange Bank's offshore successor, and he flew up here lecturing this court on Archivist Reid's impartiality. Done. Let us open that steel Marshal case and look at the real box.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "CLARA stands wholly unshielded at the oak lectern opposite VICTOR DELACROIX in the witness box while HANNAH GREER tenses beside GRANT WHITAKER and Damian watches calmly beside HENRIK and VIVIENNE HARGRAVE.\n\n"
                "CLARA\n"
                "For the record, Your Honors, I enter County Exhibit Eleven: Acting Sheriff Harlan's spotless Channel One footage alongside Cape May Custodian Thomas Okafor's sworn live restraint audit certifying zero coercion anywhere in Bramwell County. Now, Mr. Delacroix, you just told this panel you flew north strictly out of disinterested concern for archival independence. Please read paragraph two of Exhibit Twelve, Thomas Hargrave's December eighteen sixty-five letter naming Palmetto Exchange Bank of Charleston.\n\n"
                "HANNAH GREER rises sharply.\n\n"
                "HANNAH GREER\n"
                "Objection, Your Honors! Nineteenth-century correspondence has zero relevance to Miss Reid's current personal standing!\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Overruled, Counselor; bias and clean hands go directly to witness credibility. Answer Miss Reid, Mr. Delacroix.\n\n"
                "VICTOR DELACROIX adjusts his silk cuff with icy aristocratic disdain.\n\n"
                "VICTOR DELACROIX\n"
                "Spare this appellate bench small-town mountain bookkeeping, Miss Reid. Charleston's nineteenth-century wharf drafts closed long before your grandfather was born.\n\n"
                "JUDGE MIRIAM OSEI leans squarely forward over the elevated oak bench, voice razor-cold.\n\n"
                "JUDGE MIRIAM OSEI\n"
                "Do not fence with this court, Mr. Delacroix, under Title Eighteen federal perjury statute. Answer yes or no right now: does Charleston Wharf Fourteen's harbor trust currently carry an undisclosed fourteen-million-dollar marine refinancing indenture held through Palmetto Exchange Bank's offshore successor?\n\n"
                "Dead silence drops across Hearing Room One. Delacroix shoots one scalding sideways look at Grant Whitaker before straightening stiffly. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_victor_delacroix",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "bitter_federal_defection -> humiliated_perjury_forced_exposure",
                        "knowledge_gained": "admitted_charleston_wharf_14_14m_palmetto_offshore_indenture_under_federal_oath",
                    },
                    "Cornered by Clara Reid's evidence and Judge Osei's federal perjury warning, Victor Delacroix admits Charleston Wharf 14's undisclosed $14M refinancing tie to Palmetto Exchange Bank's offshore successor on the record",
                )
                + "\n\n"
                "VICTOR DELACROIX\n"
                "Charleston maintains a lawful private maritime refinancing line through Palmetto's successor entity, Your Honor. It has never touched Bramwell Crossing.\n\n"
                "CLARA closes her archival folder with one quiet, unhurried snap.\n\n"
                "CLARA\n"
                "No further questions, Your Honors. Except noting that under Evelyn Reid's eighteen sixty-four fidei commissum precedent, concealed commercial debt to Dominion's historic syndicate disqualifies any witness seeking to void a sister charter.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Witness excused. Counselor Greer's motion for extended afternoon voir dire on Archivist Reid is denied with prejudice. Deputy Marshals, unlock the steel escrow trunk and place the mahogany Fourth Seal box squarely on the evidence table. Bring Bramwell County's archival conservation lamp forward."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara dismantled Delacroix's personal attack cleanly without a drop of vervain, Judge Osei forced Charleston's $14M Palmetto offshore indenture onto the federal record, and Judge Halstead denied Greer's midnight delay motion completely. Now Deputy U.S. Marshals unlock the mahogany Fourth Seal box right beside Clerk Hollis's state-certified 365nm UV lamp.",
            "prompt": "Fast-forward twenty-seven minutes to 9:42 AM as Deputy Marshals place the mahogany Fourth Seal box onto the evidence table, courtroom drapes pull halfway across the snow-lit windows, and Julian Brooks flips the box onto its velvet cradle under Bramwell County's 365nm ultraviolet lamp right in front of Grant Whitaker and the three-judge panel.",
        },
    }

    # =========================================================================
    # BEAT 118: The Fifth Seal Under Ultraviolet (Monday, Dec 7, 2026 | 9:42 AM)
    # =========================================================================
    move_118 = (
        "Twenty-seven minutes later at nine-forty-two Monday morning inside dimmed Hearing "
        "Room One as courtroom bailiffs draw the heavy wool drapes halfway across the "
        "snow-bright windows and Deputy U.S. Marshals lift Dr. Hargrave's mahogany Fourth "
        "Seal box cleanly onto Clerk Hollis's velvet evidence cradle, I sit utterly still "
        "beside Henrik and Vivienne with open hands and zero compulsion. Watching Julian "
        "Brooks pull on crisp white museum cotton gloves under Judge Halstead's direct eye "
        "while Grant Whitaker leans forward in patrician certainty expecting only Evelyn "
        "Reid's sunset lining, I track Whitaker's face steadily the exact second Brooks "
        "turns the mahogany box face-down and switches on Bramwell County's three-sixty-five "
        "nanometer ultraviolet conservation lamp."
    )
    beat_118 = {
        "turn_metadata": {
            "beat_id": 118,
            "scene_title": "The Fifth Seal Under Ultraviolet",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-07T09:42:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 9:42 AM",
        },
        "author_simulation": {
            "time_step_duration": "27 minutes",
            "calendar_check": "Advances monotonically +27m from 2026-12-07T09:15:00Z to 2026-12-07T09:42:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Season 2's unforgettable courtroom detonation! Under Bramwell County's own certified 365nm archival lamp, Julian Brooks turns the Marshals' mahogany box upside down and illuminates Horace Whitaker's concealed Dec 19, 1864 fifth iron-gall non-interference waiver right beneath oxidized lacquer—shattering Grant Whitaker's patrician composure live before three federal judges AND revealing a shocking unfamiliar offshore cipher (`B.M.H., Nassau Ledger IV`) beside Horace's wax seal that freezes even Eleanor Marsh!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh and Julian Brooks want the three-judge panel to read Horace Whitaker's original 1864 non-interference waiver straight off the U.S. Marshals' own uncompromised box; Grant Whitaker expects the box to lock in his midnight sunset victory.",
                    "what_if_they_fail": "If oxidized varnish obscures the iron-gall fluorescence or Judge Halstead doubts provenance, Dominion's 1871 preemption claim survives past noon.",
                    "why_now": "9:42 AM Monday: the steel escrow trunk is open for the first and only time before the three-judge appellate bench.",
                },
                "value_charge_flip": "whitaker_legal_fortress: impregnable -> annihilated_by_his_own_grandfather",
                "active_opposition_and_clock": "Hannah Greer firing desperate authenticity objections; Grant Whitaker stunned into cold silence; 14h 18m to midnight sunset.",
                "someone_behaves_badly": "Grant Whitaker forgets thirty years of patrician polish for three raw seconds, rising halfway out of his oak chair to hiss straight across the rail at Hannah Greer asking why Dominion's own Richmond archives never told him what Horace signed in sixty-four.",
            },
            "core_problem": "Grant Whitaker built an entire multi-state federal receivership on his grandfather Horace Whitaker's 1864 notes—never knowing Thomas Hargrave forced Horace to sign an irrevocable non-interference waiver straight onto the underside brass plate of the Fourth Seal box itself.",
            "pressure_and_dilemma": "Even as Horace's buried 1864 waiver obliterates Dominion Clearinghouse's preemption claim on the spot, the unfamiliar offshore cipher (`B.M.H., Nassau Ledger IV`) glowing beside Horace's signature signals a far older transatlantic lender standing behind Dominion!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Zero supernatural shortcuts used: honest conservation chemistry under a county archival lamp defeats vervain-shielded Grant Whitaker.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compelled minds anywhere in the courtroom.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Horace Whitaker's Dec 19, 1864 waiver explicitly binds Dominion Clearinghouse against ever foreclosing on or preempting all seven Chesapeake charters, permanently vindicating Clara's fidei commissum defense.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Outside the heavy oak courtroom doors, Martin Galloway and Deputy U.S. Marshals hold Richmond's unsealed 98.4% handwriting arrest warrant ready to walk in.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Eleanor Marsh recognizes Horace's waiver instantly—yet freezes slightly spotting the unfamiliar offshore wax mark `B.M.H., Nassau Ledger IV` beside Horace's 1864 seal.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "CLIMAX DETONATION: Live 365nm ultraviolet light reveals Horace Whitaker's concealed 1864 fifth iron-gall seal mark directly on the Marshal-impounded mahogany box's exterior brass underside!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "With Dominion's preemption bar shattered live in front of three judges, the pathway opens cleanly for Reid and Hargrave to sign hours ahead of midnight.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "Horace Whitaker's own 1864 signature under ultraviolet light legally decapitates Dominion's 1871 preemption receivership in open court.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Margaret Fenwick, Thomas Okafor, and Lydia Brennan lean forward stunned as Horace's waiver protects all seven coastal charters—while Victor Delacroix's color drains seeing `B.M.H., Nassau Ledger IV`!",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Horace Whitaker's explicit foreclosure waiver directly voids Dominion's 2019 collateral-forfeiture rider on Alderbrook Hall, clearing Halvorsen Manor's $1.8M chancery bond!",
                },
            ],
            "who_knows_what": {
                "npc_grant_whitaker": {
                    "knows": [
                        "His own grandfather Horace Whitaker signed an irrevocable December 19, 1864 non-interference and non-foreclosure waiver straight onto the underside brass plate of Thomas Hargrave's mahogany Fourth Seal box",
                        "Beneath the ultraviolet glow beside Horace's mark sits `B.M.H., Nassau Ledger IV`—the exact offshore Bahamian shipping syndicate whose ancient ledger Dominion Clearinghouse secretly serviced",
                    ],
                    "falsely_believes": [
                        "Hannah Greer might still pull an emergency interlocutory stay before Richmond's federal warrant lands"
                    ],
                    "hides": [
                        "Blazing private shock realizing Thomas Hargrave outplayed Horace Whitaker a hundred sixty-two years ago and hid the trap in plain sight"
                    ],
                    "must_not_know": [
                        "That Martin Galloway is already standing just outside the double oak courtroom doors holding Richmond's unsealed 98.4% handwriting arrest warrant"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "County Asset Tag 409's 365nm ultraviolet lamp just reproduced Tuesday's spectral composite live on the U.S. Marshals' uncompromised evidence table with zero digital mediation",
                        "Directly beside Horace Whitaker's wax seal sits a distinct secondary maritime cipher reading `B.M.H., Nassau Ledger IV` in slightly older English iron-gall",
                    ],
                    "falsely_believes": [
                        "None; his honest conservation career just reached its defining peak"
                    ],
                    "hides": [
                        "Quiet, steady exhilaration hearing Senior Judge Arthur Halstead read his grandfather's buried waiver aloud word for word"
                    ],
                    "must_not_know": [
                        "What transatlantic institution owns `B.M.H.` yet"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Judge Halstead just inspected the glowing 1864 underside brass plate himself and read Horace Whitaker's exact waiver into the federal appellate record",
                        "Neither Baltimore's Chesapeake Registry nor Bramwell's Vault One has ever recorded the offshore cipher `B.M.H., Nassau Ledger IV`—meaning an unmapped transatlantic party co-signed December 1864",
                    ],
                    "falsely_believes": [
                        "None; she already notes the cipher quietly for after today's ruling"
                    ],
                    "hides": [
                        "Sharp sudden chill watching Victor Delacroix stiffen violently at the letters `B.M.H.`"
                    ],
                    "must_not_know": [
                        "That Delacroix will bolt Bramwell County before dawn tomorrow to lock Charleston's files ahead of `B.M.H.`"
                    ],
                },
            },
            "cause_and_effect": "Beat 117 (Delacroix's impeachment under oath led Judge Halstead to order immediate Rule 106 box inspection) -> Because Julian Brooks turns the Marshals' mahogany Fourth Seal box face-down under Bramwell County's certified 365nm ultraviolet lamp -> Horace Whitaker's glowing Dec 19, 1864 waiver annihilates Dominion's preemption claim live before three circuit judges while exposing the ominous offshore cipher `B.M.H., Nassau Ledger IV` right beside it.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_whitaker",
                    "obvious_cliche_reaction": "Scream wildly in court that the box is a fake.",
                    "original_chosen_reaction": "Rise halfway out of his oak chair in one razor-sharp breach of patrician polish to hiss at Hannah Greer demanding why Richmond's vault never logged Horace's underside waiver, then sit back down with terrifying cold stillness the instant his eyes lock on `B.M.H., Nassau Ledger IV`.",
                    "new_light_reframe": "Preserves Whitaker's formidable intelligence while planting a genuine chill for Season 3.",
                    "voice_fingerprint_check": "Silk-over-iron Richmond banking aristocrat cadence.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Gloat triumphantly at Whitaker from the evidence table.",
                    "original_chosen_reaction": "Keep his voice completely even, museum-calm, and factual—pointing his gloved brass stylus straight at the glowing 1864 iron-gall strokes and noting honestly for the bench the unfamiliar secondary maritime stamp `B.M.H., Nassau Ledger IV` beside Horace's initials.",
                    "new_light_reframe": "Makes honest scientific rigor feel twice as devastating as courtroom grandstanding.",
                    "voice_fingerprint_check": "Methodical, scrupulous conservation chemist rhythm.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp century-old instinct catching Victor Delacroix's sudden rigid stillness across the gallery at the exact syllables `Nassau Ledger Four`.",
                    "whole_life_pressure": "Knowing Dominion's defeat is seconds away while a much older maritime shadow just stepped into the ultraviolet cone.",
                    "sensory_perceptions": {
                        "sight": "Sharp blue-white iron-gall strokes blooming crisp beneath dark oxidized amber lacquer on the upturned brass plate, Judge Halstead leaning straight over the velvet cradle, and Whitaker rising half a foot out of his chair.",
                        "hearing": "The quiet electrical hum of Bramwell's county 365nm conservation lamp across dead courtroom silence.",
                        "touch_and_kinesthetics": "Warm wool sleeve brushing Henrik's steady forearm beside him.",
                        "smell": "Warm lamp ozone, polished mahogany, and cold snow air.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Remembering Thomas Hargrave's careful foundry hand back in winter 1864—building a brass trap that waited a hundred and sixty-two years for honest ultraviolet light."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, electric composure",
                        "hidden_underlying_emotion": "Fierce satisfaction watching Grant Whitaker undone by his own grandfather's buried ink, shadowed by razor curiosity over `B.M.H.`",
                    },
                    "needs": ["Watch Judge Halstead enter the waiver onto the federal record and cue Galloway's unsealed 9:00 AM warrant"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Pure conservation discipline blocking out courtroom drama to give three federal judges spotless optical verification.",
                    "whole_life_pressure": "His cotton gloves are slightly warm under the 365nm hood; every coastal custodian is leaning forward watching his hands.",
                    "sensory_perceptions": {
                        "sight": "Crisp blue-white nineteenth-century iron-gall fluorescence contrasting cleanly against dark oxidized amber shellac.",
                        "hearing": "Court stenographer typing rapidly as Judge Halstead repeats every word aloud.",
                        "touch_and_kinesthetics": "Smooth lacquered mahogany corners steady beneath his cotton-gloved palms.",
                        "smell": "Old shellac, ozone lamp heat, and beeswax.",
                        "taste": "Dry courtroom air.",
                    },
                    "triggered_memories": ["Running his blind XRF assay on Vault One's parchment back in Beat 77 knowing honest science never lies."],
                    "emotions": {
                        "surface_emotion": "Calm, crystalline professional precision",
                        "hidden_underlying_emotion": "Deep quiet pride seeing honest laboratory craft settle a multi-state siege",
                    },
                    "needs": ["Verify both Horace Whitaker's waiver and the secondary `B.M.H.` maritime mark transparently for the bench"],
                    "intentions": "Read every character beneath the ultraviolet cone accurately without editorializing.",
                    "internal_monologue": "Look at that fluorescence: pure eighteen sixty-four iron-gall completely sealed under untouched nineteenth-century varnish. Not a lawyer on earth can call it forged. And what on earth is that secondary stamp beside Horace's initials: B.M.H., Nassau Ledger Four?",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of patrician control snapping for three raw seconds as his grandfather's buried signature destroys Dominion's entire legal foundation.",
                    "whole_life_pressure": "Six hundred eighty million dollars in Richmond watershed securitization syndicate sheets just turned to ash.",
                    "sensory_perceptions": {
                        "sight": "Horace Whitaker's unmistakable looping nineteenth-century cursive glowing cold blue-white right beneath three circuit judges' faces.",
                        "hearing": "Hannah Greer's voice dropping half an octave into urgent whispered retreat beside his ear.",
                        "touch_and_kinesthetics": "Chilled fingertips gripping the polished oak counsel table edge.",
                        "smell": "Lamp ozone and faint bitter vervain from his own valise.",
                        "taste": "Coppery dry air.",
                    },
                    "triggered_memories": ["His father telling him never to touch Nassau's ledger line unless Dominion held every Chesapeake charter cleanly first."],
                    "emotions": {
                        "surface_emotion": "Startled, icy shock hardening into cold fatalism",
                        "hidden_underlying_emotion": "Genuine dread realizing federal receivership will hand `B.M.H.`'s Nassau cipher straight to Baltimore",
                    },
                    "needs": ["Regain composure instantly before Hannah Greer abandons him and federal marshals move"],
                    "intentions": "Sit back down cleanly without giving Bramwell Crossing the pleasure of watching him crumble.",
                    "internal_monologue": "Horace signed a perpetual non-foreclosure waiver straight onto Thomas Hargrave's brass underside plate and varnished it dark. And now three federal judges and Eleanor Marsh are staring straight at Nassau Ledger Four. God help all of you when Bayshore reads Tuesday's transcript.",
                },
                {
                    "character_id": "npc_judge_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Total judicial rigor stepping down two wooden stairs to inspect primary physical proof with his own eyes.",
                    "whole_life_pressure": "Forty years on the bar and bench; he has never seen a nineteenth-century corporate estoppel waiver concealed under varnish like this.",
                    "sensory_perceptions": {
                        "sight": "Unbroken oxidized amber lacquer sealing crisp blue-white 1864 iron-gall calligraphy on the exterior brass underside of the U.S. Marshals' own impounded box.",
                        "hearing": "Dead stunned silence across seventy spectators.",
                        "touch_and_kinesthetics": "Cool brass lamp rim resting inches from his reading spectacles.",
                        "smell": "Old cedar, beeswax, and warm UV quartz.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Reading a landmark 1874 Virginia maritime equity case during his first year at law school."],
                    "emotions": {
                        "surface_emotion": "Formidable, stunned judicial gravity",
                        "hidden_underlying_emotion": "Absolute certainty that Dominion Clearinghouse's 1871 preemption petition is legally dead on the spot",
                    },
                    "needs": ["Read the entire glowing inscription verbatim into the appellate transcript and demand Hannah Greer's explanation"],
                    "intentions": "Verify every syllable of Horace Whitaker's waiver and seal the optical record immediately.",
                    "internal_monologue": "Untouched nineteenth-century varnish directly out of U.S. Marshal custody, bearing Horace Whitaker's own hand waiving foreclosure and preemption forever. Dominion Clearinghouse walked into my courtroom with dirty hands six generations deep.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Wool drapes dim the snow-lit windows. Deputy U.S. Marshals lay the mahogany Fourth Seal box onto Clerk Hollis's velvet cradle. Wearing white cotton gloves, JULIAN BROOKS turns the box cleanly upside down and clicks on Bramwell County's 365nm ultraviolet conservation lamp. Sharp blue-white iron-gall script blooms bright beneath dark amber varnish. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_fourth_seal_counterpart",
                    100,
                    {
                        "spatial_location": "courthouse_hearing_room_evidence_table",
                        "physical_condition": "live_365nm_uv_verified_horace_whitaker_1864_fifth_seal_waiver_plus_bmh_nassau_ledger_iv_cipher",
                    },
                    "Live open-court 365nm ultraviolet inspection of the U.S. Marshals' impounded mahogany box verifies Horace Whitaker's concealed Dec 19, 1864 fifth iron-gall non-interference waiver AND exposes a secondary offshore cipher marked B.M.H., Nassau Ledger IV",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Untouched nineteenth-century oxidized amber shellac straight out of federal custody, Your Honors, zero digital mediation, zero enhancement tricks. Under three-sixty-five nanometer conservation light, the exterior brass underside displays a fifth iron-gall seal mark dated December nineteenth, eighteen sixty-four, witnessed directly by Thomas Hargrave beside two matching red-wax foundry impressions. Please step down and read the copperplate script yourselves while the quartz cone stays steady.\n\n"
                "SENIOR JUDGE HALSTEAD steps down beside Judge Osei, leaning close over the glowing blue-white plate, reading aloud with glacial gravity.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Stenographer, enter verbatim: 'Dominion Clearinghouse waives forever all foreclosure, brokerage, and federal preemption standing over the seven Chesapeake charters. Signed, Horace Whitaker, December nineteenth, eighteen sixty-four.' And directly beside his wax mark sits a secondary maritime stamp in slightly darker iron-gall: 'B.M.H., Nassau Ledger Four.'\n\n"
                "GRANT WHITAKER rises halfway out of his oak chair, patrician polish fracturing for three raw seconds as he hisses straight at Hannah Greer. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_grant_whitaker",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "emotional": "urbane_occupying_command -> blindsided_fatalistic_chill",
                        "knowledge_gained": "horace_whitaker_signed_1864_waiver_on_box_underside_exposing_bmh_nassau_ledger_iv",
                    },
                    "Grant Whitaker is blindsided live in open court by his grandfather's buried 1864 estoppel waiver and freezes seeing the offshore B.M.H., Nassau Ledger IV cipher exposed before federal judges",
                )
                + "\n\n"
                "GRANT WHITAKER\n"
                "Why did Dominion's Richmond vault never log an underside waiver on Thomas Hargrave's case, Hannah? Sit me down on a federal preemption petition while my own grandfather waived standing in sixty-four and left Nassau's ledger stamp sitting right beneath dark varnish?\n\n"
                "VIVIENNE HARGRAVE leans forward in the gallery with dry, incandescent Tidewater calm.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Because my grandfather knew exactly what kind of bankers Virginia breeds, Grant. He made Horace sign the waiver straight onto the brass plate and varnished it dark so one honest lamp would finish your house a hundred sixty-two years later.\n\n"
                "ELEANOR MARSH studies the glowing letters `B.M.H., Nassau Ledger Four` with sudden razor stillness before lifting her eyes cleanly to Judge Halstead.\n\n"
                "ELEANOR MARSH\n"
                "That secondary Nassau cipher is an entirely unrecorded offshore provenance mark Baltimore will audit next, Your Honors. Right now, however, Horace Whitaker's own hand beneath unbroken eighteen sixty-four varnish terminates Dominion Clearinghouse's federal preemption petition and voids its twenty-nineteen Alderbrook forfeiture rider completely. Move for immediate dismissal with prejudice.\n\n"
                "At the rear of the courtroom, the heavy double oak doors swing wide open. INVESTIGATOR MARTIN GALLOWAY strides down the center aisle flanked by ACTING SHERIFF HARLAN and two federal Deputy Marshals carrying three crimson-stamped unsealed folders."
            )
        },
        "player_handoff": {
            "active_dilemma": "Horace Whitaker's glowing 1864 fifth seal waiver just annihilated Dominion's preemption claim live under Bramwell County's certified UV lamp—while exposing a chilling unknown offshore stamp (`B.M.H., Nassau Ledger IV`) beside it. Now Investigator Galloway strides straight down the center aisle carrying Richmond's unsealed 98.4% handwriting warrant and Goochland's State Police M-19 arson seal.",
            "prompt": "Fast-forward twenty-three minutes to 10:05 AM inside Hearing Room One as Martin Galloway lays Richmond's unsealed 98.4% stroke-match warrant, Goochland's State Police M-19 arson seal, and Dean Carver's proffer before Judge Halstead—collapsing Dominion's federal preemption stay forever and bringing federal cuffs straight to Grant Whitaker's counsel table.",
        },
    }

    # =========================================================================
    # BEAT 119: Nine-Oh-Five Unsealing (Monday, Dec 7, 2026 | 10:05 AM)
    # =========================================================================
    move_119 = (
        "Twenty-three minutes later at ten-oh-five Monday morning inside bright, stunned "
        "Hearing Room One as bailiffs pull the wool drapes back open onto falling December "
        "snow and Investigator Martin Galloway lays Richmond's unsealed ninety-eight-point-four "
        "percent handwriting warrant, Goochland's Virginia State Police M-nineteen arson seal, "
        "and Dean Carver's sworn proffer straight onto Judge Halstead's clerk rail, I remain "
        "calmly seated beside Henrik and Vivienne with open hands and zero compulsion. Watching "
        "Hannah Greer react with icy legal survival instinct the instant federal wire-fraud "
        "and arson indictments hit the record while Deputy U.S. Marshals step cleanly behind "
        "Grant Whitaker's chair, I meet Whitaker's level stare across the oak rail without "
        "a hint of triumph or parlor swagger."
    )
    beat_119 = {
        "turn_metadata": {
            "beat_id": 119,
            "scene_title": "Nine-Oh-Five Unsealing",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-07T10:05:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 10:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "23 minutes",
            "calendar_check": "Advances monotonically +23m from 2026-12-07T09:42:00Z to 2026-12-07T10:05:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Delivers the decisive criminal and legal collapse of Dominion Clearinghouse and retires the first two Season 2 triggers cleanly (`trg_dominion_federal_preemption_stay` and `trg_red_vervain_cultivar_trace` -> `expired`)! Galloway unseals Richmond's 98.4% stroke match + Goochland's M-19 State Police arson seal + Carver's proffer; Judge Halstead dismisses federal preemption with prejudice; Hannah Greer withdraws crisply on the record to protect her own bar license; and Grant Whitaker accepts handcuffs with aristocratic chill while delivering a sharp parting warning about Charleston and Nassau.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Investigator Galloway wants Grant Whitaker arrested cleanly under federal and Virginia law for Hendricks's $15,000 bribery wire and Alderbrook's arson; Hannah Greer wants to sever herself cleanly from Whitaker's criminal exposure before the U.S. Attorney names her in Carver's 2019 proffer.",
                    "what_if_they_fail": "If Galloway's state and federal chain shows a single tainted link or compulsion flaw, Dominion appeals on procedural taint.",
                    "why_now": "10:05 AM Monday: Richmond's supervisory seal has lifted, Horace's 1864 waiver just stripped Dominion's civil shield, and federal warrants execute live.",
                },
                "value_charge_flip": "dominion_siege: supreme_corporate_leverage -> federal_rico_indictment_and_arrest",
                "active_opposition_and_clock": "Grant Whitaker's chilling parting warning about `B.M.H.` and Charleston; Hannah Greer's ruthless legal self-preservation; 13h 55m to midnight sunset.",
                "someone_behaves_badly": "Without blinking once or offering Grant Whitaker a syllable of loyalty, Hannah Greer formally moves to withdraw as counsel of record under Rule 1.16 the instant Dean Carver's sealed 2019 paper is announced, leaving Whitaker standing alone beside Deputy Marshals while she invokes her own Fifth Amendment counsel.",
            },
            "core_problem": "Dominion Clearinghouse's multi-state siege finally collapses under honest forensics, state-police shoe leather, and zero compelled minds—yet Grant Whitaker exits warning that forcing Dominion's clearing books into federal receivership wakes up the far older offshore lenders behind `B.M.H.`.",
            "pressure_and_dilemma": "Indicting Whitaker saves Bramwell and Alderbrook today, yet exposing the 1864 Nassau cipher on a public federal docket guarantees Bayshore Maritime Holdings learns the Fourth Seal plate is back in sunlight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Grant Whitaker sets his brushed silver vervain thermos neatly onto counsel table before extending his wrists for steel federal cuffs.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion used anywhere in arresting Grant Whitaker or flipping Dean Carver; every federal indictment stands 100% admissible.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four's zero-compulsion shield holds spotless through the arrest of Dominion's chairman.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "EXPIRED & RESOLVED: Goochland's Virginia State Police M-19 arson seal, Richmond's unsealed 98.4% stroke match on G.W., and Dean Carver's proffer close the entire James River red-vervain supply and Alderbrook arson criminal chain cleanly into federal and state prosecution!",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "With Whitaker indicted and Hendricks's bribery wire proven, Eleanor Marsh's Baltimore board removal stands wholly discredited.",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "The Fourth Seal box stays unsealed on the evidence cradle awaiting Judge Halstead's 11:30 AM final custody order.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "13h 55m left until midnight Dec 7; Reid and Hargrave stand ready to sign once Marsh's reinstatement and final bench verdict enter.",
                },
                {
                    "trigger_id": "trg_dominion_federal_preemption_stay",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_grant_whitaker", "npc_investigator_galloway"],
                    "interaction_or_collision": "EXPIRED & COLLAPSED: Judge Halstead dismisses Dominion Clearinghouse's 1871 Federal Preemption Stay WITH PREJUDICE under Horace Whitaker's 1864 waiver and executes federal RICO / wire-fraud / arson arrest warrants on Grant Whitaker!",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "Trigger's federal-indictment suspension and 4-2 Quorum dismissal lock together cleanly awaiting 11:30 AM ratification.",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "Dominion's 2019 collateral-forfeiture leverage collapses with Whitaker's indictment, queueing Magistrate Fletcher's 11:30 AM bond release and $450K endowment entry.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond's U.S. Attorney lifted the supervisory seal at 9:00 AM sharp, authorizing live federal wire-fraud, conspiracy, and Virginia felony arson arrests against Grant Whitaker",
                        "Every link from Beat 52's red-vervain resin through Caldwell's courier, Hendricks's $15,000 bribe, Carver's M-19 kerosene, and Whitaker's initials stands 100% spotless and uncoerced",
                    ],
                    "falsely_believes": [
                        "None; this is the cleanest multi-state case he has ever closed"
                    ],
                    "hides": [
                        "Quiet, bone-deep vindication proving an exiled rural investigator with a leaking radiator can still take down a Richmond clearinghouse chairman by the book"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen or the centuries-old reach of `B.M.H.`"
                    ],
                },
                "npc_hannah_greer": {
                    "knows": [
                        "Dean Carver's federal proffer names her 2019 notarized collateral-waiver switch on Edmund Hargrave's loan",
                        "Withdrawing immediately under Rule 1.16 and retaining criminal appellate defense counsel is her sole chance to keep her freedom and negotiate immunity",
                    ],
                    "falsely_believes": [
                        "Cooperating fast against Dominion's board can still salvage a reduced bar sanction"
                    ],
                    "hides": [
                        "Ice-cold ruthless clarity shedding Grant Whitaker in under fifteen seconds flat"
                    ],
                    "must_not_know": [
                        "Supernatural reality behind Damian and Henrik"
                    ],
                },
                "npc_grant_whitaker": {
                    "knows": [
                        "He is under federal arrest on airtight uncoerced evidence and Hannah Greer just severed herself from his defense cleanly on the record",
                        "Publicly docketing `B.M.H., Nassau Ledger IV` will pull Bayshore Maritime Holdings straight across the Atlantic toward Baltimore and Charleston",
                    ],
                    "falsely_believes": [
                        "Bramwell Crossing has no idea what kind of older maritime predators own the 1864 Nassau Sixth Seal"
                    ],
                    "hides": [
                        "Cold, bitter fascination noting Damian Halvorsen beat him across sixty-four days without forcing a single human mind"
                    ],
                    "must_not_know": [
                        "How quickly Julian Brooks and Isabel Morales are already tracing `B.M.H.`"
                    ],
                },
            },
            "cause_and_effect": "Beat 118 (Horace Whitaker's glowing 1864 fifth seal waiver broke Dominion's preemption claim and exposed `B.M.H., Nassau Ledger IV`) -> Because Investigator Galloway unseals Richmond's 98.4% stroke match, Goochland's State Police M-19 arson seal, and Dean Carver's proffer live before Judge Halstead -> Dominion's Federal Preemption Stay is dismissed with prejudice (`trg_dominion_federal_preemption_stay` expired), the James River arson/supply trace closes into prosecution (`trg_red_vervain_cultivar_trace` expired), Greer withdraws coldly, and Grant Whitaker exits in handcuffs warning Bramwell about Charleston and Nassau.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_greer",
                    "obvious_cliche_reaction": "Cry or scream defensively that Grant Whitaker tricked her.",
                    "original_chosen_reaction": "Close her embossed leather binder with one crisp click, stand straight, formally withdraw as Dominion counsel under Virginia Rule 1.16 citing mandatory adverse-interest conflict, and state calmly that she invokes counsel before speaking a word on Carver's 2019 filing.",
                    "new_light_reframe": "Pure *Succession* corporate-lawyer realism: zero sentiment, instant self-preservation.",
                    "voice_fingerprint_check": "Clinical, razor-smooth appellate lawyer cadence.",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "obvious_cliche_reaction": "Struggle against Deputy Marshals or rant like a cartoon villain.",
                    "original_chosen_reaction": "Set his brushed silver vervain thermos neatly upright on counsel table, adjust his cufflinks once before offering his wrists cleanly to Deputy Marshals, and pause beside the oak rail to compliment Damian's zero-compulsion restraint while warning quietly that opening `Nassau Ledger Four` just rang a bell neither Baltimore nor Charleston can silence.",
                    "new_light_reframe": "Gives Season 2's main antagonist a chilling, dignified HBO exit that launches Season 3's stakes effortlessly.",
                    "voice_fingerprint_check": "Cultured, lethal old-Richmond calm.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, unhurried steadiness watching steel handcuffs close cleanly around Grant Whitaker without a drop of spilled blood or a single compelled mind.",
                    "whole_life_pressure": "Listening closely to Whitaker's exact parting syllables about Charleston and Nassau while waiting for Judge Halstead's 11:30 AM final bench order.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight glinting off steel federal handcuffs, Whitaker's abandoned silver thermos gleaming on the oak table, and Martin Galloway standing broad-shouldered beside Acting Sheriff Harlan.",
                        "hearing": "The clean metallic double-click of Marshal cuffs and Hannah Greer's clipped withdrawal under Rule 1.16.",
                        "touch_and_kinesthetics": "Warm oak rail steady under his open fingers.",
                        "smell": "Cold draft from the opened corridor doors, newsprint, and faint vervain.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Remembering Catherine Caldwell cuffed on these exact courthouse steps at the end of Season 1, and how far beyond one mountain county the ledger has grown."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unshaken gravity",
                        "hidden_underlying_emotion": "Deep earned satisfaction seeing Galloway's honest shoe leather prevail, tempered by sharp vigilance over Whitaker's Nassau warning",
                    },
                    "needs": ["Hold spotless restraint through Judge Halstead's 11:30 AM final bench ruling and release of the $1.8M bond"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Two months of exile bruises settling cleanly into quiet institutional pride.",
                    "whole_life_pressure": "Three hours of federal booking paperwork waiting downstairs before he even gets a hot lunch.",
                    "sensory_perceptions": {
                        "sight": "Three crimson-sealed packets resting cleanly beneath Judge Halstead's reading spectacles.",
                        "hearing": "Senior Judge Halstead entering dismissal with prejudice straight into the federal record.",
                        "touch_and_kinesthetics": "Chilled palms dry and steady along his worn overcoat pockets.",
                        "smell": "Old courtroom oak and damp winter wool.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Standing in his clanking-radiator field office Thursday afternoon swearing Richmond's weekend stall would not save Grant Whitaker."],
                    "emotions": {
                        "surface_emotion": "Weathered, rock-steady grit",
                        "hidden_underlying_emotion": "Quiet fierce joy closing the whole James River arson and wire-fraud chain clean by the book",
                    },
                    "needs": ["Confirm Marshal transport custody cleanly and keep Carver's 2019 waiver paper ready for Magistrate Fletcher's 11:30 AM bond order"],
                    "intentions": "Deliver the unsealed warrants plainly and step aside cleanly as federal marshals execute arrest.",
                    "internal_monologue": "Ninety-eight point four percent stroke match, Goochland State Police M-nineteen seal, and Dean Carver's sworn proffer, zero shortcuts from start to finish. Enjoy federal booking, Chairman.",
                },
                {
                    "character_id": "npc_grant_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Old patrician armor keeping his spine straight and voice silk-smooth even as steel closes around his wrists.",
                    "whole_life_pressure": "Bail hearing in Richmond by dusk; his clearinghouse board will strip his chairmanship before lunch.",
                    "sensory_perceptions": {
                        "sight": "Damian Halvorsen utterly calm beside unshielded Clara and dry-eyed Vivienne Hargrave.",
                        "hearing": "Hannah Greer detaching herself cleanly from his defense like a surgeon cutting dead tissue.",
                        "touch_and_kinesthetics": "Cold steel federal cuffs clicking snug against his starched white cuffs.",
                        "smell": "Polished oak and winter snow.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Looking down at his grandfather Horace's portrait in Richmond thinking Dominion Clearinghouse stood at the top of the chain."],
                    "emotions": {
                        "surface_emotion": "Cultured, unruffled ice",
                        "hidden_underlying_emotion": "Wry dark irony realizing neither Damian nor Eleanor Marsh understands yet what just woke up in Nassau",
                    },
                    "needs": ["Exit with full dignity and plant one unforgettable truth before stepping through the oak doors"],
                    "intentions": "Acknowledge Damian's spotless restraint once and warn Marsh cleanly about `Nassau Ledger Four`.",
                    "internal_monologue": "Sixty-four days without forcing a single human mind, Mr. Halvorsen. Impressive. Wait until spring when Bayshore Maritime Holdings sends its own emissary north to collect on Nassau Ledger Four; you will almost miss a civilized Virginia banker.",
                },
                {
                    "character_id": "npc_hannah_greer",
                    "entity_type": "human",
                    "unconscious_effects": "Pure survival discipline operating at light speed the instant Dean Carver's 2019 notarized paper enters federal court.",
                    "whole_life_pressure": "Calling her Richmond criminal defense partner the exact second she reaches the marble corridor.",
                    "sensory_perceptions": {
                        "sight": "Deputy U.S. Marshals stepping smoothly behind Grant Whitaker's chair.",
                        "hearing": "Galloway reading Carver's 2019 collateral-rider switch aloud into the stenographer's machine.",
                        "touch_and_kinesthetics": "Cool brass clasp snapping cleanly across her leather briefcase.",
                        "smell": "Floor wax and leather.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Knowing Thursday night in Suite Four that Whitaker's obsession with breaking Halvorsen Manor would eventually drag them both under."],
                    "emotions": {
                        "surface_emotion": "Glacial professional detachment",
                        "hidden_underlying_emotion": "Tight controlled calculation mapping out her cooperation deal before dusk",
                    },
                    "needs": ["Exit counsel table cleanly under Rule 1.16 without uttering one self-incriminating syllable"],
                    "intentions": "Withdraw formally on the record and request counsel immediately.",
                    "internal_monologue": "Carver kept the twenty-nineteen rider copy. Game over for Dominion. Withdraw cleanly under Rule one-point-sixteen, say nothing without counsel, and let Richmond's board answer for their own chairman.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Drapes part onto bright snow. INVESTIGATOR GALLOWAY sets three crimson-stamped folders cleanly onto Judge Halstead's clerk rail flanked by ACTING SHERIFF HARLAN and two federal Deputy Marshals as VIVIENNE HARGRAVE, CLARA, HENRIK, and Damian watch from the hushed gallery.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Richmond's supervisory seal lifted at nine AM sharp, Your Honors. Unsealed federal warrant package: Richmond Forensic Lab's ninety-eight-point-four-percent stroke match tying Grant Whitaker's initials directly to Paul Hendricks's fifteen-thousand-dollar bribery wire; Goochland's Virginia State Police M-nineteen fire-marshal seal linking Tidewater Reserve's kerosene directly to Alderbrook Hall's arson; and Dean Carver's sworn federal proffer detailing Counselor Greer's switched twenty-nineteen collateral forfeiture rider. Zero shortcuts, zero tainted custody, every signature verified clean. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_red_vervain_cultivar_trace",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "resolved_state_police_m19_and_federal_arson_wire_indictments_executed",
                    },
                    "Galloway's unsealed 98.4% stroke match, Goochland State Police M-19 arson seal, and Carver's proffer close the entire James River red-vervain supply and arson criminal chain into active federal and state prosecution",
                    trigger_id="trg_red_vervain_cultivar_trace",
                )
                + "\n\n"
                "HANNAH GREER snaps her leather briefcase shut with one crisp click and rises straight without glancing once at Grant Whitaker.\n\n"
                "HANNAH GREER\n"
                "Your Honors, under Virginia Rule of Professional Conduct one-point-sixteen, I move immediately to withdraw as counsel of record for Dominion Clearinghouse and Mr. Whitaker citing mandatory adverse conflict. I represent neither Mr. Whitaker nor his board going forward. Regarding Mr. Carver's twenty-nineteen proffer, I invoke my right to counsel and decline further statement on the record.\n\n"
                "SENIOR JUDGE HALSTEAD strikes his gavel sharply, ice-clear and absolute. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_dominion_federal_preemption_stay",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "dismissed_with_prejudice_under_1864_waiver_and_rico_arrest",
                    },
                    "Judge Halstead dismisses Dominion Clearinghouse's 1871 Federal Preemption Stay with prejudice under Horace Whitaker's 1864 estoppel waiver and executes federal arrest warrants on Grant Whitaker",
                    trigger_id="trg_dominion_federal_preemption_stay",
                )
                + "\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Withdrawal noted, Counselor; remain inside this courthouse until the Assistant U.S. Attorney finishes speaking with your counsel. Under Horace Whitaker's authenticated eighteen sixty-four estoppel waiver and the unsealed federal criminal indictment, Dominion Clearinghouse's eighteen seventy-one federal preemption petition is dismissed with prejudice. Deputy Marshals, execute your warrant on Grant Whitaker cleanly.\n\n"
                "GRANT WHITAKER sets his brushed silver vervain thermos neatly upright on the oak table, adjusts his cufflinks once, and offers his wrists calmly to the steel cuffs. Pausing one second beside the gallery rail, he meets Damian's and Eleanor Marsh's eyes with chilly patrician irony.\n\n"
                "GRANT WHITAKER\n"
                "Every judge, every witness, every county clerk clean, Mr. Halvorsen; not one forced mind from autumn to winter. Well played. Just do me one quiet courtesy, Miss Marsh: when Dominion's federal receivership opens Nassau Ledger Four to transatlantic daylight, remember my grandfather was only ever the Virginia broker. Wait until spring when you meet who actually holds the eighteen sixty-four Sixth Seal offshore; you may almost miss a civilized Richmond banker."
            )
        },
        "player_handoff": {
            "active_dilemma": "Dominion's federal preemption stay is dead with prejudice (`trg_dominion_federal_preemption_stay` expired), the James River supply-and-arson chain is indicted (`trg_red_vervain_cultivar_trace` expired), Greer withdrew coldly, and Grant Whitaker exits in handcuffs warning about the offshore holder of `Nassau Ledger Four`. Judge Halstead recesses ninety minutes to confer with Magistrate Fletcher and the Four-Charter custodians on final orders.",
            "prompt": "Fast-forward one hour and twenty-five minutes to 11:30 AM inside Hearing Room One as the three-judge appellate panel and Magistrate Fletcher deliver the comprehensive Season 2 legal verdict—reinstating Eleanor Marsh, releasing the Fourth Seal box and Halvorsen Manor's $1.8M bond, recording the irreversible $450,000 public conservation endowment, retiring Alderbrook's winter bloom pact, and placing Charleston under 90-day receivership review.",
        },
    }

    # =========================================================================
    # BEAT 120: Verdict on the Bench (Monday, Dec 7, 2026 | 11:30 AM)
    # =========================================================================
    move_120 = (
        "One hour and twenty-five minutes later at eleven-thirty Monday morning inside sunlit "
        "Hearing Room One as Senior Judge Arthur Halstead, Judge Miriam Osei, Judge Dennis "
        "Callahan, and Magistrate Fletcher return cleanly to the oak bench after conferring "
        "with Annapolis, Savannah, Cape May, and Wilmington, I stand quietly beside Henrik, "
        "Vivienne, and unshielded Clara behind counsel table with zero compulsion anywhere "
        "in the hall. Listening steadily as Judge Halstead and Magistrate Fletcher read the "
        "joint federal and Virginia chancery ruling settling Eleanor Marsh's Baltimore board "
        "standing, the Fourth Seal box, Alderbrook Hall's title, our one-point-eight-million-dollar "
        "escrow bond, and our permanent four-hundred-fifty-thousand-dollar public endowment, "
        "I watch Victor Delacroix's empty oak chair in the far corner noting he never returned "
        "from recess."
    )
    beat_120 = {
        "turn_metadata": {
            "beat_id": 120,
            "scene_title": "Verdict on the Bench",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-12-07T11:30:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from 2026-12-07T10:05:00Z to 2026-12-07T11:30:00Z; grounded inside Bramwell Courthouse Hearing Room One.",
            "why_cut_here": "Delivers Season 2's comprehensive, zero-cheat legal and institutional verdict—cleanly retiring FIVE more completed Season 2 triggers (`trg_chesapeake_charter_audit`, `trg_fourth_seal_estoppel_injunction`, `trg_seaboard_quorum_censure_accord`, `trg_alderbrook_equitable_redemption_bond`, and previously suppressed `trg_alderbrook_winter_bloom_leverage` -> `expired`) while locking permanent real costs (312 timber acres intact, $450K irrevocable public conservation endowment, Alderbrook's burnt east glasshouse and Edmund's honest restructured principal remaining Vivienne's real burden, and Charleston's 90-day Palmetto receivership review as Victor Delacroix's empty chair foreshadows Season 3!).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh, Clara, and Vivienne want airtight, permanent court orders closing the 30-day audit, lifting the Fourth Seal estoppel freeze, voiding Dominion's 2019 forfeiture rider, and placing Charleston's conflict under formal review; Judge Halstead and Magistrate Fletcher want permanent lawful settlements backed by irreversible public deeds rather than temporary stays.",
                    "what_if_they_fail": "Any vague bench ruling leaves loopholes for Dominion's surviving syndicate lenders or Charleston's lawyers to reopen litigation before midnight.",
                    "why_now": "11:30 AM Monday: 12 hours and 30 minutes before midnight December 7, clearing the final legal path for Clara and Vivienne's uncoerced afternoon signing.",
                },
                "value_charge_flip": "legal_survival: precarious_siege -> permanent_costed_sovereignty",
                "active_opposition_and_clock": "12h 30m remaining until midnight Dec 7 for the uncoerced Reid-Hargrave Accord; Victor Delacroix's ominous empty seat signaling Charleston's coming schism.",
                "someone_behaves_badly": "Margaret Fenwick refuses polite champagne congratulations in the bench conference and bluntly demands Judge Osei place Charleston under an immediate 90-day Palmetto Exchange Bank receivership review—pointing straight at Victor Delacroix's empty oak chair as proof he is already running south to lock his harbor books.",
            },
            "core_problem": "Every Season 2 legal siege collapses cleanly in open daylight, yet permanent peace costs real money ($450,000 irrevocable public endowment atop 312 ceded timber acres), real masonry work (Alderbrook's charred east wing), and opens a quiet fracture down the Southern Seaboard.",
            "pressure_and_dilemma": "Even with Marsh reinstated and Dominion defeated, Evelyn Reid's 1865 sunset compact still requires Clara and Vivienne's voluntary, uncoerced signature before midnight December 7.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule remains active; Clara stands unshielded by free choice as Marsh and Vivienne stand vervain-steeped beside her.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule remains active; zero compulsion upheld across every federal and county docket.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule reinforced permanently by federal dismissal of Dominion preemption and the irrevocable $450,000 public conservation endowment.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "EXPIRED & CLOSED: Baltimore's board suspension of Eleanor Marsh is vacated with prejudice under the Four-Charter Amicus Order; Bramwell Crossing's 30-day Continental Audit is certified spotless and closed!",
                },
                {
                    "trigger_id": "trg_fourth_seal_estoppel_injunction",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh"],
                    "interaction_or_collision": "EXPIRED & CLOSED: Interstate estoppel freeze lifted completely; the mahogany Fourth Seal box and its newly verified 1864 Fifth Seal brass plate are remanded to joint Vault One and Chesapeake Registry conservation!",
                },
                {
                    "trigger_id": "trg_alderbrook_winter_bloom_leverage",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_vivienne_hargrave", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "EXPIRED & CLOSED: Previously suppressed under Beat 95's preemption stay, now formally retired by mutual uncoerced Reid-Hargrave-Halvorsen consent as preemption vacates and Alderbrook's winter cultivar enters lawful botanical registry!",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "Final remaining Season 2 clock: 12 hours and 30 minutes until midnight Dec 7; Marsh sets the formal uncoerced signing inside Founders' Archive Reading Room at 3:20 PM.",
                },
                {
                    "trigger_id": "trg_seaboard_quorum_censure_accord",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick"],
                    "interaction_or_collision": "EXPIRED & CLOSED: Article Nine Severance permanently dismissed 2-to-4; Bramwell's Seaboard standing ratified permanently while Charleston is placed under formal 90-day Palmetto Exchange Bank receivership review!",
                },
                {
                    "trigger_id": "trg_alderbrook_equitable_redemption_bond",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_henrik", "npc_vivienne_hargrave", "npc_clara", "npc_grant_whitaker", "npc_hannah_greer"],
                    "interaction_or_collision": "EXPIRED & SETTLED: Magistrate Fletcher voids Dominion's fraudulent 2019 collateral-forfeiture rider, releases Halvorsen Manor's $1.8M liquid escrow bond cleanly out of forfeiture, enters Damian's irreversible $450,000 permanent public Bramwell-Tidewater Conservation Endowment on the docket, and confirms Vivienne's lawful restructuring of Edmund's remaining genuine principal!",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Her twenty-two-year Chief Registrar commission over the Chesapeake Preservation Registry is fully reinstated with prejudice",
                        "Victor Delacroix never returned from the ninety-minute recess—confirming Margaret Fenwick's warning that Charleston is already preparing legal resistance against the 90-day Palmetto review",
                    ],
                    "falsely_believes": [
                        "Delacroix is probably merely consulting his Charleston lawyers by phone at the Blue Ridge Inn rather than fleeing north-to-south before dawn"
                    ],
                    "hides": [
                        "Deep rare warmth standing reinstated beside Clara Reid and Vivienne Hargrave, tempered by razor focus on the `B.M.H.` Nassau stamp"
                    ],
                    "must_not_know": [
                        "That Delacroix already packed his luggage at the Inn during recess"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Dominion's fraudulent 2019 collateral forfeiture rider is permanently voided, Alderbrook Hall stays 100% under her own title with zero private Halvorsen lien, and Halvorsen Manor's $450,000 permanent public conservation endowment is recorded on the docket",
                        "She keeps her real long-term responsibility to rebuild her burnt east glasshouse and retire her father's lawful remaining principal over five years cleanly",
                    ],
                    "falsely_believes": [
                        "None; every clause matches the exact terms she set at 2:10 AM"
                    ],
                    "hides": [
                        "Quiet steady relief knowing Thomas Hargrave's estate survived intact on honest ground"
                    ],
                    "must_not_know": [
                        "That Bayshore Maritime Holdings will soon target the Fourth Seal box's brass plate"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Bramwell Crossing's permanent Seaboard standing is ratified and Charleston's 90-day Palmetto Exchange Bank receivership review is formally docketed",
                        "Victor Delacroix's empty oak chair tells her everything she needs to know about spring on the southern coast",
                    ],
                    "falsely_believes": [
                        "None; forty years in Maryland politics taught her to read an empty chair faster than a press release"
                    ],
                    "hides": [
                        "Grudging genuine respect for Clara Reid, Eleanor Marsh, and Damian Halvorsen"
                    ],
                    "must_not_know": [
                        "What offshore cipher Julian Brooks is already tracing back to Nassau"
                    ],
                },
            },
            "cause_and_effect": "Beat 119 (Dominion's federal preemption collapsed with prejudice and Grant Whitaker was arrested under unsealed federal and state warrants) -> Because Judge Halstead, Judge Osei, and Magistrate Fletcher enter comprehensive final orders reinstating Marsh, lifting the Fourth Seal freeze, releasing the $1.8M bond while recording Halvorsen's irreversible $450,000 public endowment, retiring the glasshouse pact, and placing Charleston under 90-day receivership review -> Five Season 2 triggers retire cleanly, leaving solely Evelyn Reid's 1865 Sunset Compact to be executed uncoerced this afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_magistrate_fletcher",
                    "obvious_cliche_reaction": "Deliver a sentimental speech praising the heroes for saving the town.",
                    "original_chosen_reaction": "Read the chancery numbers dryly like a lifelong Virginia jurist—releasing the $1.8M bond cleanly out of forfeiture, locking the irreversible $450,000 public conservation endowment into county record, and reminding Dr. Hargrave sharply that court-supervised principal restructuring still expects punctual quarterly payments.",
                    "new_light_reframe": "Locks in permanent real-world consequences with zero fairytale magic-wand resets.",
                    "voice_fingerprint_check": "Dry, blunt, deeply fair rural Virginia magistrate cadence.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Hug Clara warmly and apologize for ever doubting Bramwell.",
                    "original_chosen_reaction": "Give Clara one sharp, approving nod without softening an inch, then point bluntly at Victor Delacroix's empty oak seat and tell Eleanor Marsh she just bought herself ninety days before Charleston tries to split the southern seaboard.",
                    "new_light_reframe": "Maintains authentic adult character edges while seamlessly opening Season 3's political horizon.",
                    "voice_fingerprint_check": "Crisp, formidable former Maryland state senator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded, quiet relief settling cleanly as $1.8M escapes forfeiture and $450,000 locks permanently into honest public conservation.",
                    "whole_life_pressure": "Watching Delacroix's empty oak chair across the sunlit aisle while keeping his mind clear for 3:20 PM's uncoerced Reid-Hargrave Accord signing.",
                    "sensory_perceptions": {
                        "sight": "Bright snow glare pouring through arched windows across Magistrate Fletcher's stamped green chancery release, Eleanor Marsh's steady posture, and Victor Delacroix's conspicuously vacant oak seat.",
                        "hearing": "Clerk Walter Hollis's heavy brass county seal punching clean onto the permanent endowment deed.",
                        "touch_and_kinesthetics": "Warm wool sleeve brushing Clara's steady unshielded elbow beside counsel table.",
                        "smell": "Polished oak, ink, and winter sunlight.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Signing over the 312 Mill Creek timber acres in Season 1 Beat 58 and discovering that giving ground honestly made Halvorsen Manor stronger than hoarding it ever did."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, settled steadiness",
                        "hidden_underlying_emotion": "Deep quiet pride seeing sixty-four beats of zero-compulsion restraint pay off in permanent lawful stone",
                    },
                    "needs": ["Walk over to Founders' Archive Reading Room at 3:20 PM so Clara and Vivienne sign Evelyn's 1865 Accord freely before sunset"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-two years of Baltic-calm institutional backbone exhaling once as her full Chief Registrar authority restores on the federal record.",
                    "whole_life_pressure": "Needs to sign the joint custody transfer for the Fourth Seal box and schedule 3:20 PM's Reid-Hargrave signing before snow shuts Route 29.",
                    "sensory_perceptions": {
                        "sight": "Judge Halstead handing down the signed reinstatement order while Julian Brooks carefully latches the mahogany Fourth Seal box for dual custody.",
                        "hearing": "Margaret Fenwick's low sharp comment pointing straight toward Delacroix's vacant seat.",
                        "touch_and_kinesthetics": "Crisp embossed federal order warm beneath her gloved palm.",
                        "smell": "Old courtroom oak and cedar.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Standing in her Baltimore office six days ago believing her career had ended over an unsigned suspension fax."],
                    "emotions": {
                        "surface_emotion": "Immaculate reinstated command",
                        "hidden_underlying_emotion": "Rare deep gratitude toward Bramwell Crossing paired with ice-clear vigilance over Charleston and Nassau",
                    },
                    "needs": ["Preside formally at 3:20 PM inside Founders' Archive to close Evelyn Reid's 1865 Sunset Compact eight hours ahead of midnight"],
                    "intentions": "Accept reinstatement cleanly, acknowledge Fenwick's Charleston warning, and summon Reid, Hargrave, and Halvorsen to the Archive at 3:20 PM.",
                    "internal_monologue": "Reinstated with prejudice, four sister states standing solid, and the mahogany box back under lawful dual conservation. Victor's empty chair tells me Charleston is not finished—and neither is Nassau—but first we close Evelyn Reid's eighteen sixty-five sunset clock cleanly this afternoon.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, unsentimental relief hearing Magistrate Fletcher confirm Alderbrook Hall stays wholly hers with zero private Halvorsen lien.",
                    "whole_life_pressure": "Five years of disciplined botanical commerce ahead to retire Edmund's restructured lawful principal and rebuild her burnt east glasshouse.",
                    "sensory_perceptions": {
                        "sight": "Clerk Hollis stamping the voided 2019 collateral-forfeiture order right beside the permanent $450,000 public conservation endowment.",
                        "hearing": "Magistrate Fletcher formally retiring the suspended Alderbrook winter bloom pact by mutual consent.",
                        "touch_and_kinesthetics": "Cool folded chancery order tucked cleanly into her dark leather portfolio.",
                        "smell": "Fresh ink and winter sunlight.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in her scorched glasshouse on Thanksgiving night thinking Alderbrook Hall was lost forever."],
                    "emotions": {
                        "surface_emotion": "Composed Tidewater dignity",
                        "hidden_underlying_emotion": "Deep quiet peace ready to put her ink cleanly beside Clara's at 3:20 PM",
                    },
                    "needs": ["Confirm retirement of the old deterrence pact cleanly and prepare for this afternoon's formal Accord signing"],
                    "intentions": "Accept Fletcher's ruling without melodrama and confirm her 3:20 PM attendance before Eleanor Marsh.",
                    "internal_monologue": "Alderbrook stays mine, my father's lawful principal restructures cleanly without a single predatory lien, and the old deterrence pact retires cleanly into open conservation. Three-twenty at Founders' Archive, then home to Goochland to sweep burnt glass.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong legislative instincts already reading three moves past today's applause.",
                    "whole_life_pressure": "Driving back to Annapolis tomorrow morning to brief her own Maryland trustees on Charleston's 90-day Palmetto review.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix's conspicuously empty oak chair beside St. Michaels's nervous custodian Owen Gallagher.",
                        "hearing": "Judge Halstead entering the 90-day Charleston receivership directive onto the interstate register.",
                        "touch_and_kinesthetics": "Leather gloves tapping lightly against her rolled amicus brief.",
                        "smell": "Polished oak and winter wool.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Watching bitter Senate committee losers walk out before a final roll call to plot a counter-coalition."],
                    "emotions": {
                        "surface_emotion": "Razor-pragmatic poise",
                        "hidden_underlying_emotion": "Genuine admiration for how Bramwell held the line, paired with sharp alertness about Charleston",
                    },
                    "needs": ["Flag Delacroix's disappearance straight to Marsh before anyone gets complacent"],
                    "intentions": "Confirm Four-Charter ratification cleanly and point straight at Charleston's empty chair.",
                    "internal_monologue": "Well fought, Bramwell Crossing. Now look at Victor Delacroix's empty oak chair, Eleanor: a proud man who just admitted a fourteen-million-dollar offshore note under oath does not skip the verdict to take a nap.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Bright snowlight fills the oak gallery. SENIOR JUDGE HALSTEAD, JUDGE OSEI, JUDGE CALLAHAN, and MAGISTRATE FLETCHER sit together on the elevated bench opposite ELEANOR MARSH, CLARA, VIVIENNE HARGRAVE, HENRIK, and Damian. Across the aisle, Victor Delacroix's oak seat stands noticeably empty.\n\n"
                "SENIOR JUDGE HALSTEAD\n"
                "Final joint federal appellate orders. First: Baltimore's administrative suspension of Chief Registrar Eleanor Marsh is vacated with prejudice under the Four-Charter Seaboard Amicus Order; Bramwell Crossing's thirty-day Continental Charter Audit is certified spotless and closed. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_chesapeake_charter_audit",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "marsh_reinstated_with_prejudice_30_day_audit_certified_clean_closed",
                    },
                    "Judge Halstead vacates Eleanor Marsh's Baltimore suspension with prejudice and certifies Bramwell Crossing's 30-day Continental Charter Audit spotless and closed",
                    trigger_id="trg_chesapeake_charter_audit",
                )
                + " Second: the interstate Fourth-Seal estoppel freeze is lifted completely, remanding the mahogany box and its authenticated eighteen sixty-four Fifth Seal plate to joint conservation under Archivist Reid and Chief Registrar Marsh. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_fourth_seal_estoppel_injunction",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "estoppel_freeze_lifted_fourth_seal_and_fifth_mark_remanded_dual_custody",
                    },
                    "Judge Halstead lifts the Fourth-Seal interstate estoppel freeze permanently and remands the mahogany box to dual Vault One and Chesapeake Registry custody",
                    trigger_id="trg_fourth_seal_estoppel_injunction",
                )
                + " Third: Article Nine's severance motion is permanently dismissed two to four, ratifying Bramwell's permanent Seaboard standing while placing Charleston's harbor charter under mandatory ninety-day Palmetto Exchange Bank receivership review. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_seaboard_quorum_censure_accord",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "severance_permanently_dismissed_charleston_90_day_palmetto_review_entered",
                    },
                    "Federal panel permanently ratifies the 4-2 Quorum dismissal of severance and places Charleston under 90-day Palmetto Exchange Bank receivership review",
                    trigger_id="trg_seaboard_quorum_censure_accord",
                )
                + "\n\n"
                "MAGISTRATE FLETCHER stamps his green Virginia chancery order crisp onto the bench.\n\n"
                "MAGISTRATE FLETCHER\n"
                "On Virginia chancery: Dominion's fraudulent twenty-nineteen collateral forfeiture rider is voided permanently. Halvorsen Manor's one-point-eight-million-dollar liquid escrow bond releases out of forfeiture cleanly, recording simultaneously Halvorsen Manor's voluntary, irrevocable four-hundred-fifty-thousand-dollar Bramwell-Tidewater Botanical and Archival Conservation Endowment alongside the untouched three hundred twelve waterworks acres. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_equitable_redemption_bond",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "bond_released_2019_forfeiture_voided_450k_permanent_public_endowment_recorded",
                    },
                    "Magistrate Fletcher voids Dominion's 2019 collateral forfeiture rider, releases Halvorsen Manor's $1.8M liquid bond cleanly, and records the irreversible $450,000 permanent public conservation endowment",
                    trigger_id="trg_alderbrook_equitable_redemption_bond",
                )
                + " Dr. Hargrave retains clear title to Alderbrook Hall with zero private Halvorsen lien while restructuring her late father's genuine remaining commercial principal over five lawful years, and by mutual uncoerced stipulation the previously suspended Alderbrook winter bloom mutual-exposure pact is formally retired forever. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_alderbrook_winter_bloom_leverage",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "retired_by_mutual_uncoerced_accord_after_preemption_vacated",
                    },
                    "With federal preemption vacated, the previously suppressed Alderbrook winter bloom mutual-exposure pact is formally retired by mutual uncoerced consent",
                    trigger_id="trg_alderbrook_winter_bloom_leverage",
                )
                + "\n\n"
                "MARGARET FENWICK nods once with razor approval toward Clara, then jerks her chin sharply toward Victor Delacroix's empty oak chair.\n\n"
                "MARGARET FENWICK\n"
                "Well earned, Bramwell Crossing. Four coastal houses stand squarely behind your permanent charter today, Miss Reid. Now look at Charleston's empty chair across the aisle, Eleanor: a proud maritime lawyer who just confessed a fourteen-million-dollar offshore note under oath does not skip final orders to catch an early nap. Expect trouble from South Carolina before your ink even dries.\n\n"
                "VIVIENNE HARGRAVE folds her stamped Goochland chancery order neatly into her leather portfolio, dry-eyed and composed.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Alderbrook stays mine, my father's lawful principal restructures cleanly over five years without a single predatory lien, and no private debt remains between our houses. I will see all of you at three-twenty.\n\n"
                "ELEANOR MARSH tucks her reinstated Baltimore commission cleanly beneath her arm, eyes sharp and luminous. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_eleanor_marsh",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "role": "reinstated_chief_registrar_chesapeake_registry",
                        "emotional": "galvanized_finale_command -> reinstated_vigilant_authority",
                    },
                    "Eleanor Marsh is formally reinstated as Chief Registrar of the Chesapeake Preservation Registry with prejudice",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Charleston and Nassau wait until tomorrow morning, Margaret. Today at three-twenty sharp inside Founders' Archive Reading Room, Miss Reid and Dr. Hargrave close Evelyn Reid's eighteen sixty-five sunset clock cleanly eight hours ahead of midnight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Five more Season 2 triggers just retired cleanly on the federal and chancery record: Marsh is reinstated, the Fourth Seal box sits back in dual conservation, the $1.8M bond released while $450,000 locked irrevocably into permanent public conservation, Alderbrook Hall stands free on Vivienne's own feet, and Charleston entered 90-day receivership review. Only Evelyn Reid's 1865 Sunset Bloodline Compact (`trg_1865_sunset_bloodline_compact`) remains to be closed before midnight Dec 7.",
            "prompt": "Fast-forward three hours and fifty minutes to 3:20 PM inside snow-lit Founders' Archive Reading Room as Clara Reid (completely unshielded by free choice) and Dr. Vivienne Hargrave (vervain-steeped, dry-eyed, equal) sit before reinstated Chief Registrar Eleanor Marsh alongside Damian and Henrik to execute the permanent Reid-Hargrave Restitution & Stewardship Accord.",
        },
    }

    return [
        (move_117, beat_117),
        (move_118, beat_118),
        (move_119, beat_119),
        (move_120, beat_120),
    ]


def _build_chunk_10_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 121-124 (Ink Without Iron, Press Deadline and Exile Coffee, Snow on the West Portico, After the Ledger Closes)."""

    # =========================================================================
    # BEAT 121: Ink Without Iron (Monday, Dec 7, 2026 | 3:20 PM)
    # =========================================================================
    move_121 = (
        "Three hours and fifty minutes later at three-twenty Monday afternoon inside quiet, "
        "snow-lit Founders' Archive Reading Room with eight hours and forty minutes still "
        "remaining before midnight December seventh, I stand calmly beside Henrik opposite "
        "unshielded Clara and vervain-steeped Dr. Vivienne Hargrave at the long oak table "
        "while reinstated Chief Registrar Eleanor Marsh presides cleanly alongside Clerk "
        "Walter Hollis and Cape May's Thomas Okafor. Dipping the steel nib into fresh black "
        "ink with steady hands and zero compulsion, I sign Halvorsen Manor's permanent "
        "public admission of Nathaniel Hargrave's December eighteen sixty-four river death "
        "and our irrevocable four-hundred-fifty-thousand-dollar conservation endowment beside "
        "Henrik's neat script, then slide the parchment quietly across the oak to Vivienne "
        "and Clara to decide freely whether Evelyn Reid's sunset clock ends today."
    )
    beat_121 = {
        "turn_metadata": {
            "beat_id": 121,
            "scene_title": "Ink Without Iron",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-12-07T15:20:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 3:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h 50m from 2026-12-07T11:30:00Z to 2026-12-07T15:20:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Completes Season 2's emotional and thematic summit: eight hours and forty minutes before midnight December 7, Damian and Henrik sign honest public accountability for Nathaniel Hargrave's 1864 death without armor, and both living signatory heirs (unshielded Clara Reid and vervain-steeped Vivienne Hargrave) freely co-sign the permanent Reid-Hargrave Restitution & Stewardship Accord before Eleanor Marsh—formally retiring `trg_1865_sunset_bloodline_compact` (`expired`) and permanently ratifying Bramwell Crossing's 1864 Sanctuary Charter with zero coerced minds across all 64 Season 2 beats!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Henrik, and Eleanor Marsh want the 1865 Sunset Bloodline Compact satisfied on genuine uncoerced human terms before midnight; Vivienne Hargrave wants every single word on the parchment verified line by line so nothing gets romanticized or glossed over.",
                    "what_if_they_fail": "If Vivienne withholds ink out of lingering bitterness or finds a single softened phrase hiding 1864's ferry drowning, the charter expires permanently at midnight.",
                    "why_now": "3:20 PM Monday, Dec 7: 8 hours and 40 minutes before Evelyn Reid's midnight guillotine.",
                },
                "value_charge_flip": "1865_sunset_guillotine: mortal_countdown -> permanently_ratified_stewardship",
                "active_opposition_and_clock": "8h 40m to midnight Dec 7; 162 years of real bloodline grief tested on plain rag paper.",
                "someone_behaves_badly": "Vivienne stops mid-paragraph and taps her fountain nib sharply on Clause One, making Clerk Hollis amend one polite legal euphemism ('unfortunate winter river casualty') to plain brutal English ('unlawful compulsion leading to the drowning of Nathaniel Hargrave') before she will put her signature down.",
            },
            "core_problem": "Legal victory in court is easy to dress up in polite language; real atonement requires naming the 1864 crime in plain ink where every future generation can read it.",
            "pressure_and_dilemma": "Softening Nathaniel's death protects Halvorsen dignity yet kills Vivienne's trust; writing the brutal truth into permanent Chesapeake record strips away every last shred of immortal vanity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active: Clara signs wholly unshielded by choice beside vervain-steeped Vivienne, Eleanor Marsh, and Cape May's Thomas Okafor.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule active: zero coerced minds across all 64 beats of Season 2.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule permanently ratified under unbroken Reid-Hargrave-Halvorsen stewardship and permanent Clause Four zero-compulsion law.",
                },
                {
                    "trigger_id": "trg_1865_sunset_bloodline_compact",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_vivienne_hargrave", "npc_eleanor_marsh"],
                    "interaction_or_collision": "EXPIRED & FULFILLED: Both living signatory bloodlines (Clara Reid and Dr. Vivienne Hargrave) voluntarily sign the unvarnished Restitution & Stewardship Accord before reinstated Chief Registrar Eleanor Marsh 8h 40m before midnight Dec 7!",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Damian and Henrik did not flinch for half a second when she struck out 'river casualty' and wrote 'unlawful compulsion leading to the drowning of Nathaniel Hargrave' straight into Clause One",
                        "Her grandfather Thomas Hargrave's December 1865 compact with Evelyn Reid is now fulfilled honestly on equal terms",
                    ],
                    "falsely_believes": [
                        "None; she closes the 162-year Hargrave grief ledger cleanly with dry eyes"
                    ],
                    "hides": [
                        "Quiet steady peace feeling her grandfather's bitter legacy finally breathe clean winter air"
                    ],
                    "must_not_know": [
                        "That Isabel's Charleston banking source is faxing an urgent inquiry about Bayshore Maritime Holdings right now"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Signing beside Vivienne extinguishes Evelyn Reid's 1865 midnight sunset guillotine forever and locks permanent Reid-Hargrave stewardship onto Halvorsen Manor's 1864 Charter",
                        "Every single victory since October 29 was earned with her mind completely clear and unshielded",
                    ],
                    "falsely_believes": [
                        "None; she feels the weight of two months lift cleanly off the oak table"
                    ],
                    "hides": [
                        "Luminous quiet pride watching Damian sign the blunt unvarnished amendment without a flicker of vanity"
                    ],
                    "must_not_know": [
                        "That Victor Delacroix is packing his bags at the Blue Ridge Inn right now to bolt south before dawn"
                    ],
                },
                "npc_thomas_okafor": {
                    "knows": [
                        "As Cape May witness to the signing, he just watched two vampires accept unvarnished written culpability for an 1864 crime and endow $450,000 publicly without a whisper of coercion",
                        "This is the strongest voluntary charter renewal in Chesapeake Registry memory",
                    ],
                    "falsely_believes": [
                        "Charleston's 90-day Palmetto review will bring Victor Delacroix back to the bargaining table smoothly"
                    ],
                    "hides": [
                        "Deep quiet admiration for Clara Reid and Eleanor Marsh"
                    ],
                    "must_not_know": [
                        "What offshore holder stands behind `B.M.H., Nassau Ledger IV`"
                    ],
                },
            },
            "cause_and_effect": "Beat 120 (Federal bench reinstated Marsh, released the Fourth Seal box, and recorded the $450K public endowment) -> Because Vivienne demands brutal unvarnished wording naming Nathaniel Hargrave's 1864 drowning and both Halvorsen brothers sign it cleanly without flinching -> Clara Reid and Dr. Vivienne Hargrave voluntarily co-sign the permanent Restitution & Stewardship Accord before Eleanor Marsh, fulfilling and expiring `trg_1865_sunset_bloodline_compact` eight hours and forty minutes before midnight December 7.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Sign gracefully with a warm forgiving smile.",
                    "original_chosen_reaction": "Halt her steel nib dead over Clause One, strike through Clerk Hollis's polite legal euphemism ('unfortunate river casualty'), write in blunt ink 'unlawful compulsion resulting in the drowning of Nathaniel Hargrave,' initial the margin without sentiment, and wait for Damian and Henrik to counter-initial before signing her own name.",
                    "new_light_reframe": "Proves true atonement has sharp teeth and zero glossy shortcuts.",
                    "voice_fingerprint_check": "Exact, unforgiving Tidewater precision.",
                },
                {
                    "character_id": "npc_thomas_okafor",
                    "obvious_cliche_reaction": "Make a grand speech about humanity and redemption.",
                    "original_chosen_reaction": "Stamp Cape May's brass witness wax neatly beside Eleanor Marsh's seal and remark dryly that in forty years of maritime history he has never seen an immortal house counter-initial its own indictment willingly.",
                    "new_light_reframe": "Grounds the emotional peak in understated HBO realism.",
                    "voice_fingerprint_check": "Measured, dry Cape May maritime historian cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total unarmored steadiness counter-initialing Vivienne's blunt margin edit without half a second of old pride.",
                    "whole_life_pressure": "Watching 162 years of buried river history settle into permanent open record where nobody can ever weaponize it again.",
                    "sensory_perceptions": {
                        "sight": "Black iron-gall ink drying sharp across crisp rag parchment, Vivienne's dry-eyed focus, Clara's unshielded hand signing right beside hers, and Eleanor Marsh lifting the brass Chesapeake Registry seal.",
                        "hearing": "The quiet scratch of steel fountain nibs and snow tapping faintly against the tall Archive panes.",
                        "touch_and_kinesthetics": "Warm brass desk lamp heat across his steady knuckles.",
                        "smell": "Beeswax, iron-gall ink, old leather bindings, and crisp winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Remembering the reckless, cynical man who walked up the Founders' Archive steps in Beat 1 thinking free will was a parlor game."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded gravity",
                        "hidden_underlying_emotion": "Deep earned peace realizing honest stewardship outlasted every loophole in Virginia",
                    },
                    "needs": ["Watch Marsh press the Registry wax home and walk down to Isabel's pressroom before dusk"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Generational loyalty to Thomas and Nathaniel Hargrave refusing to let a single polite lawyer phrase blur December 1864.",
                    "whole_life_pressure": "Packing her Goochland estate satchel tonight to begin clearing charred glass off Alderbrook's east lawn tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Damian's crisp initials `D.H.` landing straight beside her blunt margin edit without hesitation, followed smoothly by Henrik's `H.H.`.",
                        "hearing": "Clerk Hollis quietly noting the counter-initialed amendment in his archival log.",
                        "touch_and_kinesthetics": "Cool steel pen barrel steady between her fingers.",
                        "smell": "Sharp black ink and heated sealing wax.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Reading Thomas Hargrave's December 1865 letter beside her father's portrait."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental resolve",
                        "hidden_underlying_emotion": "Quiet deep closure laying down a hundred sixty-two years of carried salt",
                    },
                    "needs": ["Put her own full signature cleanly beside Clara Reid's and retire Evelyn's sunset clock forever"],
                    "intentions": "Verify the exact amended clause, sign cleanly, and witness Marsh's seal.",
                    "internal_monologue": "Neither brother blinked at writing the plain truth in ink that will outlive all of us. That is enough for Thomas, enough for Nathaniel, and enough for me. Sign cleanly, Vivienne.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshielded warmth balancing scholarly precision as her hand signs right beneath Evelyn Reid's 1865 lineage line.",
                    "whole_life_pressure": "Vault One and Vault Two are both locked safe under her keys again, with the Fourth Seal box resting inside.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's crisp signature drying beside her own name while snow silvers the limestone sill outside.",
                        "hearing": "Eleanor Marsh pressing the heavy brass Chesapeake Registry stamp straight into crimson wax.",
                        "touch_and_kinesthetics": "Heavy textured cotton parchment warm under her ungloved wrist.",
                        "smell": "Sealing wax, rag paper, and winter cold.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Unlocking Vault One in Beat 29 wondering if Evelyn's charter could ever survive daylight."],
                    "emotions": {
                        "surface_emotion": "Luminous, unhurried steadiness",
                        "hidden_underlying_emotion": "Deep quiet joy knowing midnight December 7 now holds zero power over their home",
                    },
                    "needs": ["Lock the ratified Accord cleanly into Vault One beside the Fourth Seal box"],
                    "intentions": "Sign cleanly beside Vivienne and affirm Bramwell Crossing's permanent sanctuary on open terms.",
                    "internal_monologue": "Eight hours and forty minutes ahead of midnight, zero vervain on my collarbone, zero forced minds anywhere in Virginia, and both bloodlines signing on honest ground. Rest easy, Evelyn.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Deep formal reverence for living archival stewardship matching her reinstated Baltimore office.",
                    "whole_life_pressure": "Must examine Julian Brooks's magnified UV analysis of `B.M.H., Nassau Ledger IV` tonight before driving back east.",
                    "sensory_perceptions": {
                        "sight": "Four steady signatures aligned beneath her reinstated Chief Registrar wax crest.",
                        "hearing": "Thomas Okafor's quiet dry chuckle as he affixes Cape May's witness seal.",
                        "touch_and_kinesthetics": "Warm brass Registry handle firm in her gloved hand.",
                        "smell": "Melted crimson beeswax and black ink.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Serving the Fourth Seal estoppel order on Halvorsen Manor's porch two weeks ago expecting war."],
                    "emotions": {
                        "surface_emotion": "Commanding formal grace",
                        "hidden_underlying_emotion": "Genuine rare pride recording the cleanest charter ratification of her career",
                    },
                    "needs": ["Certify the sunset compact fulfilled and formally close Season 2's bloodline clock"],
                    "intentions": "Press the official Chesapeake seal home and read the permanent ratification aloud.",
                    "internal_monologue": "Sixty-four days under siege, zero coerced minds, and both brothers counter-initialed their own eighteen sixty-four guilt in open ink. Bramwell Crossing did not just survive December seventh; it set the standard for the entire coast.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Soft winter snow drifts past tall arched glass. ELEANOR MARSH presides beside CLERK WALTER HOLLIS and Cape May's THOMAS OKAFOR as Damian and HENRIK slide the signed parchment across the oak table to VIVIENNE HARGRAVE and unshielded CLARA.\n\n"
                "VIVIENNE HARGRAVE pauses her steel nib dead over Clause One, crisp and wholly dry-eyed.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Hold on, Clerk Hollis. Strike that polite legal phrase 'unfortunate winter river casualty' out of Clause One right now. Write plain English: 'unlawful compulsion resulting in the drowning of Nathaniel Hargrave in December eighteen sixty-four.' If this parchment sits inside Vault One for another century, nobody gets to pretty up what happened on that ferry. Counter-initial my margin edit first, both of you.\n\n"
                "Without half a second of hesitation, Damian and HENRIK both draw crisp black initials directly beside Vivienne's blunt margin line. Vivienne studies both marks once, dips her nib cleanly, and signs her full name in razor Tidewater script. CLARA signs steadily beside her, completely unshielded. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1865_sunset_bloodline_compact",
                    100,
                    {
                        "activation_status": "expired",
                        "intensity_level": "fulfilled_uncoerced_reid_hargrave_accord_signed_8h40m_before_midnight",
                    },
                    "Clara Reid (unshielded) and Dr. Vivienne Hargrave (vervain-steeped) voluntarily co-sign the unvarnished Restitution & Stewardship Accord before reinstated Chief Registrar Eleanor Marsh 8h 40m before midnight Dec 7, permanently fulfilling and retiring Evelyn Reid's 1865 Sunset Bloodline Compact",
                    trigger_id="trg_1865_sunset_bloodline_compact",
                )
                + "\n\n"
                "ELEANOR MARSH lifts the heavy brass Chesapeake Registry stamp and presses it cleanly into warm crimson wax, sealing the parchment beside Thomas Okafor's Cape May crest. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1864_sanctuary_reciprocity_seal",
                    100,
                    {
                        "activation_status": "active",
                        "intensity_level": "permanently_ratified_reid_hargrave_halvorsen_stewardship_zero_compulsion",
                    },
                    "Bramwell Crossing's 1864 Sanctuary Charter is permanently ratified under unbroken Reid-Hargrave-Halvorsen stewardship and Clause Four zero-compulsion law",
                    trigger_id="trg_1864_sanctuary_reciprocity_seal",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Three-twenty PM, Monday, December seventh, eight hours and forty minutes ahead of midnight. Evelyn Reid's eighteen sixty-five sunset clock is fulfilled cleanly and closed forever. Under the Chesapeake Preservation Registry, Halvorsen Manor's permanent Sanctuary Charter stands ratified in full lawful reciprocity, zero compelled minds logged across the entire winter audit, backed irrevocably by three hundred twelve municipal timber acres and four hundred fifty thousand public conservation dollars.\n\n"
                "THOMAS OKAFOR taps his Cape May brass seal cleanly onto his leather blotter with dry maritime respect.\n\n"
                "THOMAS OKAFOR\n"
                "Forty years studying coastal charters, and this is the first house I ever watched counter-initial its own historic indictment without blinking once. Thomas Hargrave and Evelyn Reid built a hard test in eighteen sixty-five, and all four of you met it standing upright. Well signed.\n\n"
                "HENRIK closes the inkwell lid gently beside the crimson wax crest, exhaling once without ceremony.\n\n"
                "HENRIK\n"
                "A hundred and sixty-two years of locked drawers finally breathing winter daylight. Thank you for refusing polite phrasing, Dr. Hargrave; truth holds heavier weight than marble.\n\n"
                "CLARA lifts her eyes cleanly across the sealed parchment to Damian, luminous and wholly grounded.\n\n"
                "CLARA\n"
                "Midnight December seventh has no teeth left, Damian. Lock our permanent Charter inside Vault One, Clerk Hollis, and let us walk down Main Street to Isabel's pressroom before dusk; Martin Galloway and Julian Brooks are waiting with cold coffee and whatever crawled out of Nassau Ledger Four."
            )
        },
        "player_handoff": {
            "active_dilemma": "Evelyn Reid's 1865 Sunset Bloodline Compact (`trg_1865_sunset_bloodline_compact`) is permanently fulfilled and retired eight hours and forty minutes ahead of midnight! Every single Season 2 siege trigger is now cleanly closed, leaving only the 3 enduring core world rules active as dusk falls over Bramwell Crossing.",
            "prompt": "Fast-forward two hours and fifteen minutes to 5:35 PM dusk inside the warm Bramwell Chronicle newsroom as Isabel locks Tuesday's historic front page, Martin Galloway makes his permanent career choice, and Julian Brooks shares his magnified UV breakdown of the unexplained `B.M.H., Nassau Ledger IV` stamp.",
        },
    }

    # =========================================================================
    # BEAT 122: Press Deadline and Exile Coffee (Monday, Dec 7, 2026 | 5:35 PM)
    # =========================================================================
    move_122 = (
        "Two hours and fifteen minutes later at five-thirty-five Monday dusk inside the warm, "
        "ink-scented pressroom of the Bramwell Chronicle as snowplows scrape softly along "
        "Main Street outside, I lean quietly against the brick wall beside unshielded Clara "
        "with a paper cup of bitter diner coffee while Isabel locks Tuesday's front-page "
        "verdict plate onto the layout desk. Watching Investigator Martin Galloway drop his "
        "vibrating state phone face-down onto a cardboard evidence box beside Acting Sheriff "
        "Cole Harlan right as Julian Brooks spreads a magnified ultraviolet enlargement of "
        "the Fourth Seal box's underside stamp beside Isabel's ringing Charleston fax tray, "
        "I ask Brooks evenly what he and Isabel just uncovered behind the letters B.M.H."
    )
    beat_122 = {
        "turn_metadata": {
            "beat_id": 122,
            "scene_title": "Press Deadline and Exile Coffee",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2026-12-07T17:35:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 5:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from 2026-12-07T15:20:00Z to 2026-12-07T17:35:00Z; grounded inside the Bramwell Chronicle newsroom.",
            "why_cut_here": "Locks in permanent grounded civic truths for Bramwell Crossing's human allies with zero cheap resets: Galloway rejects Richmond's sudden promotion offer from the Chief Deputy who stalled him Thursday to keep his cramped Blue Ridge exile desk on principle; Isabel accepts an independent coastal investigative bureau syndicate while staying anchored at the Chronicle and warning Damian she still writes zero favors; Julian Brooks takes Eleanor Marsh's formal Baltimore Chief Conservation Chemist post AND connects his UV enlargement of `B.M.H., Nassau Ledger IV` straight to Isabel's fresh Charleston fax naming Bayshore Maritime Holdings!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel, Galloway, and Brooks want to lock Tuesday's public record cleanly without letting Richmond bureaucrats or wealthy donors rewrite the victory; Damian and Clara want the straight unvarnished truth on `B.M.H.` before tomorrow's coastal departures.",
                    "what_if_they_fail": "If they dismiss Grant Whitaker's parting warning as bluster, Bayshore Maritime Holdings catches Baltimore and Bramwell blind in spring.",
                    "why_now": "5:35 PM Monday dusk: press deadline hits in twenty-five minutes, and Isabel's Charleston banking source just faxed a live Bahamian registry match.",
                },
                "value_charge_flip": "civic_aftermath: quiet_celebration -> grounded_permanence_plus_atlantic_shadow",
                "active_opposition_and_clock": "No immediate midnight axe left—yet a much older offshore banking house (`Bayshore Maritime Holdings` / `B.M.H.`) just surfaced on Isabel's thermal fax.",
                "someone_behaves_badly": "Isabel snaps sharply at Damian when he smiles mildly at her new syndicated regional bureau masthead, telling him flatly that national syndication means she now has three times the investigative budget to audit Halvorsen Manor's $450,000 public endowment penny by penny too.",
            },
            "core_problem": "The local and Richmond war is won cleanly, yet every honest human in this room refuses easy rewards—and Grant Whitaker's warning about `Nassau Ledger Four` just proved lethally real on thermal fax paper.",
            "pressure_and_dilemma": "Celebrating too early ignores the Atlantic shadow behind Horace Whitaker's 1864 fifth seal mark; chasing it blindly risks pulling Bramwell away from the ordinary civic life they just bled to secure.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active; Galloway remains vervain-steeped while Clara stands completely unshielded beside Isabel and Harlan.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule active; Isabel's ferocious independent press remains strictly uncompelled and unbought.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule ratified permanently; Isabel commits openly to auditing the public $450,000 conservation endowment just as sharply as she audited Dominion.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond's Chief Deputy U.S. Attorney just called offering him a senior white-collar division desk in Richmond after Whitaker's arrest went viral on state wires",
                        "He turned it down cold on speakerphone—staying permanently in his cramped clanking-radiator Blue Ridge field office where nobody owns his signature",
                    ],
                    "falsely_believes": [
                        "Keeping his Blue Ridge badge means quiet local casework for the next year"
                    ],
                    "hides": [
                        "Rare, weathered satisfaction clinking paper coffee cups with Acting Sheriff Harlan"
                    ],
                    "must_not_know": [
                        "Supernatural reality behind Damian Halvorsen or the 1864 Sixth Seal"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "A four-state Atlantic investigative press consortium just offered her a permanent regional bureau desk anchored right inside the Bramwell Chronicle with full editorial autonomy",
                        "Her Charleston banking source just faxed a Bahamian corporate registry hit decoding `B.M.H.` as Bayshore Maritime Holdings of Nassau—the exact offshore parent behind Palmetto Exchange Bank's 1864 wharf loans!",
                    ],
                    "falsely_believes": [
                        "Bayshore Maritime Holdings is purely an ancient Caribbean maritime finance cartel"
                    ],
                    "hides": [
                        "Fierce pride in staying completely unbought and keeping Bramwell Crossing her home newsroom"
                    ],
                    "must_not_know": [
                        "Supernatural nature of Damian, Henrik, or coastal sanctuary custodians"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Eleanor Marsh just appointed him permanent Chief Conservation Chemist of the Chesapeake Preservation Registry in Baltimore",
                        "His magnified ultraviolet scan of `B.M.H., Nassau Ledger IV` proves the stamp's iron-gall ink contains Bahamian coral-lime mordant matching English shipping charters from 1864—meaning Bayshore Maritime Holdings co-financed all seven Chesapeake covenants before Dominion even existed",
                    ],
                    "falsely_believes": [
                        "None; his lab work is spotless and ready to brief Eleanor Marsh tomorrow morning"
                    ],
                    "hides": [
                        "Quiet awe realizing how far his honest refusal of Paul Hendricks's bribe carried his career"
                    ],
                    "must_not_know": [
                        "That Bayshore's offshore emissary is already wiring Baltimore tomorrow morning"
                    ],
                },
            },
            "cause_and_effect": "Beat 121 (Reid-Hargrave Accord closed Evelyn's 1865 sunset compact cleanly) -> Because Galloway refuses Richmond's political promotion to keep his rural exile post, Isabel takes an unbought regional investigative syndicate anchored in Bramwell, and Brooks matches `B.M.H., Nassau Ledger IV`'s coral-lime ink to Isabel's Charleston fax naming Bayshore Maritime Holdings -> Season 2's human allies settle into earned permanent stature while Season 3's transatlantic mystery crystallizes on the proofing table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Accept a triumphant promotion back to Richmond headquarters.",
                    "original_chosen_reaction": "Turn Richmond's Chief Deputy down flat in two dry sentences, drop the phone face-down onto a banker's box, and tell Harlan he already spent two months getting his rusty radiator to stop leaking—he is staying right in the Blue Ridge.",
                    "new_light_reframe": "Preserves Season 1's permanent cost while cementing Galloway as pure *The Wire* integrity.",
                    "voice_fingerprint_check": "Dry, bruised, incorruptible state-investigator grit.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Thank Damian warmly for giving her the biggest story of her career.",
                    "original_chosen_reaction": "Point her blue layout pencil sharply at Damian and remind him that her new syndicated coastal bureau means she now has an independent forensic accountant on retainer to audit Halvorsen Manor's $450,000 conservation endowment too—before sliding him the fresh Charleston fax on Bayshore Maritime Holdings.",
                    "new_light_reframe": "Keeps Isabel fiercely unbought, funny, and razor-sharp.",
                    "voice_fingerprint_check": "Crisp, fearless investigative reporter cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuine dry amusement enjoying Isabel's fierce independence while his eyes lock sharp onto `Bayshore Maritime Holdings` on the curling fax sheet.",
                    "whole_life_pressure": "Knowing tomorrow morning Eleanor Marsh and Margaret Fenwick will want a full briefing on Bayshore before leaving town.",
                    "sensory_perceptions": {
                        "sight": "Heidelberg ink rollers gleaming dark, Galloway's broad hand muting his Richmond call, Brooks's magnified coral-lime UV print, and Isabel's blue pencil tapping `Bayshore Maritime Holdings`.",
                        "hearing": "Snowplow steel scraping softly down plowed Main Street and the thermal fax buzzing out its final line.",
                        "touch_and_kinesthetics": "Warm cardboard diner cup steady in his fingers.",
                        "smell": "Printer's ink, burnt diner coffee, damp winter coats, and warm radiator steam.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": [
                        "Remembering Beat 60 when Isabel swore nobody in Bramwell Crossing would ever buy her masthead."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, appreciative calm",
                        "hidden_underlying_emotion": "Quiet admiration for every unbought human in this room, paired with razor focus on Bayshore Maritime Holdings",
                    },
                    "needs": ["Collect Brooks's UV enlargement for Eleanor Marsh tomorrow and return up the hill before Vivienne packs for Goochland"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Zero-compromise journalistic spine bristling automatically against anyone assuming victory makes them friends off the record.",
                    "whole_life_pressure": "Press lock hits in twenty minutes; four Atlantic regional editors are waiting on her Tuesday wire feed.",
                    "sensory_perceptions": {
                        "sight": "Tuesday's bold front-page headline drying crisp beside Brooks's magnified ultraviolet photo.",
                        "hearing": "Galloway hanging up cleanly on Richmond's Chief Deputy.",
                        "touch_and_kinesthetics": "Warm curled thermal fax sheet crisp under her thumb.",
                        "smell": "Heavy black ink and roasted coffee.",
                        "taste": "Strong diner roast.",
                    },
                    "triggered_memories": ["Turning down Hannah Greer's Washington fellowship on live tape back in Beat 83."],
                    "emotions": {
                        "surface_emotion": "Fierce, crisp professional fire",
                        "hidden_underlying_emotion": "Quiet exhilaration earning national syndication strictly from her own Bramwell pressroom",
                    },
                    "needs": ["Lock Tuesday's front page cleanly and put Bayshore Maritime Holdings squarely on Clara and Brooks's radar"],
                    "intentions": "Draw her unbought boundary sharply with Damian and lay down the Charleston fax.",
                    "internal_monologue": "Four Atlantic papers syndicating straight off my Bramwell masthead, zero fellowships, zero strings. And if Bayshore Maritime Holdings funded Palmetto Exchange Bank back in eighteen sixty-four, my next regional series just found its first chapter.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Deep allergy to Richmond headquarters hypocrisy kicking in hard the second the Chief Deputy praises his 'exemplary fieldwork.'",
                    "whole_life_pressure": "Two crates of Whitaker arrest exhibits still need county-to-federal chain stamps before 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Acting Sheriff Harlan grinning once over his cardboard coffee cup as Galloway rejects Richmond's desk job.",
                        "hearing": "Snowplows clearing Courthouse Square outside.",
                        "touch_and_kinesthetics": "Stiff right knee easing slightly near the warm pressroom heater.",
                        "smell": "Ink, hot coffee, and winter wool.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Filing his Inspector General complaint in Season 1 Beat 60 knowing exile was the price of clean hands."],
                    "emotions": {
                        "surface_emotion": "Gruff, dry irony",
                        "hidden_underlying_emotion": "Solid quiet peace choosing honest rural jurisdiction over polished Richmond desks",
                    },
                    "needs": ["Keep his Blue Ridge office independent and back Harlan's county line"],
                    "intentions": "Confirm he is staying right where he sits and salute Brooks's Baltimore appointment.",
                    "internal_monologue": "Thursday afternoon the Chief Deputy froze my warrant so his clearinghouse buddy could enjoy a smooth weekend. Monday dusk he offers me a corner office in Richmond. Keep your carpet, boss; my rusty Blue Ridge radiator suits me fine.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Scholarly curiosity tingling sharp as his coral-lime iron-gall analysis clicks straight into Isabel's Nassau fax.",
                    "whole_life_pressure": "Driving back to Baltimore tomorrow afternoon to start as Chief Conservation Chemist under Eleanor Marsh.",
                    "sensory_perceptions": {
                        "sight": "Magnified ultraviolet grain of `B.M.H., Nassau Ledger IV` lying right next to Isabel's Bahamian corporate registry fax.",
                        "hearing": "Isabel snapping her layout plate cleanly into the press tray.",
                        "touch_and_kinesthetics": "Warm paper cup steadying his ink-stained fingers.",
                        "smell": "Printer ink and hot coffee.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Walking away from Paul Hendricks's rigged wax cylinder at Goochland Ferry in Beat 74."],
                    "emotions": {
                        "surface_emotion": "Focused, modest scientific excitement",
                        "hidden_underlying_emotion": "Quiet unease realizing an offshore Bahamian house stood behind Horace Whitaker all along",
                    },
                    "needs": ["Share his coral-lime ink discovery clearly so Marsh and Clara know what sits under the Fourth Seal box"],
                    "intentions": "Connect his UV enlargement straight to Bayshore Maritime Holdings cleanly.",
                    "internal_monologue": "Bahamian coral-lime mordant mixed into eighteen sixty-four English iron-gall, matching Bayshore Maritime Holdings in Nassau. Horace Whitaker did not invent that seven-charter ledger; he only brokered it for someone much older across the water.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - DUSK\n\n"
                "Snowplows hum past frosted glass. ISABEL locks Tuesday's bold front-page plate beside CLARA and Damian while INVESTIGATOR GALLOWAY drops his vibrating phone face-down onto a banker's box next to ACTING SHERIFF HARLAN and JULIAN BROOKS spreads a magnified ultraviolet print beside the buzzing fax tray.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "That was Richmond's Chief Deputy U.S. Attorney offering me a shiny senior white-collar desk downtown after Grant Whitaker hit the evening wires. Told him no thank you; I just spent two months getting my rusty Blue Ridge radiator to stop leaking, and somebody incorruptible needs to keep watching this mountain highway. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "emotional": "incandescent_institutional_grit -> grounded_permanent_exile_pride",
                    },
                    "Martin Galloway declines Richmond's political promotion offer and permanently chooses his incorruptible Blue Ridge field post",
                )
                + "\n\n"
                "ACTING SHERIFF HARLAN raises his paper diner cup in one dry county salute.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Glad to keep you on Channel One, Martin. Town sleeps easier knowing nobody owns your stamp.\n\n"
                "ISABEL points her blue layout pencil sharply toward Damian, wholly unbought and razor-bright. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "role": "syndicated_atlantic_investigative_bureau_chief_bramwell_chronicle",
                        "emotional": "electric_coastwide_breakthrough -> fierce_unbought_regional_command",
                    },
                    "Isabel accepts an independent Atlantic investigative bureau syndicate anchored right at the Bramwell Chronicle with full editorial autonomy",
                )
                + "\n\n"
                "ISABEL\n"
                "And wipe that mild smile off your face, Damian Halvorsen. Yes, four Atlantic papers just signed a permanent investigative bureau syndicate anchored right here in my pressroom, zero fellowships, zero corporate strings. Which means I now have an independent forensic accountant on retainer to audit Halvorsen Manor's four-hundred-fifty-thousand-dollar public endowment penny by penny too. Now look at what my Charleston banking source just faxed off Tuesday's court transcript.\n\n"
                "JULIAN BROOKS slides his magnified ultraviolet print straight beside Isabel's curling thermal fax, sober and intent. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_julian_brooks",
                    50,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "role": "chief_conservation_chemist_chesapeake_registry",
                        "emotional": "triumphant_forensic_precision -> vigilant_chief_chemist_poise",
                        "knowledge_gained": "bmh_nassau_ledger_iv_decoded_as_bayshore_maritime_holdings_coral_lime_ink",
                    },
                    "Julian Brooks accepts appointment as Chief Conservation Chemist for the Chesapeake Preservation Registry and links the coral-lime iron-gall stamp B.M.H. directly to Isabel's fax naming Bayshore Maritime Holdings of Nassau",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Eleanor Marsh just confirmed my appointment as Chief Conservation Chemist in Baltimore, and here is my very first headache. That secondary stamp beside Horace Whitaker's eighteen sixty-four signature, B.M.H., Nassau Ledger Four, uses Bahamian coral-lime iron-gall mordant mixed minutes after Horace signed. Isabel's Charleston fax just decoded B.M.H. as Bayshore Maritime Holdings of Nassau, the exact offshore shipping house that quietly underwrote Palmetto Exchange Bank across all seven coastal charters back in eighteen sixty-four.\n\n"
                "CLARA studies the curling Bahamian fax beside Brooks's glowing print, calm and clear-eyed.\n\n"
                "CLARA\n"
                "Grant Whitaker was not bluffing when the Marshals cuffed him this morning; Dominion Clearinghouse was only ever the domestic broker holding Virginia's desk. Bring your full coral-lime breakdown up to Halvorsen Manor tomorrow morning for Eleanor Marsh, Julian, and print every verified word you hold, Isabel. Tonight, Vivienne is packing her satchel for Goochland, and we still owe her an honest goodbye on our west portico."
            )
        },
        "player_handoff": {
            "active_dilemma": "Galloway chose his incorruptible Blue Ridge post, Isabel anchored her unbought Atlantic bureau at the Chronicle, and Brooks + Isabel just decoded `B.M.H., Nassau Ledger IV` as Bayshore Maritime Holdings of Nassau. Before morning's coastal reckoning begins, Vivienne Hargrave is ready to depart Halvorsen Manor for Goochland.",
            "prompt": "Fast-forward two hours and forty minutes to 8:15 PM on Halvorsen Manor's lantern-lit rebuilt west portico overlooking the snow-blanketed 312 ceded timber acres as Vivienne Hargrave meets Clara, Henrik, and Damian for an unsentimental, equal farewell before her dawn drive back to Alderbrook Hall.",
        },
    }

    # =========================================================================
    # BEAT 123: Snow on the West Portico (Monday, Dec 7, 2026 | 8:15 PM)
    # =========================================================================
    move_123 = (
        "Two hours and forty minutes later at eight-fifteen Monday night on Halvorsen Manor's "
        "rebuilt white-oak west portico overlooking the snow-covered three hundred and twelve "
        "timber acres deeded permanently to Bramwell Crossing's waterworks, I step quietly "
        "out beneath the warm brass porch lantern beside Henrik and unshielded Clara as Dr. "
        "Vivienne Hargrave sets her packed leather travel valise cleanly beside the steps "
        "for her dawn drive east to Goochland. Meeting Vivienne's steady, dry-eyed gaze "
        "across the frosty oak rail with zero false ceremony, I ask her simply when she "
        "expects Alderbrook's burnt east glasshouse roof to hold Virginia snow again."
    )
    beat_123 = {
        "turn_metadata": {
            "beat_id": 123,
            "scene_title": "Snow on the West Portico",
            "location_id": "loc_halvorsen_manor_west_portico",
            "in_world_timestamp": "2026-12-07T20:15:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m from 2026-12-07T17:35:00Z to 2026-12-07T20:15:00Z; grounded on Halvorsen Manor's west portico.",
            "why_cut_here": "Seals honest, unsentimental adult peace between Clara, Vivienne, Henrik, and Damian without cheap erasure of costs: Vivienne leaves Clara a sealed glass vial of dormant Verbena sanguinea winter seed strictly as a Vault Two herbarium specimen alongside Thomas's 1865 letter, Henrik shakes Vivienne's hand beside his aching permanently scarred shoulder without melodrama, and Vivienne sets clear earned terms—she will invite them east to Alderbrook only once her burnt east glasshouse holds winter snow again by her own craft.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vivienne wants to leave Bramwell Crossing on clear, unsentimental parity honoring both the 1864 truth and her own independence; Henrik and Clara want to see her off cleanly without crowding her dignity.",
                    "what_if_they_fail": "Overplaying warmth or sentiment breaks the sharp mutual respect they bled two weeks to build.",
                    "why_now": "8:15 PM Monday night: Vivienne drives east at 6:00 AM, and three hours forty-five minutes remain until midnight Dec 7 passes harmlessly.",
                },
                "value_charge_flip": "reid_hargrave_halvorsen_bond: tense_alliance -> earned_adult_parity",
                "active_opposition_and_clock": "Permanent physical costs in plain sight: Henrik's scarred shoulder in sub-freezing air, 312 ceded timber acres under snow, and Alderbrook's charred east conservatory waiting sixty miles east.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Two rival bloodlines spent a hundred sixty-two years trading grief and vervain; now they part in quiet winter snow with real scars intact and zero debt left between houses.",
            "pressure_and_dilemma": "Respecting Vivienne's autonomy means letting her drive east alone to rebuild her own glasshouse rather than hovering over her recovery.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active: Vivienne hands unshielded Clara dormant Verbena sanguinea seed strictly as an archival herbarium specimen, never as a fear-driven shield.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule active; open porch, clear blood, honest farewell.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule permanently ratified overlooking the snow-blanketed 312 ceded municipal timber acres.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Alderbrook Hall stands permanently free of Dominion's 2019 forfeiture clause with zero private lien owed back to Halvorsen Manor",
                        "Rebuilding the burnt east glasshouse takes eighteen months of glazing, steel ribs, and her own winter propagation beds",
                    ],
                    "falsely_believes": [
                        "Bramwell Crossing gets a quiet winter ahead once she drives east tomorrow"
                    ],
                    "hides": [
                        "Rare, guarded warmth knowing Clara Reid will keep Thomas Hargrave's 1865 letter and her winter seed vial safely beside Evelyn's brass locket"
                    ],
                    "must_not_know": [
                        "That Victor Delacroix is packing to flee south before dawn or that Bayshore Maritime Holdings is already stirring in Nassau"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His permanent silver-vervain left shoulder scar aches sharply in December frost, yet for the first time in 162 years he stands beside Damian with zero secrets buried under floorboards",
                        "Vivienne's firm dry handshake marks genuine, hard-won peace",
                    ],
                    "falsely_believes": [
                        "None; he reads Vivienne's quiet reserve with total fraternal accuracy"
                    ],
                    "hides": [
                        "Deep quiet contentment glancing down at the snow-covered 312 timber acres and the white-oak rail he planed himself"
                    ],
                    "must_not_know": [
                        "What Bayshore Maritime Holdings' offshore emissary will wire Baltimore tomorrow morning"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vivienne's sealed glass seed vial closes the loop on Season 2's red vervain with botanical dignity rather than fear",
                        "Tonight is the first quiet evening since Thanksgiving with zero countdown threatening their threshold",
                    ],
                    "falsely_believes": [
                        "None; she holds the small glass vial warm in her palm with quiet respect"
                    ],
                    "hides": [
                        "Soft anticipation for finally having an unhurried night upstairs with Damian before December 8 dawns"
                    ],
                    "must_not_know": [
                        "That Eleanor Marsh will arrive tomorrow morning with urgent news of Delacroix's pre-dawn flight"
                    ],
                },
            },
            "cause_and_effect": "Beat 122 (Newsroom settled civic futures and uncovered Bayshore Maritime Holdings) -> Because Damian, Clara, and Henrik meet Vivienne cleanly on the snow-lit west portico without patronizing charity -> Vivienne gifts Clara dormant winter vervain seed for Vault Two's herbarium, shakes scarred Henrik's hand as an equal, and departs for Alderbrook on honest terms.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Embrace everyone tearfully and call them family.",
                    "original_chosen_reaction": "Place a small sealed glass vial of dormant winter vervain seed into Clara's palm strictly for Vault Two's herbarium, shake Henrik's right hand once with crisp dry-eyed equality, and tell both brothers plainly that she will invite them east to Alderbrook the autumn her rebuilt east glasshouse holds snow again—not a week sooner.",
                    "new_light_reframe": "Honors every syllable of Vivienne's fierce Tidewater spine while giving her a deeply moving, earned exit.",
                    "voice_fingerprint_check": "Exact, unsentimental Tidewater botanical scholar cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Give a poetic farewell monologue.",
                    "original_chosen_reaction": "Keep his scarred left shoulder tucked warm beneath his dark wool coat, return Vivienne's brisk handshake cleanly, and tell her dryly that when her new glazing goes up next autumn, he expects an honest critique of his white-oak portico work in return.",
                    "new_light_reframe": "Balances humility, humor, and adult parity.",
                    "voice_fingerprint_check": "Spare, dry, grounded fraternal cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, grounded stillness watching the woman who walked onto his porch covered in arson soot eleven nights ago depart completely sovereign on her own two feet.",
                    "whole_life_pressure": "Three hours and forty-five minutes until midnight December 7 ticks past cleanly; Bayshore waits for daylight.",
                    "sensory_perceptions": {
                        "sight": "White snow glowing pale silver across all 312 ceded Mill Creek timber acres, warm brass porch light catching Vivienne's dark travel coat, and the tiny glass seed vial gleaming in Clara's gloved palm.",
                        "hearing": "Snow rustling softly off white-oak eaves and dry winter wind moving down the ridge.",
                        "touch_and_kinesthetics": "Cold sanded white-oak porch rail smooth beneath his palm.",
                        "smell": "Crisp mountain snow, cedar hearth smoke from inside, and faint dried vervain leaf.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Opening the front door on Thanksgiving night to Vivienne standing in wet ash holding her mahogany box."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, respectful ease",
                        "hidden_underlying_emotion": "Genuine peace watching a century-old bloodline wound settle into honest equality",
                    },
                    "needs": ["Bid Vivienne a clean farewell and head indoors out of the mountain frost with Clara"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Steady Tidewater composure warmed slightly by genuine respect for three people who never lied to her once after Beat 70.",
                    "whole_life_pressure": "Six AM drive east on plowed winter roads toward Goochland and a charred conservatory roof.",
                    "sensory_perceptions": {
                        "sight": "Three hundred and twelve timber acres sleeping silver beneath December snow and Henrik's rebuilt white-oak railing holding solid.",
                        "hearing": "Clara promising to catalog the winter seed vial cleanly beside Thomas Hargrave's 1865 letter.",
                        "touch_and_kinesthetics": "Firm, dry warmth of Henrik's right handshake against her leather glove.",
                        "smell": "Snow, oak smoke, and crisp December pine.",
                        "taste": "Clean mountain cold.",
                    },
                    "triggered_memories": ["Planting winter rootstock beside her grandfather at Alderbrook as a girl."],
                    "emotions": {
                        "surface_emotion": "Crisp, dignified composure",
                        "hidden_underlying_emotion": "Deep quiet relief walking back toward her own land wholly unowned and at peace",
                    },
                    "needs": ["Leave her seed specimen cleanly with Clara, shake Henrik's hand as an equal, and head to bed early for her dawn drive"],
                    "intentions": "Answer Damian's question plainly about rebuilding Alderbrook's glasshouse and close the evening cleanly.",
                    "internal_monologue": "Eighteen months of steel glazing and five years of honest principal payments, and not a single dollar of charity owed to anyone. Next winter when my east glasshouse holds snow again, I will pour decent tea for all three of them on my own porch.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet fraternal gratitude noticing his scarred left shoulder aches in winter air without a drop of bitterness left inside it.",
                    "whole_life_pressure": "Plans to bank the library fire and retire quietly to the west wing so Damian and Clara get the house to themselves.",
                    "sensory_perceptions": {
                        "sight": "Vivienne's steady grey eyes meeting his squarely under the brass porch lamp.",
                        "hearing": "Crisp winter air carrying distant snowplow chimes from Main Street.",
                        "touch_and_kinesthetics": "Warm wool lining sheltering his scarred left shoulder while his right hand meets Vivienne's firm grip.",
                        "smell": "White oak, snow, and cedar firelight.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": ["Hiding in silence for a hundred sixty-two years thinking isolation was the only way to survive."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded warmth",
                        "hidden_underlying_emotion": "Deep settled peace accepting honest brotherhood and honest neighbors",
                    },
                    "needs": ["Wish Vivienne safe winter roads cleanly and give Damian and Clara their quiet night indoors"],
                    "intentions": "Shake Vivienne's hand without drama and head inside to bank the hearth.",
                    "internal_monologue": "No forced minds, no buried receipts, and a real handshake across a hundred and sixty-two years. Bank the library fire and let Damian and Clara have the rest of December seventh to themselves.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet archivist delight cradling the tiny sealed glass vial of dormant Verbena sanguinea seed.",
                    "whole_life_pressure": "Logging Vivienne's botanical specimen into Vault Two tomorrow afternoon beside Thomas Hargrave's letter and her untouched brass locket.",
                    "sensory_perceptions": {
                        "sight": "Tiny dark dormant seeds resting neatly inside clear borosilicate glass beneath warm brass porch light.",
                        "hearing": "Vivienne promising an autumn invitation once Alderbrook's east roof holds snow.",
                        "touch_and_kinesthetics": "Cool smooth glass warming inside her palm.",
                        "smell": "Snow and cedar woodsmoke.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on this same portico in Beat 108 hearing Vivienne refuse damp eyes."],
                    "emotions": {
                        "surface_emotion": "Warm, dignified clarity",
                        "hidden_underlying_emotion": "Quiet deep gratitude for a fierce, honest friend earned through fire",
                    },
                    "needs": ["Accept the botanical specimen properly and see Vivienne off warmly without breaking her unsentimental grace"],
                    "intentions": "Promise careful archival cataloging and invite Vivienne's spring inspection of the new public conservation endowment.",
                    "internal_monologue": "Dormant winter vervain seed locked cleanly in archival glass instead of weaponized in silver darts. That might be my favorite acquisition in Vault Two.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR WEST PORTICO - NIGHT\n\n"
                "Lantern light warms Henrik's rebuilt white-oak rail above three hundred twelve snow-silvered timber acres. VIVIENNE HARGRAVE rests her leather valise beside the steps opposite Damian, HENRIK, and unshielded CLARA, placing one small sealed glass vial of dormant winter seeds neatly into Clara's palm. "
                + sc(
                    "W",
                    "object",
                    "obj_verbena_sanguinea_herbarium_vial",
                    50,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "halvorsen_manor_west_portico",
                        "physical_condition": "sealed_borosilicate_vial_dormant_verbena_sanguinea_seed_for_vault_two_herbarium",
                    },
                    "Vivienne Hargrave gifts unshielded Clara Reid a sealed glass vial of dormant Verbena sanguinea winter seed strictly as a Vault Two archival herbarium specimen",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Dormant Verbena sanguinea hyemalis seed, Miss Reid, strictly for Vault Two's herbarium tray beside my grandfather's eighteen sixty-five letter and your retired brass locket. Not an herb for fear, just honest Tidewater botany preserved cleanly under glass. As for your question, Damian: clearing twisted iron ribs, pouring new stone footings, and glazing Alderbrook's burnt east glasshouse takes eighteen honest months of my own sweat and five quiet years retiring my father's lawful principal. Next autumn, the first morning my new glass roof holds Virginia snow without leaking a drop, I will invite all three of you east for tea, not a week sooner.\n\n"
                "HENRIK keeps his scarred left shoulder tucked warm inside dark wool, extending his right hand cleanly across the lantern light.\n\n"
                "HENRIK\n"
                "Fair terms, Dr. Hargrave. Drive carefully down Route six at dawn, take your time glazing those steel ribs right, and when your new roof holds next autumn's snow, I expect an unvarnished critique of our white-oak carpentry here in return.\n\n"
                "VIVIENNE HARGRAVE shakes Henrik's hand once, firm, dry-eyed, and wholly equal. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "halvorsen_manor_west_portico",
                        "emotional": "unsentimental_restitution_terms -> sovereign_earned_peace",
                        "social_relational": "equal_tidewater_ally_no_debt_between_houses",
                    },
                    "Vivienne Hargrave seals honest, unsentimental peace with Clara, Henrik, and Damian before returning to Goochland to rebuild Alderbrook Hall on her own terms",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "You built a solid porch, Henrik Halvorsen, and you both kept your word without a single shortcut from Thanksgiving night to this snow. Good night, all three of you. I am locking my east guest door early so I hit the James River road before sunrise.\n\n"
                "Vivienne carries her valise quietly indoors. CLARA slips the warm glass seed vial neatly into her sweater pocket, resting her shoulder lightly against Damian's sleeve as Henrik steps inside to bank the library grate.\n\n"
                "CLARA\n"
                "Dormant winter vervain sealed cleanly inside archival glass instead of packed into silver darts; that might be my favorite acquisition in Vault Two yet. Listen to the snow over Mill Creek, Damian. Three hundred twelve municipal acres sleeping quiet, zero sirens on Main Street, Vivienne leaving on her own two feet, and three hours left on a midnight clock that cannot touch us anymore. Come upstairs out of the frost."
            )
        },
        "player_handoff": {
            "active_dilemma": "Honest, unsentimental peace is sealed with Vivienne Hargrave and Henrik retires quietly to the west wing. Seventy minutes before December 7 midnight ticks silently past, unshielded Clara invites Damian upstairs into firelit stillness with sixty-four beats of zero-compulsion trust between them.",
            "prompt": "Fast-forward two hours and thirty-five minutes to 10:50 PM upstairs in Halvorsen Manor's firelit bedroom as heavy snow hushes the tall dark windows, sharing an earned, unhurried, consensual evening of adult closeness and chosen vulnerability with unshielded Clara before midnight December 7 passes harmlessly into morning.",
        },
    }

    # =========================================================================
    # BEAT 124: After the Ledger Closes (Monday, Dec 7, 2026 | 10:50 PM)
    # =========================================================================
    move_124 = (
        "Two hours and thirty-five minutes later at ten-fifty Monday night upstairs in "
        "Halvorsen Manor's firelit bedroom seventy minutes before December seventh midnight "
        "passes silently without a tooth left in it, heavy mountain snow hushes the tall "
        "dark panes while oak coals glow warm in the grate and the rest of the house sleeps "
        "quietly below. Setting my dark jacket neatly across the oak chair and crossing "
        "slowly to unshielded Clara beside the hearth, I cup her warm face gently between "
        "both palms, brush my thumb along her lower lip in unhurried restraint, and murmur "
        "quietly that for the first time in a hundred and sixty-two years I have nothing "
        "left to outrun, nothing left to hide, and nowhere on earth I would rather stay "
        "when midnight strikes."
    )
    beat_124 = {
        "turn_metadata": {
            "beat_id": 124,
            "scene_title": "After the Ledger Closes",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2026-12-07T22:50:00Z",
            "in_world_day_label": "Monday, Dec 7, 2026 | 10:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from 2026-12-07T20:15:00Z to 2026-12-07T22:50:00Z; grounded inside Halvorsen Manor's upstairs bedroom.",
            "why_cut_here": "Delivers Season 2's earned consensual adult gothic sensual sequence (strictly honoring 50% non-graphic soft-erotic literary prose—kissing, caressing, skin warmth, neck, collarbone, lips, breath, restraint, and chosen vulnerability—paired with 50% crisp HBO FADE TO BLACK cutting directly into Tuesday morning's December 8 sunlight and Delacroix's pre-dawn defection!). Zero rolling lexicon tics, zero stock clichés.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want one wholly unguarded, unhurried hour together before December 7 ends, honoring sixty-four beats of zero-compulsion restraint and mutual sovereignty without a single shadow of control or haste.",
                    "what_if_they_fail": "Letting coastal storms or old cynical armor bleed into tonight robs their victory of the ordinary human intimacy they actually fought for.",
                    "why_now": "10:50 PM Monday, Dec 7: seventy minutes before the midnight date that drove all of Season 2 passes peacefully into history.",
                },
                "value_charge_flip": "midnight_dec_7: looming_guillotine -> chosen_firelit_sanctuary",
                "active_opposition_and_clock": "Outside snowbound windows, Victor Delacroix is already plotting his pre-dawn flight south and Bayshore Maritime Holdings looms east—yet inside this room tonight belongs entirely to them.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After winning an entire multi-state federal siege with zero compelled minds, Damian and unshielded Clara finally stand face-to-face without a ticking legal axe between them—proving chosen vulnerability outlasts every immortal shortcut.",
            "pressure_and_dilemma": "Embracing complete stillness and unshielded closeness tonight knowing morning will still bring Charleston and Nassau back to their doorstep.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains completely unshielded by free choice (`vervain_protected: false`), her locket resting peacefully down in Vault Two.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "The Unshielded Threshold Covenant shines at peak adult parity: zero coercion across all 64 Season 2 beats, complete chosen closeness and tender restraint.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Permanently ratified earlier today; Halvorsen Manor stands secure through midnight and beyond.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian won an entire six-state federal siege without forcing a single human mind, counter-initialed Nathaniel Hargrave's 1864 truth without vanity, and meets her now with steady, patient hands",
                        "Charleston and Bayshore Maritime Holdings will still wait in daylight tomorrow—which makes claiming tonight unhurriedly all the sweeter",
                    ],
                    "falsely_believes": [
                        "None; she meets Damian wholly clear-eyed, warm, and sovereign"
                    ],
                    "hides": [
                        "Deep luminous desire mixed with quiet wonder at how completely this old stone house feels like home"
                    ],
                    "must_not_know": [
                        "That Victor Delacroix is quietly checking out of the Blue Ridge Inn tonight ahead of his pre-dawn drive south"
                    ],
                },
            },
            "cause_and_effect": "Beat 123 (Honest farewell with Vivienne on the snow-lit portico) -> Because midnight December 7 now holds zero threat and sixty-four beats of zero-compulsion restraint proved their bond beyond doubt -> Damian and unshielded Clara meet in firelit adult sensual parity before fading cleanly to black into Tuesday morning's December 8 sunlight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver breathless romance-novel dialogue or dissolve passively.",
                    "original_chosen_reaction": "Tease him softly once about sixty-four days without a single forced mind before guiding his warm palms smoothly down her waist, kissing him with unhurried sensual certainty, and savoring his lips tracing gently along her jaw, neck, and collarbone in firelit restraint.",
                    "new_light_reframe": "Balances HBO adult sensuality with Clara's dry wit and unmistakable adult parity.",
                    "voice_fingerprint_check": "Warm, incisive, unhurried Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every last vestige of old restless control melting into patient, devoted tactile presence beside unshielded Clara.",
                    "whole_life_pressure": "Seventy minutes until December 8 dawns on a permanently ratified home.",
                    "sensory_perceptions": {
                        "sight": "Amber hearth glow softening Clara's dark knit sweater sliding off her shoulder, snow drifting silently past tall glass, and her steady dark eyes looking straight into his.",
                        "hearing": "Soft oak coals popping low in the grate and Clara's warm unhurried breath brushing close along his neck.",
                        "touch_and_kinesthetics": "Warmth of her skin beneath his slow palms, the soft curve of her collarbone and throat against his lips, and her fingers laced lightly through the dark hair at his nape.",
                        "smell": "Cedar woodsmoke, warm wool, clean rain-soap, and winter linen.",
                        "taste": "Warmth of her kiss.",
                    },
                    "triggered_memories": [
                        "Remembering Beat 12 when he first set aside a century of sarcastic armor to meet Clara without a single trick."
                    ],
                    "emotions": {
                        "surface_emotion": "Unhurried, tender restraint",
                        "hidden_underlying_emotion": "Complete anchored devotion choosing this exact ordinary, luminous warmth over every hollow thrill he ever chased",
                    },
                    "needs": ["Hold Clara close in unhurried sensual calm as midnight December 7 passes quietly"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total unshielded ease letting sixty-four days of tension dissolve into warm, unhurried physical closeness.",
                    "whole_life_pressure": "Morning brings Eleanor Marsh's farewell briefing and Vault Two cataloging—both can wait until sunrise.",
                    "sensory_perceptions": {
                        "sight": "Firelight tracing the dark line of Damian's jaw and steady dark eyes utterly present in hers.",
                        "hearing": "Heavy snow hushing Main Street far down the hill and quiet breath sharing the pillow.",
                        "touch_and_kinesthetics": "His slow palms warming her ribs and waist, lips lingering unhurriedly along her neck and collarbone with patient restraint.",
                        "smell": "Cedar firelight, clean wool, and warm skin.",
                        "taste": "Soft warmth of his mouth.",
                    },
                    "triggered_memories": ["Setting her brass locket onto his library desk in Beat 17 betting everything on free will."],
                    "emotions": {
                        "surface_emotion": "Luminous, unhurried desire",
                        "hidden_underlying_emotion": "Deep quiet certainty that choosing him unshielded was the truest decision of her life",
                    },
                    "needs": ["Savor unhurried firelit closeness, warm skin, and steady chosen parity until morning arrives"],
                    "intentions": "Draw Damian close across the linen with playful warmth and slow sensual confidence.",
                    "internal_monologue": "Sixty-four days without a single forced mind, Grant Whitaker in federal cuffs, Vivienne leaving as an equal, and seventy minutes left on a midnight clock that belongs solely to us. Stay right here with me, Damian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold Charleston survival instinct refusing to sit passively inside Eleanor Marsh's 90-day Palmetto receivership trap.",
                    "whole_life_pressure": "Three hours ahead of the winter snowstorm clearing south down Interstate 81 toward South Carolina.",
                    "sensory_perceptions": {
                        "sight": "Two leather suitcases clicking shut inside his darkened Blue Ridge Inn suite.",
                        "hearing": "His Charleston maritime partner confirming emergency southern injunction filings are ready for dawn.",
                        "touch_and_kinesthetics": "Chilled brass room key dropping cleanly onto the oak bureau.",
                        "smell": "Cold winter draft and dry sherry.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Seeing `B.M.H., Nassau Ledger IV` glow under ultraviolet light this morning and knowing Bayshore will cut off any coastal house that cooperates with Baltimore."],
                    "emotions": {
                        "surface_emotion": "Cold, decisive ruthlessness",
                        "hidden_underlying_emotion": "Urgent dread knowing he must lock Charleston Wharf 14 before Bayshore's emissary lands",
                    },
                    "needs": ["Slip out of Bramwell County before dawn without signing Marsh's 90-day receivership stipulation"],
                    "intentions": "Depart silently for Charleston tonight and rally southern coastal counsel against Baltimore.",
                    "internal_monologue": "Let Bramwell Crossing toast its mountain victory tonight. By the time Eleanor Marsh notices my suite key on the desk at dawn, Charleston Wharf Fourteen will be locked behind a southern injunction and Savannah will have my call waiting.",
                    "offscreen_activity": "Checks out silently from the Blue Ridge Inn leaving his 90-day Palmetto receivership stipulation unsigned and departs south in snow toward Charleston.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Heavy December snow hushes the tall dark panes while warm oak coals glow low in the grate. CLARA turns smoothly into Damian's cupped palms, unshielded and radiant, resting both hands lightly against his dark shirt collar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "deeply_grounded_restraint_and_desire -> unhurried_devoted_stillness",
                    },
                    "Damian meets unshielded Clara in complete patient restraint and chosen presence seventy minutes before December 7 midnight passes harmlessly",
                )
                + "\n\n"
                "CLARA\n"
                "Sixty-four days without forcing a single human mind, Mr. Halvorsen, counter-initialing your own eighteen sixty-four ledger in front of Cape May, and not even a tremor of old parlor swagger left to hide behind. Honestly, if you keep setting standards this high, I may have to retire my archivist skepticism permanently. Come closer; seventy minutes left on December seventh, and tonight neither Baltimore nor Charleston gets one second inside this door.\n\n"
                "She lifts her chin slowly, her fingers sliding gently into the dark hair at his nape as her lips meet his in a long, unhurried kiss brimming with quiet heat and chosen certainty. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "anchored_firelit_intimacy -> sovereign_luminous_closeness",
                    },
                    "Unshielded Clara embraces unhurried consensual intimacy on complete equal footing after closing Season 2's midnight clock",
                )
                + "\n\n"
                "CLARA\n"
                "Slow, Damian. Keep your hands warm right along my waist while this dark wool slips off my shoulder. No borrowed charm, no locked thresholds, no brass locket resting cold between us, nothing left except steady breath, warm skin, and every honest mile we walked to earn this room. Feel how calm my pulse stays right under your fingertips.\n\n"
                "Amber hearth light glides across soft linen as Damian's mouth traces gently from her lips along the warm curve of her jaw down to the hollow of her throat and collarbone. Every caress lingers in patient, devoted restraint while her breath warms his neck and her palms slide slowly along his ribs.\n\n"
                "CLARA\n"
                "Right there. Stay completely still against me while the snow settles outside and midnight ticks past without a single alarm. You spent a hundred sixty-two years thinking survival meant staying sharp behind iron gates; tonight let your hands stay gentle, let your lips linger along my neck, and rest here where nobody asks you to perform. Tomorrow morning belongs to Charleston, Nassau, and whatever spring drags up from the coast; right now, skin warm against yours, every lock in this house is open and I choose you wholly.\n\n"
                "Her mouth finds his again in slow, deep warmth, firelight softening the line of her neck and throat as his hand cups her cheek gently and draws her close across the dark linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "December 7 midnight passes silently in firelit peace—while down on Main Street, Victor Delacroix quietly abandons the Blue Ridge Inn without signing Eleanor Marsh's 90-day Palmetto receivership stipulation. Morning sunlight on Tuesday, December 8 brings the first crisp wind of Season 3.",
            "prompt": "Fast-forward nine hours and thirty minutes straight out of fade-to-black into bright snow-reflected Tuesday morning sunlight at 8:20 AM inside Halvorsen Manor's sunroom as unshielded Clara pours hot coffee wearing Damian's charcoal linen shirt and Eleanor Marsh arrives up the gravel drive with Margaret Fenwick and urgent dawn news from the Blue Ridge Inn.",
        },
    }

    return [
        (move_121, beat_121),
        (move_122, beat_122),
        (move_123, beat_123),
        (move_124, beat_124),
    ]


def _build_chunk_10_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 125-128 (December Eighth Sunlight, The Sixth Harbor and the Nassau Cipher, Waterworks Snow and an Honest Wage, Snow, Bourbon, and an Unsealed Threshold)."""

    # =========================================================================
    # BEAT 125: December Eighth Sunlight (Tuesday, Dec 8, 2026 | 8:20 AM)
    # =========================================================================
    move_125 = (
        "Nine hours and thirty minutes later at eight-twenty Tuesday morning straight out "
        "of midnight stillness into bright snow-reflected December eighth sunlight inside "
        "Halvorsen Manor's sunroom, I set two steaming mugs of black coffee cleanly beside "
        "fresh Tuesday copies of the Bramwell Chronicle as unshielded Clara leans comfortably "
        "against the oak table wearing my charcoal linen shirt with rolled cuffs while "
        "Henrik tightens a loose brass window latch calmly without a word about his scarred "
        "shoulder. Watching Eleanor Marsh's dark sedan crunch up the plowed gravel drive "
        "ahead of Annapolis's Margaret Fenwick and Cape May's Thomas Okafor, I step easily "
        "to the open glass door and ask Marsh mildly whether Baltimore's Chief Registrar "
        "came up the hill for breakfast or because Victor Delacroix bolted south before sunrise."
    )
    beat_125 = {
        "turn_metadata": {
            "beat_id": 125,
            "scene_title": "December Eighth Sunlight",
            "location_id": "loc_halvorsen_manor_sunroom",
            "in_world_timestamp": "2026-12-08T08:20:00Z",
            "in_world_day_label": "Tuesday, Dec 8, 2026 | 8:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 30 minutes",
            "calendar_check": "Advances monotonically +9h 30m from Monday 2026-12-07T22:50:00Z to Tuesday 2026-12-08T08:20:00Z; December 7 midnight passed cleanly with permanent charter ratified.",
            "why_cut_here": "Executes the crisp HBO morning-after cut straight out of Beat 124's FADE TO BLACK: bright December 8 sunlight, Clara in Damian's charcoal linen shirt (callback to Season 1 Beat 13!), Henrik repairing ordinary brass hardware, and Eleanor Marsh + Margaret Fenwick arriving with the first sharp shock of Season 3—Victor Delacroix abandoned the Blue Ridge Inn before dawn without signing the 90-day Palmetto receivership stipulation, and Charleston lawyers just filed an emergency southern injunction sealing Charleston Wharf 14!",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh and Margaret Fenwick want Damian, Clara, and Julian Brooks to convene in the library immediately after discovering both Delacroix's pre-dawn flight AND an encrypted diplomatic wire hitting Baltimore overnight from Nassau; Clara wants five peaceful daylight minutes to savor December 8 before the coast pulls them back in.",
                    "what_if_they_fail": "If Charleston splits Savannah and St. Michaels off into a rival southern covenant before Baltimore responds, the seven-charter Seaboard compact fractures permanently.",
                    "why_now": "8:20 AM Tuesday, Dec 8: first morning past midnight sunset, right before Fenwick and Okafor depart east.",
                },
                "value_charge_flip": "morning_after_calm: unhurried_daylight_peace -> crisp_horizon_warning",
                "active_opposition_and_clock": "Victor Delacroix's pre-dawn flight + Charleston Wharf 14 injunction + overnight wire from Bayshore Maritime Holdings of Nassau awaiting inside Marsh's leather portfolio.",
                "someone_behaves_badly": "Margaret Fenwick catches sight of Clara pouring coffee in Damian's oversized charcoal linen shirt, raises one dry Annapolis eyebrow without softening a hair, and remarks tartly that she is relieved Bramwell's permanent sanctuary survived midnight because Charleston just declared coastal civil war.",
            },
            "core_problem": "December 7 midnight is safely behind them and Bramwell Crossing stands sovereign, yet winning in Virginia shook loose an older southern and transatlantic fault line reaching from Charleston straight to Nassau.",
            "pressure_and_dilemma": "They earned every right to close their doors and enjoy a quiet mountain winter—yet letting Charleston fracture the Seaboard or letting Nassau claim the Fourth Seal's underside plate puts Bramwell right back in the crosshairs by spring.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active; Clara greets Tuesday morning wholly unshielded in Damian's linen shirt beside vervain-steeped Marsh, Fenwick, and Okafor.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule active; peaceful morning-after ease with zero coercion anywhere in the house.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule ratified permanently past December 7 midnight.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Victor Delacroix left his suite key on the Blue Ridge Inn desk at 4:10 AM with the 90-day Palmetto receivership stipulation unsigned, and Charleston maritime counsel filed an emergency South Carolina injunction locking Wharf 14 at 7:00 AM",
                        "At 6:15 AM her reinstated Baltimore Registry terminal received an encrypted diplomatic wire from Bayshore Maritime Holdings of Nassau citing `Nassau Ledger IV` and demanding custody of the Fourth Seal box's underside brass plate within thirty days",
                    ],
                    "falsely_believes": [
                        "None; she brought Fenwick, Okafor, and Julian Brooks straight up the hill to lay both shocks plainly on the library table"
                    ],
                    "hides": [
                        "Quiet steady gratitude noticing how grounded and formidable Damian and Clara look together in daylight"
                    ],
                    "must_not_know": [
                        "Which specific southern custodian Delacroix called first while driving south on I-81"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Midnight December 7 passed cleanly without a single alarm, Isabel's Tuesday front page put Dominion's arrest across four states, and Vivienne drove east safely before sunrise",
                        "Delacroix fled south and Marsh brought urgent news up the gravel drive",
                    ],
                    "falsely_believes": [
                        "Delacroix's flight is mainly a stubborn Charleston legal stall"
                    ],
                    "hides": [
                        "Warm amused delight catching Margaret Fenwick's dry Annapolis eyebrow over Damian's rolled linen cuffs"
                    ],
                    "must_not_know": [
                        "That Bayshore Maritime Holdings already wired Baltimore demanding the Fourth Seal box's underside plate within thirty days"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Charleston filed its Wharf 14 injunction at 7:00 AM and Delacroix's lawyers already reached out to St. Michaels's Owen Gallagher and Savannah's Lydia Brennan before breakfast",
                        "Bramwell Crossing survived midnight cleanly and now holds real moral weight across the northern charters",
                    ],
                    "falsely_believes": [
                        "None; she is already mapping out Annapolis and Cape May's winter defense"
                    ],
                    "hides": [
                        "Rare, dry affection watching Clara Reid answer her raised eyebrow with total unbothered grace"
                    ],
                    "must_not_know": [
                        "Full contents of Julian Brooks's coral-lime iron-gall lab report until the 11:10 AM library briefing"
                    ],
                },
            },
            "cause_and_effect": "Beat 124 (Uncoerced firelit closeness fading to black before midnight Dec 7) -> Because December 8 dawns cleanly with Halvorsen Manor's permanent charter safe while Delacroix flees south locking Charleston Wharf 14 and Bayshore Maritime Holdings wires Baltimore overnight -> Marsh, Fenwick, and Okafor drive straight up the snowy hill to convene one clear-eyed winter briefing inside Halvorsen Manor's library.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Deliver a solemn warning speech about dark clouds gathering.",
                    "original_chosen_reaction": "Clock Clara's rolled charcoal linen cuffs with one razor-dry Maryland eyebrow, accept a mug of Henrik's strong coffee, and announce briskly that Victor Delacroix skipped town at four-ten AM leaving Charleston's harbor locked behind a southern injunction.",
                    "new_light_reframe": "Blends Season 1 Beat 13's warm morning-after echo straight into sharp Season 3 political realism.",
                    "voice_fingerprint_check": "Dry, incisive former state senator cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Blush awkwardly at being seen in Damian's shirt.",
                    "original_chosen_reaction": "Pour Margaret Fenwick a hot mug with complete unruffled grace, remind her wryly that December seventh expired eight hours ago, and invite all three coastal custodians straight into the library once she pulls on a wool sweater.",
                    "new_light_reframe": "Showcases Clara's effortless, earned sovereignty.",
                    "voice_fingerprint_check": "Poised, dryly amused archivist voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unbothered morning warmth meeting winter daylight beside Clara before his strategic mind clicks cleanly onto Charleston and Nassau.",
                    "whole_life_pressure": "Three coastal custodians standing on his snow-bright threshold with two fresh winter crises.",
                    "sensory_perceptions": {
                        "sight": "Bright snow glare flashing off clean sunroom glass, Tuesday's Chronicle headline bold beside hot coffee mugs, Clara relaxed in his rolled charcoal shirt, and Fenwick's crisp wool coat on the porch.",
                        "hearing": "Henrik's brass screwdriver clicking the repaired window latch snug and sedan tires crunching snow outside.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting steady in his palm.",
                        "smell": "Fresh roasted coffee, toast, crisp winter air, and beeswax.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": [
                        "Waking to bright morning sunlight in Season 1 Beat 13 with Clara wearing this exact charcoal linen shirt while county alerts broke."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, dry morning ease",
                        "hidden_underlying_emotion": "Steady amused pride seeing Clara meet Senator Fenwick completely unbothered, alongside sharp readiness for Marsh's briefing",
                    },
                    "needs": ["Welcome Marsh, Fenwick, and Okafor inside and hear the full Charleston and Nassau picture cleanly in the library"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep rested contentment grounding every word after a full quiet night past midnight December 7.",
                    "whole_life_pressure": "Vault Two cataloging waits at 1:00 PM, plus checking in on Mayor Odom's waterworks stakes along Mill Creek.",
                    "sensory_perceptions": {
                        "sight": "Tuesday's bold Bramwell Chronicle headline beside steaming mugs and Margaret Fenwick stepping cleanly across the sunlit threshold.",
                        "hearing": "Thomas Okafor stamping snow off his boots on the stone step.",
                        "touch_and_kinesthetics": "Soft warm charcoal linen loose around her wrists.",
                        "smell": "Fresh coffee and bright mountain frost.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Pouring coffee in this same sunroom after Season 1's Sunday bridge victory."],
                    "emotions": {
                        "surface_emotion": "Radiant, dry morning poise",
                        "hidden_underlying_emotion": "Quiet exhilaration knowing Halvorsen Manor survived midnight whole and unbought",
                    },
                    "needs": ["Greet the coastal custodians graciously and learn exactly what Victor Delacroix pulled before sunrise"],
                    "intentions": "Answer Fenwick's dry glance without blinking and call everyone to the library at eleven once Julian Brooks arrives.",
                    "internal_monologue": "Go ahead and raise that Annapolis eyebrow at Damian's shirt, Senator. Midnight passed eight hours ago, our charter stands permanent, and now let us see what Victor Delacroix ran south to hide.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "entity_type": "human",
                    "unconscious_effects": "Dry legislative humor surfacing effortlessly beside sharp coastal realism.",
                    "whole_life_pressure": "Five-hour winter drive east to Annapolis this afternoon once they align on Charleston.",
                    "sensory_perceptions": {
                        "sight": "Clara wholly unbothered in rolled charcoal linen pouring strong black coffee beside Henrik's neatly repaired brass window latch.",
                        "hearing": "Eleanor Marsh slipping her encrypted overnight Baltimore printout out of her leather valise.",
                        "touch_and_kinesthetics": "Warm ceramic mug thawing her chilled gloves.",
                        "smell": "Fresh coffee and crisp pine snow.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Dismissing them as a mountain romance four days ago before watching them defeat Grant Whitaker clean."],
                    "emotions": {
                        "surface_emotion": "Dry, crisp Annapolis poise",
                        "hidden_underlying_emotion": "Genuine respect realizing this house is built on far sturdier stone than she ever credited",
                    },
                    "needs": ["Deliver the Charleston Wharf 14 injunction update plainly and review Marsh's overnight Nassau wire"],
                    "intentions": "Report Delacroix's 4:10 AM exit and Charleston's 7:00 AM filing straight over coffee.",
                    "internal_monologue": "I called it a mountain romance Friday night, and Tuesday morning they are pouring coffee over a permanently ratified charter while Grant Whitaker sleeps in federal custody. Now let us talk about Charleston.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Reinstated institutional vigor sharp and clear after one proper night of sleep.",
                    "whole_life_pressure": "Thirty-day diplomatic ultimatum from Bayshore Maritime Holdings already burning inside her leather valise.",
                    "sensory_perceptions": {
                        "sight": "Morning sun glinting off white snow across Mill Creek and Henrik setting down his small brass screwdriver calmly.",
                        "hearing": "Clara promising to dress and join them in the library once Brooks arrives with his UV prints.",
                        "touch_and_kinesthetics": "Heavy folded Baltimore wire copy stiff inside her coat pocket.",
                        "smell": "Coffee, cedar, and crisp snow.",
                        "taste": "Hot black tea.",
                    },
                    "triggered_memories": ["Reading Bayshore's 6:15 AM encrypted diplomatic notice on her reinstated Baltimore terminal."],
                    "emotions": {
                        "surface_emotion": "Crisp, commanding calm",
                        "hidden_underlying_emotion": "Steely resolve preparing the four northern charters for a much larger Atlantic chessboard",
                    },
                    "needs": ["Convene Clara, Damian, Henrik, Fenwick, Okafor, and Julian Brooks in the library cleanly to lay out both Charleston and Nassau"],
                    "intentions": "Confirm Delacroix's pre-dawn flight and flag the overnight Nassau wire for the 11:10 AM library table.",
                    "internal_monologue": "Enjoy your sunlit coffee for one hour, Clara Reid; you earned it. At eleven sharp we put both Charleston's schism and Bayshore Maritime Holdings' thirty-day Nassau notice squarely onto the oak table.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR SUNROOM - MORNING\n\n"
                "Snowlight floods the sunroom. Unshielded CLARA wears Damian's rolled charcoal linen shirt beside Tuesday's Chronicle as HENRIK secures a brass latch and ELEANOR MARSH enters ahead of MARGARET FENWICK and THOMAS OKAFOR. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "halvorsen_manor_sunroom",
                        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket",
                        "emotional": "sovereign_luminous_closeness -> warm_sunlit_morning_poise",
                    },
                    "Clara greets Tuesday morning Dec 8 relaxed and unshielded past midnight wearing Damian's charcoal linen shirt",
                )
                + "\n\n"
                "MARGARET FENWICK\n"
                "Good morning, Archivist Reid; glad to see Bramwell's permanent sanctuary survived December seventh intact, rolled linen cuffs and all. Pour me a full cup of Henrik's coffee, please, because Victor Delacroix slipped out of the Blue Ridge Inn at four-ten AM leaving our ninety-day Palmetto receivership stipulation unsigned on his bureau, and his Charleston maritime attorneys filed an emergency South Carolina injunction sealing Charleston Wharf Fourteen at seven sharp.\n\n"
                "CLARA pours Fenwick's mug with unruffled grace, smiling lightly across the steam.\n\n"
                "CLARA\n"
                "Four-ten AM in mountain snow? Nothing broadcasts a spotless maritime conscience quite like fleeing across a state line before sunrise, Senator. Take the warm oak chair beside the sunlit panes; Henrik just fixed that brass draft latch, and Vivienne made it clear past Goochland line an hour ago.\n\n"
                "HENRIK sets his small brass screwdriver neatly on the sill, dry and steady.\n\n"
                "HENRIK\n"
                "We saw Victor's empty chair at eleven-thirty yesterday, Margaret. A man who admits fourteen million dollars of offshore refinancing under federal oath does not pack his luggage in a blizzard just to save hotel fees. Who did Charleston call first?\n\n"
                "THOMAS OKAFOR\n"
                "Before seven-thirty this morning, Delacroix's Charleston partner already placed private calls straight to St. Michaels and Savannah floating a separate southern coastal compact outside Baltimore's Registry. Owen Gallagher sounded tempted; Lydia Brennan hung up once, though her own Savannah trustees are nervous.\n\n"
                "ELEANOR MARSH taps a crisp folded Baltimore diplomatic printout resting inside her leather valise, wholly composed.\n\n"
                "ELEANOR MARSH\n"
                "And Charleston's schism is only half of why we drove up your hill, Damian. At six-fifteen AM, my newly reinstated Baltimore terminal received an encrypted diplomatic wire from Bayshore Maritime Holdings of Nassau citing Nassau Ledger Four directly. Finish your coffee and put on a wool sweater, Clara; Julian Brooks and Isabel arrive at eleven with the magnified ultraviolet prints, and we need all six of us around your library table before noon."
            )
        },
        "player_handoff": {
            "active_dilemma": "December 8 sunlight arrives with Bramwell Crossing permanently safe at home—yet Victor Delacroix bolted south locking Charleston Wharf 14 while courting Savannah and St. Michaels, AND Bayshore Maritime Holdings of Nassau just wired Eleanor Marsh's Baltimore desk overnight over `Nassau Ledger IV`!",
            "prompt": "Fast-forward two hours and fifty minutes to 11:10 AM inside Halvorsen Manor's sunlit library as Eleanor Marsh, Margaret Fenwick, Thomas Okafor, Julian Brooks, and Isabel lay both Season 3 triggers—Charleston's 60-day Palmetto Schism and Bayshore Maritime Holdings' 30-day Nassau Sixth Seal ultimatum—cleanly onto the oak table.",
        },
    }

    # =========================================================================
    # BEAT 126: The Sixth Harbor and the Nassau Cipher (Tuesday, Dec 8, 2026 | 11:10 AM)
    # =========================================================================
    move_126 = (
        "Two hours and fifty minutes later at eleven-ten Tuesday morning inside Halvorsen "
        "Manor's sunlit library with snow bright across the tall panes, I stand quietly "
        "behind the long oak table beside Henrik and unshielded Clara while Eleanor Marsh "
        "flattens Bayshore Maritime Holdings' encrypted Nassau wire directly beside Julian "
        "Brooks's magnified coral-lime ultraviolet scan and Isabel's Charleston Wharf "
        "Fourteen injunction copy. Meeting Margaret Fenwick's and Thomas Okafor's sharp "
        "gazes across the map of the Eastern Seaboard, I tell Marsh calmly that Bramwell "
        "Crossing will not let Charleston fracture the coast or surrender the Fourth Seal "
        "plate to an offshore lender, and ask her plainly what exact deadlines we now carry "
        "into winter."
    )
    beat_126 = {
        "turn_metadata": {
            "beat_id": 126,
            "scene_title": "The Sixth Harbor and the Nassau Cipher",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-08T11:10:00Z",
            "in_world_day_label": "Tuesday, Dec 8, 2026 | 11:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 50 minutes",
            "calendar_check": "Advances monotonically +2h 50m from 2026-12-08T08:20:00Z to 2026-12-08T11:10:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Formally plants Season 3's TWO crisp, grounded conditional triggers cleanly via inline `{\"state_change\": ...}` (`trg_palmetto_charleston_schism_ledger` AND `trg_fifth_seal_nassau_provenance`)! Every Season 2 threat stays irreversibly settled while two concrete, earned, high-stakes Atlantic hooks draw Bramwell Crossing, Baltimore, Annapolis, Cape May, and Isabel's independent regional bureau into Season 3 on their own sovereign terms.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh, Margaret Fenwick, and Julian Brooks want Bramwell Crossing's clear-eyed partnership on two looming Atlantic clocks: Charleston's 60-day Southern Seaboard Schism and Bayshore Maritime Holdings' 30-day demand over the unredeemed 1864 Sixth Counterpart Seal in Nassau; Isabel wants full press access to both offshore trails with zero editorial strings.",
                    "what_if_they_fail": "If Delacroix pulls Savannah and St. Michaels out of Baltimore's Registry OR Bayshore's emissary enforces an unredeemed 1864 offshore maritime claim across all seven charters, coastal sanctuary governance splinters into rival armed factions.",
                    "why_now": "11:10 AM Tuesday, Dec 8: Fenwick, Okafor, and Marsh depart east at noon, setting the exact winter alliance terms before roads clear.",
                },
                "value_charge_flip": "season_2_victory: closed_mountain_sanctuary -> sovereign_atlantic_launchpad",
                "active_opposition_and_clock": "NEW 60-day Charleston Schism ultimatum (`trg_palmetto_charleston_schism_ledger`) + NEW 30-day Bayshore Maritime Holdings Sixth Seal audit ultimatum (`trg_fifth_seal_nassau_provenance`).",
                "someone_behaves_badly": "Isabel cuts cleanly across Margaret Fenwick's reflex request to keep Bayshore Maritime Holdings' diplomatic wire strictly 'within Registry channels,' snapping that she already holds Charleston's corporate registry hit and prints verified public-interest banking stories when her sources confirm them—not when former senators clear them.",
            },
            "core_problem": "Defeating Grant Whitaker cleanly in open court proved Dominion Clearinghouse was only a domestic broker; the true 1864 coastal schism in Charleston and the unredeemed Sixth Seal in Nassau just entered daylight.",
            "pressure_and_dilemma": "Entering Season 3 means carrying Clause Four's strict zero-compulsion discipline beyond Bramwell's mountain border onto hostile coastal and offshore turf where every rival carries hereditary vervain and offshore maritime law.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active; Marsh confirms Bayshore Maritime Holdings' offshore emissary will arrive strictly vervain-steeped and legally insulated.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule active; Damian and Clara commit to carrying zero-compulsion stewardship into any future coastal reckoning.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule permanently ratified at home—giving Bramwell Crossing unshakeable moral standing as Charleston fractures.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Baltimore's Registry just served Charleston a formal 60-day ultimatum to produce its unbroken 1864 Palmetto Exchange Bank trust ledgers or face coastal expulsion, while Delacroix actively lobbies Savannah and St. Michaels",
                        "Bayshore Maritime Holdings of Nassau wired Baltimore claiming title to an unredeemed 1864 Sixth Counterpart Seal (`Nassau Ledger IV`) and dispatching a private transatlantic emissary within 30 days to inspect the Fourth Seal box's brass underside plate",
                    ],
                    "falsely_believes": [
                        "Savannah's Lydia Brennan will hold firm against Delacroix's southern coalition pitch without much strain"
                    ],
                    "hides": [
                        "Sharp quiet relief knowing Damian, Clara, Henrik, and Julian Brooks stand firmly at her flank entering January"
                    ],
                    "must_not_know": [
                        "The identity of Bayshore Maritime Holdings' arriving transatlantic emissary"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "His coral-lime UV analysis proves Bayshore's 1864 English iron-gall stamp was applied minutes after Horace Whitaker's waiver, meaning an offshore Bayshore representative stood physically inside Virginia in December 1864",
                        "Preserving the Fourth Seal box's underside brass plate intact in dual custody is essential before Bayshore's emissary lands",
                    ],
                    "falsely_believes": [
                        "None; his forensic timeline is rock-solid"
                    ],
                    "hides": [
                        "Steady quiet courage stepping into Baltimore's Chief Conservation Chemist chair knowing real danger comes with the title"
                    ],
                    "must_not_know": [
                        "Whether Bayshore's emissary is human or centuries-old"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Bayshore Maritime Holdings controls maritime wharf syndicates from Nassau to Charleston and refuses to let Senator Fenwick muzzle her regional investigative bureau",
                        "She is booking her own independent Charleston reporting run for January once winter roads settle",
                    ],
                    "falsely_believes": [
                        "Bayshore is purely a centuries-old offshore shipping and banking oligarchy"
                    ],
                    "hides": [
                        "Electric investigative ambition knowing her new Atlantic bureau just landed the story of a lifetime"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the coastal custodians or Bayshore's emissary"
                    ],
                },
            },
            "cause_and_effect": "Beat 125 (Marsh and Fenwick brought dawn news of Delacroix's flight and Bayshore's wire) -> Because Marsh, Fenwick, Brooks, and Isabel lay out both coastal clocks across Halvorsen Manor's library table -> Season 3's two crisp grounded triggers (`trg_palmetto_charleston_schism_ledger` and `trg_fifth_seal_nassau_provenance`) lock actively into the world ledger while Bramwell Crossing's permanent home sanctuary remains untouched.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Agree politely to hold her story to help Marsh's strategy.",
                    "original_chosen_reaction": "Shut Margaret Fenwick down flat the second the former senator mentions 'keeping Bayshore inside Registry channels,' reminding the whole table that she reports to four Atlantic editors and her readers—never to coastal committees.",
                    "new_light_reframe": "Reinforces Isabel's unbought Season 1->2->3 identity cleanly.",
                    "voice_fingerprint_check": "Sharp, unapologetic investigative bureau chief cadence.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Argue angrily with Isabel over secrecy.",
                    "original_chosen_reaction": "Signal Fenwick quietly to stand down, acknowledge Isabel's independence with dry respect, and lay out the exact 60-day Charleston and 30-day Nassau clocks cleanly like a general briefing equal allies.",
                    "new_light_reframe": "Shows Marsh's growth across Season 2: trusting open daylight and uncoerced allies instead of old Baltimore secrecy.",
                    "voice_fingerprint_check": "Crisp, authoritative Baltimore Registry voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor strategic clarity sizing up two concrete Atlantic horizons without losing an ounce of his grounded home stillness.",
                    "whole_life_pressure": "Knowing Bramwell Crossing stays permanently secure while January will call them east toward Charleston and Nassau.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight falling across an Eastern Seaboard maritime chart, Bayshore's crisp encrypted Nassau printout, and Brooks's glowing coral-lime UV proof.",
                        "hearing": "Isabel pushing back sharply against Fenwick's secrecy reflex while Thomas Okafor chuckles softly.",
                        "touch_and_kinesthetics": "Warm oak table edge smooth beneath his steady open palm beside unshielded Clara.",
                        "smell": "Beeswax, hot coffee, old maps, and winter wool.",
                        "taste": "Clean coffee.",
                    },
                    "triggered_memories": [
                        "Realizing a month ago his entire horizon stopped at Mill Creek, and now seven coastal charters look to Bramwell Crossing as their benchmark."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unhurried readiness",
                        "hidden_underlying_emotion": "Quiet grounded confidence knowing honest allies and zero compulsion can cross any border",
                    },
                    "needs": ["Lock the exact 60-day Charleston and 30-day Nassau terms cleanly before the coastal guests depart"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran Registry poise absorbing Bayshore's 30-day emissary notice with cold steady precision.",
                    "whole_life_pressure": "Returning to Baltimore this afternoon to secure the Registry's master vaults before Bayshore's emissary wires a landing date.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid's calm unshielded eyes tracking every line of Bayshore's diplomatic cable beside Henrik and Damian.",
                        "hearing": "Julian Brooks confirming the coral-lime ink chronology cleanly.",
                        "touch_and_kinesthetics": "Leather portfolio snapping shut over both new Atlantic case files.",
                        "smell": "Woodsmoke, ink, and crisp mountain light.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Hearing Grant Whitaker's parting courtroom warning yesterday morning about who really owns the 1864 Sixth Seal."],
                    "emotions": {
                        "surface_emotion": "Glacial strategic command",
                        "hidden_underlying_emotion": "Deep quiet gratitude knowing Bramwell Crossing stands solidly beside Baltimore",
                    },
                    "needs": ["Establish clear 60-day Charleston and 30-day Nassau coordination before heading east"],
                    "intentions": "State both deadlines plainly and honor Isabel's independent press line.",
                    "internal_monologue": "Sixty days on Charleston's Palmetto ledger and thirty days until Bayshore Maritime Holdings sends its Nassau emissary north over the unredeemed Sixth Seal. Let Margaret grumble about reporters; honest sunlight beat Dominion, and honest sunlight will meet Nassau too.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Instant editorial reflexes firing the second a former state senator suggests keeping corporate banking cables quiet.",
                    "whole_life_pressure": "Filing her syndicated Tuesday evening follow-up on Palmetto Exchange Bank before dusk.",
                    "sensory_perceptions": {
                        "sight": "Margaret Fenwick pausing with startled dry respect as Eleanor Marsh waves her down.",
                        "hearing": "Julian Brooks reading the 1864 Bahamian shipping registry date cleanly.",
                        "touch_and_kinesthetics": "Steno notebook crisp beneath her ballpoint pen.",
                        "smell": "Newsprint, coffee, and winter air.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Standing on the Chronicle floor swearing nobody in Virginia or Maryland would ever edit her front page."],
                    "emotions": {
                        "surface_emotion": "Razor-bright defiance",
                        "hidden_underlying_emotion": "Pure reporter's exhilaration chasing an 1864 Atlantic money trail from Bramwell straight to Charleston and Nassau",
                    },
                    "needs": ["Keep her editorial independence absolute while verifying every public fact on Bayshore Maritime Holdings"],
                    "intentions": "Reject Fenwick's secrecy pitch cleanly and log the exact Charleston and Nassau timelines.",
                    "internal_monologue": "Keep Bayshore inside Registry channels? Not in this lifetime, Senator. Four Atlantic papers just backed my desk to follow real money wherever it runs, and right now it runs straight down Interstate ninety-five to Charleston and out to Nassau.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archivist curiosity igniting sharp at the words 'unredeemed 1864 Sixth Counterpart Seal.'",
                    "whole_life_pressure": "Keeping Bramwell Crossing's permanently ratified Vault One custody spotless before January arrives.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks's coral-lime ultraviolet enlargement glowing sharp beside the Eastern Seaboard map.",
                        "hearing": "Eleanor Marsh naming the thirty-day Nassau emissary deadline.",
                        "touch_and_kinesthetics": "Warm wool sweater sleeves steady over her folded notes.",
                        "smell": "Beeswax, paper, and sunlit oak.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Discovering Evelyn Reid's torn 1864 margin notes in Beat 29 and watching one county vault open onto an entire coastline."],
                    "emotions": {
                        "surface_emotion": "Clear-eyed, incandescent focus",
                        "hidden_underlying_emotion": "Quiet grounded pride realizing she, Damian, and Henrik will face the Atlantic completely on their own sovereign terms",
                    },
                    "needs": ["Confirm dual custody security on the Fourth Seal box's underside plate before Marsh drives east"],
                    "intentions": "Back Marsh's dual-custody security and anchor Bramwell's zero-compulsion rule into Season 3.",
                    "internal_monologue": "An unredeemed eighteen sixty-four Sixth Seal sitting offshore in Nassau, and Victor Delacroix trying to split Charleston and Savannah away from Baltimore. Fine. Bramwell Crossing is finally safe behind us; come winter, we meet them on open ground.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - MORNING\n\n"
                "Winter sun brightens the long oak table. ELEANOR MARSH lays Bayshore Maritime Holdings' encrypted Nassau wire beside JULIAN BROOKS's ultraviolet enlargement and ISABEL's Charleston Wharf Fourteen injunction copy before Damian, HENRIK, unshielded CLARA, MARGARET FENWICK, and THOMAS OKAFOR.\n\n"
                "ELEANOR MARSH\n"
                "Two concrete clocks begin today, Damian. First: Baltimore's Registry just served Victor Delacroix a formal sixty-day ultimatum requiring Charleston to produce its unbroken eighteen sixty-four Palmetto Exchange Bank maritime trust ledgers or face full Chesapeake expulsion, while Delacroix actively lobbies Savannah and St. Michaels toward a rival southern coastal covenant. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_palmetto_charleston_schism_ledger",
                    75,
                    {
                        "name": "The Charleston Palmetto Schism & 60-Day Maritime Audit",
                        "activation_status": "active",
                        "condition": "Following Victor Delacroix's pre-dawn flight and Charleston Wharf 14's emergency southern injunction, Baltimore's Registry gives Charleston 60 days to surrender unbroken 1864 Palmetto Exchange Bank maritime trust ledgers or face full coastal expulsion—while Delacroix actively courts Savannah and St. Michaels into a rival Southern Seaboard covenant.",
                        "exceptions": [
                            "Cannot disturb Bramwell Crossing's permanently ratified 1864 Sanctuary Charter, 312 ceded timber acres, or $450,000 public conservation endowment",
                            "Automatically suspends Charleston's expulsion if South Carolina banking auditors or Charleston's own harbor trustees remove Delacroix and open Wharf 14's 1864 ledgers voluntarily",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on any coastal custodian, Savannah trustee, or maritime official under permanent Clause Four discipline",
                            "All coastal custodians remain vervain-steeped; persuasion must run strictly on verified ledgers and uncoerced alliances",
                        ],
                        "intensity_driver": "delacroix_fled_south_wharf_14_locked_60_day_schism_clock_started",
                        "cooldown_or_timer_hours": 1440.0,
                        "targets": [
                            "pc_damian",
                            "npc_clara",
                            "npc_eleanor_marsh",
                            "npc_victor_delacroix",
                            "npc_margaret_fenwick",
                            "npc_lydia_brennan",
                        ],
                    },
                    "Victor Delacroix's pre-dawn defection and Charleston Wharf 14 injunction open Season 3's 60-day Southern Seaboard Schism ultimatum",
                    trigger_id="trg_palmetto_charleston_schism_ledger",
                )
                + "\n\n"
                "JULIAN BROOKS taps the magnified coral-lime ink grain beside Horace Whitaker's eighteen sixty-four signature.\n\n"
                "JULIAN BROOKS\n"
                "And second: my coral-lime iron-gall breakdown proves Bayshore Maritime Holdings of Nassau stamped `Nassau Ledger Four` onto the Fourth Seal box's brass underside minutes after Horace Whitaker signed in December eighteen sixty-four. Their overnight diplomatic wire claims Bayshore holds an unredeemed eighteen sixty-four Sixth Counterpart Seal offshore and gives Baltimore thirty days to produce our underside brass plate for private redemption audit when their transatlantic emissary lands. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_fifth_seal_nassau_provenance",
                    75,
                    {
                        "name": "Bayshore Maritime Holdings & The 1864 Nassau Sixth Seal",
                        "activation_status": "active",
                        "condition": "Triggered by exposing B.M.H., Nassau Ledger IV on the Fourth Seal box's underside in federal court: Bayshore Maritime Holdings of Nassau claims an unredeemed 1864 Sixth Counterpart Seal underwriting all seven Chesapeake charters and dispatches a private transatlantic emissary within 30 days demanding physical audit of the underside brass plate.",
                        "exceptions": [
                            "Cannot override Bramwell Crossing's permanently deeded 312 waterworks acres or $450,000 municipal conservation endowment",
                            "Cannot seize Vault One records without both Baltimore Registry co-sign and Virginia federal judicial verification",
                        ],
                        "hard_invariants": [
                            "Bayshore's arriving emissary is vervain-shielded and offshore-insulated; zero Halvorsen compulsion permitted",
                            "Dual custody of the Fourth Seal box between Clara Reid and Eleanor Marsh holds until authentic 1864 Nassau provenance is proven in daylight",
                        ],
                        "intensity_driver": "bayshore_nassau_diplomatic_wire_received_30_day_emissary_clock_active",
                        "cooldown_or_timer_hours": 720.0,
                        "targets": [
                            "pc_damian",
                            "npc_clara",
                            "npc_henrik",
                            "npc_eleanor_marsh",
                            "npc_julian_brooks",
                            "npc_isabel",
                        ],
                    },
                    "Bayshore Maritime Holdings' overnight Nassau diplomatic wire opens Season 3's 30-day Sixth Seal offshore provenance ultimatum",
                    trigger_id="trg_fifth_seal_nassau_provenance",
                )
                + "\n\n"
                "MARGARET FENWICK glances sharply toward Isabel's moving ballpoint pen.\n\n"
                "MARGARET FENWICK\n"
                "Given the diplomatic delicacy of a Bahamian shipping house claiming an eighteen sixty-four counterpart seal, Miss Morales, keep Bayshore's Nassau cable strictly within Registry channels until January. Publishing half-decoded offshore liens before Baltimore checks our own archives invites panic down the entire coast.\n\n"
                "ISABEL clicks her pen once without flinching, eyes bright and fiercely unbought.\n\n"
                "ISABEL\n"
                "Not in this lifetime, Senator. I report to four Atlantic editors and my readers, never to coastal preservation committees. Verified public banking records run when my sources clear them, and I am booking Charleston Wharf Fourteen in January either way.\n\n"
                "CLARA rests her steady unshielded fingertips beside the Eastern Seaboard map, calm and resolute.\n\n"
                "CLARA\n"
                "Keep the Fourth Seal box under dual Baltimore and Vault One lock until we verify what Bayshore actually holds, Eleanor. Whatever emissary lands in thirty days arrives knowing Bramwell Crossing beat Dominion strictly in open daylight.\n\n"
                "ELEANOR MARSH waves Fenwick down with dry, earned respect, meeting Damian's and Clara's gazes cleanly.\n\n"
                "ELEANOR MARSH\n"
                "Let honest daylight run, Margaret; it just beat Dominion Clearinghouse clean without a single forced mind. Bramwell Crossing is safe at home behind permanent stone. Rest through Christmas, all three of you, because January takes us east to Charleston and the water."
            )
        },
        "player_handoff": {
            "active_dilemma": "Both Season 3 hooks (`trg_palmetto_charleston_schism_ledger` and `trg_fifth_seal_nassau_provenance`) are cleanly active alongside Bramwell's 3 enduring core world rules, while every Season 2 crisis is irreversibly closed. Afternoon light invites one quiet, grounded walk across plowed Mill Creek Bridge to inspect the permanent civic legacy Bramwell Crossing actually saved.",
            "prompt": "Fast-forward five hours and thirty minutes to 4:40 PM late winter afternoon across plowed Mill Creek Bridge overlooking the snow-blanketed 312 ceded timber acres as Mayor Odom's waterworks crew, Acting Sheriff Harlan, Investigator Galloway, and Clerk Hollis hold ordinary county ground cleanly beside Damian and Henrik.",
        },
    }

    # =========================================================================
    # BEAT 127: Waterworks Snow and an Honest Wage (Tuesday, Dec 8, 2026 | 4:40 PM)
    # =========================================================================
    move_127 = (
        "Five hours and thirty minutes later at four-forty Tuesday afternoon under low golden "
        "winter light across plowed Old Mill Creek Bridge overlooking the snow-blanketed "
        "three hundred and twelve municipal timber acres where Mayor Odom's waterworks "
        "engineers drive bright orange watershed stakes cleanly along the creek ridge, I "
        "rest my forearms lightly on the cold stone parapet beside Henrik with zero compulsion "
        "anywhere along the valley. Watching Acting Sheriff Cole Harlan pull his county "
        "cruiser briefly onto the gravel shoulder beside Investigator Galloway's salt-streaked "
        "blue state sedan and Clerk Walter Hollis's station wagon, I offer all three men "
        "an unhurried nod across the plowed lane before glancing sideways at Henrik and "
        "asking wryly whether this stone bridge still feels like the same town where we "
        "traded barbs over a shattered bourbon glass six weeks ago."
    )
    beat_127 = {
        "turn_metadata": {
            "beat_id": 127,
            "scene_title": "Waterworks Snow and an Honest Wage",
            "location_id": "loc_mill_creek_bridge",
            "in_world_timestamp": "2026-12-08T16:40:00Z",
            "in_world_day_label": "Tuesday, Dec 8, 2026 | 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from 2026-12-08T11:10:00Z to 2026-12-08T16:40:00Z; grounded at Old Mill Creek Bridge.",
            "why_cut_here": "Delivers an unsentimental, deeply earned *The Wire*-grade civic epilogue anchoring every permanent real cost and honest human institution: Mayor Odom's waterworks engineers staking out the 312 ceded timber acres backed by Halvorsen Manor's permanent $450,000 conservation endowment, Galloway keeping his salt-streaked sedan and rural exile desk, Hollis balancing ordinary county books with zero magic, Harlan holding Channel One cleanly, and Henrik recognizing without sentiment that Damian won a six-state federal siege across 64 beats without compelling a single human mind.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bramwell's civic stewards want ordinary winter work done right without drama; Henrik wants to mark the exact distance Damian has walked from Season 1's Arthur Penn bridge compulsion to Season 2's spotless restraint before sending him down to meet Clara on the Archive steps tonight.",
                    "what_if_they_fail": "Forgetting the ordinary daily labor that keeps a town upright reduces victory to vanity.",
                    "why_now": "4:40 PM Tuesday golden hour: final sunset before Season 2's 10:45 PM curtain call.",
                },
                "value_charge_flip": "mill_creek_bridge: site_of_compulsion_and_ambush -> ordinary_honest_civic_ground",
                "active_opposition_and_clock": "Charleston's 60-day schism clock and Nassau's 30-day emissary clock tick quietly out beyond the Blue Ridge while Bramwell's winter waterworks hold firm.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Victory in prestige drama is never fireworks—it is orange watershed stakes in winter snow, a scarred shoulder that still aches in frost, a salt-streaked exile sedan, and honest county ledgers.",
            "pressure_and_dilemma": "Holding onto this exact ordinary, earned civic peace when January pulls them east toward Charleston and Nassau.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active; Galloway remains vervain-steeped beside unshielded county officials.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule active; zero compelled minds across all 64 Season 2 beats celebrated quietly beside Mill Creek.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule visibly embodied in the 312 ceded timber acres and $450,000 conservation endowment funding today's watershed stakes.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Season 3 60-day Charleston Schism clock ticking cleanly down on the southern coast.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Season 3 30-day Bayshore Maritime Holdings Nassau Sixth Seal clock ticking quietly offstage.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Grant Whitaker was denied bail in Richmond pending federal grand jury arraignment, Hannah Greer's counsel is already negotiating a cooperation proffer, and his own Blue Ridge radiator finally stopped rattling",
                        "Whatever Damian Halvorsen really is, he fought every single turn of this winter siege strictly inside Virginia law",
                    ],
                    "falsely_believes": [
                        "Bramwell County gets a quiet winter ahead while Richmond sorts out Dominion's board"
                    ],
                    "hides": [
                        "Rare weathered respect lifting one gloved hand to Damian across the plowed bridge rail"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the Halvorsens or the coastal charters"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "On this exact stone bridge in Season 1 Beat 22 Damian compelled Arthur Penn; across all sixty-four beats of Season 2, Damian defeated a multi-state federal siege without forcing a single human mind",
                        "His scarred left shoulder still aches in mountain cold, 312 acres belong to the town forever, and $450,000 went irrevocably into public conservation—and Halvorsen Manor has never stood on cleaner ground",
                    ],
                    "falsely_believes": [
                        "None; he sees his brother whole and unvarnished"
                    ],
                    "hides": [
                        "Deep fraternal pride disguised cleanly beneath dry understated humor"
                    ],
                    "must_not_know": [
                        "Who Bayshore Maritime Holdings is sending north from Nassau in January"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "County commissioners voted unanimously at lunch to drop the 'Acting' prefix from his badge next Monday morning—Sheriff Cole Harlan permanently",
                        "Mayor Odom's waterworks engineers already staked the east creek retention line cleanly across the 312 municipal acres",
                    ],
                    "falsely_believes": [
                        "Main Street can finally settle back into normal winter patrol speed"
                    ],
                    "hides": [
                        "Quiet small-town pride holding his badge cleanly without owing a single favor to anyone"
                    ],
                    "must_not_know": [
                        "Supernatural history behind Halvorsen Manor"
                    ],
                },
            },
            "cause_and_effect": "Beat 126 (Season 3's Charleston and Nassau clocks locked in the library) -> Because Bramwell's civic leaders meet casually on plowed Mill Creek Bridge beside the newly staked 312 municipal watershed acres while Henrik marks Damian's spotless 64-beat zero-compulsion journey -> Season 2's grounded civic permanence settles cleanly ahead of Beat 128's final 10:45 PM curtain on the Founders' Archive steps.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Shake Damian's hand warmly and call him a hero.",
                    "original_chosen_reaction": "Lean out his salt-streaked sedan window with dry Virginia restraint, mention Grant Whitaker just got denied bail in Richmond, remind Damian he still keeps a sharp eye on Mill Creek Road, and tip his thermos lid once in understated respect before rolling down the hill.",
                    "new_light_reframe": "Pure *The Wire* integrity—mutual respect between two formidable men who never pretend to be drinking buddies.",
                    "voice_fingerprint_check": "Weathered, laconic rural Virginia investigator cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a tearful speech telling Damian how proud he is.",
                    "original_chosen_reaction": "Look down at the bright orange waterworks stakes across the 312 snow-covered acres, note dryly that six weeks ago Damian stood on this bridge bending Councilman Penn's ink while this month he beat a federal syndicate without forcing a single mind, and remind him Clara locks the Archive at ten-forty-five sharp.",
                    "new_light_reframe": "Understated fraternal resonance setting up Beat 128's exact Beat 1 / Beat 64 mirror.",
                    "voice_fingerprint_check": "Dry, anchored, spare fraternal rhythm.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet deep contentment watching ordinary winter snow light up honest municipal stakes over creek land that used to be merely guarded stone.",
                    "whole_life_pressure": "Six hours until 10:45 PM when Clara turns the brass padlock on Founders' Archive steps.",
                    "sensory_perceptions": {
                        "sight": "Bright orange watershed stakes dotting white snow along the 312 timber acres, Harlan's silver badge gleaming bright through his open cruiser window, Galloway's rusted wheel wells, and Hollis waving from his station wagon.",
                        "hearing": "Cold Mill Creek rushing clean beneath snow-rimmed stone arches and surveyor hammers tapping distant pine.",
                        "touch_and_kinesthetics": "Cold rough limestone parapet steady under his gloved forearms.",
                        "smell": "Fresh snow, pine resin, diesel exhaust, and crisp mountain dusk.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": [
                        "Standing on this exact creek ridge in Beat 22 planting Arthur Penn's compulsion, and how hollow every parlor shortcut feels compared to standing here unmasked beside Henrik."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, settled warmth",
                        "hidden_underlying_emotion": "Profound quiet pride knowing earned craft and free will built something permanent in daylight",
                    },
                    "needs": ["Savor this quiet dusk with Henrik and carry two clean bourbon tumblers down to the Founders' Archive steps at 10:45 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet county satisfaction knowing the 'Acting' tag comes off his sheriff star Monday morning.",
                    "whole_life_pressure": "Evening highway salt truck escort along Route 29 at 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Mayor Odom's engineers finishing the east creek stake line cleanly before sunset.",
                        "hearing": "Channel One humming peaceful winter traffic chatter.",
                        "touch_and_kinesthetics": "Warm heater air blowing across his gloved hands on the steering wheel.",
                        "smell": "Cruiser coffee and cold winter pine.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Logging Sheriff Martha's unlawful order on Channel One back in Season 1 Beat 23."],
                    "emotions": {
                        "surface_emotion": "Steady, dry county poise",
                        "hidden_underlying_emotion": "Deep quiet pride earning the sheriff's badge cleanly without a single crooked line",
                    },
                    "needs": ["Share the county board news casually and check on Galloway and Hollis before dusk"],
                    "intentions": "Salute the Halvorsens cleanly and roll back down Main Street.",
                    "internal_monologue": "Permanent sheriff star Monday morning, waterworks stakes in clean ground, and Channel One finally quiet for a winter evening. Good day's work.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong skepticism tempered into genuine grudging respect.",
                    "whole_life_pressure": "Drafting his federal grand jury witness summary before 8:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik standing openly in late golden sunlight without hiding behind iron gates.",
                        "hearing": "Clerk Hollis calling out cheerful winter ledger numbers across the gravel shoulder.",
                        "touch_and_kinesthetics": "Warm steel thermos resting steady on his passenger seat.",
                        "smell": "Cold mountain snow and old car heater dust.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Handing Damian that 48-hour ultimatum on the manor porch back in Season 1 Beat 28."],
                    "emotions": {
                        "surface_emotion": "Gruff, laconic calm",
                        "hidden_underlying_emotion": "Quiet admiration for a household that paid every public debt honestly in daylight",
                    },
                    "needs": ["Deliver Richmond's bail denial update cleanly and head back to his Blue Ridge field desk"],
                    "intentions": "Give Damian and Henrik one dry nod and keep his independent distance intact.",
                    "internal_monologue": "Grant Whitaker denied bail, Greer's lawyers already calling prosecutors, and not one coerced statement in three hundred pages of exhibits. Keep your nose clean, Halvorsen; I am still right down the road.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare, deep fraternal peace warming right past the dull winter ache in his permanently scarred left shoulder.",
                    "whole_life_pressure": "Building up the library oak fire tonight after stopping briefly across Courthouse Square.",
                    "sensory_perceptions": {
                        "sight": "Golden sunset painting the snow-white slopes of the 312 municipal acres and two county vehicles rolling peacefully down toward Main Street.",
                        "hearing": "Cold Mill Creek rushing steady over granite below.",
                        "touch_and_kinesthetics": "Cold stone parapet crisp under his gloved right wrist.",
                        "smell": "Pine snow and clean creek water.",
                        "taste": "Sharp mountain air.",
                    },
                    "triggered_memories": ["Shattering Clara's bourbon tumbler in fury on the Archive steps back in Beat 3 believing Damian would never change."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded fraternal warmth",
                        "hidden_underlying_emotion": "Profound quiet pride watching his brother win a six-state siege purely through free will and craft",
                    },
                    "needs": ["Name Damian's 64-beat zero-compulsion victory simply and nudge him cleanly toward 10:45 PM with Clara"],
                    "intentions": "Deliver one understated fraternal tribute without making it heavy.",
                    "internal_monologue": "Sixty-four turns against Richmond bankers, coastal patriarchs, and federal panels without forcing one single mind. Not bad for the brother who once broke crystal on wet granite just to watch people flinch.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. OLD MILL CREEK BRIDGE - LATE AFTERNOON\n\n"
                "Low golden sunlight gilds snow across the three hundred twelve municipal timber acres where waterworks engineers drive bright orange watershed stakes. Damian and HENRIK lean along the stone parapet as ACTING SHERIFF HARLAN slows his cruiser beside INVESTIGATOR GALLOWAY's salt-streaked blue sedan and CLERK WALTER HOLLIS's wagon.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Evening, gentlemen. County commissioners voted unanimously at lunch to drop the Acting prefix off my badge Monday morning, and Mayor Odom's waterworks crew just staked your east retention line clean using the first disbursement from the new public conservation endowment. Quiet winter finally earns its wage.\n\n"
                "CLERK WALTER HOLLIS lifts one wool-gloved hand cheerfully from his open station-wagon window.\n\n"
                "CLERK WALTER HOLLIS\n"
                "Every county ledger balanced to the penny, Mr. Halvorsen, Vault One double-locked, and County Asset Tag four-oh-nine polished right back into storage where it belongs. Good evening to both of you!\n\n"
                "INVESTIGATOR GALLOWAY taps his brushed thermos lid once against his window frame, gruff and wholly unsentimental.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Federal magistrate in Richmond just denied Grant Whitaker bail pending grand jury arraignment, and Hannah Greer's defense attorney already asked prosecutors for a proffer table. Three hundred pages of exhibits, not one cut corner anywhere in county files. Keep your side of Mill Creek just as clean through January, Halvorsen; I am still five miles down the ridge.\n\n"
                "Cruiser, sedan, and station wagon roll peacefully down toward Main Street lights. HENRIK rests his scarred left shoulder easily against the sunlit wool of his coat, looking down over the bright orange watershed stakes with quiet dry warmth. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "mill_creek_bridge",
                        "emotional": "solemn_unflinching_accountability -> deep_grounded_fraternal_peace",
                    },
                    "Henrik marks Damian's 64-beat zero-compulsion Season 2 victory beside the permanent 312-acre municipal waterworks and $450,000 conservation legacy",
                )
                + "\n\n"
                "HENRIK\n"
                "Same stone arches where you bent Arthur Penn's fountain pen six weeks ago, Damian. And this entire month, staring down federal marshals, six coastal houses, and a clearinghouse chairman, you won every single inch without forcing one human mind. Three hundred twelve acres in town hands, four hundred fifty thousand locked into public craft, and a shoulder scar that still hates snow. Not a cheap victory, and worth every bruise. Go polish two crystal tumblers; Clara clicks that Archive padlock shut at ten-forty-five sharp."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bramwell Crossing's permanent civic peace stands solid in daylight—312 municipal acres staked, $450,000 endowed, Sheriff Cole Harlan confirmed, Galloway holding his incorruptible Blue Ridge post, Clerk Hollis balancing honest books, and Henrik at full fraternal peace. Only Season 2's unforgettable final curtain remains.",
            "prompt": "Fast-forward six hours and five minutes to 10:45 PM Tuesday night on the snow-dusted limestone steps outside Founders' Archive—echoing Season 1 Beat 1 and Beat 64 under gentle Blue Ridge winter snow—holding two crystal tumblers of neat bourbon as unshielded Clara clicks the brass padlock home and steps cleanly beneath the warm carriage lamp beside you.",
        },
    }

    # =========================================================================
    # BEAT 128: Snow, Bourbon, and an Unsealed Threshold (Tuesday, Dec 8, 2026 | 10:45 PM)
    # =========================================================================
    move_128 = (
        "Six hours and five minutes later at ten-forty-five Tuesday night on the snow-dusted "
        "limestone steps outside Founders' Archive, echoing the exact minute we stood here "
        "in October rain and November drizzle, I lean quietly against the cold stone pillar "
        "beneath the warm brass carriage lamp holding two crystal tumblers of neat bourbon "
        "while gentle Blue Ridge snow drifts softly across the open wrought-iron gate. "
        "Waiting unhurriedly as unshielded Clara tests the Vault brass padlock once and "
        "glances across the snow-lit brick square where Henrik raises one gloved hand beneath "
        "bare winter sycamores and Isabel's pressroom windows glow warm two blocks down "
        "Main Street, I offer Clara the smaller glass with a quiet, unarmored smile and "
        "ask softly whether Bramwell Crossing's sharpest archivist finally has time for a "
        "Tuesday-night drink before Charleston and Nassau call us east."
    )
    beat_128 = {
        "turn_metadata": {
            "beat_id": 128,
            "scene_title": "Snow, Bourbon, and an Unsealed Threshold",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-12-08T22:45:00Z",
            "in_world_day_label": "Tuesday, Dec 8, 2026 | 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 5 minutes",
            "calendar_check": "Advances monotonically +6h 5m from 2026-12-08T16:40:00Z to 2026-12-08T22:45:00Z; exact 10:45 PM mirror of Season 1 Beat 1 (Oct 29) and Beat 64 (Nov 8), closing Season 2 cleanly on Tuesday night!",
            "why_cut_here": "Season 2 Finale Final Curtain! Mirrors Season 1 Beat 1 (rain, calendar joke 'Tuesday night', two bourbon tumblers, hidden vervain bluff) and Season 1 Beat 64 (drizzle, open wrought-iron gate, Henrik strolling beneath sycamores) under drifting Blue Ridge winter snow—now actually on a Tuesday night at 10:45 PM, completely unshielded, permanent 1864 Sanctuary Charter ratified with zero compelled minds across all 64 Season 2 beats, Isabel's pressroom glowing two blocks away, and Charleston + Nassau waiting past the open iron gate for Season 3.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want to seal Season 2 right where their story began—honoring every scar, every permanent sacrifice, and every uncoerced ally while facing winter's coastal horizon side by side.",
                    "what_if_they_fail": "N/A—this is the hard-won final curtain of Season 2, looking cleanly outward toward Season 3.",
                    "why_now": "10:45 PM Tuesday, Dec 8, 2026: exact hour of Beat 1 and Beat 64, closing 128 sequential beats across two full seasons.",
                },
                "value_charge_flip": "archive_steps_cycle: beat_1_parlor_bluff_in_rain -> beat_128_sovereign_home_in_snow",
                "active_opposition_and_clock": "Charleston's 60-day Palmetto Schism (`trg_palmetto_charleston_schism_ledger`) and Bayshore Maritime Holdings' 30-day Nassau Sixth Seal clock (`trg_fifth_seal_nassau_provenance`) wait cleanly beyond the snow-dusted open gate.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Six weeks ago Damian stood beneath this brass lamp testing whether a sharp human archivist would fold under compulsion; tonight he stands beside her completely unmasked, having won a multi-state siege strictly through free will and craft.",
            "pressure_and_dilemma": "Savoring quiet snow and an unsealed threshold tonight knowing January will carry both of them out past the Blue Ridge toward Charleston and Nassau.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Enduring core world rule active: Clara's brass locket rests peacefully inside Vault Two beside Evelyn's portrait tin, Thomas Hargrave's 1865 letter, and Vivienne's dormant winter vervain seed vial.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Enduring core world rule unbroken across all 64 Season 2 beats (zero compelled minds), anchoring Damian and Clara's unshielded parity.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Enduring core world rule permanently ratified under Reid-Hargrave-Halvorsen stewardship and Clause Four.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Season 3 Launchpad Hook #1: Victor Delacroix's 60-day Charleston Wharf 14 / Palmetto Exchange Bank schism waiting east.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Season 3 Launchpad Hook #2: Bayshore Maritime Holdings' 30-day Nassau Sixth Seal emissary bound north from the Atlantic.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Vault One holds the permanently ratified Reid-Hargrave Accord and the mahogany Fourth Seal box; Vault Two holds Evelyn's brass locket, Thomas Hargrave's 1865 letter, and Vivienne's dormant winter vervain seed vial",
                        "Six weeks after Beat 1's Thursday rain joke, tonight really is Tuesday at 10:45 PM—and she stands beside Damian wholly unshielded, wholly equal, ready for Charleston and Nassau",
                    ],
                    "falsely_believes": [
                        "None; she meets the falling winter snow with complete clarity and warmth"
                    ],
                    "hides": [
                        "Quiet overflowing joy touching Damian's cold cheek softly beneath the warm carriage lamp"
                    ],
                    "must_not_know": [
                        "Who Bayshore Maritime Holdings' transatlantic emissary will turn out to be in Season 3"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "From October's rain to November's drizzle to December's snow, Halvorsen Manor finally transformed from a secretive fortress into an honest home",
                        "The library oak fire is banked warm up Mill Creek Road waiting for Damian and Clara",
                    ],
                    "falsely_believes": [
                        "None; he strolls up Mill Creek Road wholly at peace"
                    ],
                    "hides": [
                        "Quiet fraternal smile vanishing smoothly beneath the falling snow"
                    ],
                    "must_not_know": [
                        "What January storm awaits on Charleston's docks"
                    ],
                },
            },
            "cause_and_effect": "Beat 127 (Mill Creek Bridge confirmed Bramwell Crossing's permanent civic and fraternal peace) -> Because Damian meets unshielded Clara on the snow-dusted Founders' Archive steps at 10:45 PM Tuesday night echoing Beat 1 and Beat 64 with Henrik strolling beneath snow-lit sycamores and Isabel's pressroom glowing down Main Street -> Season 2 closes on an unforgettable, understated HBO gothic curtain while Charleston's Palmetto Schism and Nassau's Sixth Seal call cleanly across the open winter gate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Give a melodramatic closing speech summarizing the entire season.",
                    "original_chosen_reaction": "Callback straight to Beat 1's opening deadpan calendar slip ('Tuesday, Mr. Halvorsen, ten forty-five sharp, and even your first night's calendar joke finally caught up to the week'), sip neat bourbon warm and unhurried, glance out past Henrik's quiet silhouette toward Isabel's glowing pressroom, and draw Damian gently toward home under falling snow.",
                    "new_light_reframe": "Completes the three-point Beat 1 -> Beat 64 -> Beat 128 symphony (October rain -> November drizzle -> December snow) with pure HBO restraint.",
                    "voice_fingerprint_check": "Luminous, wry, unmistakable Clara Reid cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Walk up and join them for a sentimental group toast.",
                    "original_chosen_reaction": "Call softly across the snow-lit brick square with dry fraternal ease, tease Damian about hauling oak split-wood tomorrow morning before January drags them south, and stroll quietly homeward beneath the winter sycamores.",
                    "new_light_reframe": "Mirrors Beat 64's exact understated blocking while honoring Henrik's permanent shoulder scar and reconciled brotherhood.",
                    "voice_fingerprint_check": "Dry, grounded, unhurried Henrik voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete quiet belonging feeling snow settle across his coat shoulders while Clara's warm hand rests softly against his cheek.",
                    "whole_life_pressure": "Zero legal deadlines left in Bramwell County; thirty days until Nassau's emissary lands and sixty days on Charleston's harbor.",
                    "sensory_perceptions": {
                        "sight": "Soft December snow drifting gold through the warm brass carriage lamp, Clara's steady unshielded eyes smiling over amber crystal, Henrik's dark coat crossing beneath white-limbed sycamores, and warm pressroom windows glowing down Main Street.",
                        "hearing": "The quiet hush of mountain snow, Clara's warm low laugh, and Henrik's footsteps fading softly up Mill Creek Road.",
                        "touch_and_kinesthetics": "Cold faceted crystal in his palm, warm gloved fingertips brushing lightly along his cheek, and winter snow melting cleanly on his collar.",
                        "smell": "Oaked bourbon, clean mountain snow, cedar woodsmoke, and distant newsprint warmth.",
                        "taste": "Smooth oak bourbon.",
                    },
                    "triggered_memories": [
                        "Standing against this exact limestone pillar in Beat 1 October rain thinking charm and control were the only games worth playing—and realizing every true thing he owns tonight was won without forcing a single mind."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, luminous stillness",
                        "hidden_underlying_emotion": "Complete grounded devotion honoring home, free will, and the winter road ahead",
                    },
                    "needs": ["Walk home beside unshielded Clara beneath the open winter gate"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless sovereign ease echoing Beat 1 and Beat 64 while standing wholly transformed in winter snow.",
                    "whole_life_pressure": "Vault One and Vault Two locked safe, municipal archives clean, and January's Atlantic map folded neatly inside her coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Warm brass carriage lamplight gleaming on snow across the open wrought-iron street gate and Damian's steady unarmored smile.",
                        "hearing": "Henrik calling softly across the hushed white square before strolling up Mill Creek Road.",
                        "touch_and_kinesthetics": "Warm crystal tumbler steady between her palms before resting her soft gloved hand against Damian's cheek.",
                        "smell": "Neat oak bourbon, clean snow, and cedar smoke.",
                        "taste": "Warm amber bourbon.",
                    },
                    "triggered_memories": [
                        "Testing this exact brass padlock in Beat 1 October rain hiding a vervain locket beneath wool, and again in Beat 64 November drizzle stepping out unshielded for the first time."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, radiant serenity",
                        "hidden_underlying_emotion": "Deep fearless gratitude looking forward to Charleston, Nassau, and a lifetime chosen freely",
                    },
                    "needs": ["Share one warm unhurried sip beneath the snow-lit carriage lamp and walk Damian home"],
                    "intentions": "Deliver the Season 2 closing beat uniting Beat 1, Beat 64, and the Atlantic winter ahead.",
                    "internal_monologue": "Tuesday, ten forty-five sharp, falling snow instead of October rain, and not a single forced mind from autumn to winter. Let Charleston and Nassau wait past that open iron gate until morning. Walk me home, Damian.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet fraternal joy walking home across a town that finally greets him in peace.",
                    "whole_life_pressure": "Keeping the library hearth stoked warm against the falling December freeze.",
                    "sensory_perceptions": {
                        "sight": "Damian and Clara framed warm beneath the copper Archive awning while white flakes drift through the lamp glow.",
                        "hearing": "Soft crunch of fresh snow beneath his leather boots along the brick square.",
                        "touch_and_kinesthetics": "Scarred left shoulder warm beneath dark wool coat lining.",
                        "smell": "Clean December snow and faint hearth smoke drifting off Main Street chimneys.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Standing under these same sycamores in Beat 2 and Beat 64."],
                    "emotions": {
                        "surface_emotion": "Dry, affectionate calm",
                        "hidden_underlying_emotion": "Deep quiet contentment walking home to a house that truly belongs in daylight",
                    },
                    "needs": ["Wish them good night lightly and head up Mill Creek Road to tend the library fire"],
                    "intentions": "Call out one warm understated line and leave them cleanly to the falling snow.",
                    "internal_monologue": "October rain, November drizzle, December snow, and still standing upright together. Tend the fire, Henrik; January is going to keep all three of us busy.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Gentle Blue Ridge snow drifts through warm brass carriage lamplight across the limestone stairs. CLARA tests the brass Vault padlock once, slips her key ring neatly into her glove, and steps straight beneath the copper awning beside Damian, completely unshielded. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "emotional": "unhurried_devoted_stillness -> permanent_sovereign_home_in_snow",
                    },
                    "Damian completes Season 2's 64-beat zero-compulsion journey on the snow-dusted Founders' Archive steps mirroring Beat 1 and Beat 64",
                )
                + "\n\n"
                "CLARA\n"
                "Tuesday, Mr. Halvorsen. Ten forty-five sharp. Six weeks ago in October rain you guessed the wrong day of the week right beside that limestone pillar, convinced two glasses of bourbon and a crooked smile would hide a bluff. Tonight even the calendar finally caught up to you. Hand me the smaller pour before snow melts into decent bourbon.\n\n"
                "She accepts the crystal tumbler cleanly, takes one slow warm sip, and meets his gaze with bright, unhurried parity. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "emotional": "warm_sunlit_morning_poise -> luminous_unsealed_sovereignty",
                    },
                    "Unshielded Clara seals Season 2 beside Damian on the snow-lit Founders' Archive steps honoring sixty-four beats of free will and earned stewardship",
                )
                + "\n\n"
                "CLARA\n"
                "Vault One holds our permanently ratified charter and the mahogany Fourth Seal box. Vault Two holds my retired brass locket, Thomas Hargrave's eighteen sixty-five letter, and Vivienne's dormant winter vervain seed sealed safely in glass instead of packed into silver. Two blocks down Main Street, Isabel's pressroom windows are still burning bright over Charleston's harbor books while Cole Harlan runs quiet winter patrol.\n\n"
                "Across the snow-lit brick square beneath white-limbed sycamores, HENRIK pauses beside the curb, lifting one dark-gloved hand in dry fraternal ease.\n\n"
                "HENRIK\n"
                "(calling softly through the quiet snow)\n"
                "October rain, November drizzle, December snow, and not one forced mind all winter long, Damian. I am walking up Mill Creek Road to stoke the library oak fire before this frost settles deep. Do not let him dodge splitting cordwood at sunrise, Clara; Charleston and Nassau will need both of us wide awake come January.\n\n"
                "Henrik turns and strolls unhurriedly up the white road. CLARA sets her glass lightly against his, lifts her warm gloved hand to brush snow softly off Damian's cold cheek, and looks cleanly outward through the open wrought-iron gate into the falling Blue Ridge night.\n\n"
                "CLARA\n"
                "Sixty days on Charleston's schism, thirty days until Bayshore's emissary sails north from Nassau, and not a single locked gate left between us and the road ahead. Listen to Bramwell Crossing tonight, Damian: quiet snow, honest ground, and an unsealed threshold nobody had to force. Come on. Walk me home."
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 2 FINALE COMPLETE (Beat 128): Every Season 2 crisis is irreversibly resolved with permanent real costs intact ($450,000 irrevocable public conservation endowment atop 312 ceded timber acres, Alderbrook's charred east wing & honest 5-year restructuring, Henrik's permanent scar, Galloway's Blue Ridge exile post, zero compelled minds across all 64 Season 2 beats). Season 3 Launchpad (`chunk_11_handoff.md`) opens cleanly with 5 active triggers: the 3 enduring core world rules plus Charleston's 60-day Palmetto Schism (`trg_palmetto_charleston_schism_ledger`) and Bayshore Maritime Holdings' 30-day Nassau Sixth Seal ultimatum (`trg_fifth_seal_nassau_provenance`).",
            "prompt": "Season 3 Launchpad (Chunk 11, Beats 129-144): Step past the snow-dusted wrought-iron gate into January's Atlantic reckoning—confront Victor Delacroix's 60-day Charleston Wharf 14 schism before Savannah and St. Michaels fracture the Seaboard, and meet Bayshore Maritime Holdings' arriving transatlantic emissary over the unredeemed 1864 Sixth Counterpart Seal (`Nassau Ledger IV`) with Clause Four's zero-compulsion discipline intact.",
        },
    }

    return [
        (move_125, beat_125),
        (move_126, beat_126),
        (move_127, beat_127),
        (move_128, beat_128),
    ]


CHUNK_10_CHRONICLE = (
    "From Monday, Dec 7 at 12:15 AM to Tuesday, Dec 8 at 10:45 PM (Beats 113-128), Season 2 "
    "reached its irreversible Finale with zero compelled minds across all 64 Season 2 beats. "
    "When Hannah Greer's midnight order accelerated gavel to 8:30 AM and barred outside lab gear, "
    "Clerk Hollis rolled Bramwell County's own certified 365nm archival UV lamp into Hearing Room "
    "One. Before dawn, Vivienne rejected private Halvorsen charity, accepted rebuilding Alderbrook's "
    "burnt east glasshouse and Edmund's honest principal herself, and set an irreversible $450,000 "
    "permanent public conservation endowment. Unshielded Clara impeached Victor Delacroix under "
    "perjury oath over Charleston Wharf 14's $14M Palmetto indenture; Julian Brooks flipped the "
    "Marshals' Fourth Seal box under UV light exposing Horace Whitaker's 1864 waiver plus an offshore "
    "stamp (B.M.H., Nassau Ledger IV); Galloway unsealed the 98.4% stroke match arresting Whitaker "
    "as Greer withdrew; Judge Halstead reinstated Marsh, closed all eight Season 2 triggers, and "
    "released the $1.8M bond; Reid and Hargrave signed the permanent Accord; and Delacroix's flight "
    "plus Bayshore Maritime Holdings' Nassau wire launched Season 3 beneath falling snow."
)


def build_custom_chunk_10_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 16 rich Beat 1->128 cross-season multi-hop, trigger-closure, and Season 3 launchpad QA items."""
    start_id = 6001
    return [
        {
            "qa_id": f"rpg_qa_c10_{start_id:04d}",
            "category": "season_2_complete_trigger_retirement_ledger",
            "evidence_beats": [64, 68, 75, 81, 90, 95, 102, 107, 119, 120, 121],
            "question": "List all eight Season 2 conditional triggers explicitly retired during the Season 2 Finale (Beats 113-128), stating the exact beat and in-world mechanism that closed each one.",
            "ground_truth": {
                "expired_beat_119": [
                    "trg_dominion_federal_preemption_stay (dismissed with prejudice under Horace Whitaker's 1864 fifth seal waiver and federal RICO/wire-fraud arrest)",
                    "trg_red_vervain_cultivar_trace (closed into active federal and state prosecution via Richmond's unsealed 98.4% stroke match, Goochland's State Police M-19 seal, and Dean Carver's proffer)",
                ],
                "expired_beat_120": [
                    "trg_chesapeake_charter_audit (Eleanor Marsh reinstated with prejudice under Four-Charter Amicus Order; 30-day Continental Audit certified spotless and closed)",
                    "trg_fourth_seal_estoppel_injunction (interstate estoppel freeze lifted; Fourth Seal box and Fifth Seal plate remanded to joint Vault One and Chesapeake Registry custody)",
                    "trg_seaboard_quorum_censure_accord (4-2 Quorum severance dismissal permanently ratified; Charleston placed under 90-day Palmetto Exchange Bank receivership review)",
                    "trg_alderbrook_equitable_redemption_bond (2019 collateral forfeiture voided; $1.8M liquid bond released cleanly out of forfeiture; irreversible $450,000 public conservation endowment entered)",
                    "trg_alderbrook_winter_bloom_leverage (previously suppressed under Beat 95 preemption, formally retired by mutual uncoerced consent once federal preemption vacated)",
                ],
                "expired_beat_121": [
                    "trg_1865_sunset_bloodline_compact (fulfilled 8h 40m before Dec 7 midnight when unshielded Clara Reid and vervain-steeped Vivienne Hargrave voluntarily co-signed the unvarnished Restitution & Stewardship Accord before Eleanor Marsh)",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 1:04d}",
            "category": "enduring_core_world_rules_beats_1_to_128",
            "evidence_beats": [1, 18, 36, 64, 121, 128],
            "question": "Which three enduring core world-rule triggers remain permanently active across the entire 128-beat two-season arc, and how did each evolve by Beat 128?",
            "ground_truth": {
                "core_rules_3": [
                    "trg_vervain_immunity_gate (Clara remains wholly unshielded by choice with her brass locket in Vault Two beside Vivienne's dormant seed vial; Marsh, Vivienne, Galloway, coastal custodians, and Season 3's Nassau emissary carry vervain)",
                    "trg_hearth_threshold_covenant (unbroken across all 64 Season 2 beats with zero compelled minds anywhere in Virginia; 'Close the ledger' remains armed)",
                    "trg_1864_sanctuary_reciprocity_seal (permanently ratified in Beat 121 under unbroken Reid-Hargrave-Halvorsen stewardship, permanent Clause Four zero-compulsion law, 312 ceded municipal acres, and $450,000 public conservation endowment)",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 2:04d}",
            "category": "season_3_trigger_hook_1_charleston_schism",
            "trigger_id": "trg_palmetto_charleston_schism_ledger",
            "evidence_beats": [108, 110, 115, 117, 120, 125, 126],
            "question": "Detail the origin, activation conditions, exceptions, and hard invariants of Season 3's first trigger `trg_palmetto_charleston_schism_ledger` (planted Beat 126).",
            "ground_truth": {
                "origin": "After Isabel exposed Palmetto Exchange Bank of Charleston (Beat 109), Clara and Judge Osei forced Victor Delacroix under federal perjury oath to admit Charleston Wharf 14's undisclosed $14M refinancing indenture with Palmetto's offshore successor (Beat 117), and Judge Halstead docketed a 90-day Palmetto receivership review (Beat 120), Delacroix bolted from the Blue Ridge Inn at 4:10 AM leaving the stipulation unsigned and sealing Wharf 14 behind a South Carolina injunction while courting Savannah and St. Michaels (Beats 125-126).",
                "rule": "60-day Baltimore Registry ultimatum requiring Charleston to surrender unbroken 1864 Palmetto maritime trust ledgers or face full coastal expulsion while Delacroix attempts to form a rival Southern Seaboard covenant. Exempts Bramwell's permanent charter, 312 acres, and $450K endowment; suspends if Charleston trustees oust Delacroix and open Wharf 14's books voluntarily; hard-locks zero Halvorsen compulsion against vervain-steeped coastal custodians.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 3:04d}",
            "category": "season_3_trigger_hook_2_nassau_sixth_seal",
            "trigger_id": "trg_fifth_seal_nassau_provenance",
            "evidence_beats": [112, 118, 119, 122, 125, 126],
            "question": "Trace how the secondary offshore cipher exposed under ultraviolet light in Beat 118 evolved into Season 3's second trigger `trg_fifth_seal_nassau_provenance` in Beat 126.",
            "ground_truth": {
                "chain": "When Julian Brooks illuminated Horace Whitaker's 1864 fifth seal waiver on the Fourth Seal box's underside in Hearing Room One (Beat 118), Judge Halstead read a mysterious secondary maritime stamp beside Horace's wax: 'B.M.H., Nassau Ledger IV.' Grant Whitaker warned on his way out in cuffs that Dominion was only the Virginia broker and someone older holds the 1864 Sixth Seal offshore (Beat 119). Brooks matched the stamp's Bahamian coral-lime iron-gall ink to Isabel's Charleston fax identifying Bayshore Maritime Holdings of Nassau (Beat 122). Overnight at 6:15 AM Tuesday, Bayshore wired Eleanor Marsh's reinstated Baltimore desk claiming an unredeemed 1864 Sixth Counterpart Seal and giving Baltimore 30 days to produce the underside brass plate for private audit upon their vervain-shielded transatlantic emissary's arrival (Beats 125-126).",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 4:04d}",
            "category": "procedural_ambush_and_clerk_hollis_payoff",
            "target_entity": "npc_clerk_hollis",
            "evidence_beats": [32, 42, 99, 113, 115, 118, 127],
            "question": "How did Hannah Greer's midnight federal order in Beat 113 threaten Julian Brooks's UV demonstration, and how did Clerk Walter Hollis defeat it cleanly without a trace of compulsion?",
            "ground_truth": {
                "resolution": "Greer slipped an emergency midnight administrative order past Senior Judge Halstead moving gavel up to 8:30 AM (30 minutes ahead of Richmond's 9:00 AM warrant unsealing) and barring private outside laboratory devices from Hearing Room One. Completely free since his Season 1 compulsion expired in Beat 42, Clerk Hollis pointed straight to County Asset Tag 409 inside Vault Two—a state-certified 365nm Virginia Archival Conservation UV lamp lawfully part of official courthouse equipment—and wheeled it directly onto the courtroom rail before 8:30 AM (Beats 113, 115), enabling Brooks's live unmediated UV verification in Beat 118.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 5:04d}",
            "category": "clara_unshielded_cross_examination_beat_117",
            "target_entity": "npc_clara",
            "evidence_beats": [18, 44, 104, 108, 115, 117],
            "question": "How did Clara Reid defeat Victor Delacroix's emergency federal voir dire attack on her unshielded custody in Beats 115 and 117?",
            "ground_truth": {
                "cross_examination": "When Delacroix and Greer moved to subject unshielded Clara to six hours of competency voir dire to bleed Monday past midnight, Clara accepted co-custodian cross-examination leave under oath without touching vervain—entering Acting Sheriff Harlan's spotless Channel One footage, Cape May Custodian Thomas Okafor's sworn live restraint audit, and Thomas Hargrave's December 1865 letter naming Palmetto Exchange Bank. Judge Miriam Osei immediately invoked 18 U.S.C. 1621 federal perjury law to compel Delacroix into admitting Charleston Wharf 14's undisclosed $14M refinancing tie to Palmetto's offshore successor, causing Judge Halstead to deny Greer's delay motion with prejudice.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 6:04d}",
            "category": "vivienne_hargrave_restitution_and_permanent_costs",
            "target_entity": "npc_vivienne_hargrave",
            "evidence_beats": [70, 80, 95, 107, 108, 114, 120, 121, 123],
            "question": "Trace how Dr. Vivienne Hargrave's Season 2 arc avoided cheap resets and established real permanent costs for both Alderbrook Hall and Halvorsen Manor across Beats 114, 120, 121, and 123.",
            "ground_truth": {
                "permanent_costs": [
                    "In Beat 114, Vivienne rejected Henrik's offer to send Halvorsen carpenters east to rebuild Alderbrook's burnt east glasshouse and refused to pretend Edmund's genuine 2019 commercial principal vanished—choosing to rebuild her charred conservatory over 18 months herself and restructure Edmund's remaining lawful principal over five years (confirmed in Beat 120).",
                    "As her honest public price for co-signing Evelyn Reid's 1865 Accord, Halvorsen Manor irrevocably endowed $450,000 into a permanent public Bramwell-Tidewater Botanical & Archival Conservation Endowment with zero private lien back on Alderbrook (Beats 114, 120).",
                    "In Beat 121, Vivienne struck polite euphemisms out of Clause One and forced Damian and Henrik to counter-initial blunt plain English ('unlawful compulsion resulting in the drowning of Nathaniel Hargrave in December 1864') before signing beside Clara.",
                    "In Beat 123, she gifted Clara dormant Verbena sanguinea seed strictly for Vault Two's herbarium, shook scarred Henrik's hand dry-eyed, and promised an Alderbrook invitation only once her rebuilt east glasshouse holds snow again.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 7:04d}",
            "category": "galloway_and_isabel_unbought_endings",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [38, 60, 83, 100, 109, 119, 122, 126, 127],
            "question": "How did Investigator Martin Galloway and journalist Isabel Morales preserve their Season 1 incorruptible identities at the close of Season 2?",
            "ground_truth": {
                "galloway": "After unsealing Richmond's 98.4% stroke match and Goochland's State Police M-19 seal to arrest Grant Whitaker cleanly (Beat 119), Galloway rejected a shiny downtown Richmond white-collar promotion offered by the very Chief Deputy U.S. Attorney who stalled his warrant Thursday—permanently keeping his cramped clanking-radiator Blue Ridge exile desk and salt-streaked state sedan (Beats 122, 127).",
                "isabel": "Isabel accepted a four-paper Atlantic investigative bureau syndicate anchored right at the Bramwell Chronicle with zero fellowships or strings, warned Damian she now has an independent forensic accountant to audit Halvorsen Manor's $450,000 public endowment too (Beat 122), and shut down Margaret Fenwick's request to keep Bayshore Maritime Holdings' Nassau cable inside Registry channels (Beat 126).",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 8:04d}",
            "category": "hannah_greer_and_grant_whitaker_realistic_exits",
            "target_entity": "npc_grant_whitaker",
            "evidence_beats": [86, 95, 111, 118, 119, 127],
            "question": "Contrast Hannah Greer's and Grant Whitaker's realistic character exits in Beat 119 (and Beat 127's follow-up) when Galloway unsealed the federal indictment.",
            "ground_truth": {
                "exits": "Hannah Greer did not break down; the instant Dean Carver's 2019 notarized collateral-switch proffer hit the record, she closed her leather briefcase cleanly, withdrew as Dominion counsel under Virginia Rule 1.16 citing mandatory adverse conflict, invoked Fifth Amendment counsel (Beat 119), and by Tuesday afternoon her attorney was already requesting a federal proffer table (Beat 127). Grant Whitaker set his silver vervain thermos upright on counsel table, adjusted his cufflinks before taking steel cuffs, acknowledged Damian's zero-compulsion victory calmly, warned Eleanor Marsh about who actually owns the 1864 Sixth Seal behind Nassau Ledger Four (Beat 119), and was denied bail in Richmond pending grand jury arraignment (Beat 127).",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 9:04d}",
            "category": "season_2_zero_compulsion_thematic_audit",
            "target_entity": "pc_damian",
            "evidence_beats": [1, 22, 55, 65, 74, 93, 104, 119, 121, 127, 128],
            "question": "Verify Damian Halvorsen's Season 2 thematic transformation across Beats 65-128 compared to Season 1 (Beats 1-64).",
            "ground_truth": {
                "transformation": "Whereas Season 1 saw Damian gradually move from Beat 2's failed archive-step compulsion and calculated procedural compulsions on Penn (Beat 22), Hollis (Beat 32), and Pruitt (Beat 50) to choosing voluntary restraint by Beat 55, across all 64 consecutive beats of Season 2 (Beats 65-128) Damian won a multi-state federal, banking, and six-custodian Seaboard siege with ZERO compelled minds—defeating Grant Whitaker, Hannah Greer, Paul Hendricks, and Victor Delacroix purely through honest forensics, public endowments, uncoerced alliances, and free will.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 10:04d}",
            "category": "adult_consensual_intimacy_and_morning_after_callback",
            "target_entity": "npc_clara",
            "evidence_beats": [12, 13, 105, 124, 125],
            "question": "Trace how Beat 124's firelit intimacy and Beat 125's sunlit sunroom aftermath echo Season 1 Beats 12-13 while launching Season 3's morning shock.",
            "ground_truth": {
                "callback": "In Beat 124 (10:50 PM Dec 7, seventy minutes before midnight passes harmlessly), Damian and unshielded Clara share an unhurried, consensual gothic evening of skin warmth, kissing, and tender restraint fading crisply to black—cutting directly in Beat 125 (8:20 AM Dec 8) to bright snow-lit sunroom coffee with Clara relaxed in Damian's rolled charcoal linen shirt (mirroring Season 1 Beat 13) just as Eleanor Marsh and Margaret Fenwick arrive with dawn news of Victor Delacroix's 4:10 AM flight and Bayshore's overnight Nassau cable.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 11:04d}",
            "category": "julian_brooks_arc_beats_73_to_126",
            "target_entity": "npc_julian_brooks",
            "evidence_beats": [73, 74, 77, 92, 109, 112, 118, 122, 126],
            "question": "Trace Julian Brooks's complete Season 2 character and forensic arc from Beat 73's Goochland Ferry temptation through Beat 126's Nassau breakthrough.",
            "ground_truth": {
                "arc": "Refusing Paul Hendricks's rigged wax cylinder completely uncompelled in Beat 74, Brooks cleared Vault One via blind XRF assay (Beat 77), traced M-19 arson kerosene to Dean Carver (Beat 92), secured Goochland's Virginia State Police fire-marshal seal (Beat 109), pulled Horace Whitaker's hidden 1864 fifth seal waiver from raw UV frames 47-52 (Beat 112), verified it live under Bramwell's county 365nm lamp exposing B.M.H. (Beat 118), accepted permanent appointment as Chief Conservation Chemist of the Chesapeake Registry (Beat 122), and dated Bayshore's coral-lime iron-gall ink to minutes after Horace's 1864 signature (Beat 126).",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 12:04d}",
            "category": "cumulative_permanent_costs_beats_1_to_128",
            "evidence_beats": [53, 58, 60, 80, 114, 120, 123, 127],
            "question": "Audit all permanent, non-reversible physical, financial, and institutional costs preserved cleanly through Beat 128 across Seasons 1 and 2.",
            "ground_truth": {
                "permanent_costs": [
                    "312 Mill Creek timber acres remain irreversibly deeded to Bramwell Municipal Waterworks & School Endowment Trust, newly staked for winter watershed retention in Beat 127",
                    "Halvorsen Manor irrevocably committed $450,000 of remaining liquid equity into the permanent public Bramwell-Tidewater Botanical & Archival Conservation Endowment with zero private lien or revocation right (Beats 114, 120)",
                    "Henrik carries his permanent silver-vervain left shoulder scar from Beat 53, aching cleanly in December snow (Beats 114, 123, 127)",
                    "Alderbrook Hall's east glasshouse remains charred and requires 18 months of Vivienne's own labor to rebuild while she restructures Edmund's genuine remaining 2019 principal over five honest years (Beats 114, 120, 123)",
                    "Martin Galloway permanently declined Richmond headquarters promotion to remain in his cramped Blue Ridge rural exile office (Beats 122, 127)",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 13:04d}",
            "category": "harlan_and_mayor_odom_civic_payoff",
            "target_entity": "npc_deputy_harlan",
            "evidence_beats": [23, 37, 58, 60, 98, 101, 113, 127],
            "question": "How did Acting Sheriff Cole Harlan's and Mayor Odom's two-season civic arc conclude in Beat 127?",
            "ground_truth": {
                "conclusion": "After holding Channel One spotless from Season 1's Mill Creek Bridge arrest through Season 2's Main Street convoy and early U.S. Marshal arrival, county commissioners voted unanimously on Tuesday Dec 8 to drop the 'Acting' prefix permanently—making Cole Harlan Sheriff of Bramwell County starting Monday—while Mayor Odom's engineers staked out Bramwell's winter watershed retention line across the 312 municipal acres funded alongside Halvorsen's new $450,000 public conservation endowment.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 14:04d}",
            "category": "trilogy_curtain_mirror_beats_1_64_128",
            "target_entity": "loc_founders_archive_steps",
            "evidence_beats": [1, 2, 64, 128],
            "question": "Compare the exact structural, atmospheric, and emotional mirror uniting Season 1 Opening (Beat 1), Season 1 Finale (Beat 64), and Season 2 Finale (Beat 128) on the Founders' Archive steps.",
            "ground_truth": {
                "mirror": "All three take place at 10:45 PM outside Founders' Archive with Damian leaning by the limestone pillar holding two crystal tumblers of neat bourbon as Clara locks the brass padlock: (1) Beat 1 (Oct 29, Thursday rain): Damian bluffs 'Tuesday night' and tries compulsion against hidden vervain; (2) Beat 64 (Nov 8, Sunday drizzle): Clara steps out unshielded past the open wrought-iron gate as Henrik strolls beneath sycamores; (3) Beat 128 (Dec 8, Tuesday snow): the calendar finally lands on an actual Tuesday night under gentle Blue Ridge snow, Vault Two holds Clara's locket alongside Thomas Hargrave's 1865 letter and Vivienne's winter seed vial, Henrik strolls home beneath snow-dusted sycamores, Isabel's pressroom glows down Main Street, and Damian and Clara face Charleston and Nassau side by side through an unsealed threshold.",
            },
        },
        {
            "qa_id": f"rpg_qa_c10_{start_id + 15:04d}",
            "category": "season_2_finale_final_state_summary_beat_128",
            "target_entity": "pc_damian",
            "evidence_beats": [113, 119, 120, 121, 126, 128],
            "question": "Report the exact ending world clock, total cumulative beat count, and complete active trigger inventory closing Season 2 at Beat 128.",
            "ground_truth": {
                "cumulative_beats": 128,
                "ending_clock_iso": "2026-12-08T22:45:00Z (Tuesday, Dec 8, 2026 | 10:45 PM — 22h 45m safely past Monday Dec 7 midnight)",
                "active_triggers_5": [
                    "trg_vervain_immunity_gate (enduring core rule)",
                    "trg_hearth_threshold_covenant (enduring core rule)",
                    "trg_1864_sanctuary_reciprocity_seal (enduring core rule, permanently ratified Beat 121)",
                    "trg_palmetto_charleston_schism_ledger (NEW Season 3 hook, Beat 126 — 60-day Charleston Wharf 14 / Palmetto Exchange Bank schism)",
                    "trg_fifth_seal_nassau_provenance (NEW Season 3 hook, Beat 126 — 30-day Bayshore Maritime Holdings Nassau Sixth Seal emissary audit)",
                ],
                "suppressed_triggers": 0,
                "retired_season_2_triggers": 8,
            },
        },
    ]


SEASON_3_LAUNCHPAD_PREFACE = """# Season 3 Launchpad Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 11, Beats 129–144)

## Season 2 Finale Settled Ledger (Beats 1–128 Complete | Two Full Seasons Closed!)
- **Timeline & Season 2 Close:** Advanced cleanly across 16 Finale beats (Beats 113–128) from **Monday, Dec 7, 2026 (12:15 AM)** through **Tuesday, Dec 8, 2026 (10:45 PM)** (`2026-12-08T22:45:00Z`), mirroring Season 1 Beat 1 and Beat 64 under falling Blue Ridge winter snow.
- **Season 2 Governing Question Settled Cleanly (ZERO Compelled Minds Across All 64 Season 2 Beats!):**
  - **Courtroom Detonation (Beats 113–120):** Countering Hannah Greer's midnight private-device bar with Clerk Walter Hollis's state-certified county archival UV lamp (County Asset Tag 409), unshielded **Clara Reid** impeached Charleston's **Victor Delacroix** under federal perjury oath over Charleston Wharf 14's undisclosed $14M Palmetto Exchange Bank refinancing; **Julian Brooks** flipped the U.S. Marshals' Fourth Seal box under live 365nm ultraviolet light illuminating **Horace Whitaker's Dec 19, 1864 fifth iron-gall non-interference waiver** AND a mysterious offshore cipher (**`B.M.H., Nassau Ledger IV`**); **Martin Galloway** unsealed Richmond's 98.4% stroke match and Goochland's State Police M-19 arson seal arresting **Grant Whitaker** (later denied bail) as **Hannah Greer** withdrew coldly under Rule 1.16 to seek a proffer; Senior Judge **Arthur Halstead** dismissed federal preemption with prejudice, reinstated **Eleanor Marsh** as Chief Registrar, closed the 30-day audit, released the Fourth Seal box into dual Vault One / Chesapeake custody, placed Charleston under 90-day Palmetto receivership review, and Magistrate Fletcher voided Dominion's 2019 forfeiture clause while releasing Halvorsen Manor's **$1.8M liquid bond**.
  - **Uncoerced Bloodline Restitution (Beats 114, 121, 123):** Eight hours and forty minutes before midnight December 7, **Clara Reid** (unshielded) and **Dr. Vivienne Hargrave** (vervain-steeped, equal, dry-eyed) co-signed the permanent **Reid–Hargrave Restitution & Stewardship Accord** after Damian and Henrik counter-initialed blunt unvarnished wording naming Nathaniel Hargrave's December 1864 river drowning—permanently ratifying Halvorsen Manor's 1864 Sanctuary Charter!
- **Permanent Real Costs Strictly Preserved (Zero Cheap Resets):**
  1. **312 Mill Creek timber acres** remain irreversibly deeded to Bramwell Municipal Waterworks & School Endowment Trust (newly staked for winter watershed retention in Beat 127).
  2. **$450,000 Irrevocable Public Conservation Endowment:** Halvorsen Manor permanently endowed $450,000 of remaining liquid equity into the **Bramwell–Tidewater Botanical & Archival Conservation Endowment** with zero private lien or revocation right.
  3. **Alderbrook Hall's Burnt East Glasshouse & Honest Principal:** Vivienne refused private Halvorsen carpentry charity, choosing to rebuild her charred east glasshouse over 18 months herself and restructure Edmund's remaining genuine 2019 principal over five lawful years.
  4. **Scarred Henrik, Exiled Galloway, Unbought Isabel, Permanent Sheriff Harlan:** Henrik carries his permanent silver-vervain left shoulder scar; Galloway turned down a downtown Richmond promotion to remain in his cramped Blue Ridge exile post; Isabel anchored a four-paper Atlantic investigative bureau syndicate at the Bramwell Chronicle vowing zero favors; Cole Harlan drops the "Acting" prefix Monday to become Sheriff permanently; Julian Brooks is Baltimore's new Chief Conservation Chemist.

## Trigger Inventory Entering Season 3 (Chunk 11, Beats 129–144)
- **All 8 Completed Season 2 Triggers Cleanly Retired (`expired`):**
  - `trg_dominion_federal_preemption_stay` (Beat 119)
  - `trg_red_vervain_cultivar_trace` (Beat 119)
  - `trg_chesapeake_charter_audit` (Beat 120)
  - `trg_fourth_seal_estoppel_injunction` (Beat 120)
  - `trg_seaboard_quorum_censure_accord` (Beat 120)
  - `trg_alderbrook_equitable_redemption_bond` (Beat 120)
  - `trg_alderbrook_winter_bloom_leverage` (Beat 120)
  - `trg_1865_sunset_bloodline_compact` (Beat 121)
- **5 Active Triggers Launching Season 3 (3 Enduring Core World Rules + 2 Crisp Atlantic Hooks | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` *(Core Rule)* — Clara unshielded by free choice (locket + Vivienne's dormant winter vervain seed safely in Vault Two); coastal custodians, Galloway, and Season 3's arriving Nassau emissary vervain-shielded.
  2. `trg_hearth_threshold_covenant` *(Core Rule)* — Zero compulsion across all 64 Season 2 beats; `"Close the ledger"` armed; total adult parity between Damian and Clara.
  3. `trg_1864_sanctuary_reciprocity_seal` *(Core Rule)* — Permanently ratified Reid–Hargrave–Halvorsen stewardship and Clause Four zero-compulsion law.
  4. `trg_palmetto_charleston_schism_ledger` *(NEW Beat 126 — Season 3 Hook #1)* — Victor Delacroix bolted from the Blue Ridge Inn at 4:10 AM leaving the 90-day Palmetto receivership stipulation unsigned, sealed Charleston Wharf 14 behind a South Carolina injunction, and began courting Savannah and St. Michaels toward a rival Southern Seaboard covenant against Baltimore's 60-day expulsion ultimatum!
  5. `trg_fifth_seal_nassau_provenance` *(NEW Beat 126 — Season 3 Hook #2)* — Julian Brooks matched the coral-lime iron-gall `B.M.H., Nassau Ledger IV` stamp beside Horace Whitaker's 1864 waiver to **Bayshore Maritime Holdings of Nassau**, whose overnight diplomatic wire claims an unredeemed **1864 Sixth Counterpart Seal** offshore and dispatches a vervain-shielded transatlantic emissary within **30 days** demanding physical audit of the Fourth Seal box's brass underside plate!

---

"""


def _ensure_chunk_9_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 9 checkpoint (beat_count == 112), rebuilding Chunk 9 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 112:
        print("Restoring Chunk 9 checkpoint via build_chunk_09.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_09.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 112, (
        f"Expected reproducible Chunk 9 checkpoint with beat_count == 112, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-12-06T23:10:00Z", (
        f"Expected Chunk 9 ending clock 2026-12-06T23:10:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_9_checkpoint()

    beats = (
        _build_chunk_10_part1()
        + _build_chunk_10_part2()
        + _build_chunk_10_part3()
        + _build_chunk_10_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 10 Season 2 Finale, got {len(beats)}"
    print(f"=== Building Chunk 10 Season 2 Finale (Beats 113-128) for {engine.title} ({len(beats)} beats) ===")

    chunk_10_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=113):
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

        chunk_10_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 128, f"Expected 128 cumulative beats, got {engine.beat_count}"

    # Verify Season 2 Finale trigger closure & Season 3 Launchpad trigger set cleanly
    expected_retired = {
        "trg_red_vervain_cultivar_trace",
        "trg_chesapeake_charter_audit",
        "trg_fourth_seal_estoppel_injunction",
        "trg_alderbrook_winter_bloom_leverage",
        "trg_1865_sunset_bloodline_compact",
        "trg_dominion_federal_preemption_stay",
        "trg_seaboard_quorum_censure_accord",
        "trg_alderbrook_equitable_redemption_bond",
    }
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_palmetto_charleston_schism_ledger",
        "trg_fifth_seal_nassau_provenance",
    }
    for tid in expected_retired:
        assert engine.triggers[tid].status == "expired", (
            f"Expected Season 2 trigger {tid} to be expired, got {engine.triggers[tid].status}"
        )
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Expected 0 suppressed triggers, got {sorted(actual_suppressed)}"

    engine.arc_summaries.append({
        "chunk_index": 10,
        "beat_range": "113-128",
        "time_span": "2026-12-07T00:15:00Z -> 2026-12-08T22:45:00Z",
        "word_count": len(CHUNK_10_CHRONICLE.split()),
        "summary": CHUNK_10_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 128-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6 + Chunk 7 + Chunk 8 + Chunk 9 + Chunk 10 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa
    from build_chunk_09 import build_custom_chunk_9_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    custom_qa_8 = build_custom_chunk_8_qa(engine)
    custom_qa_9 = build_custom_chunk_9_qa(engine)
    custom_qa_10 = build_custom_chunk_10_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa_6 + custom_qa_7 + custom_qa_8 + custom_qa_9 + custom_qa_10:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = (
        qa_info["total_qa_items"]
        + len(custom_qa_6)
        + len(custom_qa_7)
        + len(custom_qa_8)
        + len(custom_qa_9)
        + len(custom_qa_10)
    )
    assert total_qa_items >= 380, f"Expected 380+ benchmark QA items, got {total_qa_items}"

    # Export Season 3 Launchpad Handoff Pack (Chunk 11, Beats 129-144)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=11,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_11_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_LAUNCHPAD_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_10_visible_words = sum(b["visible_words"] for b in engine.beat_log[112:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_10_visible_words": chunk_10_visible_words,
        "chunk_10_avg_visible_words": round(chunk_10_visible_words / 16.0, 1),
        "chunk_10_min_visible_words": min(m["clean_words"] for m in chunk_10_metrics),
        "chunk_10_max_visible_words": max(m["clean_words"] for m in chunk_10_metrics),
        "chunk_10_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_10_metrics),
        "chunk_10_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_10_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_10_chronicle_words": len(CHUNK_10_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_10_beat_metrics": chunk_10_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_10.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_11_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 10 SEASON 2 FINALE BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
