"""Build Chunk 4 (Beats 29-40) for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 3 checkpoint (`beat_count == 28` via
`RPGStateEngine.load_checkpoint(OUT_DIR)` — automatically rebuilding Chunk 3
if needed), validates every new beat (Beats 29-40) with zero errors and zero
warnings, folds world/mind/narrative state deterministically, appends a crisp
Chunk 4 chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (40 cumulative beats)
  - beats.jsonl (40 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 40 beats)
  - benchmark_qa.jsonl (all 40 beats)
  - chunk_05_handoff.md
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


def build_chunk_4_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_move, beat_json) pairs for Chunk 4 (Beats 29-40)."""

    # =========================================================================
    # BEAT 29: Box Fourteen at Eight O'Clock (Monday 8:05 AM)
    # =========================================================================
    move_29 = (
        "Arriving at the Founders' Archive fifty minutes later at eight-oh-five Monday morning "
        "alongside Clara and Henrik while Isabel speeds down to the courthouse to pull Richmond "
        "bar records on Catherine Caldwell, I stay respectfully one pace outside the brass vault "
        "threshold so nobody can claim I tampered with county shelves. Watching Clara turn her "
        "archive key in the Box Fourteen steel drawer, I ask Henrik quietly whether Evelyn Reid "
        "ever kept a duplicate copy of the eighteen sixty-four Sanctuary Charter anywhere outside "
        "this room, just in case Sheriff Martha did not leave town empty-handed at six-twenty-five."
    )
    beat_29 = {
        "turn_metadata": {
            "beat_id": 29,
            "scene_title": "Box Fourteen at Eight O'Clock",
            "location_id": "loc_founders_archive_vault",
            "in_world_timestamp": "2026-11-02T08:05:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 8:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50 minutes from 2026-11-02T07:15:00Z to 2026-11-02T08:05:00Z (Monday morning); relocates Damian, Clara, and Henrik from Halvorsen Manor front porch to the Founders' Archive vault.",
            "why_cut_here": "Enters right as Clara unlocks Box 14 expecting to secure the original 1864 Sanctuary Charter; cuts immediately on the shock discovery that Sheriff Martha emptied the charter sub-folder seven minutes before her 6:25 AM suspension, leaving only County Clerk Walter Hollis's 6:18 AM receipt and a torn strip of Evelyn Reid's linen marginalia.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to secure the original sealed 1864 Sanctuary Charter inside Box 14 before Catherine Caldwell reaches town at dusk; Henrik wants to verify what legal trap Judge Caldwell wrote into the parchment; Sheriff Martha's pre-suspension requisition has already gutted the vault.",
                    "what_if_they_fail": "Without the original sealed 1864 parchment, Virginia Special Heritage Enforcement executes a lawful daylight sweep of Halvorsen Manor at Wednesday 7:15 AM.",
                    "why_now": "47 hours and 10 minutes remain on Galloway's statutory clock, and Catherine Caldwell arrives from Richmond at dusk.",
                },
                "value_charge_flip": "archival_control: + -> stripped",
                "active_opposition_and_clock": "47h 10m until Wednesday 7:15 AM statutory sweep; Sheriff Martha's 6:18 AM pre-suspension requisition removed the original 1864 Charter from Box 14.",
                "someone_behaves_badly": "Henrik sharply blames himself for trusting county iron over his own cellar vault, snapping at Clara's calm procedural check before catching himself.",
            },
            "core_problem": "Clara assumed her municipal vault keys guaranteed custody of Box 14; Sheriff Martha exploited the seven-minute window between Arthur Penn's bank ouster and her 6:25 AM suspension to strip the charter legally on paper.",
            "pressure_and_dilemma": "They cannot report the charter stolen to Galloway without proving they lack possession, yet letting Martha hand the original parchment straight to Catherine Caldwell at dusk hands Caldwell total control of the revocation docket.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains completely unshielded by choice (blood clear since Sunday 8:13 PM); Sheriff Martha and Martin Galloway remain vervain-protected.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Active on Deputy Cole Harlan, currently covering day shift at the courthouse; did not block Martha's 6:18 AM civil clerk requisition because Clerk Hollis processed it administratively without deputy escorts.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian honors the threshold visibly by staying outside the brass vault rail and keeping all 1864 records open with Clara.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active on Arthur Penn offscreen at the courthouse clerk's annex after firing twice on the bridge and bank resignation.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Box 14's original 1864 Sanctuary Charter sub-folder was removed at 6:18 AM via an emergency Sheriff requisition signed by County Clerk Walter Hollis",
                        "A torn sliver of Evelyn Reid's linen marginalia stuck inside the steel sleeve cites a Two-Key Living Bloodline Clause and a 'No Forced Mind Within the County Seal' condition",
                    ],
                    "falsely_believes": [
                        "Walter Hollis signed the 6:18 AM requisition strictly under routine bureaucratic bullying from Martha without knowing what the parchment was"
                    ],
                    "hides": [
                        "Burning professional outrage at seeing her own archival chain of custody violated seven minutes before Martha lost her badge"
                    ],
                    "must_not_know": [
                        "Sheriff Martha already moved the original charter into Bramwell First National Bank Safe-Deposit Box 19 awaiting Catherine Caldwell"
                    ],
                    "nested_tom": [
                        "Clara realizes Henrik fears she will regret leaving her brass locket behind now that Martha is playing dirty with county vaults"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "No duplicate parchment exists; Judge Thomas Caldwell insisted on a single original wax-sealed linen charter stored in municipal custody",
                        "Martha seized the parchment at 6:18 AM using Clerk Walter Hollis's stamp",
                    ],
                    "falsely_believes": [
                        "Martha is hiding the original charter at her own house or cruiser lockbox until dusk"
                    ],
                    "hides": [
                        "Sharp guilt over a hidden line Evelyn Reid wrote into the 1864 covenant that he has not yet remembered word for word"
                    ],
                    "must_not_know": [
                        "Martha contacted Catherine Caldwell forty-eight hours earlier on Saturday afternoon"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "She removed the 1864 Sanctuary Charter cleanly at 6:18 AM before the 6:25 AM administrative suspension landed on her desk",
                        "The sealed folder now rests inside Bramwell First National Bank Safe-Deposit Box 19 under an escrow co-key set for Catherine Caldwell",
                    ],
                    "falsely_believes": [
                        "Clara and the Halvorsens will waste all of Monday morning chasing a courthouse clerk who is too timid to contradict a sheriff"
                    ],
                    "hides": [
                        "Cold satisfaction that her Saturday phone call to Richmond bought her a weapon stronger than any county badge"
                    ],
                    "must_not_know": [
                        "Isabel is already pulling Catherine Caldwell's Virginia bar filings and Saturday toll records at the courthouse press terminal"
                    ],
                },
            },
            "cause_and_effect": "Beat 28 (Galloway gave 48 hours to produce the original sealed 1864 Sanctuary Charter from the Archive vault) -> Because Sheriff Martha exploited the seven minutes before her 6:25 AM suspension to pull the sub-folder through County Clerk Walter Hollis -> Clara opens Box 14 to find an empty linen sleeve, a 6:18 AM county receipt, and a torn marginal strip revealing the 'No Forced Mind' clause, sending them straight to the courthouse to intercept Hollis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Panic loudly and collapse onto a chair despairing that everything is lost.",
                    "original_chosen_reaction": "Pinch the carbon requisition slip with clinical archivist fury, read the exact timestamp 6:18 AM aloud, and immediately isolate the torn scrap of Evelyn Reid's linen margin caught on the brass brad.",
                    "new_light_reframe": "Turns an archival defeat into a forensic lead: Martha left Walter Hollis's ink signature and a crucial clause clue right in the drawer.",
                    "voice_fingerprint_check": "Crisp archival precision sharpened by quiet, dangerous anger.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Brood silently in the corner blaming Damian.",
                    "original_chosen_reaction": "Snap impatiently at himself for trusting nineteenth-century iron locks, apologize in half a breath, and name Judge Caldwell's single-copy rule plainly so they do not waste an hour searching the manor.",
                    "new_light_reframe": "Shows genuine fraternal accountability and grounded friction under time pressure.",
                    "voice_fingerprint_check": "Direct, austere, historically exact.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, predatory clarity rising behind his ribs as he sees Martha's 6:18 AM ambush, deliberately checked by his promise to stay on Clara's side of the brass rail.",
                    "whole_life_pressure": "The faint dry chill of early November clings to his wool sleeves from the quick walk up Courthouse Hill.",
                    "sensory_perceptions": {
                        "sight": "Overhead fluorescent light glinting off the empty steel drawer of Box 14, a pink carbon requisition slip in Clara's fingers, and a ragged linen corner caught on a brass fastener.",
                        "hearing": "The metallic scrape of the steel file rail and the steady hum of the vault dehumidifier.",
                        "touch_and_kinesthetics": "Cool brass railing under his fingertips as he holds his stance outside the vault door.",
                        "smell": "Old acid-free linen boxes, floor wax, and faint cedar from Henrik's coat.",
                        "taste": "Clean morning coffee still faint on his tongue.",
                    },
                    "triggered_memories": [
                        "Watching Judge Thomas Caldwell melt burgundy sealing wax over a single heavy sheet of rag linen in October 1864 while rain drummed on the courthouse slate."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-quiet tactical poise",
                        "hidden_underlying_emotion": "Fierce protectiveness seeing Martha strike directly at Clara's professional vault",
                    },
                    "needs": [
                        "Trace the original 1864 Charter from Clerk Walter Hollis before Catherine Caldwell arrives at dusk",
                        "Keep every counter-move clean under the Unshielded Threshold Covenant",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce territorial pride over her municipal vault colliding with a chill of recognition seeing her ancestor's torn handwriting left behind.",
                    "whole_life_pressure": "Two county budget folders she promised the town treasurer by ten o'clock are still sitting untouched on her front desk.",
                    "sensory_perceptions": {
                        "sight": "An empty acid-free folder in Box 14 with Walter Hollis's shaky blue ink across a pink sheriff transfer slip stamped 06:18.",
                        "hearing": "The faint rattle of brass keys on her ring and Henrik's tight exhalation behind her shoulder.",
                        "touch_and_kinesthetics": "Dry rag-paper grain of the torn 1864 corner pinched between her thumb and forefinger.",
                        "smell": "Archival dust, iron drawer grease, and clean winter air from the corridor.",
                        "taste": "Bitter black coffee from Halvorsen Manor.",
                    },
                    "triggered_memories": [
                        "Her mentor at Virginia Commonwealth University warning her that corrupt officials never burn a deed when they can misfile it under an administrative slip."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-calm forensic fury",
                        "hidden_underlying_emotion": "Startled awe realizing Evelyn Reid wrote a free-will clause straight into the 1864 county charter",
                    },
                    "needs": [
                        "Corner County Clerk Walter Hollis before Martha's transfer disappears behind private escrow",
                        "Understand what the 'No Forced Mind' marginal clause means for Damian and Henrik",
                    ],
                    "intentions": "Show Damian and Henrik the 6:18 AM receipt and the torn marginal strip, then march straight to the Courthouse Clerk's wing to find Hollis.",
                    "internal_monologue": "Six-eighteen AM. Seven minutes before the Commonwealth Attorney pulled her badge, Martha bullied poor Walter Hollis into unlocking my annex. And she tore the corner pulling it out in a rush. Let us see what Evelyn actually inked on that edge.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 vigilance flaring into self-reproach for assuming county iron would keep the charter safe.",
                    "whole_life_pressure": "His phone buzzed once in his coat pocket with a text from Isabel asking them to meet her outside the Courthouse east hall.",
                    "sensory_perceptions": {
                        "sight": "Clara lifting the ragged one-inch strip of yellowed nineteenth-century linen up to the vault lamp.",
                        "hearing": "The low mechanical hum of the archive air filter and distant footsteps down the limestone hall.",
                        "touch_and_kinesthetics": "His leather gloves folded tightly inside his coat pocket.",
                        "smell": "Dry rag parchment and cold limestone.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid dipping her iron-gall nib twice to add a clean marginal line beside Judge Caldwell's signature while Henrik held the tallow lamp steady."
                    ],
                    "emotions": {
                        "surface_emotion": "Curt, clipped frustration",
                        "hidden_underlying_emotion": "Deep unease knowing Judge Caldwell's Clause Four could turn Damian's own Tuesday compulsion of Isabel into a legal execution order",
                    },
                    "needs": [
                        "Tell Damian and Clara honestly that no second original exists",
                        "Reach Isabel and Walter Hollis at the courthouse before nine o'clock",
                    ],
                    "intentions": "Confirm there is no duplicate charter, explain the marginal line plainly, and follow Clara straight to the courthouse.",
                    "internal_monologue": "There is no duplicate. Judge Caldwell smashed the second wax matrix in front of us in sixty-four so neither side could forge a spare. If Catherine Caldwell gets hold of that original sheet before dusk, she will wield Clause Four like an axe.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative adrenaline firing on all cylinders after pulling a goldmine from Virginia State Bar filings.",
                    "whole_life_pressure": "Her editor already called twice demanding her afternoon follow-up draft on Arthur Penn's bank ouster.",
                    "sensory_perceptions": {
                        "sight": "Three printed Virginia State Corporation Commission filings fanned across a Courthouse press bench showing Catherine Caldwell as registered counsel for Piedmont Heritage Holdings.",
                        "hearing": "Heels clicking sharply across the marble corridor and Councilman Penn's muffled, furious shouting behind the Law Library door.",
                        "touch_and_kinesthetics": "Warm laser-printer paper curled in her left hand.",
                        "smell": "Toner ink and courthouse floor polish.",
                        "taste": "Lukewarm gas-station espresso.",
                    },
                    "triggered_memories": [
                        "Spotting a shell-company overlap in a Richmond highway contract three years ago that won her first state press award."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-bright journalistic triumph",
                        "hidden_underlying_emotion": "Sharp professional alarm realizing Catherine Caldwell is far more connected than a simple estate heir",
                    },
                    "needs": ["Brief Clara and Damian immediately outside the Courthouse east corridor"],
                    "intentions": "Flag down Deputy Harlan for a hallway check and wait for Clara, Damian, and Henrik at the east doors.",
                    "internal_monologue": "Piedmont Heritage Holdings, two Richmond hunter-family trusts, and a twelve-minute toll call from Martha's county landline Saturday at four-ten PM. Galloway thinks Caldwell woke up at five AM out of civic duty. Wait until Clara sees this.",
                    "offscreen_activity": "At the Courthouse press terminal, Isabel pulls Catherine Caldwell's Virginia bar and corporate trust filings plus Saturday's county toll log, then texts Henrik to meet her in the east corridor.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE VAULT - MORNING\n\n"
                "Cold overhead light washes across gray steel cabinets. CLARA slides Box Fourteen open, lifts an acid-free sub-folder, and freezes over a single pink carbon slip. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_sanctuary_charter",
                    75,
                    {
                        "spatial_location": "missing_from_box_14_requisitioned_0618",
                        "ownership_possession": "npc_sheriff_martha_chain_of_custody",
                        "physical_condition": "removed_at_0618_with_torn_margin_left_behind",
                    },
                    "Clara discovers the original 1864 Mill Creek Sanctuary Charter was removed from Box 14 at 6:18 AM under Sheriff Martha's emergency requisition",
                )
                + "\n\n"
                "CLARA\n"
                "She beat us by an hour and forty minutes. Sheriff Emergency Requisition Form Four, stamped six-eighteen this morning. Seven minutes before the Commonwealth Attorney suspended her badge. Signed by Walter Hollis from the County Clerk's desk.\n\n"
                "HENRIK\n"
                "(stepping sharply to the steel drawer, voice clipped)\n"
                "There is no duplicate, Damian. Judge Thomas Caldwell shattered the second wax matrix in front of us in October eighteen sixty-four so nobody could forge a counter-copy. I trusted county iron when I should have kept my eyes on that clerk's door. Forgive me, Clara. That was careless.\n\n"
                "CLARA\n"
                "Save the guilt for five minutes, Henrik. Martha pulled it out so fast she snagged the bottom stitch on my brass clip. Look at what stayed inside the sleeve.\n\n"
                "Clara lifts a ragged inch of yellowed rag linen cleanly toward the fluorescent lamp. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "founders_archive_vault",
                        "emotional": "stunned_fierce_resolve -> ice_calm_forensic_fury",
                        "knowledge_gained": "martha_pulled_charter_0618_via_hollis_and_clause_four_no_forced_mind",
                    },
                    "Clara uncovers Martha's 6:18 AM requisition via Walter Hollis and reads Evelyn Reid's torn 1864 marginalia",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {
                        "location": "founders_archive_vault",
                        "emotional": "poised_flank_sentinel -> austere_alarmed_candor",
                        "knowledge_gained": "martha_took_only_original_charter_at_0618",
                    },
                    "Henrik confirms no duplicate parchment exists and recognizes Evelyn Reid's Clause Four marginalia",
                )
                + "\n\n"
                "CLARA\n"
                "That is Evelyn Reid's neat iron-gall hand in the margin. Listen to the broken line: 'Sanctuary stands solely by Dual Bloodline Witness and falls void upon proven forced mind within the county seal.' Henrik, what did Judge Caldwell write into Clause Four?\n\n"
                "HENRIK\n"
                "Exactly what you just read, Clara. If a living Caldwell heir proves either that the original sealed parchment is gone, or that either of us violated a resident's free will inside Bramwell Crossing after renewal, Virginia Heritage code strips Halvorsen Manor's protection on the spot. No appeal.\n\n"
                "CLARA\n"
                "(locking Box Fourteen briskly, eyes sharp on Damian across the brass rail)\n"
                "Which explains why Martha wanted the original parchment out of my custody before nine. If she hides it until Wednesday sunrise, Galloway sweeps the house by default. If Catherine Caldwell produces it herself at dusk, she uses Clause Four like a scalpel. And notice what else, Damian?\n\n"
                "HENRIK\n"
                "Isabel's phone just buzzed mine. She is waiting in the Courthouse east hall with Catherine Caldwell's Richmond bar files, and she says Walter Hollis is sitting right down the hall.\n\n"
                "CLARA\n"
                "Then we do not waste a second guessing where Martha hid Box Fourteen. Walter Hollis signed his own thirty-year clerk's name onto that pink carbon at six-eighteen, and he is about to tell us where he sent my parchment."
            )
        },
        "player_handoff": {
            "active_dilemma": "Box 14 is empty: Sheriff Martha used County Clerk Walter Hollis at 6:18 AM to remove the only original 1864 Sanctuary Charter seven minutes before her suspension, and Evelyn Reid's torn margin warns that proven compulsion inside Bramwell Crossing voids sanctuary under Clause Four.",
            "prompt": "Thirty-five minutes later at 8:40 AM in the Courthouse east corridor, Isabel is waiting with Catherine Caldwell's Richmond bar filings and Deputy Harlan is patrolling the hall near the Law Library. How do you press Isabel's intel and test what Harlan knows without tripping alarms?",
        },
    }

    # =========================================================================
    # BEAT 30: The Richmond Syndicate (Monday 8:40 AM)
    # =========================================================================
    move_30 = (
        "Striding quietly down the marble Courthouse east corridor at eight-forty beside Clara while "
        "Henrik stays outside in the sedan watching the bank and courthouse steps, I meet Isabel "
        "against the limestone alcove and let her lay her Virginia State Bar printouts straight "
        "into Clara's hands. When Acting Day-Shift Deputy Cole Harlan pauses beside the Law Library "
        "double doors with his clipboard, I greet him mildly without leaning an inch into his space "
        "and ask whether suspended sheriffs are still allowed to requisition nineteenth-century "
        "county deeds before sunrise, or if Walter Hollis is currently entertaining Councilman "
        "Arthur Penn inside that library."
    )
    beat_30 = {
        "turn_metadata": {
            "beat_id": 30,
            "scene_title": "The Richmond Syndicate",
            "location_id": "loc_courthouse_east_corridor",
            "in_world_timestamp": "2026-11-02T08:40:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 8:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35 minutes from 2026-11-02T08:05:00Z to 2026-11-02T08:40:00Z (Monday morning); relocates Damian and Clara to the Courthouse east corridor while Henrik holds watch outside.",
            "why_cut_here": "Pays off Isabel's independent Richmond bar research (exposing Catherine Caldwell's Hunter-backed land syndicate and Martha's secret Saturday call) and Harlan's procedural integrity; cuts right as Deputy Harlan warns that a furious Councilman Penn is inside the Law Library dictating paperwork to Walter Hollis while refusing to touch a single pen.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants to verify why a high-priced Richmond Supreme Court appellate litigator is chasing a small-town 1864 deed; Clara wants Deputy Harlan's formal chain-of-custody witness on Martha's 6:18 AM seizure; Harlan wants clean courthouse order after Monday morning's administrative earthquake.",
                    "what_if_they_fail": "If Penn and Hollis execute an escrow transfer for Catherine Caldwell before dusk, the original 1864 Charter disappears behind Richmond attorney-client privilege.",
                    "why_now": "Arthur Penn is inside the Law Library with Walter Hollis right now, and Catherine Caldwell hits town at 5:15 PM dusk.",
                },
                "value_charge_flip": "opponent_scope: local_dispute -> state_syndicate",
                "active_opposition_and_clock": "46h 35m until Wednesday 7:15 AM sweep; Catherine Caldwell's Piedmont Heritage Holdings syndicate arrives at dusk; Arthur Penn is active inside the Law Library right now.",
                "someone_behaves_badly": "Isabel cuts off Clara's thank-you crisply, reminding both Clara and Damian that she is not their personal research assistant and that her Monday afternoon piece will print every lawful fact about the 1864 charter regardless of who it burns.",
            },
            "core_problem": "Everyone assumed Catherine Caldwell was merely an offended estate heir alerted at 5:00 AM; Isabel's filings prove Martha called Caldwell Saturday afternoon and Caldwell fronts a wealthy Richmond heritage syndicate.",
            "pressure_and_dilemma": "Isabel's fierce press independence is both their sharpest weapon against Caldwell's syndicate and a live risk if she digs into Clause Four's 'forced mind' wording; meanwhile Penn has figured out a clever workaround to keep operating without touching a pen.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded in the public corridor; Sheriff Martha remains vervain-protected off-site during her suspension.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Remains fully suppressed by Clara's killswitch; Isabel acts out of pure autonomous investigative pride.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Active on Deputy Cole Harlan; no off-book weapon order is occurring right now, so Harlan acts strictly on his own crisp academy professionalism while noting Martha's 6:18 AM requisition fell seven minutes before her suspension.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully honored; Damian exerts zero pressure on Harlan or Isabel.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active on Councilman Penn inside the Law Library right now, driving his bizarre refusal to pick up any pen while shouting dictation at Clerk Hollis.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Catherine Caldwell is chief appellate counsel for Piedmont Heritage Holdings, a Richmond land-trust syndicate backed by old Virginia Hunter families",
                        "Sheriff Martha's county landline placed a twelve-minute toll call to Caldwell's Richmond office Saturday at 4:10 PM, thirty-seven hours before Galloway's 5:00 AM inquiry",
                        "Box 14's original 1864 Charter was removed by Martha at 6:18 AM via Clerk Walter Hollis",
                    ],
                    "falsely_believes": [
                        "Caldwell's interest is strictly historical land-control and elite Richmond syndicate politics rather than a $40 million mineral/water-rights mortgage"
                    ],
                    "hides": [
                        "She already requested the municipal tax-lien ledger on Piedmont Heritage Holdings from her Richmond courthouse contact"
                    ],
                    "must_not_know": [
                        "Damian is about to propose a conditional compulsion on Clerk Walter Hollis to Clara"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Sheriff Martha signed an administrative requisition at 6:18 AM, seven minutes before the Commonwealth Attorney's suspension order hit dispatch at 6:25 AM",
                        "Councilman Arthur Penn is currently inside the Law Library with his private attorney dictating a property proxy to Clerk Walter Hollis while refusing to touch a single fountain pen",
                    ],
                    "falsely_believes": [
                        "Arthur Penn is avoiding fountain pens simply out of nervous superstitious shock after losing his bank chairmanship this morning"
                    ],
                    "hides": [
                        "Quiet disbelief watching the richest man in Bramwell Crossing recoil from a ballpoint pen like a rattlesnake"
                    ],
                    "must_not_know": [
                        "Damian planted both trg_deputy_vervain_blindspot on him and trg_penn_ledger_candor_vow on Councilman Penn"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Martha colluded with Catherine Caldwell on Saturday afternoon, proving Galloway's 5:00 AM alert was not an organic surprise",
                        "Arthur Penn is inside the Law Library right now working around Damian's Signed-Ink compulsion by refusing to hold a pen",
                    ],
                    "falsely_believes": [
                        "Walter Hollis still has the original 1864 Charter locked somewhere inside the Courthouse Clerk's wing"
                    ],
                    "hides": [
                        "A sharp flash of respect for how cunningly Arthur Penn adapted to a compulsion he does not even realize he carries"
                    ],
                    "must_not_know": [
                        "The charter is already inside Bramwell First National Bank Safe-Deposit Box 19"
                    ],
                },
            },
            "cause_and_effect": "Beat 29 (Box 14 revealed Martha's 6:18 AM requisition through Clerk Walter Hollis) -> Because Damian and Clara intercept Isabel and Deputy Harlan in the Courthouse east corridor -> Isabel exposes Martha's Saturday call to Caldwell's Richmond syndicate, and Harlan reveals Penn is right behind the Law Library doors dictating a pen-free proxy to Walter Hollis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Cheerfully team up as Damian's loyal sidekick and promise to bury anything inconvenient.",
                    "original_chosen_reaction": "Hand over the bar filings crisply, immediately draw a hard editorial boundary reminding them she writes for the Chronicle and not Halvorsen Manor, and watch Clara's reaction to the Saturday toll log.",
                    "new_light_reframe": "Reinforces Isabel's fierce press independence and raises the stakes: she is an ally of truth, not a house pet.",
                    "voice_fingerprint_check": "Fast, punchy investigative reporter cadence with zero sentimentality.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Whisper conspiratorially and promise to break rules to help Damian.",
                    "original_chosen_reaction": "Give a deadpan, strictly by-the-book account of the 6:18 AM timestamp versus the 6:25 AM suspension, then add an almost amused procedural note about Arthur Penn refusing to hold a ballpoint pen inside the Law Library.",
                    "new_light_reframe": "Shows Harlan's uncorrupted county professionalism while inadvertently alerting Damian and Clara to Penn's clever workaround.",
                    "voice_fingerprint_check": "Measured Virginia county law-enforcement clarity with dry rural understatement.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp intellectual amusement flaring at the news that Arthur Penn is dodging fountain pens like live wires, balanced by keen alertness to Catherine Caldwell's Saturday collusion with Martha.",
                    "whole_life_pressure": "Morning courthouse foot traffic echoes down the marble corridor, carrying the smell of wet wool coats and floor wax.",
                    "sensory_perceptions": {
                        "sight": "Isabel tapping a highlighted Saturday 4:10 PM phone entry on her printout while Deputy Harlan rests a brass pen neatly along his county clipboard.",
                        "hearing": "Councilman Penn's muffled, pompous bark carrying dimly through the oak transom of the Law Library twenty feet down the hall.",
                        "touch_and_kinesthetics": "Cold marble draft brushing past his wool coat.",
                        "smell": "Fresh laser toner, rain-damp limestone, and lemon oil from the wood paneling.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "An old Richmond barrister in 1894 who tried to sign a land deed with a wax thumbprint after swearing he would never pick up a quill again."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, attentive calm",
                        "hidden_underlying_emotion": "Keen strategic focus sizing up both Caldwell's syndicate and Walter Hollis behind that oak door",
                    },
                    "needs": [
                        "Observe Arthur Penn's workaround and learn where Walter Hollis sent Box 14's charter",
                        "Keep every next step transparent with Clara under the covenant",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Lingering pride in her own autonomy making her doubly careful never to sound like she is taking orders from Halvorsen Manor.",
                    "whole_life_pressure": "Her phone screen shows two missed calls from her managing editor asking whether the Commonwealth Attorney will comment by noon.",
                    "sensory_perceptions": {
                        "sight": "Clara scanning the Piedmont Heritage Holdings incorporation page with sharp, swift comprehension.",
                        "hearing": "The heavy brass hinge of the courthouse lobby door thudding shut down the stairs.",
                        "touch_and_kinesthetics": "Her reporter's pen clipped firmly inside her leather jacket lapel.",
                        "smell": "Floor wax and damp newsprint.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": [
                        "Swearing to herself Saturday night on the Gala veranda that she would never again be anybody's uncredited messenger."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental independence",
                        "hidden_underlying_emotion": "Genuine concern for Clara walking straight into a Richmond Supreme Court litigator's crosshairs",
                    },
                    "needs": [
                        "Put Catherine Caldwell's Saturday collusion on Clara's radar cleanly",
                        "Hold her own editorial distance while staying close enough to cover the story",
                    ],
                    "intentions": "Deliver the corporate filings and Saturday toll log, state her press boundary flatly, and head back to track Caldwell's hotel arrival.",
                    "internal_monologue": "Martha called Catherine Caldwell at four-ten Saturday afternoon, four hours before the Gala even opened. That means this whole revocation docket was loaded in Richmond before Penn even embarrassed himself on the bridge. Clara deserves the map, and my readers deserve the whole rotten syndicate.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief that Isabel stayed fiercely independent rather than retreating, paired with sudden tactical focus on the oak Law Library door.",
                    "whole_life_pressure": "She left her heavy wool scarf on the Archive counter and feels the marble hallway chill across her collar.",
                    "sensory_perceptions": {
                        "sight": "Piedmont Heritage Holdings printed in bold black type above Catherine Caldwell's Virginia Bar number.",
                        "hearing": "Harlan's steady boots halting beside the oak transom and Arthur Penn's sharp voice carrying through the wood.",
                        "touch_and_kinesthetics": "Crisp laser paper rustling lightly between her fingers.",
                        "smell": "Toner ink and old courthouse cedar.",
                        "taste": "Dry focus.",
                    },
                    "triggered_memories": [
                        "Her grandfather saying that whenever Richmond lawyers show up in a mountain county on a Monday, somebody already counted the timber twice."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, laser-sharp composure",
                        "hidden_underlying_emotion": "Dawning admiration for Isabel's reporting mixed with acute urgency over Box 14",
                    },
                    "needs": [
                        "Verify what Arthur Penn is dictating to Walter Hollis right now",
                        "Pin down the exact physical location of the original 1864 Charter",
                    ],
                    "intentions": "Thank Isabel on equal footing without crowding her boundary, hear Harlan's report cleanly, and step toward the Law Library door with Damian.",
                    "internal_monologue": "So Martin Galloway is not even the real engine behind this—Martha phoned Richmond Saturday afternoon. And Arthur Penn is inside that library refusing to touch a pen. Clever old fox. Let us see what he is forcing Walter Hollis to stamp.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Active Public-Dispatch Conscience Protocol sitting quietly dormant while his own natural Virginia academy integrity keeps him strictly by the book.",
                    "whole_life_pressure": "He is covering two deputy shifts back-to-back since Martha's suspension left the county desk short-handed until four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Clara holding a stack of Richmond printouts beside Damian's calm dark coat and Isabel's press badge.",
                        "hearing": "The courthouse radiator clanking once behind the marble bench and Penn barking inside the Law Library.",
                        "touch_and_kinesthetics": "Weight of his county radio clipped neatly to his left shoulder strap.",
                        "smell": "Lemon wood polish and wet boots.",
                        "taste": "Plain black station coffee.",
                    },
                    "triggered_memories": [
                        "His academy sergeant telling him that when a suspended boss pulls a file seven minutes before her suspension, you log the clock to the second."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, dry county professionalism",
                        "hidden_underlying_emotion": "Quiet amusement watching Arthur Penn act terrified of ordinary ink pens",
                    },
                    "needs": [
                        "Keep the courthouse corridor lawful and calm during Monday morning business",
                        "Give Clara accurate public-record timestamps without overstepping his deputy lane",
                    ],
                    "intentions": "Confirm the 6:18 AM timestamp gap cleanly, warn them Penn is inside with Hollis right now, and continue his corridor patrol.",
                    "internal_monologue": "Six-eighteen AM on the slip, six-twenty-five on the Commonwealth Attorney's fax. Legally Martha still held the badge for those seven minutes, dirty as it smells. And Arthur Penn is in there waving both hands behind his back like a Bic pen might bite him.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "trg_penn_ledger_candor_vow sitting coiled like a wire whenever his hand drifts near ink, driving a fierce conscious terror of touching any pen after two catastrophic confessions.",
                    "whole_life_pressure": "His wife has already locked his study door at home and his Richmond banker gave him until Tuesday noon to contain the scandal.",
                    "sensory_perceptions": {
                        "sight": "County Clerk Walter Hollis blinking nervously behind wire spectacles above a rubber county notary stamp.",
                        "hearing": "His own clipped voice echoing off the Law Library bookshelves.",
                        "touch_and_kinesthetics": "Both hands clasped rigidly behind his cashmere coattails away from the brass inkstand.",
                        "smell": "Old calfskin law reporters and stale cologne.",
                        "taste": "Sour stomach acid.",
                    },
                    "triggered_memories": [
                        "Listening to his own voice blurt out Elias Penn's 312 forged timber acres in front of four bank attorneys at six-ten this morning."
                    ],
                    "emotions": {
                        "surface_emotion": "Blistering patrician arrogance",
                        "hidden_underlying_emotion": "Cold, frantic dread that his own tongue turns traitor the second his fingers touch a fountain pen",
                    },
                    "needs": ["Execute a stamped proxy transfer of Council archival authority to Catherine Caldwell without touching ink"],
                    "intentions": "Force Walter Hollis to stamp and witness his dictated oral proxy before anyone walks through the door.",
                    "internal_monologue": "Twice! Twice I pick up a pen and blurt out great-grandfather's cellar like a lunatic! Fine. I will not touch ink anywhere in this county. Let Hollis stamp the dictated proxy under Virginia oral-attestation code and let Catherine Caldwell crush Halvorsen Manor by sundown.",
                    "offscreen_activity": "Inside the Law Library with both hands clasped behind his back, Arthur Penn dictates an oral archival-escrow proxy to rattled County Clerk Walter Hollis so Caldwell can claim control of Box 14's records.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE EAST CORRIDOR - MORNING\n\n"
                "ISABEL fans three crisp Virginia State Bar printouts across the marble ledge beside CLARA. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {
                        "location": "courthouse_east_corridor",
                        "emotional": "triumphant_alert_warning -> sharp_autonomous_briefing",
                        "knowledge_gained": "caldwell_fronts_piedmont_heritage_holdings_and_martha_called_saturday",
                    },
                    "Isabel delivers Catherine Caldwell's corporate syndicate filings and Martha's Saturday phone log while asserting strict press independence",
                )
                + "\n\n"
                "ISABEL\n"
                "Read line three before you thank me, Clara, and do not thank me anyway. I am covering a statehouse story, not running errands for Halvorsen Manor. Catherine Caldwell is chief appellate counsel for Piedmont Heritage Holdings, a Richmond land trust funded by three old Virginia Hunter families. And Martha's county desk placed a twelve-minute toll call to Caldwell's private line Saturday at four-ten PM.\n\n"
                "CLARA\n"
                "(finger tracing the Saturday timestamp cleanly)\n"
                "Four-ten Saturday afternoon. Four hours before the Gala even started. Which means Investigator Galloway did not wake Catherine Caldwell up at five this morning. Martha invited her two days ago as a kill switch.\n\n"
                "ISABEL\n"
                "Exactly. And if your eighteen sixty-four charter shows up in public hands before Wednesday, I print every lawful syllable of it, whoever it burns. Clear?\n\n"
                "CLARA\n"
                "Crystal clear, Isabel. I would not trust your paper if you promised anything else.\n\n"
                "DEPUTY HARLAN steps neatly past the Law Library oak double doors, tucking his brass pen behind his clipboard. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    25,
                    {
                        "location": "courthouse_east_corridor",
                        "emotional": "iron_channel_one_integrity -> dry_procedural_alertness",
                    },
                    "Deputy Harlan logs the 6:18 AM pre-suspension requisition gap and warns that Penn is inside the Law Library with Clerk Hollis",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "Morning, Miss Reid. Mr. Halvorsen. Before you ask about that pink requisition slip from Box Fourteen, I already checked the dispatch stamp. Sheriff Martha logged her withdrawal with Clerk Hollis at six-eighteen. The Commonwealth Attorney's administrative suspension did not hit our fax tray until six-twenty-five. Seven minutes on the right side of the clock, strictly on paper.\n\n"
                "CLARA\n"
                "Seven minutes to strip an uncatalogued nineteenth-century charter out of my vault. Is Walter Hollis in his office right now, Deputy?\n\n"
                "DEPUTY HARLAN\n"
                "(glancing dryly toward the oak transom as muffled shouting echoes inside)\n"
                "He is right behind those Law Library doors with Councilman Arthur Penn. Funniest courthouse sight I have seen in nine years, honestly. Penn marched in here red-faced ten minutes ago demanding Walter stamp an emergency oral proxy for some Richmond lawyer, and Penn refuses to pick up a single ballpoint pen. Keeps both hands locked behind his coattails like the inkstand might bite him.\n\n"
                "CLARA\n"
                "(shooting one razor-sharp sideways glance at Damian, voice calm)\n"
                "Dictating without touching ink. Well, nobody ever accused Arthur Penn of being slow on legal loopholes. Thank you, Deputy. We will keep the library door open."
            )
        },
        "player_handoff": {
            "active_dilemma": "Arthur Penn has cleverly deduced how to work around trg_penn_ledger_candor_vow by dictating an oral proxy to County Clerk Walter Hollis without touching a pen, and Walter Hollis is the only man in town who knows where Martha hid Box 14's original 1864 Sanctuary Charter.",
            "prompt": "You have twenty-five minutes before the clerk's morning window closes. How do you step into the Law Library, disrupt Penn's workaround, and strictly honor trg_hearth_threshold_covenant with Clara if you intend to plant a conditional compulsion on unshielded Clerk Walter Hollis?",
        },
    }

    # =========================================================================
    # BEAT 31: Dictated Without Ink (Monday 9:05 AM — New Trigger #1 Planted!)
    # =========================================================================
    move_31 = (
        "Pushing the tall oak Law Library door cleanly open at nine-oh-five beside Clara just as "
        "Arthur Penn finishes barking his pen-free oral proxy at trembling County Clerk Walter "
        "Hollis, I pause politely by the brass umbrella stand and remark aloud that Virginia Code "
        "requires a notary witness to verify every page before stamping a proxy, which sends Penn "
        "storming out in crimson fury rather than risk picking up a fountain pen in front of us. "
        "Once the door clicks shut behind Penn, I turn straight to Clara before taking a single "
        "step toward Hollis and state every clause aloud for her approval under our covenant: if "
        "she consents, I will plant a strict archival provenance scruple on Walter Hollis so "
        "whenever any out-of-county lawyer, suspended official, or courier tries to move or bury "
        "an 1864 deed without declaring its exact vault location, lockbox number, and chain-of-"
        "custody seal on the recorded clerk's intercom, Hollis feels an urgent civil-service duty "
        "to announce every digit aloud over the open counter mic and hand Clara a signed carbon "
        "receipt, pausing automatically under physical threat or courtroom gag order."
    )
    beat_31 = {
        "turn_metadata": {
            "beat_id": 31,
            "scene_title": "Dictated Without Ink",
            "location_id": "loc_courthouse_law_library",
            "in_world_timestamp": "2026-11-02T09:05:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 9:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25 minutes from 2026-11-02T08:40:00Z to 2026-11-02T09:05:00Z (Monday morning); moves inside the Courthouse Law Library.",
            "why_cut_here": "Pays off Arthur Penn's rational pen-free workaround to trg_penn_ledger_candor_vow, demonstrates Damian's faithful compliance with trg_hearth_threshold_covenant (explicit prior clause disclosure to Clara), and plants New Trigger #1 (`trg_hollis_chain_of_custody_tell`) on unshielded Clerk Walter Hollis right before time-skipping to Catherine Caldwell's dusk arrival.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Penn wants Hollis to stamp an oral escrow proxy without Penn touching ink; Damian wants Clara's explicit covenant approval to turn Hollis's bureaucratic caution into a live provenance trap against Catherine Caldwell; Clara wants to recover Box 14 without violating her own moral ceiling.",
                    "what_if_they_fail": "If Hollis hides Martha's transfer behind quiet county paperwork at dusk, Caldwell files a clean 'missing-charter default' and locks Halvorsen Manor into a Wednesday sunrise sweep.",
                    "why_now": "Penn is seconds from escaping with a stamped proxy, and Hollis will sit at the main Clerk's counter when Catherine Caldwell walks in at dusk.",
                },
                "value_charge_flip": "archival_blindness: - -> primed_countertrap",
                "active_opposition_and_clock": "46h 10m to Wednesday 7:15 AM sweep; 8h 10m until Catherine Caldwell reaches Bramwell Crossing at 5:15 PM dusk; Penn storms off furious to warn Caldwell.",
                "someone_behaves_badly": "Clara forces Damian to add a hard sunset expiration and zero-humiliation safeguard onto Walter Hollis before she gives her nod, reminding him crisply that Walter Hollis is a frightened fifty-eight-year-old clerk with a pension, not a chess pawn like Arthur Penn.",
            },
            "core_problem": "Penn's pen-free proxy proves intelligent enemies adapt around narrow compulsions, while Clara insists that even necessary counter-compulsions on ordinary townspeople must carry tight ethical guardrails.",
            "pressure_and_dilemma": "Walter Hollis is too terrified of Sheriff Martha and Richmond lawyers to volunteer where Box 14 went if merely asked politely, yet overriding him brutally would turn Damian into the very tyrant Clara refuses to love.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "County Clerk Walter Hollis wears zero vervain; Clara stands unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan holds his routine corridor post outside the open Law Library door.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "FIRES CLEANLY: Damian discloses every exact clause of trg_hollis_chain_of_custody_tell to Clara beforehand, accepts her added pension-protection guardrail, and proceeds only after her explicit verbal consent.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Does NOT fire because Arthur Penn keeps both hands locked behind his coattails and refuses to touch a pen, proving intelligent rational workaround behavior.",
                },
            ],
            "who_knows_what": {
                "npc_councilman_penn": {
                    "knows": [
                        "Damian and Clara just walked in and quoted the Virginia notary verification statute, ruining his rushed oral proxy",
                        "Catherine Caldwell arrives at dusk and will still need his courthouse cooperation",
                    ],
                    "falsely_believes": [
                        "Storming out without touching a pen kept him safely ahead of whatever nerve spell rattled him at the bridge and bank"
                    ],
                    "hides": [
                        "Blistering humiliation realizing he cannot even sign his own name inside Bramwell County without risking financial ruin"
                    ],
                    "must_not_know": [
                        "Damian is about to plant trg_hollis_chain_of_custody_tell on Walter Hollis the moment the oak door shuts"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "Sheriff Martha used a 6:18 AM emergency slip to pull the 1864 Sanctuary Charter and instructed him to log a dusk escrow transfer when Richmond counsel arrives",
                        "Clara Reid is watching him closely with the dark-haired Halvorsen visitor",
                    ],
                    "falsely_believes": [
                        "His sudden burst of ironclad procedural pride about announcing every 1864 deed's vault shelf and lockbox code over the recorded counter mic is purely his own thirty-year Virginia clerk's instinct to protect his pension from Richmond lawsuits"
                    ],
                    "hides": [
                        "Deep nervous relief at feeling a crisp, lawful rulebook settle in his mind after a terrifying morning with Martha and Penn"
                    ],
                    "must_not_know": [
                        "Damian just planted trg_hollis_chain_of_custody_tell in his mind with Clara's explicit prior consent"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Every exact clause, exception, and hard invariant of trg_hollis_chain_of_custody_tell because Damian disclosed them before speaking to Hollis",
                        "Hollis will keep his dignity, pension, and sharp mind intact while exposing whoever tries to hide an 1864 deed at the counter",
                    ],
                    "falsely_believes": [
                        "Hollis's provenance scruple will simply reveal a courthouse basement locker rather than a private bank safe-deposit box"
                    ],
                    "hides": [
                        "Quiet, deep steadiness seeing Damian accept her ethical guardrail without a trace of resentment or mockery"
                    ],
                    "must_not_know": [
                        "Catherine Caldwell is bringing a felony accessory subpoena aimed squarely at Clara herself at dusk"
                    ],
                },
            },
            "cause_and_effect": "Beat 30 (Harlan reported Penn dictating a pen-free proxy to Walter Hollis inside the Law Library) -> Because Damian disrupts Penn's workaround legally and secures Clara's explicit covenant approval with pension safeguards before planting trg_hollis_chain_of_custody_tell on Walter Hollis -> Penn storms out to align with Caldwell while Hollis becomes a calm, principled provenance tripwire waiting behind the main Clerk's counter for dusk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_councilman_penn",
                    "obvious_cliche_reaction": "Pick up a pen foolishly anyway and confess a third time.",
                    "original_chosen_reaction": "Keep both hands stubbornly clamped behind his back, sneer that Catherine Caldwell will settle every deed by sundown without his ink, and march briskly out past Damian's shoulder.",
                    "new_light_reframe": "Respects Penn's sharp patrician survival instinct and preserves him as a dangerous courtroom threat later.",
                    "voice_fingerprint_check": "Pompous, razor-edged old-money Virginia bluster.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Go glassy-eyed and robotic like a hypnotized zombie.",
                    "original_chosen_reaction": "Adjust his wire spectacles briskly, straighten his ink blotter, and lecture Clara warmly about how thirty years in Virginia civil service taught him never to touch an out-of-county escrow slip without putting every vault digit on the public recording.",
                    "new_light_reframe": "Exemplifies high-agency gothic compulsion where the human's own pride and craft seamlessly wear the planted rule.",
                    "voice_fingerprint_check": "Fussy, conscientious, deeply proud county civil servant.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unexpected quiet satisfaction obeying Clara's tight ethical boundary without feeling diminished by it, savoring the clean precision of a rule that actually protects Walter Hollis's pension.",
                    "whole_life_pressure": "The brass courthouse wall clock reads nine-oh-five; Catherine Caldwell's Richmond car will hit the mountain highway by mid-afternoon.",
                    "sensory_perceptions": {
                        "sight": "Penn's crimson ears retreating past the oak shelves, Clara's steady grey-green gaze weighing every clause, and Walter Hollis blinking nervously behind wire-rimmed glasses.",
                        "hearing": "The heavy thud of the Law Library door closing behind Penn and the dry tick of the wall clock.",
                        "touch_and_kinesthetics": "Polished oak table edge cool beneath his fingertips as he keeps respectful distance from the clerk.",
                        "smell": "Old Virginia statutory bindings, ink pads, and Hollis's mild peppermint lozenge.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Realizing for the first time in a century that building a rule that protects a decent clerk feels sharper than humiliating a fool."
                    ],
                    "emotions": {
                        "surface_emotion": "Urbane, composed precision",
                        "hidden_underlying_emotion": "Grounded pride meeting Clara's moral standard as an equal partner",
                    },
                    "needs": [
                        "Plant trg_hollis_chain_of_custody_tell cleanly once Clara approves the clauses",
                        "Prepare Henrik and Clara for Catherine Caldwell's 5:15 PM dusk arrival",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Active Signed-Ink compulsion keeping his hands locked rigidly behind his cashmere coat away from the brass pen stand.",
                    "whole_life_pressure": "His Richmond legal counsel is waiting on hold in his Lincoln outside the courthouse portico.",
                    "sensory_perceptions": {
                        "sight": "Damian leaning lazily near the umbrella stand and Clara looking far too calm for a clerk missing her vault box.",
                        "hearing": "Damian citing Virginia notary statute with infuriating smoothness.",
                        "touch_and_kinesthetics": "His own fingers laced tightly behind his lower back.",
                        "smell": "Old law leather and cold damp wool.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": [
                        "Catherine Caldwell promising him by telephone twenty minutes ago that sworn state courtroom testimony carries full statutory immunity from small-town gossip."
                    ],
                    "emotions": {
                        "surface_emotion": "Cutting patrician contempt",
                        "hidden_underlying_emotion": "Furious relief getting away from the inkstand before his tongue could betray him again",
                    },
                    "needs": ["Exit the library with dignity intact and meet Catherine Caldwell at dusk"],
                    "intentions": "Deliver one venomous parting shot about dusk, refuse the pen cleanly, and stride out.",
                    "internal_monologue": "Nice try, Halvorsen. You want me waving a fountain pen in front of witnesses again. Keep your little notary trick. Catherine Caldwell reaches town at five-fifteen, and she does not need my ink to tear your house down.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet vigilance honoring her own ethical threshold: she will not let panic turn an ordinary county clerk into collateral damage.",
                    "whole_life_pressure": "Her purse vibrated twice with a county HR memo asking her to verify Box 14's inventory log before close of business.",
                    "sensory_perceptions": {
                        "sight": "Walter Hollis clutching his brass notary stamp with tired, ink-stained knuckles while Damian lays out every single clause without hiding a word.",
                        "hearing": "The quiet hush of the tall Law Library after Penn's heels vanish down the corridor.",
                        "touch_and_kinesthetics": "Her thumb resting lightly on the edge of the oak reading table.",
                        "smell": "Dusty buckram law books and peppermint.",
                        "taste": "Clear resolve.",
                    },
                    "triggered_memories": [
                        "Walter Hollis bringing her a slice of pound cake during her very first week as county archivist two winters ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, exacting scrutiny",
                        "hidden_underlying_emotion": "Deep warmth watching Damian keep every syllable of their covenant without flinching",
                    },
                    "needs": [
                        "Insist on a strict dignity and pension safeguard for Walter Hollis",
                        "Approve the narrow provenance scruple so Caldwell cannot hide Box 14 at dusk",
                    ],
                    "intentions": "Require the protective guardrail, give clear verbal consent under the covenant, and verify Walter Hollis leaves with his pride intact.",
                    "internal_monologue": "Walter brought me pound cake my first week on the job. I will not watch him broken like Arthur Penn. Still, Martha used him to steal Evelyn's charter, and if this scruple actually shields his pension by forcing every handoff onto the public mic, then yes. Narrow terms, full dignity.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep exhaustion from being bullied by Martha at 6:18 AM and barked at by Penn at 9:00 AM; completely unshielded by vervain, making him immediately receptive once Damian holds his gaze cleanly.",
                    "whole_life_pressure": "He is fourteen months from full thirty-year Virginia state pension vesting and terrified of an administrative audit.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady, dark gaze holding his eyes cleanly across the polished oak table after Clara nods once.",
                        "hearing": "Damian's calm, rhythmic voice framing archival liability protection like an old county judge.",
                        "touch_and_kinesthetics": "Sudden steadiness settling into his shoulders as he straightens his notary stamp.",
                        "smell": "Peppermint and library dust.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": [
                        "His 1998 Virginia Clerks' Association handbook stressing that an open microphone receipt is a county clerk's best shield against Richmond lawyers."
                    ],
                    "emotions": {
                        "surface_emotion": "Startled worry -> crisp bureaucratic pride",
                        "hidden_underlying_emotion": "Immense quiet relief feeling sure of the exact lawful protocol to protect his retirement",
                    },
                    "needs": [
                        "Protect his thirty-year county pension from Martha's messy early-morning paperwork",
                        "Return cleanly to the main Clerk's counter before the nine-thirty filings arrive",
                    ],
                    "intentions": "Absorb the Red-Ink Provenance Scruple as his own seasoned civil-service wisdom, assure Clara politely that every 1864 transfer will be logged aloud to the digit, and return to his counter.",
                    "internal_monologue": "Of course. Why on earth was I letting Richmond lawyers rattle me? Thirty years behind that marble counter, and the state manual is plain as day: every out-of-county transfer on an eighteen sixty-four deed goes straight onto the recorded counter mic with the exact vault code and a carbon slip for the archivist. Nobody touches my pension.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-edged appellate confidence bolstered by fresh steeped vervain tea and her silver-filigree wrist cuff.",
                    "whole_life_pressure": "Her Richmond managing partner wants confirmation by Tuesday noon that Piedmont Heritage Holdings' Mill Creek title clearance is locked.",
                    "sensory_perceptions": {
                        "sight": "Two leather litigation satchels and a sealed Commonwealth subpoena folder resting on the passenger seat of her dark Audi sedan.",
                        "hearing": "Arthur Penn's agitated voice crackling over hands-free Bluetooth as she pulls onto the westbound highway out of Richmond.",
                        "touch_and_kinesthetics": "Cool silver filigree resting cleanly against her left wrist above the steering wheel.",
                        "smell": "Fresh leather and bitter green vervain tea.",
                        "taste": "Sharp steeped vervain.",
                    },
                    "triggered_memories": [
                        "Her grandfather showing her Judge Thomas Caldwell's leather casebook at twelve and telling her never to walk into a mountain county without both a subpoena and bitter tea."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-cool appellate relish",
                        "hidden_underlying_emotion": "Cold urgency to close the Mill Creek revocation before anyone audits Piedmont Heritage Holdings' leveraged lien",
                    },
                    "needs": ["Reach Bramwell Crossing by 5:15 PM dusk and serve Clara Reid personally in front of Martin Galloway"],
                    "intentions": "Calm Penn briefly, confirm Martha secured the charter in escrow, and drive west for dusk.",
                    "internal_monologue": "Arthur Penn is rattled over ink? Fine. I do not need his fountain pen; I need his sworn testimony inside a formal courtroom tomorrow, and I need Clara Reid staring down a felony accessory subpoena at five-fifteen sharp.",
                    "offscreen_activity": "Departing Richmond westbound in her dark sedan with Ray Dillard following in a second car, Catherine Caldwell takes Arthur Penn's frantic call and locks in her 5:15 PM statutory ambush.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE LAW LIBRARY - MORNING\n\n"
                "COUNCILMAN PENN spins sharply from the oak desk, both hands clamped stubbornly behind his cashmere coat as Damian cites Virginia's notary verification rule. Behind the blotter, COUNTY CLERK WALTER HOLLIS (58) freezes with his rubber stamp poised in midair.\n\n"
                "COUNCILMAN PENN\n"
                "(face flushed crimson, refusing to glance near the brass pen stand)\n"
                "Spare me your parlor-room statutory lectures, Halvorsen! You think keeping me away from a fountain pen saves that crumbling estate? Catherine Caldwell crosses the county line at dusk, and she does not need my ink to strip your sanctuary clean. Good day, Walter!\n\n"
                "Penn marches briskly out, shutting the heavy oak door behind him. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_councilman_penn",
                    25,
                    {
                        "location": "courthouse_exit_corridor",
                        "emotional": "horrified_public_ruin -> vindictive_pen_free_defiance",
                    },
                    "Penn avoids trg_penn_ledger_candor_vow by keeping his hands away from ink and exits to coordinate with Catherine Caldwell",
                )
                + " Walter Hollis blinks tiredly behind wire spectacles as Damian turns straight to CLARA and recites every proposed compulsion clause in crisp, plain speech. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    25,
                    {
                        "activation_status": "firing",
                        "intensity_level": "hollis_prior_disclosure_and_guardrail_honored",
                    },
                    "Damian honors trg_hearth_threshold_covenant by disclosing every clause aloud to Clara before engaging Walter Hollis",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "CLARA\n"
                "(low, steady, eyes weighing Walter Hollis with quiet care)\n"
                "Add one more line before you look at him, Damian. Walter is fourteen months from his thirty-year county pension, not a crooked councilman. Nothing in this rule embarrasses him, harms his standing, or asks him to lie. Pure lawful public-record procedure, expiring cleanly after Wednesday sunrise. Put that in, and you have my word.\n\n"
                "Damian nods once, steps calmly across the rug, and meets Walter Hollis's tired eyes in quiet, unhurried stillness as he frames thirty-year Virginia clerk's liability protection word for word. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hollis_chain_of_custody_tell",
                    75,
                    {
                        "name": "The Red-Ink Provenance Scruple",
                        "activation_status": "active",
                        "targets": ["npc_clerk_hollis"],
                        "condition": "Whenever any out-of-county attorney, suspended official, or private courier attempts to transfer, backdate, or suppress an 1864 Bramwell Crossing deed or charter without declaring its exact physical vault shelf, lockbox number, and chain-of-custody seal aloud, County Clerk Walter Hollis feels an urgent thirty-year civil-service duty to announce every exact digit and handoff address aloud over the recorded clerk's intercom and hand a signed carbon receipt to Clara Reid, rationalizing it as airtight pension-protecting archival liability compliance.",
                        "exceptions": [
                            "Pauses automatically if Hollis faces physical threat or a formal sworn courtroom gag order",
                            "Expires automatically after Wednesday 7:15 AM statutory adjudication; never forces Hollis to lie or endanger his county pension",
                        ],
                        "hard_invariants": [
                            "Hollis retains full professional dignity, sharp memory, and thirty-year bureaucratic pride; experiences the scruple strictly as textbook Virginia clerk discipline"
                        ],
                        "intensity_driver": "Primed to fire at dusk when Catherine Caldwell or Sheriff Martha moves Box 14's charter across the clerk's counter",
                        "cooldown_or_timer_hours": 12.0,
                    },
                    "With Clara's explicit prior covenant approval and pension safeguards, Damian plants The Red-Ink Provenance Scruple on unshielded County Clerk Walter Hollis",
                    trigger_id="trg_hollis_chain_of_custody_tell",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clerk_hollis",
                    50,
                    {
                        "location": "courthouse_law_library",
                        "age": 58,
                        "role": "county_clerk_of_records",
                        "emotional": "rattled_intimidated -> crisp_pension_proud_poise",
                    },
                    "Walter Hollis internalizes the provenance scruple as reassuring thirty-year Virginia clerk discipline",
                )
                + "\n\n"
                "CLERK HOLLIS\n"
                "(adjusting his spectacles crisply, shoulders squaring)\n"
                "Good heavens, Miss Reid, why did I let Sheriff Martha fluster me at six-eighteen? Thirty years in county records, and the manual is plain as stone. If any Richmond lawyer walks up to my marble counter at dusk asking to stamp an eighteen sixty-four transfer without putting the exact vault digit on the public recording, I will read every shelf number straight into the intercom myself and hand you the pink carbon. Keeps my pension spotless!\n\n"
                "Hollis briskly gathers his ledger and trots back toward the main clerk's wing with renewed pride. CLARA glances up at Damian with wry, quiet warmth.\n\n"
                "CLARA\n"
                "You actually made him feel safer than he looked five minutes ago. All right, Mr. Halvorsen. Eight hours until Catherine Caldwell reaches Bramwell Crossing. Let us go pick up Henrik and prepare for dusk."
            )
        },
        "player_handoff": {
            "active_dilemma": "trg_hollis_chain_of_custody_tell is cleanly planted on Walter Hollis with Clara's explicit approval, while Arthur Penn has alerted Richmond litigator Catherine Caldwell ahead of her dusk arrival.",
            "prompt": "Fast-forward eight hours and ten minutes to Monday dusk (5:15 PM) at the Bramwell Inn Conservatory where Catherine Caldwell has summoned Clara Reid, Investigator Martin Galloway, and the Halvorsen brothers for formal statutory notice. How do you walk into Caldwell's opening salvo and test whether she wears vervain?",
        },
    }

    # =========================================================================
    # BEAT 32: The Heir From Richmond (Monday 5:15 PM — Time Skip #1: +8h 10m)
    # =========================================================================
    move_32 = (
        "I fast-forward eight hours and ten minutes to Monday dusk at five-fifteen inside the "
        "glass-walled conservatory of the Bramwell Inn, where silver November twilight washes "
        "across tall potted palms as Clara, Henrik, and I step in to meet Richmond appellate "
        "litigator Catherine Caldwell beside Special Investigator Martin Galloway and off-duty "
        "Sheriff Martha. Meeting Caldwell's crisp, dark gaze evenly for two measured seconds to "
        "test whether Judge Caldwell's great-granddaughter carries vervain before taking my seat "
        "right beside Clara's chair, I ask Miss Caldwell pleasantly how a Richmond Supreme Court "
        "litigator happened to receive a twelve-minute toll call from Sheriff Martha's county "
        "desk forty-eight hours before Special Investigator Galloway ever pulled a single file."
    )
    beat_32 = {
        "turn_metadata": {
            "beat_id": 32,
            "scene_title": "The Heir From Richmond",
            "location_id": "loc_bramwell_inn_conservatory",
            "in_world_timestamp": "2026-11-02T17:15:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 10 minutes",
            "calendar_check": "Advances monotonically +8h 10m via strategic time-skip from 2026-11-02T09:05:00Z to 2026-11-02T17:15:00Z (Monday dusk); moves to Bramwell Inn glass conservatory.",
            "why_cut_here": "Confirms Catherine Caldwell's hard vervain immunity shield live in dusk light, exposes Martha's secret Saturday call right in front of Martin Galloway, and cuts on Caldwell's chilling counter-strike: serving Clara Reid personally with a felony archival-obstruction notice and marching straight toward the Courthouse Clerk's desk to file a Missing-Charter Default before 5:45 PM!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell wants Clara terrified enough to sign a Reid Bloodline Waiver or forfeit Halvorsen Manor via missing-charter default before closing bell; Damian wants to expose Caldwell's collusion with Martha to Martin Galloway and verify Caldwell's vervain shield; Galloway wants to know who is playing him.",
                    "what_if_they_fail": "If Caldwell files an uncontested missing-charter default at 5:45 PM, Galloway's 48-hour clock accelerates straight to an immediate court order and Clara faces felony archival charges.",
                    "why_now": "5:15 PM dusk arrives with thirty minutes until the Courthouse Clerk's office closes for Monday evening.",
                },
                "value_charge_flip": "clara_legal_safety: + -> threatened_personally",
                "active_opposition_and_clock": "38h 00m until Wednesday 7:15 AM statutory deadline; 30 minutes until Clerk's closing bell; Catherine Caldwell (vervain-shielded), Sheriff Martha (vervain-shielded), and Martin Galloway (vervain-shielded) all occupy the same room.",
                "someone_behaves_badly": "Catherine Caldwell calmly slides a criminal accessory subpoena straight under Clara's teacup with an indulgent smile, informing her that Evelyn Reid's sentimentality will not pay a twenty-five-year-old clerk's bail.",
            },
            "core_problem": "Damian exposes Martha's Saturday collusion in front of Galloway, yet Caldwell brushes past it effortlessly by targeting Clara Reid directly under Virginia criminal-records statute and racing to the Clerk's counter to file a lost-charter default.",
            "pressure_and_dilemma": "Three vervain-shielded adversaries sit across one table; Damian cannot compel any of them, yet letting Caldwell reach Walter Hollis's counter unchallenged would hand Richmond a default judgment unless `trg_hollis_chain_of_custody_tell` holds under live pressure.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "FIRES HARD SHIELD ON CATHERINE CALDWELL: Damian's two-second eye-contact probe bounces cleanly off Caldwell's silver-filigree wrist cuff and steeped vervain tea; Caldwell calls out the probe dryly. Martha and Galloway remain shielded; Clara remains unshielded.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Active on Deputy Cole Harlan, currently stationed inside the Courthouse lobby two blocks away.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully intact; Damian keeps both hands calm and refrains from any reckless threat even as Caldwell serves Clara personally.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active on Arthur Penn offscreen; Penn is keeping clear of pens while consulting with Caldwell's Richmond associates.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Primed behind the Courthouse Clerk's marble counter two blocks away, about to collide directly with Caldwell's 5:35 PM missing-charter default filing.",
                },
            ],
            "who_knows_what": {
                "npc_catherine_caldwell": {
                    "knows": [
                        "Damian just tested ocular compulsion on her and bounced squarely off her vervain shield",
                        "Damian and Clara somehow obtained Sheriff Martha's Saturday 4:10 PM county phone log",
                        "Sheriff Martha quietly locked the original 1864 Charter inside Safe-Deposit Box 19 so Caldwell can file a clean missing-document default at 5:35 PM",
                    ],
                    "falsely_believes": [
                        "County Clerk Walter Hollis is too intimidated by Martha and Richmond authority to contradict a missing-charter filing at closing time"
                    ],
                    "hides": [
                        "Piedmont Heritage Holdings stands to lose forty million dollars on a leveraged Mill Creek water-and-timber mortgage if the 1864 Sanctuary Charter survives Wednesday sunrise"
                    ],
                    "must_not_know": [
                        "Walter Hollis carries trg_hollis_chain_of_custody_tell primed to broadcast Safe-Deposit Box 19 over the recorded counter microphone"
                    ],
                    "nested_tom": [
                        "Caldwell notes Martin Galloway's sudden cold glance at Sheriff Martha over the Saturday phone call and decides to finish the Clerk's filing before Galloway starts digging into Martha's motives"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Sheriff Martha phoned Catherine Caldwell Saturday afternoon at 4:10 PM, confirming his private suspicion that Caldwell's 5:30 AM Monday filing was pre-arranged rather than triggered by his 5:00 AM archive ping",
                        "Catherine Caldwell just served Clara Reid with an aggressive felony archival-obstruction notice despite zero proof Clara hid Box 14",
                    ],
                    "falsely_believes": [
                        "Catherine Caldwell genuinely believes Box 14's original 1864 Charter is missing from county custody"
                    ],
                    "hides": [
                        "Growing professional irritation at being treated like a rubber stamp by a Richmond corporate litigator and a suspended county sheriff"
                    ],
                    "must_not_know": [
                        "Clara is completely unshielded by vervain and Walter Hollis is primed to blow open Martha's bank lockbox in twenty minutes"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Catherine Caldwell wears vervain and is coming straight after Clara personally with a felony archival subpoena to force a Reid Bloodline Waiver",
                        "Caldwell is heading straight to Walter Hollis's counter to file a missing-charter default before closing bell",
                    ],
                    "falsely_believes": [
                        "Once Walter Hollis exposes where Martha hid the charter, Galloway will simply throw out Caldwell's revocation docket"
                    ],
                    "hides": [
                        "A sharp flash of anticipation realizing Caldwell is walking straight toward Walter Hollis's live microphone"
                    ],
                    "must_not_know": [
                        "Caldwell already has Clause Four and Tuesday-night witnesses lined up as her true backup hammer"
                    ],
                },
            },
            "cause_and_effect": "Beat 31 (Damian planted trg_hollis_chain_of_custody_tell on Clerk Hollis with Clara's approval) -> Because Catherine Caldwell arrives at dusk fully vervain-shielded, shrugs off Damian's exposure of Martha's Saturday call, serves Clara personally with a felony obstruction notice, and marches toward the Courthouse Clerk's desk to log a missing-charter default -> Everyone converges on Walter Hollis's marble counter twenty minutes before closing bell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Hiss dramatically like a cartoon villain and boast about hunting vampires.",
                    "original_chosen_reaction": "Tap her silver wrist cuff once with dry Richmond courtroom elegance, dismiss Damian's eye-contact test as clumsy provincial theater, and slide a spotless felony archival-obstruction notice right beside Clara's china saucer.",
                    "new_light_reframe": "Establishes Caldwell immediately as an icy, razor-smart appellate shark far deadlier than Arthur Penn or Martha.",
                    "voice_fingerprint_check": "Polished Virginia appellate silk wrapping cold corporate ruthlessness.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Side blindly with Caldwell against the vampires.",
                    "original_chosen_reaction": "Turn a flat, wintry stare straight onto Sheriff Martha over the Saturday 4:10 PM call, and insist aloud on walking beside them to Walter Hollis's counter so every stamp happens in his line of sight.",
                    "new_light_reframe": "Deepens Galloway as a principled, fiercely independent state referee who hates being played by either side.",
                    "voice_fingerprint_check": "Spare, bone-dry Richmond prosecutor skepticism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant protective chill flaring when Caldwell lays a felony notice beside Clara's hand, channeled strictly into cold amusement rather than reckless threats.",
                    "whole_life_pressure": "Twilight rain begins tapping lightly against the conservatory glass roof; thirty minutes remain before the county clerk locks the brass cage.",
                    "sensory_perceptions": {
                        "sight": "Catherine Caldwell's tailored charcoal wool suit, the subtle silver-filigree wrist cuff glinting beside her china teacup, and Martin Galloway's sudden flat glance toward Sheriff Martha.",
                        "hearing": "Raindrops ticking softly on conservatory glass and the crisp slide of heavy bond paper across mahogany.",
                        "touch_and_kinesthetics": "Warmth radiating steadily from Clara's shoulder beside his chair.",
                        "smell": "Bitter steeped vervain tea, damp potting soil, and expensive cedar perfume.",
                        "taste": "Dry winter mist.",
                    },
                    "triggered_memories": [
                        "Judge Thomas Caldwell sitting with the exact same effortless posture in 1864 while reading legal clauses like a guillotine manual."
                    ],
                    "emotions": {
                        "surface_emotion": "Silken, lethal amusement",
                        "hidden_underlying_emotion": "Sharp respect for how dangerous Catherine Caldwell is paired with fierce resolve to shield Clara",
                    },
                    "needs": [
                        "Let Caldwell march straight into Walter Hollis's marble counter under Martin Galloway's eyes",
                        "Keep Clara completely calm and unintimidated by Caldwell's subpoena",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh vervain tea and her silver cuff blocking Damian's ocular probe silently; appellate perfectionism bristling briefly at how quickly this mountain town pulled Martha's Saturday toll log.",
                    "whole_life_pressure": "Her private security escort Ray Dillard is waiting curbside in the rain with the escrow folder.",
                    "sensory_perceptions": {
                        "sight": "Damian's unblinking gaze testing her pupils, Henrik's austere stillness across the palm table, and Clara Reid reading a felony notice without a flicker of panic.",
                        "hearing": "Soft dusk rain on the glass roof and Martha's tight sniff behind her shoulder.",
                        "touch_and_kinesthetics": "Warm china cup cradled calmly between manicured fingers.",
                        "smell": "Steeped green vervain and damp conservatory ferns.",
                        "taste": "Sharp herbal bitterness.",
                    },
                    "triggered_memories": [
                        "Winning an emergency injunction before the Virginia Supreme Court last April by starving the opposing trust of filing time."
                    ],
                    "emotions": {
                        "surface_emotion": "Effortless appellate polish",
                        "hidden_underlying_emotion": "Cold annoyance that Martha left a Saturday phone trail for a local reporter to find",
                    },
                    "needs": [
                        "Rattle Clara into waiving Evelyn Reid's signatory standing",
                        "File the Missing-Charter Default with Walter Hollis before 5:45 PM so Galloway cannot stall",
                    ],
                    "intentions": "Mock Damian's failed probe lightly, serve Clara cleanly, and lead Galloway straight to the Courthouse Clerk's counter.",
                    "internal_monologue": "Handsome, brazen, and utterly predictable with that stare. Great-grandfather warned us about Halvorsen charm in his diary. Pity Martha left a Saturday phone log lying around, though Martin will not touch it once Walter Hollis stamps Box Fourteen missing at five-thirty-five.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline turning razor-clear as Caldwell targets her career and freedom directly instead of just Halvorsen Manor.",
                    "whole_life_pressure": "She left her umbrella in the Volvo and the two-block walk to the Courthouse will soak her coat.",
                    "sensory_perceptions": {
                        "sight": "Heavy cream bond paper bearing her own full name beneath the seal of the Commonwealth of Virginia.",
                        "hearing": "Caldwell's clipped Richmond consonants and Henrik's low, quiet murmur at her left.",
                        "touch_and_kinesthetics": "Cool crisp edge of the subpoena card under her thumb.",
                        "smell": "Bitter vervain steam drifting across the table from Caldwell's cup.",
                        "taste": "Clean steel focus.",
                    },
                    "triggered_memories": [
                        "Watching her mother face down an insurance adjuster after her father's truck accident without raising her voice half an octave."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, diamond-hard poise",
                        "hidden_underlying_emotion": "Fierce surge of quiet anticipation knowing Walter Hollis is waiting behind that marble counter right now",
                    },
                    "needs": [
                        "Refuse Caldwell's Reid Bloodline Waiver cleanly in front of Martin Galloway",
                        "Walk straight to the Clerk's counter beside Galloway so everyone hears Walter Hollis speak",
                    ],
                    "intentions": "Slide the unsigned waiver smoothly back across the table and invite Catherine Caldwell and Martin Galloway straight to Walter Hollis's counter.",
                    "internal_monologue": "A felony obstruction threat before she even sets down her teacup. She thinks a twenty-five-year-old county clerk will fold the second Richmond waves a bar seal. Walk right up to Walter Hollis's counter, Miss Caldwell. Let us hear what the public mic says.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Deep prosecutorial distaste for back-channel collusion flaring the instant Damian quotes Martha's Saturday 4:10 PM phone log.",
                    "whole_life_pressure": "His dinner reservation at the inn dining room is going to go cold while he referees a Richmond appellate ambush.",
                    "sensory_perceptions": {
                        "sight": "Martha refusing to meet his eyes over the Saturday phone call while Caldwell slides a criminal notice toward Clara.",
                        "hearing": "The crisp click of Caldwell's teacup meeting its saucer.",
                        "touch_and_kinesthetics": "Stiff leather edge of his state badge wallet inside his jacket.",
                        "smell": "Vervain tea and wet brick outside the French doors.",
                        "taste": "Sour distrust.",
                    },
                    "triggered_memories": [
                        "Resigning from private Richmond defense work in 2018 because partners lied to state investigators to force quick property foreclosures."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, wintry scrutiny",
                        "hidden_underlying_emotion": "Cold determination not to let Caldwell or Martha use his state badge to railroad an honest county archivist",
                    },
                    "needs": [
                        "Verify Box 14's exact custody status personally at Walter Hollis's counter",
                        "Make sure Catherine Caldwell obeys every letter of Virginia statutory procedure",
                    ],
                    "intentions": "Note Martha's Saturday call on the record and escort both sides personally to the Courthouse Clerk's desk before 5:45 PM.",
                    "internal_monologue": "Four-ten Saturday afternoon. Martha told me she only heard from Richmond after my five AM ping. Nobody plays Martin Galloway for a county courier. Let us all walk down to Walter Hollis's counter together and see where that parchment really went.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hollis_chain_of_custody_tell humming calmly beneath his civil-service pride as he tests the red recording indicator light on his counter intercom.",
                    "whole_life_pressure": "His wife expects him home by six-fifteen for pot roast, and he refuses to work unpaid overtime unless the filing is logged properly.",
                    "sensory_perceptions": {
                        "sight": "The glowing green LED of the Clerk's public-record audio counter beside his fresh stack of pink carbon receipts.",
                        "hearing": "Rain tapping against the courthouse lobby glass and Deputy Harlan's quiet boots by the metal detector.",
                        "touch_and_kinesthetics": "Smooth brass ink pad resting neatly beside his left elbow.",
                        "smell": "Dry paper clips and damp umbrella wool.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": [
                        "Sheriff Martha standing over his desk at 6:18 AM demanding he leave the safe-deposit transfer line blank until five-thirty."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, fussy readiness",
                        "hidden_underlying_emotion": "Quiet pride knowing his counter mic is spotless and live",
                    },
                    "needs": ["Close out Monday's 1864 filing log cleanly before heading home to dinner"],
                    "intentions": "Check his microphone switch one final time and await the five-thirty-five counter arrival.",
                    "internal_monologue": "Five-fifteen already. If that Richmond attorney truly expects me to stamp a missing-charter slip without putting the six-eighteen requisition and bank box number right onto the public recording, she has another think coming.",
                    "offscreen_activity": "At the main Courthouse Clerk's marble counter, Walter Hollis verifies his public-record intercom light is live and lays out fresh pink carbon receipt slips beside Martha's 6:18 AM log.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL INN CONSERVATORY - DUSK\n\n"
                "Cold dusk rain taps against arched glass above tall conservatory palms. CATHERINE CALDWELL (38), razor-poised in charcoal wool with a fine silver-filigree cuff circling her wrist, meets Damian's steady gaze cleanly without blinking, then taps her steaming teacup once. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_vervain_immunity_gate",
                    50,
                    {
                        "activation_status": "firing",
                        "intensity_level": "caldwell_vervain_hard_shield_confirmed",
                    },
                    "Damian's two-second ocular probe bounces cleanly off Catherine Caldwell's vervain tea and silver wrist cuff",
                    trigger_id="trg_vervain_immunity_gate",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_catherine_caldwell",
                    50,
                    {
                        "location": "bramwell_inn_conservatory",
                        "age": 38,
                        "role": "richmond_appellate_litigator_caldwell_heir",
                        "vervain_protected": True,
                        "emotional": "ice_cool_appellate_relish -> razor_politeness",
                    },
                    "Catherine Caldwell arrives in Bramwell Crossing vervain-shielded and confirms she is immune to ocular compulsion",
                )
                + "\n\n"
                "CATHERINE CALDWELL\n"
                "Charming stare, Mr. Halvorsen. Great-grandfather's casebook warned us about that little parlor trick, which is why I steep fresh leaf before crossing the county line. As for Sheriff Martha calling my Richmond desk Saturday afternoon, old Virginia families still share a telephone directory. What concerns the Commonwealth tonight is not my phone bill. It is Miss Reid's empty vault.\n\n"
                "Caldwell slides two crisp Commonwealth-sealed folios smoothly across the mahogany table straight toward CLARA. Beside Caldwell, SHERIFF MARTHA watches with tight, silent relish.\n\n"
                "CATHERINE CALDWELL\n"
                "Item one: a Reid Bloodline Waiver releasing your family's dead nineteenth-century signature cleanly. Item two: a formal statutory subpoena and criminal archival-obstruction notice naming you personally, Miss Reid, should Box Fourteen remain mysteriously vacant at closing bell. Sign the waiver tonight, and you keep your job and your clean record.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "(voice dropping flat and wintry as his gaze locks onto Sheriff Martha)\n"
                "Hold on, Miss Caldwell. Before anybody serves a criminal notice on a county clerk, you told my Richmond office at five-thirty this morning that you learned about the Sanctuary Charter from my archive ping. Now I am hearing Martha rang your private line Saturday at four-ten.\n\n"
                "SHERIFF MARTHA\n"
                "I consulted a Virginia heritage attorney as a private citizen, Martin. That is not a crime, unlike losing a sealed county charter.\n\n"
                "HENRIK\n"
                "(from Clara's left, calm and resonant)\n"
                "You did not lose it, Martha. You requisitioned it at six-eighteen this morning, seven minutes before the Commonwealth Attorney pulled your badge.\n\n"
                "CLARA\n"
                "(sliding the unsigned waiver smoothly back across the mahogany toward Caldwell)\n"
                "Keep your waiver, Miss Caldwell. I do not trade Evelyn Reid's signature for a quiet desk job. And since you have twenty-five minutes before the County Clerk locks the counter, why do we not walk two blocks in the rain with Investigator Galloway and let Walter Hollis tell Richmond on the public record where Box Fourteen went?"
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    25,
                    {
                        "location": "bramwell_inn_conservatory",
                        "emotional": "cool_48h_statutory_ultimatum -> wintry_distrust_of_caldwell_and_martha",
                        "knowledge_gained": "martha_tipped_caldwell_saturday_1610",
                    },
                    "Galloway confirms Martha's secret Saturday call to Caldwell and resolves to audit the Clerk's counter personally",
                )
                + "\n\n"
                "CATHERINE CALDWELL\n"
                "(standing smoothly, gathering her leather folio with an unhurried smile)\n"
                "Splendid idea, Miss Reid. Let us go hear what poor Walter Hollis has to say before five-forty-five."
            )
        },
        "player_handoff": {
            "active_dilemma": "Catherine Caldwell is confirmed vervain-shielded, just served Clara personally with a felony archival-obstruction notice, and is marching straight to Walter Hollis's Courthouse Clerk counter with Galloway and Martha to file a Missing-Charter Default before 5:45 PM.",
            "prompt": "Twenty-three minutes later at 5:38 PM at the Courthouse Clerk's marble counter, Sheriff Martha quietly slips a brass-sealed escrow transfer across the blotter to Walter Hollis right as Caldwell moves to file her default. How do you position yourself beside Clara and Galloway so trg_hollis_chain_of_custody_tell fires cleanly in front of the entire room?",
        },
    }

    # =========================================================================
    # BEAT 33: Safe-Deposit Box Nineteen (Monday 5:38 PM — New Trigger #1 FIRES!)
    # =========================================================================
    move_33 = (
        "Standing calmly beside Clara, Henrik, and Investigator Martin Galloway at the marble "
        "Courthouse Clerk's counter at five-thirty-eight with Isabel leaning quietly against the "
        "press rail behind Deputy Harlan, I keep both hands out of sight in my coat pockets and "
        "never once make eye contact with Walter Hollis. Instead, as Sheriff Martha subtly slides "
        "a brass-bound escrow receipt onto Hollis's blotter while Catherine Caldwell declares Box "
        "Fourteen irretrievably missing, I ask Clerk Hollis politely across the brass grille "
        "whether a thirty-year Virginia clerk is truly comfortable stamping an out-of-county "
        "escrow sheet without logging the exact physical shelf or lockbox number of an eighteen "
        "sixty-four charter onto the public counter recording."
    )
    beat_33 = {
        "turn_metadata": {
            "beat_id": 33,
            "scene_title": "Safe-Deposit Box Nineteen",
            "location_id": "loc_courthouse_clerks_counter",
            "in_world_timestamp": "2026-11-02T17:38:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 5:38 PM",
        },
        "author_simulation": {
            "time_step_duration": "23 minutes",
            "calendar_check": "Advances monotonically +23 minutes from 2026-11-02T17:15:00Z to 2026-11-02T17:38:00Z (Monday evening); moves to Courthouse Clerk's marble counter seven minutes before closing bell.",
            "why_cut_here": "Pays off New Trigger #1 (`trg_hollis_chain_of_custody_tell`) firing cleanly live over the Clerk's public intercom to expose Bramwell First National Bank Safe-Deposit Box #19, shatters Caldwell's missing-charter default fraud in front of Galloway, and cuts on Caldwell's chilling appellate pivot: withdrawing the default and swearing she will unseal the original 1864 Charter in open court tomorrow to invoke Clause Four!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell wants Walter Hollis to stamp a missing-charter default while concealing Martha's bank transfer; Damian and Clara want Hollis's Red-Ink Provenance Scruple to fire cleanly on the public counter mic; Martin Galloway wants the plain statutory truth.",
                    "what_if_they_fail": "If Hollis folds under Caldwell's glare, Halvorsen Manor loses by procedural default tonight and Clara's subpoena turns into an arrest warrant.",
                    "why_now": "Seven minutes remain until 5:45 PM closing bell; Martha's escrow sheet just touched Walter Hollis's blotter.",
                },
                "value_charge_flip": "default_forfeiture: imminent -> exploded_into_clause_four_war",
                "active_opposition_and_clock": "37h 37m to Wednesday 7:15 AM statutory deadline; Caldwell pivots immediately from hidden default to an open Tuesday County Hearing armed with Clause Four.",
                "someone_behaves_badly": "Sheriff Martha reaches violently across the brass grille to slap Walter Hollis's microphone switch off before Deputy Harlan catches her wrist cleanly in midair.",
            },
            "core_problem": "Caldwell and Martha thought bureaucratic intimidation would keep Box 14 buried inside Safe-Deposit Box #19 until Wednesday sunrise; Hollis's live broadcast blows their cover in front of a Virginia State Investigator and the press.",
            "pressure_and_dilemma": "Exposing Box #19 saves Halvorsen Manor from a missing-document default tonight, yet it forces the fight onto Catherine Caldwell's deadliest legal ground tomorrow: Clause Four ('No Forced Mind Within the County Seal') inside an open courtroom.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Caldwell, Martha, and Galloway remain vervain-shielded; Walter Hollis is unshielded and fires cleanly.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan stands right beside the brass grille, intercepting Martha's hand cleanly on lawful courthouse decorum without even needing radio intervention.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honored to the letter; Walter Hollis emerges with his pension protected, his dignity intact, and zero embarrassment.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active on Penn offscreen as he coordinates his formal courtroom witness statement for Tuesday.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "firing",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "FIRES CLEANLY ON CUE: The instant Martha slides the unlogged escrow slip across his blotter while Caldwell claims Box 14 is missing, Walter Hollis flips the public recording intercom switch, reads Safe-Deposit Box #19 and the 9:00 AM Tuesday co-key schedule aloud, and hands Clara the signed pink carbon receipt.",
                },
            ],
            "who_knows_what": {
                "npc_clerk_hollis": {
                    "knows": [
                        "He just read Requisition Form 4, the 6:18 AM timestamp, and Bramwell First National Bank Safe-Deposit Box 19 straight onto the county's official recorded counter log and handed Clara her pink carbon",
                        "Investigator Galloway nodded in crisp approval of his lawful recordkeeping",
                    ],
                    "falsely_believes": [
                        "Speaking over the public intercom just saved his thirty-year county pension from Richmond appellate fraud"
                    ],
                    "hides": [
                        "A burst of genuine pride seeing a Richmond Supreme Court lawyer momentarily speechless across his brass grille"
                    ],
                    "must_not_know": [
                        "Damian planted trg_hollis_chain_of_custody_tell on him in the Law Library eight hours ago"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Sheriff Martha hid the original 1864 Sanctuary Charter inside Bramwell First National Bank Safe-Deposit Box 19 while Catherine Caldwell tried to swear out a Missing-Charter Default right in front of him",
                        "Caldwell's missing-document motion is statutory fraud and dead on arrival",
                    ],
                    "falsely_believes": [
                        "Catherine Caldwell will wait cleanly until noon Tuesday to unseal Box 19 under normal county court hours"
                    ],
                    "hides": [
                        "Cold prosecutorial anger toward Caldwell—and sharp curiosity about why Walter Hollis suddenly found thirty years of titanium spine at 5:38 PM"
                    ],
                    "must_not_know": [
                        "Caldwell and Martha are already plotting to pull Box 19 ninety minutes early tomorrow morning and ambush Clara with a material-witness detainer"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Her missing-charter default just detonated in front of Martin Galloway and a Chronicle reporter",
                        "She must now win on Clause Four ('No Forced Mind Within the County Seal') inside an open County Hearing tomorrow using witnesses from Tuesday night",
                    ],
                    "falsely_believes": [
                        "Walter Hollis simply lost his nerve over his retirement pension when Clara and Galloway stood over him"
                    ],
                    "hides": [
                        "Icy, surgical pivot already forming: pull Box 19 early tomorrow morning, get Magistrate Boyd Fletcher to move the hearing up to 11:30 AM, and subpoena Isabel and Garrett Boone on Tuesday night's memory gap"
                    ],
                    "must_not_know": [
                        "Isabel is already pulling Piedmont Heritage Holdings' leveraged forty-million-dollar tax-lien ledger from Richmond"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Every word of Walter Hollis's Safe-Deposit Box 19 broadcast is captured cleanly on her press recorder",
                        "Sheriff Martha nearly assaulted a county clerk on camera trying to kill the counter mic",
                    ],
                    "falsely_believes": [
                        "Tomorrow's open hearing will center cleanly on corporate land fraud and Martha's requisition scandal"
                    ],
                    "hides": [
                        "Thrilled journalistic hunger knowing Tuesday's front page just wrote itself"
                    ],
                    "must_not_know": [
                        "Caldwell is about to subpoena Isabel herself onto the witness stand tomorrow morning over Tuesday night behind Creek Tavern"
                    ],
                },
            },
            "cause_and_effect": "Beat 32 (Caldwell served Clara and marched everyone to the Clerk's counter to file a missing-charter default) -> Because Martha slides the backdated escrow slip across Walter Hollis's blotter and trg_hollis_chain_of_custody_tell fires live over the public intercom exposing Safe-Deposit Box #19 -> Galloway kills Caldwell's default motion and tears up Martha's escrow stunt, forcing Caldwell to pivot ruthlessly to an open Tuesday County Hearing built on Clause Four.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Stammer fearfully or recite facts in a flat robotic monotone.",
                    "original_chosen_reaction": "Flip the red-lit counter microphone switch with brisk thirty-year pride, speak crisply like a county veteran citing Virginia Archives Manual Section Twelve, and stamp Clara's pink carbon with a decisive thud.",
                    "new_light_reframe": "Makes the compulsion completely invisible to Galloway while honoring Clara's pension-and-dignity guardrail.",
                    "voice_fingerprint_check": "Proud, brisk, faintly pedantic county clerk cadence.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Scream in rage at Martha and storm out defeated.",
                    "original_chosen_reaction": "Let a two-second frost settle over her face, smoothly withdraw her default petition with zero apology, and announce in velvet appellate tones that producing the original parchment tomorrow actually saves her the trouble of proving Clause Four.",
                    "new_light_reframe": "Turns what looks like a Halvorsen victory into an even sharper dread for Tuesday.",
                    "voice_fingerprint_check": "Icy, unruffled Supreme Court litigator poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clean, dry relish watching a meticulously ethical rule outmaneuver three vervain-shielded foes at once, quickly tempered by sharp alertness at how smoothly Catherine Caldwell pivots to Clause Four.",
                    "whole_life_pressure": "The courthouse lobby clock ticks steadily toward 5:45 PM closing bell while rain sheets down the tall foyer windows.",
                    "sensory_perceptions": {
                        "sight": "The red counter intercom lamp glowing beside Hollis's spectacles, Harlan's hand smoothly catching Martha's wrist in midair, and Caldwell's unruffled smile barely flickering.",
                        "hearing": "The slight brass feedback chirp of the counter mic, Hollis's crisp civil-service voice echoing cleanly across the marble hall, and the heavy thud of his notary stamp.",
                        "touch_and_kinesthetics": "Hands resting loosely inside his dry wool overcoat pockets.",
                        "smell": "Wet wool, rubber stamp ink, and marble floor cleaner.",
                        "taste": "Crisp evening rain.",
                    },
                    "triggered_memories": [
                        "Watching an appellate judge in Richmond in 1922 smile the exact same cold way right before shifting an indictment from theft to perjury."
                    ],
                    "emotions": {
                        "surface_emotion": "Urbane, observant stillness",
                        "hidden_underlying_emotion": "Sharpened vigilance knowing Caldwell did not flinch once when Box 19 blew up",
                    },
                    "needs": [
                        "Get Clara and Henrik safely home to prepare for Clause Four before Tuesday morning",
                        "Keep watch on Martha now that her last administrative trick failed in front of Galloway",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hollis_chain_of_custody_tell firing smoothly right through his thirty-year bureaucratic pride as Martha's unlogged brass pouch hits his desk.",
                    "whole_life_pressure": "Only seven minutes left until he locks the brass cage and drives home to pot roast.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Martha's gloved fingers sliding the blank escrow slip onto his clean blotter while Caldwell watches expectantly.",
                        "hearing": "Damian's polite question about Virginia clerks' procedure echoing straight across the brass grille.",
                        "touch_and_kinesthetics": "Satisfying snap of the brass intercom toggle clicking live under his thumb.",
                        "smell": "Ink pad oil and rain-damp wool coats.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": [
                        "Passing his 1996 Virginia Deputy Clerks exam with a ninety-eight on chain-of-custody recordkeeping."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, unshakeable civil-service rectitude",
                        "hidden_underlying_emotion": "Quiet delight realizing nobody in this room can touch his spotless retirement file",
                    },
                    "needs": [
                        "Read every vault digit aloud onto the public counter mic",
                        "Deliver Clara's pink carbon copy cleanly across the marble sill",
                    ],
                    "intentions": "Switch on the intercom, announce Safe-Deposit Box #19 and Tuesday's 9:00 AM bank schedule aloud, and hand Clara her stamped carbon.",
                    "internal_monologue": "Oh no you do not, Sheriff Martha. Nobody slides an unlogged bank escrow slip across Walter Hollis's counter seven minutes before closing. Manual Section Twelve says straight onto the public microphone, every digit, and pink carbon straight to the municipal archivist.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined appellate reflex suppressing instant fury at Martha's sloppy clerk handling.",
                    "whole_life_pressure": "Her Richmond managing partner expects a status wire before seven o'clock.",
                    "sensory_perceptions": {
                        "sight": "Galloway's cold eyes narrowing onto her default motion and Isabel's red press-recorder light blinking happily behind the rail.",
                        "hearing": "Walter Hollis's booming intercom voice announcing Safe-Deposit Box Nineteen across the entire courthouse lobby.",
                        "touch_and_kinesthetics": "Cool leather clasp of her litigation folio under her palm.",
                        "smell": "Wet marble and ink.",
                        "taste": "Faint leftover vervain leaf.",
                    },
                    "triggered_memories": [
                        "Never arguing a dead motion in front of a skeptical judge when a deadlier statute sits in your second folder."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unruffled graciousness",
                        "hidden_underlying_emotion": "Cold fury at Martha paired with ruthless determination to crush them via Clause Four tomorrow morning",
                    },
                    "needs": [
                        "Withdraw the default motion gracefully before Galloway writes up a bar complaint",
                        "Lock in an open Tuesday County Hearing where Clause Four and sworn witnesses strip Halvorsen Manor clean",
                    ],
                    "intentions": "Fold the default sheet cleanly, promise to unseal Box 19 tomorrow in open court, and signal Martha silently to meet her outside.",
                    "internal_monologue": "Idiots. Martha swore that timid old clerk would fold. Fine. Burn the missing-document play cleanly right now before Martin puts it in a Richmond memo. Tomorrow we put the original charter under Magistrate Fletcher's gavel and bleed them dry on Clause Four.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp prosecutorial radar pinging twice: once at Caldwell's blatant attempted fraud, and once at how smoothly Walter Hollis happened to perform at the exact right second.",
                    "whole_life_pressure": "He still needs to file his Monday field addendum to Richmond before eight o'clock.",
                    "sensory_perceptions": {
                        "sight": "Deputy Harlan calmly intercepting Sheriff Martha's hand above the counter mic while Clara pockets her pink carbon slip.",
                        "hearing": "The metallic hum of the clerk's intercom clicking off after Hollis's crisp closing timestamp.",
                        "touch_and_kinesthetics": "The crisp edge of Caldwell's default motion sliding into his gloved fingers.",
                        "smell": "Rain-damp coats and brass polish.",
                        "taste": "Bitter cold tea.",
                    },
                    "triggered_memories": [
                        "Catching a corporate real-estate attorney hiding a deed in a sister bank vault during a 2021 Tidewater inquiry."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-cold statutory authority",
                        "hidden_underlying_emotion": "Dry, reluctant admiration for whoever taught Walter Hollis to love Section Twelve so fiercely",
                    },
                    "needs": [
                        "Void Caldwell's missing-charter default immediately",
                        "Order the original 1864 Sanctuary Charter produced cleanly in County Court tomorrow under state custody",
                    ],
                    "intentions": "Strike the default motion on the record, warn Martha off touching county staff, and set Tuesday's open inspection under strict Virginia procedure.",
                    "internal_monologue": "Safe-Deposit Box Nineteen. If that clerk had not flipped his mic, Caldwell would have tricked me into signing a fraudulent default order tonight. Funny how every time Damian Halvorsen stands ten feet away with his hands in his pockets, county officials suddenly discover spotless procedure. Tomorrow I watch both sides like a hawk.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ray_dillard",
                    "entity_type": "human",
                    "unconscious_effects": "Blue-collar Richmond contractor pragmatism: he gets paid double scale for county process service and never asks what his clients put inside their leather bags.",
                    "whole_life_pressure": "His pickup's windshield wipers are streaking badly in the cold November rain parked outside the courthouse steps.",
                    "sensory_perceptions": {
                        "sight": "Yellow courthouse lobby light spilling onto wet granite steps as rain pours off the portico roof.",
                        "hearing": "A muted country station on his cab radio and his burner phone buzzing with a text from Martha.",
                        "touch_and_kinesthetics": "Cold steering wheel plastic under dry palms.",
                        "smell": "Damp vinyl seats and stale black coffee.",
                        "taste": "Cheap diner mint.",
                    },
                    "triggered_memories": [
                        "Serving a hostile eviction warrant in Petersburg last winter without ever asking who owned the holding company."
                    ],
                    "emotions": {
                        "surface_emotion": "Bored, watchful patience",
                        "hidden_underlying_emotion": "Mild unease about how tense that suspended county sheriff sounded on the phone",
                    },
                    "needs": ["Await Catherine Caldwell's evening instructions and collect his Tuesday retainer"],
                    "intentions": "Read Martha's text about meeting behind the bank at seven-thirty AM tomorrow and keep the engine warm.",
                    "internal_monologue": "Two thousand a day just to haul lockboxes and serve state papers for a Richmond firm. Fine by me, long as the checks clear and nobody expects me to read the fine print.",
                    "offscreen_activity": "Parked curbside outside the Courthouse portico in the rain, Caldwell's Richmond process escort Ray Dillard receives Sheriff Martha's encrypted text instructing him to meet at Bramwell First National Bank ninety minutes early Tuesday morning.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE CLERK'S COUNTER - EVENING\n\n"
                "Seven minutes before closing bell. SHERIFF MARTHA slides a brass-bound escrow sheet quietly onto COUNTY CLERK WALTER HOLLIS's blotter while CATHERINE CALDWELL lays her Missing-Charter Default motion cleanly beside it. The instant Damian asks his mild question about Virginia clerk procedure, Hollis clicks the red-lit public intercom switch live. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hollis_chain_of_custody_tell",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "live_intercom_box_19_disclosure",
                    },
                    "The Red-Ink Provenance Scruple fires aloud over the Courthouse Clerk's recorded intercom, exposing Safe-Deposit Box 19",
                    trigger_id="trg_hollis_chain_of_custody_tell",
                )
                + "\n\n"
                "CLERK HOLLIS\n"
                "(voice booming crisply over the recorded lobby speakers)\n"
                "Logging County Archives Manual Section Twelve at seventeen-thirty-eight! I cannot stamp Box Fourteen missing, Miss Caldwell, because Sheriff Martha withdrew the sealed eighteen sixty-four Mill Creek Sanctuary Charter under Requisition Four at six-eighteen this morning and placed it into Bramwell First National Bank Safe-Deposit Box Nineteen awaiting your nine AM Tuesday counter-signature! Pink provenance carbon straight to Archivist Clara Reid, keeping my thirty-year pension spotless!\n\n"
                "Martha lunges sharply across the marble sill to slap the intercom switch off; DEPUTY HARLAN catches her wrist cleanly in midair before her palm touches brass. Behind the press rail, ISABEL holds her blinking digital recorder proudly high. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_sanctuary_charter",
                    50,
                    {
                        "spatial_location": "bramwell_first_national_bank_box_19",
                        "physical_condition": "logged_on_public_intercom_carbon_in_clara_hands",
                    },
                    "Clerk Hollis publicly logs the charter's exact bank vault location and hands Clara the official pink provenance carbon",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "Easy, Martha. You are on administrative suspension. Hands off county recording equipment.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "(lifting Caldwell's default motion neatly off the blotter, voice ice-flat)\n"
                "Filing a sworn missing-document default while holding the Tuesday bank key to the original parchment is statutory fraud, Miss Caldwell. This petition is dead. And if you try one more back-channel stunt under my state docket, I will refer your bar number to Richmond myself.\n\n"
                "Caldwell does not blink. Two seconds of winter frost pass across her features before she smooths her charcoal lapel and offers Galloway an unruffled appellate smile. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_catherine_caldwell",
                    50,
                    {
                        "location": "courthouse_clerks_counter",
                        "emotional": "razor_politeness -> icy_clause_four_pivot",
                    },
                    "Caldwell abandons her blown default motion cleanly and pivots immediately to an open Tuesday County Hearing under Clause Four",
                )
                + "\n\n"
                "CATHERINE CALDWELL\n"
                "How refreshing to find a diligent county clerk, Investigator. Clearly my local liaison misspoke about custody. I withdraw the default motion gladly. In fact, producing the original eighteen sixty-four Sanctuary Charter in open County Court tomorrow saves me half an afternoon.\n\n"
                "CLARA\n"
                "(folding her stamped pink carbon slip neatly into her coat pocket)\n"
                "Because you never cared whether Box Fourteen was lost, Miss Caldwell. You want Clause Four.\n\n"
                "CATHERINE CALDWELL\n"
                "Give the archivist a gold star. 'Void upon proven forced mind within the county seal.' Tell me, Mr. Halvorsen, how well do your quiet Tuesday-night friends hold up under sworn penalty of perjury? See you all in court tomorrow."
            )
        },
        "player_handoff": {
            "active_dilemma": "Walter Hollis's Red-Ink Provenance Scruple blew up Caldwell's fraudulent missing-charter default and exposed Safe-Deposit Box #19, yet Catherine Caldwell pivoted straight onto her deadliest weapon: invoking Clause Four in open court tomorrow and hinting directly at Isabel's Tuesday-night memory wipe.",
            "prompt": "Fast-forward four hours and thirty-two minutes to Monday night at 10:10 PM back inside Halvorsen Manor's quiet firelit library after Henrik finishes translating every line he remembers of Judge Caldwell's Clause Four. With Clara's brass locket still sitting untouched on the desk and tomorrow's court showdown looming, how do you drop your swagger when Henrik steps out to check the shutters and meet Clara honestly?",
        },
    }

    # =========================================================================
    # BEAT 34: No Glass Between Us (Monday 10:10 PM — Time Skip #2 + Intimacy 50/50)
    # =========================================================================
    move_34 = (
        "I fast-forward four hours and thirty-two minutes to ten-ten Monday night back inside "
        "Halvorsen Manor's firelit library while cold rain drums steadily against the tall leaded "
        "panes. Listening quietly as Henrik finishes laying out the exact wording of Judge "
        "Caldwell's Clause Four and steps calmly out into the hall to double-lock the courtyard "
        "shutters for the night, I walk over to the mahogany desk where Clara's brass vervain "
        "locket still rests untouched beside her stamped pink clerk's receipt. Looking straight "
        "into Clara's unshielded gaze without hiding behind a single dry joke, I admit softly "
        "that watching Catherine Caldwell slide a felony subpoena beside her teacup tonight made "
        "every reckless, hundred-and-sixty-year-old instinct in me want to burn every rulebook "
        "between here and Richmond just to keep a single hair on her head out of danger."
    )
    beat_34 = {
        "turn_metadata": {
            "beat_id": 34,
            "scene_title": "No Glass Between Us",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-02T22:10:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 10:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 32 minutes",
            "calendar_check": "Advances monotonically +4h 32m via strategic time-skip from 2026-11-02T17:38:00Z to 2026-11-02T22:10:00Z (Monday night); returns to Halvorsen Manor library.",
            "why_cut_here": "Delivers the emotional crucible before Tuesday's Act II reversal—contrasting Damian's old temptation toward reckless immortal control against Clara's fierce insistence on equal, unarmored partnership—and transitions through non-graphic soft-erotic sensual prose (50%) into a crisp HBO fade-to-black (50%) cutting straight to Tuesday morning's aftermath!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants to confess the razor temptation he felt watching Caldwell threaten Clara legally; Clara wants Damian to trust her as an unshielded equal partner rather than retreating into reckless immortal shortcuts or wrapping her behind brass glass.",
                    "what_if_they_fail": "If Damian slips back into ruthless control tomorrow to 'protect' Clara, he breaks trg_hearth_threshold_covenant and loses the very human belonging that makes Halvorsen Manor worth saving.",
                    "why_now": "Late Monday night, less than fourteen hours before Catherine Caldwell unseals the 1864 Sanctuary Charter and invokes Clause Four in County Court.",
                },
                "value_charge_flip": "protective_temptation: coiled -> anchored_in_earned_trust",
                "active_opposition_and_clock": "33h 05m until Wednesday 7:15 AM statutory sweep; tomorrow morning Catherine Caldwell moves Box 19 and brings Clause Four into court.",
                "someone_behaves_badly": "Clara sharply taps the untouched brass locket on the desk and refuses to let Damian romanticize recklessness as devotion, telling him bluntly that burning down the rules to 'save' her is just another way of choosing control over her voice.",
            },
            "core_problem": "Damian fears that staying clean under their covenant will get Clara indicted or hurt tomorrow; Clara insists that earned trust and sovereign partnership only mean anything when the stakes are genuinely lethal.",
            "pressure_and_dilemma": "Tomorrow brings a legal and physical ambush neither of them fully sees yet; tonight is their last unhurried breath inside the storm, forcing Damian to choose honest closeness over restless control.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket remains untouched on the mahogany desk; she stands completely unshielded by conscious choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-shift until 7:00 AM Tuesday morning.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Deepened emotionally right before Tuesday's supreme crucible: both acknowledge aloud what tomorrow's danger will test.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Dormant late Monday night while Penn rehearses his sworn courtroom testimony with Caldwell.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Active after firing cleanly at 5:38 PM; Walter Hollis is home eating pot roast with his wife.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Caldwell's remark about 'Tuesday-night friends' strongly hints someone tipped her off about Isabel behind Creek Tavern",
                        "Damian and Clara need a quiet night without Henrik pacing the rug",
                    ],
                    "falsely_believes": [
                        "Tomorrow's court session will begin cleanly at noon Tuesday, leaving them all morning to coordinate with Isabel"
                    ],
                    "hides": [
                        "Quiet gratitude seeing Damian speak honestly about his worst impulse instead of acting on it in secret"
                    ],
                    "must_not_know": [
                        "Caldwell already called County Magistrate Boyd Fletcher to move the hearing up to 11:30 AM and pull Box 19 ninety minutes early"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian nearly reached for his old ruthless shortcuts when Caldwell threatened her with a felony subpoena",
                        "She is staying completely unshielded right beside him because she trusts the man who told her the truth rather than hiding it",
                    ],
                    "falsely_believes": [
                        "They have until noon Tuesday to walk into court on equal footing"
                    ],
                    "hides": [
                        "Deep, luminous certainty that whatever happens tomorrow morning, tonight belongs entirely to them"
                    ],
                    "must_not_know": [
                        "Sheriff Martha is already loading a silver-tipped vervain injector and meeting Ray Dillard behind Bramwell First National Bank at dawn"
                    ],
                },
            },
            "cause_and_effect": "Beat 33 (Walter Hollis exposed Box #19 and Caldwell pivoted straight to Clause Four and Tuesday-night witnesses) -> Because Damian confesses his fierce protective temptation aloud instead of hiding behind immortal swagger while Clara refuses to retreat behind brass glass -> They seal their earned adult closeness across firelight and rain before cutting cleanly to Tuesday morning's crisis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Swoon passively and tell Damian he is her dark protector.",
                    "original_chosen_reaction": "Push back cleanly on his urge to burn the rulebook, call out that reckless protection is just control dressed up in devotion, and then close the distance on her own unapologetic terms—initiating slow, unhurried adult closeness.",
                    "new_light_reframe": "Makes the intimacy deeply earned, reciprocal, and psychologically charged rather than melodramatic.",
                    "voice_fingerprint_check": "Lucid, tender, candid archivist warmth with zero melodrama.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a heavy-handed lecture on morality before leaving.",
                    "original_chosen_reaction": "Finish summarizing Clause Four's courtroom trap in three crisp sentences, wish Clara goodnight with quiet respect, and shut the library door softly behind him.",
                    "new_light_reframe": "Lets the adult romance breathe without fraternal awkwardness.",
                    "voice_fingerprint_check": "Understated, dry, steady older-brother economy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old restless hunger for total control loosening beneath the quiet steadiness of Clara's unshielded palms against his collar.",
                    "whole_life_pressure": "Cold rain lashes the library glass; the grandfather clock in the foyer marks ten-ten PM.",
                    "sensory_perceptions": {
                        "sight": "Amber hearth light gleaming across Clara's dark hair, the untouched brass locket on the desk corner, and the quiet warmth in her eyes.",
                        "hearing": "Rain drumming softly against leaded windows, crackling oak coals, and the soft brush of her breath beside his lips.",
                        "touch_and_kinesthetics": "Her warm fingers sliding calmly beneath his dark shirt collar and the steady pulse beneath her unshielded neck.",
                        "smell": "Applewood smoke, clean wool, rain outside, and faint cedar soap on her skin.",
                        "taste": "Warm closeness and clean evening air.",
                    },
                    "triggered_memories": [
                        "Realizing that a hundred and sixty years of fleeting conquests never quieted the static in his chest the way five honest minutes with Clara do."
                    ],
                    "emotions": {
                        "surface_emotion": "Unmasked, grounded devotion",
                        "hidden_underlying_emotion": "Quiet awe at feeling genuinely chosen without a single game left on the board",
                    },
                    "needs": [
                        "Hold Clara without rushing or hiding behind swagger",
                        "Carry this steadiness intact into tomorrow's hearing",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet relief watching Damian speak aloud the exact danger he used to hide for decades.",
                    "whole_life_pressure": "One of the rear courtyard shutter latches rattled loose in the wind ten minutes ago and needs a wooden wedge.",
                    "sensory_perceptions": {
                        "sight": "Clara resting her hand lightly beside the untouched pink receipt while Damian stands completely still across the hearth rug.",
                        "hearing": "Wind gusting across the manor eaves and the soft pop of settling firelogs.",
                        "touch_and_kinesthetics": "Cool brass doorknob turning smoothly in his palm.",
                        "smell": "Woodsmoke and damp cedar.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Seeing the exact same fierce steadiness in Evelyn Reid's eyes the night before Judge Caldwell signed the charter."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, understated trust",
                        "hidden_underlying_emotion": "Sober resolve preparing for whatever Catherine Caldwell brings into County Court tomorrow",
                    },
                    "needs": ["Secure the courtyard shutters and give Damian and Clara the night in peace"],
                    "intentions": "Finish his quick note on Clause Four and step smoothly out into the foyer.",
                    "internal_monologue": "He told her the ugly truth instead of swallowing it and doing something reckless at three in the morning. That alone changes everything. I will wedge the courtyard shutter and leave the upstairs quiet.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, unhurried desire grounded in complete emotional sovereignty: she is not afraid of tomorrow, and she is not afraid of wanting him right now.",
                    "whole_life_pressure": "Her charcoal blazer for tomorrow's court hearing is already pressed and hanging on the upstairs wardrobe hook.",
                    "sensory_perceptions": {
                        "sight": "Firelight catching the sharp line of Damian's cheekbone as the library door clicks shut behind Henrik.",
                        "hearing": "Rain streaking down the glass and the low, quiet hush of the dark house.",
                        "touch_and_kinesthetics": "Warmth radiating through his dark linen shirt beneath her palms and the smooth curve of his throat against her lips.",
                        "smell": "Applewood smoke, old leather bindings, and crisp night rain.",
                        "taste": "Warm, unhurried sweetness as his mouth meets hers.",
                    },
                    "triggered_memories": [
                        "Sunday night upstairs when she realized for the first time that staying with Damian felt like breathing clean mountain air."
                    ],
                    "emotions": {
                        "surface_emotion": "Candid, luminous warmth",
                        "hidden_underlying_emotion": "Fierce, unshakeable devotion choosing this man with both eyes wide open",
                    },
                    "needs": [
                        "Anchor Damian cleanly in mutual trust rather than protective recklessness",
                        "Step into unhurried, consenting closeness before Tuesday morning arrives",
                    ],
                    "intentions": "Challenge his urge to burn the rulebook, step close to unfasten his collar, and draw him upstairs into quiet firelit intimacy.",
                    "internal_monologue": "He is terrified she will put me in handcuffs tomorrow, and every old instinct in him wants to tear Richmond apart to stop it. Good. Let him say it out loud so it has nowhere dark to hide. Tonight there is no brass chain, no subpoena, and no glass between us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered fury hardening into cold, ruthless finality after Deputy Harlan grabbed her wrist in front of the whole county lobby.",
                    "whole_life_pressure": "Her county cruiser keys sit in an evidence envelope at dispatch; she is driving her late husband's dark pickup truck tonight.",
                    "sensory_perceptions": {
                        "sight": "Two glass vials of distilled red vervain oil and a silver-tipped spring injector lined neatly across her kitchen oilcloth.",
                        "hearing": "Rain drumming hard on her tin porch roof.",
                        "touch_and_kinesthetics": "Cold milled aluminum of the injector barrel against her leather-gloved thumb.",
                        "smell": "Pungent crushed red vervain and gun oil.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": [
                        "Her grandfather swearing that once a Halvorsen charms the county clerk, paper stops working and only silver and red vervain finish the job."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-cold finality",
                        "hidden_underlying_emotion": "Bitter satisfaction knowing Catherine Caldwell gave her silent clearance to pull Box 19 early and corner Clara Reid during tomorrow's recess",
                    },
                    "needs": ["Meet Ray Dillard behind Bramwell First National Bank at 7:30 AM and strip Clara Reid out of the Halvorsens' corner"],
                    "intentions": "Pack the silver-tipped vervain injector and silver letter-opener cleanly into her coat lining before dawn.",
                    "internal_monologue": "Badge or no badge, tomorrow ends this house. Caldwell gets her courtroom gavel at eleven-thirty, and during recess Ray and I dose little Miss Reid so thoroughly she cannot walk back into Halvorsen Manor even if she begs.",
                    "offscreen_activity": "At her dark farmhouse table, suspended Sheriff Martha packs a silver-tipped red vervain injector and silver blade for Tuesday morning's early bank pickup and courthouse recess ambush.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Cold rain drums steadily against leaded glass. HENRIK folds his handwritten Clause Four notes cleanly beside the hearth and pauses at the oak door.\n\n"
                "HENRIK\n"
                "Caldwell's remark about Tuesday-night friends means somebody whispered Isabel's name into her ear. If she subpoenas Isabel under Clause Four tomorrow, our only defense is clean law and whatever Isabel keeps off the record. I am going to wedge the courtyard shutter and let you two get some quiet. Goodnight, Clara.\n\n"
                "CLARA\n"
                "Goodnight, Henrik. Thank you for telling us plain.\n\n"
                "The oak door clicks softly shut. CLARA glances once at her untouched brass locket beside the pink clerk's carbon, then turns cleanly to face Damian across the warm rug, tapping the locket edge lightly with one fingertip. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "ice_calm_forensic_fury -> candid_luminous_devotion",
                    },
                    "Clara refuses to let Damian hide behind reckless protection and anchors him in mutual, unshielded trust",
                )
                + "\n\n"
                "CLARA\n"
                "I appreciate the honesty, Damian, truly. So let me answer you just as plain. Burning down every rulebook between here and Richmond to wrap me in glass is not devotion. It is just your old addiction to controlling the whole table dressed up in a nicer coat. I left that brass chain right here on your desk because I trust the man who gave Walter Hollis a pension guardrail today. Do not trade him away the second Catherine Caldwell flashes a subpoena.\n\n"
                "She steps smoothly across the firelit wool rug until her warmth meets his chest, lifting both hands unhurriedly to unbutton the top of his dark linen collar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "quiet_earned_belonging -> anchored_unarmored_trust",
                    },
                    "Damian sets aside his reckless protective impulse to meet Clara in unhurried, reciprocal intimacy",
                )
                + "\n\n"
                "CLARA\n"
                "(voice dropping low, wry tenderness warming his lips)\n"
                "Tomorrow belongs to Judge Caldwell's parchment and County Court. Tonight nobody gets to own this room except us. Stop guarding the door and come here.\n\n"
                "Her warm palms glide smoothly along the line of his jaw, tilting his face down into a slow, unhurried kiss that lingers without rush or swagger. Warm breath mingles against warm skin as his hands caress softly down the curve of her waist, drawing her close while her silk blouse slips gently off her shoulder. His lips trace the clean line of her throat and unshielded collarbone, tasting faint cedar and rain-chilled warmth as her fingers thread smoothly into his dark hair and guide him up the firelit stairs toward the quiet linen bed.\n\n"
                "CLARA\n"
                "(whispering softly against his mouth, steady and sure)\n"
                "No glass between us, Damian. Just stay right here until morning.\n\n"
                "Rain softens across the dark eaves as warm firelight glows low over the bedroom floorboards.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "You chose honest, unarmored closeness over reckless shortcuts across Monday night's fade-to-black, anchoring your covenant with Clara before Tuesday's County Court hearing.",
            "prompt": "Fast-forward eleven hours and fifty minutes across the fade-to-black to Tuesday morning at 10:00 AM inside Halvorsen Manor's sunlit kitchen just as Isabel bursts through the side terrace doors with Deputy Cole Harlan live on speakerphone. How do you greet the morning calm before Isabel drops Tuesday's emergency ambush?",
        },
    }

    # =========================================================================
    # BEAT 35: Ninety Minutes Early (Tuesday 10:00 AM — Time Skip #3: +11h 50m)
    # =========================================================================
    move_35 = (
        "I fast-forward eleven hours and fifty minutes across the fade-to-black to bright Tuesday "
        "morning at ten o'clock in Halvorsen Manor's sunlit kitchen, setting a warm mug of fresh "
        "black coffee smoothly beside Clara's elbow as she buttons the cuffs of her charcoal court "
        "blazer without a hint of hurry. When Henrik strides in from the hallway holding the "
        "sunroom door open for a breathless Isabel who already has Deputy Cole Harlan live on "
        "speakerphone, I lean calmly against the marble island and ask Isabel dryly whether "
        "Catherine Caldwell decided noon was too polite an hour for Richmond."
    )
    beat_35 = {
        "turn_metadata": {
            "beat_id": 35,
            "scene_title": "Ninety Minutes Early",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-11-03T10:00:00Z",
            "in_world_day_label": "Tuesday, Nov 03, 2026 | 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 50 minutes",
            "calendar_check": "Advances monotonically +11h 50m across the fade-to-black from 2026-11-02T22:10:00Z (Monday night) to 2026-11-03T10:00:00Z (Tuesday morning); moves to Halvorsen Manor sunlit kitchen.",
            "why_cut_here": "Executes the crisp HBO post-fade-to-black morning aftermath turning immediately into Tuesday's escalating trap: Catherine Caldwell and Martha pulled Box #19 ninety minutes early with private Richmond escort Ray Dillard, County Magistrate Boyd Fletcher moved the emergency hearing up to 11:30 AM, and subpoenas just dropped on Clara, Penn, Garrett Boone, and Isabel!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel and Deputy Harlan want to warn Damian, Clara, and Henrik that Caldwell just hijacked the Tuesday schedule; Clara wants to reach the Courthouse before Magistrate Fletcher hears testimony in her absence; Caldwell wants to spring Clause Four before Isabel's Richmond lien query returns.",
                    "what_if_they_fail": "If they miss the 11:30 AM gavel, Magistrate Fletcher issues an uncontested forfeiture order and Ray Dillard executes a state material-witness detainer directly on Clara.",
                    "why_now": "Only ninety minutes remain until 11:30 AM court, and Caldwell already holds the sealed original 1864 Sanctuary Charter from Safe-Deposit Box #19.",
                },
                "value_charge_flip": "morning_calm: + -> compressed_ambush",
                "active_opposition_and_clock": "21h 15m until Wednesday 7:15 AM statutory sweep; 90 minutes until Magistrate Boyd Fletcher's 11:30 AM emergency hearing; Caldwell holds the original 1864 Charter and four subpoenas.",
                "someone_behaves_badly": "Isabel snaps sharply at Damian over the subpoena naming Creek Tavern bartender Garrett Boone and herself, demanding straight to his face how much of Tuesday night's erased memory is about to blow up her career under oath.",
            },
            "core_problem": "Caldwell did not wait for noon—she accelerated the entire court clock, took physical custody of Box 19's original charter ninety minutes early, and subpoenaed Isabel and Garrett Boone to weaponize Damian's Tuesday-night compulsion under Clause Four.",
            "pressure_and_dilemma": "Isabel faces a brutal clash between her journalistic honor and sworn perjury over Damian's Tuesday-night violation, while Clara faces a Richmond process enforcer holding a material-witness detainer at the Courthouse doors.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains unshielded by free choice as she dresses for court; Martha, Caldwell, and Galloway remain vervain-protected; Ray Dillard is NOT vervain-shielded.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Remains fully suppressed; Isabel's sharp anger over the Tuesday-night subpoena is 100% genuine autonomous fury.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Active on Deputy Cole Harlan, speaking via speakerphone from the Courthouse annex after spotting Martha and Ray Dillard escorting Caldwell out of the bank ninety minutes early.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully intact; Clara puts her court folder together without reaching once for the brass locket sitting in the library.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active on Penn, who just accepted Caldwell's formal courtroom subpoena—where his compulsion's sworn-courtroom exception pauses it cleanly!",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Active at the Courthouse; Hollis already logged the early bank release properly, which is how Deputy Harlan caught the timing.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Catherine Caldwell just served subpoenas on Isabel, Creek Tavern bartender Garrett Boone, Councilman Arthur Penn, and Clara Reid for an emergency 11:30 AM hearing before Magistrate Boyd Fletcher",
                        "Caldwell is targeting Tuesday night behind Creek Tavern—meaning Damian's past compulsion of Isabel is now live courtroom ammunition",
                    ],
                    "falsely_believes": [
                        "Her Richmond courthouse source will not finish pulling Piedmont Heritage Holdings' leveraged tax-lien ledger until late tonight"
                    ],
                    "hides": [
                        "Fierce determination to invoke Virginia Journalist Shield Law rather than let Catherine Caldwell use her trauma as a weapon—even though she is still furious at Damian for putting her in that chair"
                    ],
                    "must_not_know": [
                        "Sheriff Martha plans to corner Clara in the Courthouse rear stair alcove during the hearing recess with Ray Dillard"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Off-duty Sheriff Martha and a Richmond private process escort named Ray Dillard walked Catherine Caldwell out of Bramwell First National Bank with Box 19 at 7:30 AM—ninety minutes ahead of schedule",
                        "Magistrate Boyd Fletcher moved the preliminary charter inspection up to 11:30 AM sharp and Martin Galloway is already inside the Hearing Room checking the wax seal",
                    ],
                    "falsely_believes": [
                        "Ray Dillard is simply a licensed Richmond courier carrying routine civil detainers"
                    ],
                    "hides": [
                        "Sharp protective unease seeing suspended Sheriff Martha hanging around the courthouse rear corridor like a hawk"
                    ],
                    "must_not_know": [
                        "Martha slipped a silver-tipped vervain injector into Ray Dillard's coat pocket thirty minutes ago"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "They have ninety minutes before Magistrate Boyd Fletcher unseals the original 1864 Sanctuary Charter in open court",
                        "Isabel is furious and cornered over being subpoenaed about Tuesday night behind Creek Tavern",
                    ],
                    "falsely_believes": [
                        "Investigator Martin Galloway's presence inside the Courthouse guarantees nobody will try physical violence on Clara in broad daylight"
                    ],
                    "hides": [
                        "Quiet, warm afterglow from last night sharpening instantly into clear-eyed readiness for court"
                    ],
                    "must_not_know": [
                        "Martha is waiting in the rear stair landing for the first five-minute recess to dose Clara with red vervain"
                    ],
                },
            },
            "cause_and_effect": "Beat 34 (Damian and Clara anchored their unarmored trust through Monday night's fade-to-black) -> Because Caldwell and Martha pull Box 19 ninety minutes early and subpoena Clara, Penn, Garrett Boone, and Isabel for an accelerated 11:30 AM hearing -> Isabel confronts Damian sharply over Tuesday night's fallout while everyone races to the Courthouse Hearing Room.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Calmly shrug off being subpoenaed over her erased memory as if she already forgave everything.",
                    "original_chosen_reaction": "Slap her crisp white court subpoena squarely onto the marble kitchen island beside Damian's coffee mug and call out the exact cost of his Tuesday-night mistake in sharp, unsentimental reporter's fire—while making clear she still refuses to hand Catherine Caldwell a single gift.",
                    "new_light_reframe": "Proves past mistakes still carry real, costly weight in Act II rather than magically vanishing.",
                    "voice_fingerprint_check": "Blistering, fiercely independent journalist cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Defend Damian blindly or apologize for him.",
                    "original_chosen_reaction": "Look straight at Isabel with calm respect, acknowledge cleanly that Isabel owes Damian nothing on that witness stand, and remind everyone they have one hour to reach the Courthouse before Fletcher strikes the gavel.",
                    "new_light_reframe": "Shows Clara's sovereign maturity: she loves Damian without erasing his past debt to Isabel.",
                    "voice_fingerprint_check": "Steady, fair-minded archivist poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, steady clarity from waking beside Clara sharpening immediately into razor alertness as his Tuesday-night compulsion of Isabel circles straight back as Catherine Caldwell's courtroom sword.",
                    "whole_life_pressure": "Bright November sun streams across the marble kitchen counter; ninety minutes until 11:30 AM court.",
                    "sensory_perceptions": {
                        "sight": "Isabel slapping a folded white county subpoena beside his porcelain coffee mug while Clara fastens her charcoal blazer cuff calmly.",
                        "hearing": "Deputy Harlan's flat Virginia drawl crackling clearly over Isabel's speakerphone.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug resting near his palm.",
                        "smell": "Fresh dark roast coffee, crisp morning frost from the terrace doors, and rain-washed oak leaves.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": [
                        "Sitting across from Isabel at Creek Tavern on Thursday night thinking a clever compulsion loop carried zero lasting price."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, steady accountability",
                        "hidden_underlying_emotion": "Sober recognition that his old Tuesday-night shortcut is now landing straight on Isabel and Clara",
                    },
                    "needs": [
                        "Face Isabel's fair anger without excuses",
                        "Reach the Courthouse Hearing Room before 11:30 AM and guard Clara from Ray Dillard and Martha",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Old violation from Tuesday night flaring hot the second Catherine Caldwell's process server handed her a subpoena naming Garrett Boone and Creek Tavern.",
                    "whole_life_pressure": "Her Richmond statehouse source texted 'found something huge in Piedmont tax liens, need six hours to verify' ten minutes ago.",
                    "sensory_perceptions": {
                        "sight": "Clara looking rested and diamond-steady in charcoal wool beside Damian's calm stance.",
                        "hearing": "Deputy Harlan confirming Box 19 already walked through the courthouse doors.",
                        "touch_and_kinesthetics": "Cold phone glass gripped tightly in her right hand.",
                        "smell": "Fresh roasted coffee and cold morning air.",
                        "taste": "Sharp, impatient adrenaline.",
                    },
                    "triggered_memories": [
                        "Garrett Boone wiping bourbon glasses two yards away while Damian spoke to her at Creek Tavern."
                    ],
                    "emotions": {
                        "surface_emotion": "Blistering, unsentimental edge",
                        "hidden_underlying_emotion": "Fierce journalistic pride refusing to break under Caldwell's subpoena",
                    },
                    "needs": [
                        "Deliver Harlan's warning on the accelerated 11:30 AM hearing",
                        "Make Damian look squarely at the bill coming due from Tuesday night",
                    ],
                    "intentions": "Drop the subpoena on the marble island, let Harlan relay the bank pickup, and lay down her terms before heading to court.",
                    "internal_monologue": "Garrett Boone AND me on the same subpoena list. Caldwell knows something happened at Creek Tavern last week. I am not handing that Richmond corporate shark my notebooks or my dignity, Damian, so do not expect me to smile while I take the stand.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded strength from last night holding completely steady even as the court clock cuts itself in half.",
                    "whole_life_pressure": "She needs to grab her certified Box 14 inventory binder from the foyer bench before they pull out of the drive.",
                    "sensory_perceptions": {
                        "sight": "The bold black court stamp reading 11:30 AM across Isabel's subpoena and the name 'Ray Dillard, Special Process Server' inked along the footer.",
                        "hearing": "Harlan's steady warning over the phone speaker about Martha hanging near the rear stairwell.",
                        "touch_and_kinesthetics": "Crisp wool sleeve button slipping neatly through its loop.",
                        "smell": "Dark coffee and sunlit pine outside the terrace glass.",
                        "taste": "Clean morning coffee.",
                    },
                    "triggered_memories": [
                        "Reading Evelyn Reid's torn margin yesterday morning: 'Void upon proven forced mind within the county seal.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Clear-eyed, calm command",
                        "hidden_underlying_emotion": "Quiet gratitude for Isabel's loyalty mixed with laser focus on Magistrate Fletcher's gavel",
                    },
                    "needs": [
                        "Honor Isabel's autonomy cleanly without asking her to perjure herself",
                        "Reach the Courthouse Hearing Room before Caldwell locks down the 1864 Charter",
                    ],
                    "intentions": "Acknowledge Isabel's right to protect herself cleanly, note Ray Dillard's detainer, and lead them straight to the cars.",
                    "internal_monologue": "Ninety minutes early. Caldwell wants to crush us before Isabel's Richmond digging finishes. And Isabel has every right to be furious over Tuesday night. We walk in side by side, eyes open, and see what Evelyn Reid actually put on that parchment.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant 1864 battle-calm snapping into place as he hears Martha escorted a private Richmond courier out of the bank at 7:30 AM.",
                    "whole_life_pressure": "His dark sedan is already backed out facing the gravel gate with a full tank.",
                    "sensory_perceptions": {
                        "sight": "Clara's calm eyes meeting his across the kitchen island and Isabel's clenched fist beside the speakerphone.",
                        "hearing": "Harlan's voice confirming Investigator Galloway is already inside the Hearing Room.",
                        "touch_and_kinesthetics": "Cold brass car key fob resting solid in his palm.",
                        "smell": "Coffee and November frost.",
                        "taste": "Clean focus.",
                    },
                    "triggered_memories": [
                        "Walking into Bramwell Courthouse in October 1864 knowing half the county wanted blood and only clean law stood between them and fire."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, quiet vigilance",
                        "hidden_underlying_emotion": "Deep fraternal worry over Martha lurking off-duty near the rear courthouse stairs",
                    },
                    "needs": [
                        "Keep physical eyes on Clara and Martha inside the Courthouse building",
                        "Read the unsealed 1864 Sanctuary Charter line by line when Caldwell rolls it out",
                    ],
                    "intentions": "Ask Harlan to keep his radio live on the annex hall and pull the car up to the front steps.",
                    "internal_monologue": "Martha is suspended and hanging around the back stairwell with a hired Richmond process server. That is not legal strategy; that is a trap. I stay three paces behind Clara inside that building.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Cold statutory discipline inspecting the burgundy wax crest on the newly delivered 1864 Sanctuary Charter inside the Courthouse Hearing Room.",
                    "whole_life_pressure": "He skipped breakfast to verify Box 19's seal personally after Caldwell rushed Magistrate Fletcher's docket.",
                    "sensory_perceptions": {
                        "sight": "The heavy yellowed 1864 linen sheet lying inside a clear museum frame on Magistrate Fletcher's oak table, bearing three crisp signatures and a second fine block of Evelyn Reid's small ink along the lower margin.",
                        "hearing": "Magistrate Boyd Fletcher clearing his throat irritably behind the bench.",
                        "touch_and_kinesthetics": "Thin white cotton archival gloves fitted snugly over his fingers.",
                        "smell": "Old rag linen, sealing wax, and floor polish.",
                        "taste": "Plain steeped vervain.",
                    },
                    "triggered_memories": [
                        "Realizing an appellate lawyer who rushes a hearing ninety minutes early is almost always hiding a weakness on her own side of the ledger."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, impartial scrutiny",
                        "hidden_underlying_emotion": "Deepening suspicion that Catherine Caldwell is terrified of what might surface if this hearing waits until Wednesday",
                    },
                    "needs": ["Keep strict state chain-of-custody over the original 1864 Charter until all parties arrive at 11:30 AM"],
                    "intentions": "Verify every seal intact and refuse to let Magistrate Fletcher start a single minute before Clara Reid and the Halvorsens take their seats.",
                    "internal_monologue": "Caldwell rushed the bank at seven-thirty and twisted old Fletcher's arm for an eleven-thirty gavel. Nobody sprints that hard unless somebody is gaining on them from Richmond. Let us see what happens when Clara Reid walks in.",
                    "offscreen_activity": "Inside the Courthouse Hearing Room, Martin Galloway inspects the unsealed 1864 Sanctuary Charter under archival gloves and informs Magistrate Fletcher that not a word enters the record before Clara Reid arrives.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Bright November sun slants across white marble and steaming porcelain coffee mugs. CLARA fastens the wool cuff of her charcoal court blazer calmly as HENRIK opens the terrace door for ISABEL, who slaps a crisp white county subpoena squarely beside Damian's mug with DEPUTY HARLAN live on speakerphone. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "clothing_appearance": "charcoal_wool_court_blazer_no_locket",
                        "emotional": "candid_luminous_devotion -> clear_eyed_court_readiness",
                    },
                    "Clara wakes calm and unshielded after Monday night and prepares immediately for the accelerated court ambush",
                )
                + "\n\n"
                "ISABEL\n"
                "Forget noon, Damian. Catherine Caldwell convinced Magistrate Boyd Fletcher to move the emergency charter hearing up to eleven-thirty sharp. And look who just got served alongside Clara and Arthur Penn: Creek Tavern bartender Garrett Boone, and me.\n\n"
                "DEPUTY HARLAN (V.O.)\n"
                "(through speaker, crisp and urgent)\n"
                "Miss Reid, Mr. Halvorsen, Clerk Hollis logged it properly so dispatch saw the stamp. Off-duty Sheriff Martha and a Richmond private process escort named Ray Dillard walked Miss Caldwell out of Bramwell First National Bank with Box Nineteen at seven-thirty sharp. Ninety minutes early. Investigator Galloway is already guarding the parchment in the Hearing Room, and Martha is hanging around the rear courthouse stair looking far too pleased with herself.\n\n"
                "ISABEL\n"
                "(clicking speakerphone off, eyes blazing squarely at Damian)\n"
                "Garrett Boone saw us talking at Creek Tavern last week, Damian. Caldwell knows about Tuesday night, and she is putting me under sworn penalty of perjury in ninety minutes to trigger Clause Four. I am not perjuring myself for Halvorsen Manor, and I am not handing that Richmond shark my press notebooks either. You owe me straight truth before we walk in there: did you leave any other loose ends at that bar?\n\n"
                "CLARA\n"
                "(setting her coffee mug cleanly beside the subpoena, voice steady)\n"
                "Isabel is right, Damian. She owes none of us a lie on that witness stand. And look at the footer on that paper: Ray Dillard is carrying a signed state material-witness detainer with my name on it. Why is Catherine Caldwell sprinting ninety minutes ahead of her own schedule?\n\n"
                "ISABEL\n"
                "(a sharp, dry flash crossing her face as she pockets her phone)\n"
                "Because my Richmond courthouse source just texted me ten minutes ago. She hit something massive inside Piedmont Heritage Holdings' tax-lien ledger and needs until tonight to pull certified copies. Caldwell knows someone is digging.\n\n"
                "HENRIK\n"
                "(lifting his car keys from the marble edge, calm and iron-steady)\n"
                "Then eleven-thirty is Caldwell's kill shot before tonight's records land. Grab your Box Fourteen binder, Clara. If Sheriff Martha is loitering near the back courthouse stairs with a hired Richmond escort, none of us walks a single hallway alone."
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "emotional": "sharp_autonomous_briefing -> fierce_cornered_independence",
                        "knowledge_gained": "subpoenaed_with_garrett_boone_for_1130_clause_four_hearing",
                    },
                    "Isabel confronts Damian directly over the Tuesday-night subpoena while keeping her Richmond lien investigation moving",
                )
            )
        },
        "player_handoff": {
            "active_dilemma": "Catherine Caldwell moved the hearing up to 11:30 AM, already holds the original 1864 Sanctuary Charter from Box 19, subpoenaed Isabel and Garrett Boone over Tuesday night's Creek Tavern compulsion, and brought private Richmond escort Ray Dillard with a detainer on Clara while suspended Sheriff Martha lurks near the back stairs.",
            "prompt": "One hour and twenty minutes later at 11:20 AM inside the oak-paneled Courthouse Hearing Room, Magistrate Boyd Fletcher slams his gavel open while Catherine Caldwell unrolls the original 1864 Mill Creek Sanctuary Charter in front of Martin Galloway and calls Garrett Boone as her first witness. How do you take your seat beside Clara and Henrik while reading the unsealed 1864 Charter terms?",
        },
    }

    # =========================================================================
    # BEAT 36: The Wax of Sixty-Four (Tuesday 11:20 AM — New Trigger #2 Planted!)
    # =========================================================================
    move_36 = (
        "Taking my seat calmly at eleven-twenty Tuesday morning inside the oak-paneled Bramwell "
        "Courthouse Hearing Room beside Clara and Henrik as Magistrate Boyd Fletcher bangs his "
        "gavel early, I watch Catherine Caldwell unroll the yellowed, burgundy-waxed original "
        "eighteen sixty-four Mill Creek Sanctuary Charter beneath Investigator Martin Galloway's "
        "cotton-gloved supervision while Isabel slides onto the front press bench beside a pale, "
        "sweating Garrett Boone. Leaning slightly toward Clara only enough to let my voice carry "
        "past her collar without interrupting the bench, I tell her quietly to ask Investigator "
        "Galloway for an official archival verification photograph of the full parchment right now "
        "so we have every single word of Evelyn Reid's dense lower-margin script before Catherine "
        "Caldwell seals that glass frame shut."
    )
    beat_36 = {
        "turn_metadata": {
            "beat_id": 36,
            "scene_title": "The Wax of Sixty-Four",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-03T11:20:00Z",
            "in_world_day_label": "Tuesday, Nov 03, 2026 | 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 20 minutes",
            "calendar_check": "Advances monotonically +1h 20m from 2026-11-03T10:00:00Z to 2026-11-03T11:20:00Z (Tuesday late morning); relocates to the Bramwell Courthouse Hearing Room.",
            "why_cut_here": "Unseals the genuine 1864 Mill Creek Sanctuary Charter live in open court, registers New Trigger #2 (`trg_1864_sanctuary_reciprocity_seal`) binding all three bloodlines with Clause Four's forfeiture rule, lets Clara capture a crisp archival reference photo of Evelyn's overlooked lower margin under Galloway's nod, and cuts on a tense ten-minute recess right after Garrett Boone testifies about Tuesday night behind Creek Tavern!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell wants Magistrate Boyd Fletcher to record Clause Four into active state jurisdiction and lay the testimonial foundation to break Halvorsen sanctuary via Garrett Boone and Isabel; Clara wants a high-resolution verification photograph of the full 1864 parchment before Caldwell locks it away; Galloway wants clean, symmetric statutory fairness.",
                    "what_if_they_fail": "If Boone's testimony and Isabel's compelled recollection satisfy Clause Four, the 1864 Sanctuary Charter forfeits immediately by sunrise.",
                    "why_now": "Magistrate Fletcher opened court ten minutes ahead of schedule, the 1864 wax crest is intact, and Boone just swore under oath about Creek Tavern.",
                },
                "value_charge_flip": "sanctuary_shield: unverified -> live_double_edged_statute",
                "active_opposition_and_clock": "19h 55m until Wednesday 7:15 AM deadline; Catherine Caldwell holds the hearing floor, Garrett Boone just testified under oath, and Isabel is called next after a ten-minute recess.",
                "someone_behaves_badly": "Magistrate Boyd Fletcher testily snaps at Clara for requesting an archival inspection photo during his expedited docket before Investigator Galloway calmly overrides him on statutory chain-of-custody.",
            },
            "core_problem": "The original 1864 Sanctuary Charter is genuine and intact, saving Halvorsen Manor from missing-document forfeiture—yet its own Clause Four turns Damian's past Creek Tavern compulsion into a live legal guillotine.",
            "pressure_and_dilemma": "Caldwell has cornered Isabel onto the witness list right after a ten-minute recess, while off-duty Sheriff Martha and Ray Dillard are quietly waiting in the rear stairwell outside the Hearing Room doors.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Caldwell and Galloway sit shielded inside the Hearing Room; Clara remains completely unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan stands bailiff guard near the front courtroom double doors while watching the outer corridor.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honored cleanly; Damian uses zero compulsion inside the Courthouse, relying purely on Clara's sharp archival eye.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn sits silently in the rear gallery with his hands clasped neatly, holding back for formal sworn courtroom testimony where his compulsion's sworn-oath exception will pause it cleanly.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Walter Hollis logged the early bank pull onto the docket cleanly, keeping chain of custody verified.",
                },
            ],
            "who_knows_what": {
                "npc_catherine_caldwell": {
                    "knows": [
                        "The 1864 Mill Creek Sanctuary Charter is now formally entered into active court jurisdiction under Virginia Special Heritage Code",
                        "Garrett Boone just testified under oath that Damian stared into Isabel's eyes behind Creek Tavern until she went eerily quiet and walked out forgetting her tab",
                    ],
                    "falsely_believes": [
                        "Evelyn Reid's tiny faded script along the bottom linen border is merely standard nineteenth-century witness notarization"
                    ],
                    "hides": [
                        "She quietly signaled Sheriff Martha during Boone's testimony to intercept Clara during the ten-minute recess"
                    ],
                    "must_not_know": [
                        "Clara just snapped a crisp close-up archival photo of Evelyn Reid's bottom-margin reciprocity clause under Galloway's explicit permission"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The original 1864 Sanctuary Charter is authentic and now governs the hearing as an active three-line statutory rule",
                        "She holds a crystal-clear archival photograph of the entire parchment—including three dense lines of Evelyn Reid's small ink along the bottom border that Caldwell never read aloud",
                    ],
                    "falsely_believes": [
                        "Stepping out into the quiet rear archive stair alcove during the ten-minute recess to zoom in on Evelyn's margin photo is completely safe inside the Courthouse"
                    ],
                    "hides": [
                        "A sharp spark of curiosity spotting the Latin words 'fidei commissum' inside Evelyn Reid's fine bottom script"
                    ],
                    "must_not_know": [
                        "Sheriff Martha and Ray Dillard are waiting behind the rear stairwell fire door right now with a silver-tipped vervain injector"
                    ],
                },
                "npc_garrett_boone": {
                    "knows": [
                        "He told Magistrate Fletcher truthfully that the dark-haired Halvorsen sat nose-to-nose with Isabel at Creek Tavern and Isabel looked stunned afterward",
                        "Arthur Penn's estate lawyer quietly forgave his two months of back patio rent if he answered the subpoena promptly",
                    ],
                    "falsely_believes": [
                        "He is just helping clear up a weird bar-night dispute over local property deeds"
                    ],
                    "hides": [
                        "Deep discomfort seeing Isabel stare daggers into his back from the press bench"
                    ],
                    "must_not_know": [
                        "Supernatural compulsion actually occurred two yards from his beer taps"
                    ],
                },
            },
            "cause_and_effect": "Beat 35 (Caldwell pulled Box 19 early and subpoenaed Boone and Isabel for 11:30 AM) -> Because Caldwell enters the original 1864 Sanctuary Charter into active court record (activating trg_1864_sanctuary_reciprocity_seal) and puts Garrett Boone on the stand while Galloway grants Clara one crisp verification photo -> Magistrate Fletcher grants a ten-minute recess before Isabel testifies, sending Clara toward the quiet rear alcove to zoom in on Evelyn Reid's overlooked margin text.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Let Caldwell bully Clara out of inspecting the document.",
                    "original_chosen_reaction": "Calmly tell Magistrate Fletcher that Virginia Heritage Code entitles the municipal archivist to one unobstructed verification photograph of any unsealed charter, letting Clara capture the full sheet including Evelyn's bottom margin.",
                    "new_light_reframe": "Rewards Clara's forensic craft and deepens Galloway's stubborn institutional fairness.",
                    "voice_fingerprint_check": "Dry, unhurried state-prosecutor rectitude.",
                },
                {
                    "character_id": "npc_garrett_boone",
                    "obvious_cliche_reaction": "Invent wild supernatural accusations out of thin air.",
                    "original_chosen_reaction": "Give a nervous, completely grounded bartender's account—admitting he never heard their exact words over the jukebox, only saw Isabel go stone-still and walk out leaving half a bourbon untouched while squinting awkwardly away from Isabel's glare.",
                    "new_light_reframe": "Preserves strict Fog of War: Boone tells only what an ordinary human actually saw, which is still plenty dangerous under Caldwell's framing.",
                    "voice_fingerprint_check": "Plainspoken, awkward Virginia tavern owner.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic focus watching Clara zoom her lens smoothly across Evelyn Reid's overlooked lower margin while keeping his pulse steady as Garrett Boone describes Tuesday night.",
                    "whole_life_pressure": "The brass courtroom clock above Magistrate Fletcher's head clicks to 11:28 AM; ten minutes of recess remain before Isabel is called.",
                    "sensory_perceptions": {
                        "sight": "The heavy yellowed 1864 linen sheet gleaming under the glass evidence frame, Clara's steady hands snapping one crisp vertical photograph, and Arthur Penn watching smugly from the rear wooden bench.",
                        "hearing": "Magistrate Fletcher's impatient gavel rap, Boone's hesitant baritone on the witness mic, and Isabel flipping her press notebook shut.",
                        "touch_and_kinesthetics": "Polished oak counsel bench smooth under his forearm.",
                        "smell": "Old courtroom varnish, damp wool coats, and faint sealing wax.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid bending close over the bottom border of that exact linen sheet in 1864 while Judge Caldwell turned his back to pour brandy."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, watchful composure",
                        "hidden_underlying_emotion": "Prickling protective alarm realizing Sheriff Martha is notably absent from the public gallery",
                    },
                    "needs": [
                        "Keep close eyes on Clara during the ten-minute recess since Martha is nowhere in the seating gallery",
                        "Read what Evelyn Reid hid in that bottom margin once recess begins",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Cool appellate triumph as Magistrate Fletcher enters Clause Four cleanly onto the record.",
                    "whole_life_pressure": "Her phone buzzed silently inside her wool pocket with a single word from Martha: 'Stairwell.'",
                    "sensory_perceptions": {
                        "sight": "Clara stepping down from the exhibit rail with her phone camera after snapping one routine photo, and Isabel sitting rigid on the press bench.",
                        "hearing": "Fletcher calling a ten-minute recess before calling Isabel to the stand.",
                        "touch_and_kinesthetics": "Cool silver wrist cuff resting cleanly against her silk sleeve.",
                        "smell": "Courtroom cedar and faint vervain.",
                        "taste": "Dry satisfaction.",
                    },
                    "triggered_memories": [
                        "Closing an appellate oral argument when the opposing witness list finally collapses under its own contradictions."
                    ],
                    "emotions": {
                        "surface_emotion": "Polished courtroom command",
                        "hidden_underlying_emotion": "Cold relish knowing Isabel takes the stand in ten minutes while Martha handles Clara outside",
                    },
                    "needs": [
                        "Lock Clause Four into the court record before Isabel's Richmond digging surfaces",
                        "Keep Galloway focused inside the Hearing Room during the ten-minute recess",
                    ],
                    "intentions": "Read Clause Four cleanly into the record, finish Boone's questioning smoothly, and engage Galloway at the exhibit table as recess begins.",
                    "internal_monologue": "Clause Four is live on the state docket, Boone put Damian and Isabel together on Tuesday night under oath, and Fletcher just gave us ten minutes. Let Clara wander into the hall to play with her phone photo while Martha puts red vervain straight into her collar.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Intense archival focus flaring as she spots three tiny lines of Evelyn Reid's distinctive ink tucked right along the bottom stitched edge of the 1864 Charter.",
                    "whole_life_pressure": "Her phone battery sits at nineteen percent and needs bright hallway light to enlarge the fine nineteenth-century script.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's unmistakable tilted handwriting running beneath the main wax seal where Catherine Caldwell never even glanced.",
                        "hearing": "Fletcher banging his gavel for a ten-minute recess and gallery benches scraping across oak flooring.",
                        "touch_and_kinesthetics": "Smooth glass screen of her phone resting warm in her palm.",
                        "smell": "Old oak paneling and floor wax.",
                        "taste": "Sharp curiosity.",
                    },
                    "triggered_memories": [
                        "Finding an overlooked 1880s deed codicil in her second month at the Archive simply because she photographed the stitched margin before closing the box."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, razor-focused archivist poise",
                        "hidden_underlying_emotion": "Electric excitement suspecting Evelyn Reid slipped a counter-clause right beneath Judge Caldwell's nose",
                    },
                    "needs": [
                        "Enlarge her photograph of Evelyn's bottom margin in quiet corridor light during the ten-minute recess",
                        "Bring whatever she finds straight back to Damian and Henrik before Isabel takes the stand",
                    ],
                    "intentions": "Thank Galloway cleanly for the photo permission and step toward the sunlit rear stairwell alcove to zoom in on the bottom border.",
                    "internal_monologue": "Caldwell did not even look below the wax crest. There are three full lines in Evelyn's tiny hand stitched right into the bottom border. Ten minutes of recess—I am stepping into the quiet side hall light to enlarge this right now.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Steeped vervain keeping his head crystal clear while his prosecutorial instincts quietly note both Caldwell's speed and Martha's strange absence from the gallery.",
                    "whole_life_pressure": "Richmond Special Heritage division wants his preliminary docket memo by four o'clock.",
                    "sensory_perceptions": {
                        "sight": "The genuine 1864 Mill Creek Sanctuary Charter resting under glass, Clara's swift archival photograph, and Arthur Penn's tight smug grin in the rear row.",
                        "hearing": "Garrett Boone stammering awkwardly through his tavern recollection.",
                        "touch_and_kinesthetics": "Soft cotton archival gloves peeling neatly off his fingers.",
                        "smell": "Old rag linen and courtroom varnish.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": [
                        "Spotting an empty chair where an angry former sheriff should have been sitting ten minutes before a witness got jumped in a parking garage."
                    ],
                    "emotions": {
                        "surface_emotion": "Impartial, bone-dry precision",
                        "hidden_underlying_emotion": "Quiet unease wondering why Sheriff Martha never walked into the Hearing Room",
                    },
                    "needs": [
                        "Keep the 1864 Charter locked securely under state custody during recess",
                        "Watch whether Caldwell tries to rush Magistrate Fletcher past proper procedure",
                    ],
                    "intentions": "Grant Clara her verification photo cleanly, log the 1864 Charter into active jurisdiction, and remain beside the evidence case during recess.",
                    "internal_monologue": "Authentic seal, authentic signatures, and Boone barely testified to more than a quiet drink. Yet Arthur Penn looks like he already owns the gavel, and Sheriff Martha is conspicuously missing from the room. Keep your eyes open, Martin.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Bitter, cornered vengeance overriding every last shred of former law-enforcement restraint.",
                    "whole_life_pressure": "Her suspended badge sits at dispatch; she has zero official authority left in Bramwell County.",
                    "sensory_perceptions": {
                        "sight": "Ray Dillard leaning casually beside the heavy rear stairwell fire door with the silver-tipped red vervain injector hidden inside his denim cuff.",
                        "hearing": "The distant muffled rap of Magistrate Fletcher's recess gavel echoing down the limestone hall.",
                        "touch_and_kinesthetics": "Cold weight of her grandmother's vervain-dipped silver letter-opener tucked cleanly inside her wool pocket.",
                        "smell": "Limestone stair dust and sharp red vervain oil.",
                        "taste": "Bitter copper resolve.",
                    },
                    "triggered_memories": [
                        "Deputy Harlan logging her onto Channel One twice in twenty-four hours in front of Richmond."
                    ],
                    "emotions": {
                        "surface_emotion": "Cold, predatory stillness",
                        "hidden_underlying_emotion": "Desperate satisfaction believing one dose of concentrated red vervain into Clara Reid ends Halvorsen Manor's sanctuary before noon",
                    },
                    "needs": ["Box Clara Reid into the rear stair alcove during the ten-minute recess and force-dose her or bait Damian into bloody violation of Clause Four"],
                    "intentions": "Wait for Clara's heels to turn toward the bright rear stair window and step smoothly out behind her with Ray Dillard.",
                    "internal_monologue": "Recess gavel. Here comes little Miss Reid staring down at her phone like she owns this courthouse. Either Ray puts red vervain straight into her neck and drags her into protective custody, or Damian Halvorsen loses his temper in front of witnesses and burns his own charter down.",
                    "offscreen_activity": "Stationed behind the Courthouse rear stairwell fire door with Ray Dillard, suspended Sheriff Martha arms her vervain-dipped silver blade as recess begins.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MORNING\n\n"
                "Oak benches gleam under tall November windows. CATHERINE CALDWELL unrolls the yellowed, burgundy-waxed 1864 Mill Creek Sanctuary Charter inside a glass evidence frame as INVESTIGATOR GALLOWAY verifies the seal in white cotton gloves. MAGISTRATE BOYD FLETCHER (61) frowns sharply when CLARA requests a verification photograph, until Galloway raises one calm hand. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1864_sanctuary_reciprocity_seal",
                    100,
                    {
                        "name": "The 1864 Three-Line Sanctuary Charter",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                        "condition": "Entered into live Virginia Special Heritage jurisdiction upon unsealing the original 1864 parchment: Halvorsen Manor holds lawful sanctuary solely while (1) the original sealed charter remains intact under verified custody, (2) no Halvorsen exercises proven non-consensual compulsion within Bramwell Crossing under Clause Four ('No Forced Mind Within the County Seal'), and (3) both living human signatory bloodlines (Reid and Caldwell) uphold good-faith reciprocity without private commercial self-dealing.",
                        "exceptions": [
                            "Clause Four forfeiture requires sworn evidentiary proof or live courtroom demonstration of unlawful coercion",
                            "Evelyn Reid's newly photographed lower-margin codicil voids any signatory heir's revocation standing if that heir acts for concealed private commercial profit over Mill Creek land",
                        ],
                        "hard_invariants": [
                            "Any compulsion used by Damian or Henrik inside the Courthouse immediately voids sanctuary and exposes Clara Reid to felony accessory custody",
                            "Investigator Galloway enforces every clause strictly under Virginia statutory evidence rules regardless of personal sympathy",
                        ],
                        "intensity_driver": "Unsealed live in County Court; Clause Four currently aimed straight at Isabel's Tuesday-night memory",
                        "cooldown_or_timer_hours": 24.0,
                    },
                    "The original 1864 Mill Creek Sanctuary Charter is entered into live court jurisdiction, activating its three-line reciprocity and Clause Four forfeiture rules",
                    trigger_id="trg_1864_sanctuary_reciprocity_seal",
                )
                + "\n\n"
                "MAGISTRATE FLETCHER\n"
                "(frowning irritably across his spectacles as Clara lifts her phone)\n"
                "We do not run an afternoon museum tour on an emergency state docket, Miss Reid. Sit back down.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Under Virginia Heritage Code, Your Honor, the county archivist is entitled to one clear verification frame before I lock the evidence case. Take your photograph cleanly, Miss Reid.\n\n"
                "Clara frames the entire linen sheet carefully, capturing three dense lines of tiny script along the bottom border before stepping back cleanly. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_charter_margin_photo",
                    75,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "clara_phone_gallery",
                        "physical_condition": "high_resolution_capture_including_evelyn_reid_bottom_margin",
                    },
                    "Clara captures a high-resolution verification photograph of the entire 1864 Sanctuary Charter including Evelyn Reid's overlooked bottom margin",
                )
                + " Caldwell smoothly summons Creek Tavern bartender GARRETT BOONE (41) to the witness mic.\n\n"
                "CATHERINE CALDWELL\n"
                "Mr. Boone, you swore earlier that on Tuesday night last week, Mr. Damian Halvorsen sat across from reporter Isabel inside your tavern. Describe what happened to Isabel's demeanor when he held her eyes.\n\n"
                "GARRETT BOONE\n"
                "(squinting awkwardly away from ISABEL's fierce glare on the press bench)\n"
                "Look, ma'am, the jukebox was loud, I never heard a word they said. All I saw was him leaning close, staring straight at her, and next second she went flat quiet like somebody unplugged her radio, paid double, and walked out leaving half a bourbon untouched.\n\n"
                "CATHERINE CALDWELL\n"
                "Thank you, Mr. Boone. Your Honor, Clause Four of the eighteen sixty-four Charter voids sanctuary upon proven forced mind within the county seal. Next, I call Isabel to testify under penalty of perjury regarding what happened to her memory that night.\n\n"
                "MAGISTRATE FLETCHER\n"
                "(banging his gavel sharply)\n"
                "Press counsel requested ten minutes before Miss Isabel takes the stand. Ten-minute recess, eleven-thirty-eight sharp. Nobody leaves the courthouse.\n\n"
                "Benches scrape across oak. CLARA lifts her glowing phone screen toward the bright rear corridor window, turning softly toward Damian and Henrik.\n\n"
                "CLARA\n"
                "Caldwell never even read below the wax crest. Evelyn stitched three tiny lines right along the bottom hem. Give me two minutes by the rear stair window where the sun hits clean so I can read it before Isabel goes up."
            )
        },
        "player_handoff": {
            "active_dilemma": "The 1864 Sanctuary Charter is now live under court jurisdiction (trg_1864_sanctuary_reciprocity_seal), Boone testified about Tuesday night, and Clara just stepped toward the bright rear stairwell alcove to zoom in on Evelyn Reid's hidden bottom margin—while suspended Sheriff Martha is conspicuously missing from the Hearing Room.",
            "prompt": "Four minutes later at 11:32 AM, you and Henrik follow Clara's tracks around the limestone bend into the rear stair alcove and freeze at what you see: Sheriff Martha holds a vervain-dipped silver blade beside unshielded Clara while Richmond enforcer Ray Dillard levels a silver-tipped red vervain injector two inches from Clara's neck, daring you to either snap Dillard's neck or compel him inside the Courthouse! How do you save Clara without breaking trg_hearth_threshold_covenant or Clause Four?",
        },
    }

    # =========================================================================
    # BEAT 37: Red Vervain on Marble (Tuesday 11:32 AM — Covenant Crucible & Harlan FIRES!)
    # =========================================================================
    move_37 = (
        "Rounding the limestone corridor corner at eleven-thirty-two beside Henrik and catching "
        "sight of suspended Sheriff Martha pressing a vervain-dipped silver letter-opener beside "
        "Clara's coat while unshielded Richmond enforcer Ray Dillard aims a spring-loaded red "
        "vervain injector two inches from Clara's unshielded throat, I lock every lethal hundred-"
        "and-sixty-year-old impulse down cold and refuse to compel Dillard or kill a single soul "
        "inside Bramwell Courthouse. Keeping my eyes straight on Clara for half a heartbeat so she "
        "knows my word holds even with silver at her throat, I drive cleanly straight into the "
        "narrow gap between Martha's wrist and Clara's collarbone—taking the burning slash of "
        "Martha's vervain-silver blade squarely across my own left forearm while slamming Dillard's "
        "injector wrist cleanly against the limestone wall so Clara slips free straight behind "
        "Henrik just as Deputy Cole Harlan's boots thunder up the back stairwell."
    )
    beat_37 = {
        "turn_metadata": {
            "beat_id": 37,
            "scene_title": "Red Vervain on Marble",
            "location_id": "loc_courthouse_rear_stair_alcove",
            "in_world_timestamp": "2026-11-03T11:32:00Z",
            "in_world_day_label": "Tuesday, Nov 03, 2026 | 11:32 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12 minutes from 2026-11-03T11:20:00Z to 2026-11-03T11:32:00Z (Tuesday recess); relocates to the Courthouse rear stairwell alcove.",
            "why_cut_here": "Stages the supreme Act II crucible testing trg_hearth_threshold_covenant under mortal and legal threat to unshielded Clara: Damian honors the covenant and Clause Four cleanly at real physical cost (taking a burning vervain-silver forearm slash!), Deputy Harlan's trg_deputy_vervain_blindspot FIRES live on Channel One to arrest Sheriff Martha in cuffs, and the beat cuts as Catherine Caldwell and Investigator Galloway burst through the stairwell door right as Martha screams Isabel's Tuesday-night memory wipe aloud while blood soaks Damian's torn cuff!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sheriff Martha wants either to dose unshielded Clara with concentrated red vervain or provoke Damian into bloody/compelled violation of Clause Four inside the Courthouse; Damian wants to pull Clara clear without breaking his covenant or Clause Four; Deputy Harlan wants lawful county order and safety for an unarmed county archivist.",
                    "what_if_they_fail": "If Damian compels Dillard or snaps his neck, Clause Four shatters and Clara goes to Richmond in cuffs; if Damian hesitates half a second, red vervain goes straight into Clara's throat.",
                    "why_now": "Six minutes remain in the court recess, silver is two inches from Clara's neck, and Galloway's footsteps are twenty yards down the hall.",
                },
                "value_charge_flip": "covenant_integrity: tested_with_blood -> proven_at_physical_cost",
                "active_opposition_and_clock": "19h 43m until Wednesday 7:15 AM adjudication; armed off-duty Sheriff Martha + Ray Dillard ambush Clara; Galloway & Caldwell arrive right on the bloody aftermath.",
                "someone_behaves_badly": "Even pinned on marble in Deputy Harlan's handcuffs, Sheriff Martha refuses quiet defeat and screams Isabel's Tuesday-night memory wipe straight into Investigator Galloway's and Catherine Caldwell's faces while pointing at the smoking dark blood soaking Damian's sleeve.",
            },
            "core_problem": "Martha engineered an impossible trap where using vampire speed to kill or compulsion to disarm would destroy sanctuary legally—forcing Damian to absorb real vervain-silver agony with his own body to protect Clara cleanly.",
            "pressure_and_dilemma": "Damian saves Clara's life and proves his word under fire, and Harlan arrests Martha cleanly—yet Damian now bears a searing vervain-silver laceration that he CANNOT visibly supernaturally heal in front of Galloway and Caldwell, AND Martha's parting scream just handed Caldwell explosive new probable cause!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains completely unshielded as Martha attacks; Martha's vervain-dipped silver blade inflicts burning vervain toxicity directly into Damian's left forearm.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "firing",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "FIRES LIVE ON CHANNEL ONE: Seeing suspended Sheriff Martha deploy an off-book silver blade and unmarked vervain injector against an unarmed county archivist, Deputy Cole Harlan broadcasts every weapon detail onto open county dispatch while tackling and cuffing Martha cleanly.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "HONORED UNDER MORTAL THREAT: Damian refuses both lethal slaughter and unapproved compulsion even when his own 15-minute lethal self-defense exception could have excused it—paying in his own blood instead to keep Clara's trust and Clause Four spotless.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Penn stays safely inside the Hearing Room waiting for court to reconvene.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Dormant downstairs at the Clerk's counter.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero Halvorsen compulsion occurs inside the Courthouse, keeping Clause Four unbreached right now—yet Caldwell immediately seizes on the stairwell blood and Martha's screamed accusation to demand emergency impoundment.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian stepped straight in front of a vervain-dipped silver blade and bled rather than kill or compel Ray Dillard inside the Courthouse",
                        "Deputy Harlan just logged Martha's armed attack onto Channel One and put Martha in handcuffs, while Ray Dillard fled down the fire stairs",
                        "Her phone with the high-resolution photograph of Evelyn Reid's bottom margin stayed safely tucked inside her blazer pocket",
                    ],
                    "falsely_believes": [
                        "Because Martha was caught red-handed attacking an unarmed county archivist, Magistrate Fletcher will surely rule in their favor when court reconvenes"
                    ],
                    "hides": [
                        "Fierce, aching terror seeing dark blood soak Damian's torn cuff and smell sharply of burned vervain"
                    ],
                    "must_not_know": [
                        "Caldwell is about to twist this exact stairwell violence into an order stripping Clara's Archive keys and impounding the 1864 Charter"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Deputy Cole Harlan just slapped steel handcuffs onto her wrists on live county radio—her life in Bramwell County law enforcement is over forever",
                        "Her vervain-silver blade opened Damian's forearm cleanly right before Galloway and Caldwell opened the stairwell door",
                    ],
                    "falsely_believes": [
                        "Screaming Isabel's Tuesday-night memory wipe in front of Galloway and Caldwell guarantees Halvorsen Manor burns at sunrise"
                    ],
                    "hides": [
                        "One last bitter heirloom tin tucked inside her coat lining—the 1864 clue about Halvorsen Manor's cornerstone that she will slip under her holding-cell door tonight"
                    ],
                    "must_not_know": [
                        "Clara already photographed Evelyn Reid's hidden bottom-margin codicil before walking into the stairwell"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Suspended Sheriff Martha just ambushed Clara Reid with a vervain-coated silver blade and hired escort Ray Dillard fled the scene",
                        "Damian Halvorsen took the slash cleanly protecting Clara without hurting either human—and the dark blood smoking slightly against the vervain oil confirms supernatural physiology right before his eyes",
                    ],
                    "falsely_believes": [
                        "Catherine Caldwell had no prior knowledge of Martha's physical stairwell ambush"
                    ],
                    "hides": [
                        "Quiet, reluctant respect seeing a vampire take silver across his own arm to keep a county archivist unharmed without shedding human blood"
                    ],
                    "must_not_know": [
                        "Caldwell silently tipped Martha via text six minutes ago that Clara was stepping into the hall"
                    ],
                },
            },
            "cause_and_effect": "Beat 36 (Clara stepped into the bright rear stairwell alcove during recess to enlarge Evelyn Reid's hidden margin photo) -> Because Martha and Ray Dillard ambush unshielded Clara with red vervain and silver, Damian absorbs a burning vervain-silver forearm slash rather than break his covenant or Clause Four, and Deputy Harlan fires Channel One to arrest Martha -> Martha screams Tuesday night's secret as Caldwell and Galloway walk in on the bloody marble, setting up Magistrate Fletcher's devastating reconvened ruling.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Scream helplessly and faint into Damian's arms.",
                    "original_chosen_reaction": "Drop straight behind Henrik's shoulder the instant Damian opens the lane, immediately pull her own crisp white linen handkerchief out of her blazer pocket, and wrap Damian's bleeding forearm tightly before Galloway can study how fast the cut reacts.",
                    "new_light_reframe": "Quick-witted, practical partnership under fire: Clara protects Damian's cover while tending his real wound.",
                    "voice_fingerprint_check": "Steady, urgent, pragmatic archivist grit.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Hesitate out of loyalty to his former boss.",
                    "original_chosen_reaction": "Key his Channel One shoulder mic without breaking stride, read Martha's silver letter-opener and Dillard's spring-loaded injector straight onto county dispatch, and snap steel handcuffs onto his own former sheriff with crisp Virginia academy discipline.",
                    "new_light_reframe": "Delivers a visceral, earned payoff to trg_deputy_vervain_blindspot and Harlan's true character.",
                    "voice_fingerprint_check": "Unflinching, clipped law-enforcement command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Searing white-hot vervain fire racing straight up his left forearm from the silver edge—deliberately held in stony silence without letting a single supernatural healing twitch show in front of Martin Galloway.",
                    "whole_life_pressure": "Five minutes until Magistrate Fletcher bangs the recess gavel back in.",
                    "sensory_perceptions": {
                        "sight": "Crimson soaking fast through his torn charcoal wool cuff, Clara's steady fingers wrapping clean white linen tight around his wrist, and Martha pinned face-first to the limestone stair landing in Harlan's cuffs.",
                        "hearing": "Harlan's Channel One radio crackling sharply, Ray Dillard's boots slamming down the fire stairs, and Martha shouting venomously as Galloway and Caldwell push through the double doors.",
                        "touch_and_kinesthetics": "Blistering vervain-silver burn biting deep down his left ulna beneath Clara's firm knot.",
                        "smell": "Sharp crushed red vervain oil, copper blood, and limestone dust.",
                        "taste": "Bitter metallic smoke.",
                    },
                    "triggered_memories": [
                        "Burning soot and vervain ash in the 1864 cellar—only this time nobody died and Clara is standing untouched beside him."
                    ],
                    "emotions": {
                        "surface_emotion": "Steely, dry composure masking sharp physical pain",
                        "hidden_underlying_emotion": "Fierce quiet certainty that bleeding once to keep Clara sovereign and safe was worth every drop",
                    },
                    "needs": [
                        "Keep the vervain-silver burn concealed beneath Clara's linen wrap while Galloway and Caldwell inspect the scene",
                        "Walk back into Magistrate Fletcher's Hearing Room standing straight without giving Caldwell an inch",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Total scorched-earth fury as steel handcuffs lock behind her back for the first time in twenty-two years.",
                    "whole_life_pressure": "Her career, pension, and county standing just died on a courthouse stair landing.",
                    "sensory_perceptions": {
                        "sight": "Her silver letter-opener spinning across gray marble and dark blood dripping off Damian's cuff onto the stone.",
                        "hearing": "Deputy Harlan reading her Miranda warning straight into county dispatch.",
                        "touch_and_kinesthetics": "Cold steel handcuffs biting into her wrists as Harlan hauls her upright.",
                        "smell": "Crushed red vervain and blood.",
                        "taste": "Bitter triumph and ash.",
                    },
                    "triggered_memories": [
                        "Swearing on her grandfather's badge at twenty-four that no Halvorsen would ever outlive her family."
                    ],
                    "emotions": {
                        "surface_emotion": "Spitting, scorched-earth rage",
                        "hidden_underlying_emotion": "Cold, bitter satisfaction seeing Caldwell's eyes lock straight onto Damian's smoking red cuff",
                    },
                    "needs": ["Burn Halvorsen Manor down legally on her way to a holding cell by outing Isabel's Tuesday-night memory wipe aloud"],
                    "intentions": "Scream the Creek Tavern compulsion straight into Galloway's and Caldwell's faces before Harlan drags her down to booking.",
                    "internal_monologue": "Cuff me all you want, Cole! Look at that blood smoking on his sleeve, Martin! Ask Isabel why she lost two hours of her life behind Creek Tavern on Tuesday night! I am going down, Halvorsen, and your precious house is coming with me!",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline roaring cleanly into fierce protective competence as she binds Damian's burning arm.",
                    "whole_life_pressure": "Her left coat lapel is torn where Dillard's sleeve brushed her, and her phone screen is safely locked inside her pocket.",
                    "sensory_perceptions": {
                        "sight": "The nasty, steaming vervain-silver cut slicing cleanly along Damian's left forearm and Martha's venomous glare from Harlan's grip.",
                        "hearing": "Harlan's crisp radio dispatch and Caldwell's heels halting sharply at the fire door.",
                        "touch_and_kinesthetics": "Hot wet linen pressing firmly over Damian's forearm as she pulls the knot tight.",
                        "smell": "Sharp red vervain oil and warm copper.",
                        "taste": "Iron-steady resolve.",
                    },
                    "triggered_memories": [
                        "Last night when she told Damian not to trade away the honest man he became the second danger hit—and watching him bleed rather than break his word."
                    ],
                    "emotions": {
                        "surface_emotion": "Fierce, crisp steadiness",
                        "hidden_underlying_emotion": "Overwhelming love and raw fear seeing him hurt because he stood between her and silver",
                    },
                    "needs": [
                        "Bind Damian's arm cleanly before Caldwell or Galloway looks too closely at the vervain burn",
                        "Stand square beside him when Magistrate Fletcher reconvenes in five minutes",
                    ],
                    "intentions": "Knot her linen handkerchief firmly over his forearm, face Caldwell and Galloway without blinking, and demand Martha's arrest enter the court record.",
                    "internal_monologue": "He did not kill Dillard. He did not compel a soul. He walked straight into silver for me and kept every single word of our covenant. Tie it tight, Clara. Do not let Catherine Caldwell see him flinch.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot firing with thunderous clarity as he spots an off-book silver blade and unmarked injector in a suspended sheriff's hands.",
                    "whole_life_pressure": "He needs backup from Unit Two immediately to seal the rear parking lot for Ray Dillard's fleeing pickup.",
                    "sensory_perceptions": {
                        "sight": "The smashed glass vervain vial oozing red oil beside the limestone wall and Martha spitting fury as he cuffs her cleanly.",
                        "hearing": "County dispatch acknowledging Unit Four's felony assault code over his shoulder mic.",
                        "touch_and_kinesthetics": "Solid click of double-locked Smith and Wesson cuffs around Martha's wrists.",
                        "smell": "Pungent herbal oil and limestone.",
                        "taste": "Grim duty.",
                    },
                    "triggered_memories": [
                        "Swearing his Virginia deputy oath to protect every resident of Bramwell Crossing without fear or favor."
                    ],
                    "emotions": {
                        "surface_emotion": "Iron-steady command",
                        "hidden_underlying_emotion": "Deep sorrow arresting the woman who trained him—overridden cleanly by righteous anger at her attacking Clara Reid",
                    },
                    "needs": [
                        "Log every unmarked weapon onto Channel One and secure Martha in holding",
                        "Issue an immediate BOLO on Richmond escort Ray Dillard",
                    ],
                    "intentions": "Complete his Channel One broadcast, bag the silver blade and smashed injector with gloved hands, and escort Martha down to county holding.",
                    "internal_monologue": "An unmarked injector and a silver blade aimed straight at the county archivist inside our own courthouse. I never thought I would put cuffs on Martha, yet every word of my oath says right here, right now, on open radio.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Razor focus pacing outside the Hearing Room press rail rehearsing Virginia Code Section 19.2 Journalist Shield Law before her turn on the stand.",
                    "whole_life_pressure": "Her editor is texting live updates from the Chronicle newsroom awaiting her testimony.",
                    "sensory_perceptions": {
                        "sight": "Deputy Harlan's county radio squawking faintly down the far hall as Galloway and Caldwell sprint toward the rear stairwell doors.",
                        "hearing": "A sharp shout from the rear corridor echoing faintly past the oak courtroom doors.",
                        "touch_and_kinesthetics": "Her brass press card gripped steady between thumb and forefinger.",
                        "smell": "Floor polish and stale coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": [
                        "Reading Virginia Supreme Court shield-law precedent in journalism school about refusing to hand a private litigant an investigative reporter's confidential notes."
                    ],
                    "emotions": {
                        "surface_emotion": "Steely, defiant poise",
                        "hidden_underlying_emotion": "Sudden alarm hearing commotion erupt from the rear stairwell where Clara went",
                    },
                    "needs": ["Find out what just happened to Clara and hold her press boundary when Magistrate Fletcher calls her name"],
                    "intentions": "Grab her notebook and hurry to the corridor threshold just as Harlan escorts a handcuffed Martha past the Hearing Room.",
                    "internal_monologue": "That was Harlan's dispatch radio barking felony assault on the back landing. Clara went out there two minutes ago! Whatever Martha just pulled, Caldwell is about to try to spin it inside that courtroom.",
                    "offscreen_activity": "Rehearsing Virginia Journalist Shield Law outside the Hearing Room, Isabel hears Harlan's Channel One felony-assault broadcast and rushes to the hallway edge just in time to see Martha led out in cuffs.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE REAR STAIR ALCOVE - MORNING\n\n"
                "Sunlight cuts across gray limestone. SHERIFF MARTHA's vervain-dipped silver letter-opener flashes straight across Damian's left forearm as he steps cleanly into the gap between her blade and CLARA's throat, slamming RAY DILLARD's spring-loaded injector wrist hard against the wall so the glass vial shatters in red oil. Clara drops cleanly behind HENRIK as DEPUTY HARLAN sprints up the back steps, shoulder mic already keyed live. "
                + sc(
                    "W",
                    "person_or_agent",
                    "pc_damian",
                    75,
                    {
                        "location": "courthouse_rear_stair_alcove",
                        "medical_injury": "vervain_silver_forearm_laceration",
                        "emotional": "anchored_unarmored_trust -> steely_bleeding_restraint",
                    },
                    "Damian absorbs a burning vervain-silver forearm laceration protecting Clara rather than breaking trg_hearth_threshold_covenant or Clause Four",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "honored_under_mortal_threat_with_zero_compulsion",
                    },
                    "Damian honors trg_hearth_threshold_covenant under mortal silver threat to Clara without killing or compelling inside the Courthouse",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "felony_assault_channel_one_arrest_of_martha",
                    },
                    "Deputy Harlan's Public-Dispatch Conscience Protocol fires live on Channel One as he arrests suspended Sheriff Martha for armed assault",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "(tackling Martha smoothly onto the landing and snapping steel cuffs cleanly behind her wrists)\n"
                "Dispatch, Unit Four, rear courthouse landing! Logging felony armed assault by suspended Sheriff Martha against county archivist Clara Reid using one off-book silver blade and one unmarked spring injector! Accomplice Ray Dillard fleeing south fire exit! Send Unit Two immediately!\n\n"
                "CLARA\n"
                "(whipping a crisp white linen handkerchief from her pocket and binding Damian's steaming, blood-soaked cuff tightly)\n"
                "Hold still, Damian. Do not pull back. Henrik, keep between them and the door. You did not touch Dillard's mind, and nobody died. Look at me, I am fine!\n\n"
                "The stairwell fire door swings wide. INVESTIGATOR GALLOWAY and CATHERINE CALDWELL halt sharply on the threshold, eyes locking immediately onto the dark blood soaking Clara's linen wrap and the pungent red oil pooling on marble. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    100,
                    {
                        "location": "county_custody_handcuffed",
                        "emotional": "venomous_parting_gambit -> scorched_earth_arrest",
                    },
                    "Deputy Harlan places suspended Sheriff Martha under felony arrest on Channel One",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "(spitting venomously as Harlan hauls her upright in steel cuffs)\n"
                "Go ahead, Cole, lock me up! Look at his torn sleeve smoking against red vervain, Martin! Ask reporter Isabel right now why Damian Halvorsen wiped two hours of her memory behind Creek Tavern last Tuesday! Put her under oath, Catherine! Burn that house to ash at sunrise!\n\n"
                "CATHERINE CALDWELL\n"
                "(voice ice-smooth, staring straight down at the crimson linen around Damian's cuff)\n"
                "How tragic that former Sheriff Martha lost her composure. Yet you heard her words aloud, Investigator, and nobody bleeds smoke over ordinary kitchen steel.\n\n"
                "HENRIK\n"
                "(voice granite-calm as Harlan marches Martha down the steps)\n"
                "She brought a concealed silver weapon into a county courthouse to attack an unarmed clerk, Investigator. My brother stepped between that blade and Clara so nobody died on your marble floor. Notice who drew blood and who kept both hands empty.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "(gaze shifting dryly from Damian's tightly bound forearm up to Caldwell's suddenly gleaming eyes)\n"
                "I saw who bled and who held the knife, Henrik. I also just heard a sworn law officer shout felony coercion into a corridor full of witnesses. Everybody back inside the Hearing Room right now. Magistrate Fletcher is calling Isabel."
            )
        },
        "player_handoff": {
            "active_dilemma": "You proved your covenant with Clara in blood—taking a burning vervain-silver slash rather than killing or compelling inside the Courthouse—and Deputy Harlan arrested Sheriff Martha on Channel One, yet Martha screamed Isabel's Tuesday-night memory wipe straight into Galloway's and Caldwell's ears right as court reconvenes.",
            "prompt": "Thirteen minutes later at 11:45 AM back inside the oak Hearing Room with Clara's bloodstained linen bound tightly around your aching left forearm, Isabel steps up to the witness stand under Catherine Caldwell's razor glare while Arthur Penn smiles quietly from the gallery. How do you hold steady beside Clara as Isabel faces Caldwell's Clause Four cross-examination and Magistrate Fletcher delivers his interim order?",
        },
    }

    # =========================================================================
    # BEAT 38: Impounded Until Sunrise (Tuesday 11:45 AM — Costly Act II Reversal!)
    # =========================================================================
    move_38 = (
        "Returning quietly to the oak counsel bench at eleven-forty-five with my torn left wool "
        "cuff buttoned neatly over Clara's tightly knotted linen bandage so neither Magistrate "
        "Fletcher nor Catherine Caldwell can catch the faint sting of vervain eating at my skin, "
        "I sit completely motionless beside Clara and Henrik as Isabel takes the witness chair. "
        "Offering Isabel zero pleading glances and zero pressure, I meet Investigator Galloway's "
        "watchful gaze squarely across the glass evidence frame while Catherine Caldwell moves to "
        "turn Tuesday night's tavern rumors and the stairwell blood into a courtroom hammer."
    )
    beat_38 = {
        "turn_metadata": {
            "beat_id": 38,
            "scene_title": "Impounded Until Sunrise",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-03T11:45:00Z",
            "in_world_day_label": "Tuesday, Nov 03, 2026 | 11:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Advances monotonically +13 minutes from 2026-11-03T11:32:00Z to 2026-11-03T11:45:00Z (Tuesday midday); returns inside the Courthouse Hearing Room.",
            "why_cut_here": "Delivers the genuinely costly Act II Reversal: Isabel fiercely upholds her press independence via Virginia Journalist Shield Law (refusing to hand Caldwell a Clause Four conviction on the spot!), YET Caldwell still lands three crushing institutional blows via Magistrate Fletcher's interim gavel: (1) impounding the original 1864 Sanctuary Charter into Galloway's locked State Case, (2) stripping Clara Reid's county archive keys under a 24-hour town-limits suspension order, and (3) locking Wednesday 7:15 AM Final Forfeiture Adjudication with Arthur Penn set to testify under formal courtroom oath!",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell wants immediate Clause Four forfeiture—or failing that, total state impoundment of the charter, Clara's archival suspension, and a Wednesday sunrise final kill; Isabel wants to defend her editorial sovereignty without lying or serving Caldwell; Clara and Damian want to survive the hearing with sanctuary still alive until Isabel's Richmond tax-lien records arrive tonight.",
                    "what_if_they_fail": "If Isabel folds under Caldwell's questioning, Halvorsen Manor forfeits immediately at noon; even with Isabel holding Shield Law, losing the charter and Clara's keys leaves them cornered with nineteen hours to live.",
                    "why_now": "11:45 AM reconvenes straight off a bloody stairwell arrest; Magistrate Fletcher is furious and ready to drop the hammer.",
                },
                "value_charge_flip": "institutional_standing: contested -> stripped_and_impounded",
                "active_opposition_and_clock": "19h 30m until Wednesday 7:15 AM Final Forfeiture Adjudication; original 1864 Charter impounded by State, Clara stripped of Archive keys and confined to town limits, Damian wounded by vervain-silver, Arthur Penn primed to testify under sworn courtroom oath.",
                "someone_behaves_badly": "Catherine Caldwell smoothly pivots over Martha's felony arrest without a shred of shame—disavowing Martha coldly as a 'rogue former official' while simultaneously using the blood on Damian's sleeve to demand Clara Reid's immediate archival suspension!",
            },
            "core_problem": "Honoring the covenant saved Clara's life and put Martha in cuffs, and Isabel's press shield blocked instant forfeiture—yet Catherine Caldwell still walks out of the Hearing Room holding every legal lever with nineteen hours left on the clock.",
            "pressure_and_dilemma": "They have lost physical access to the 1864 Charter, Clara has lost her municipal archive office and keys, Damian is weakened by vervain poison, and Arthur Penn's sworn courtroom testimony tomorrow bypasses `trg_penn_ledger_candor_vow`'s courtroom exception cleanly!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Damian bears active localized vervain-silver burn beneath his linen bandage; Clara stays unshielded; Caldwell and Galloway remain shielded.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Fully suppressed; Isabel invokes Virginia Journalist Shield Law entirely out of fierce editorial integrity and personal sovereignty.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is downstairs booking Sheriff Martha into county holding after his live Channel One arrest.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Holds iron-strong through defeat: Clara's trust in Damian is forged solid even as Magistrate Fletcher strips her county vault keys.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "blocked_by_exception",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "SCOPE EXCEPTION LOOMING: Caldwell formally enters Arthur Penn onto tomorrow's sworn state courtroom witness docket—where trg_penn_ledger_candor_vow's explicit courtroom-oath exception pauses his compulsion cleanly!",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Active downstairs; Hollis's clean record stands unchallenged.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "GOVERNS THE INTERIM ORDER: Because Isabel blocks immediate Clause Four proof via Shield Law, Magistrate Fletcher cannot forfeit sanctuary today—instead he impounds the original charter into Galloway's State Lockbox and sets Final Dawn Adjudication for Wednesday 7:15 AM.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "She just invoked Virginia Journalist Shield Law cleanly on the stand, denying Caldwell her instant Clause Four kill while refusing to perjure herself for Halvorsen Manor",
                        "Magistrate Fletcher just stripped Clara's archive keys and impounded the 1864 Charter until Wednesday 7:15 AM",
                    ],
                    "falsely_believes": [
                        "Caldwell's case is now resting solely on Arthur Penn's sworn testimony tomorrow"
                    ],
                    "hides": [
                        "Fierce determination to drive straight back to her desk and rip Piedmont Heritage Holdings' forty-million-dollar lien open before midnight"
                    ],
                    "must_not_know": [
                        "Damian's forearm wound is poisoned with red vervain silver rather than an ordinary paper-knife cut"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Isabel held Shield Law like steel, stalling forfeiture for nineteen hours—yet Magistrate Fletcher just gave Caldwell almost everything else: state impoundment of the charter, Clara's archival suspension, and Arthur Penn's sworn courtroom testimony at Wednesday 7:15 AM",
                        "Disavowing Martha coldly protected Caldwell's bar standing cleanly in front of Martin Galloway",
                    ],
                    "falsely_believes": [
                        "Stripping Clara's vault keys and keeping the original 1864 Charter locked inside Martin Galloway's case prevents the Halvorsens from finding any textual counter-weapon before sunrise"
                    ],
                    "hides": [
                        "She has a midnight back-room meeting scheduled tonight with Councilman Arthur Penn's Richmond banker to guarantee Penn's testimony tomorrow morning"
                    ],
                    "must_not_know": [
                        "Clara already holds a high-resolution photograph of Evelyn Reid's overlooked bottom-margin self-dealing clause inside her blazer pocket"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "She just surrendered her brass Founders' Archive ring onto Magistrate Fletcher's bench under a 24-hour administrative suspension and town-limits order",
                        "The original 1864 Sanctuary Charter is locked inside Investigator Galloway's state case until Wednesday 7:15 AM—yet she STILL has her crisp photograph of Evelyn Reid's bottom margin safely inside her pocket",
                    ],
                    "falsely_believes": [
                        "Galloway sided strictly with Magistrate Fletcher's heavy-handed impoundment"
                    ],
                    "hides": [
                        "Cold fury over losing her beloved vault keys channeled straight into tending Damian's vervain burn and decoding Evelyn Reid's hidden margin tonight"
                    ],
                    "must_not_know": [
                        "Investigator Galloway is already quietly planning to trail Catherine Caldwell tonight after noticing how ruthlessly she threw Martha under the bus"
                    ],
                },
            },
            "cause_and_effect": "Beat 37 (Damian took a vervain-silver slash protecting Clara while Harlan cuffed Martha and Martha screamed Isabel's Tuesday secret) -> Because Isabel invokes Virginia Journalist Shield Law blocking immediate forfeiture, yet Caldwell disavows Martha cleanly and uses Boone, the stairwell blood, and Arthur Penn's sworn Wednesday docket to win Magistrate Fletcher's interim order -> The 1864 Charter is impounded by the State, Clara loses her archive keys under a 24-hour town-limits order, and the final Wednesday 7:15 AM clock drops to nineteen hours.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Lie cheerfully under oath for Damian or weep and confess everything to Caldwell.",
                    "original_chosen_reaction": "Look Catherine Caldwell straight in the eye, invoke Virginia Code Section 19.2 Journalist Shield Law with crisp newsroom fire, and tell Caldwell coldly that a Richmond corporate litigator does not get to subpoena a reporter's private notes to settle a land grab.",
                    "new_light_reframe": "Honors Isabel's complex autonomy completely: she neither forgives Damian blindly nor lets Caldwell use her as a weapon.",
                    "voice_fingerprint_check": "Sharp, fearless, razor-precise investigative reporter.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Panic and shout at Isabel on the stand.",
                    "original_chosen_reaction": "Smile coolly at Isabel's shield claim, immediately sever ties with arrested Sheriff Martha in two surgical sentences, and pivot straight to Magistrate Fletcher to strip Clara's archive keys and lock in Arthur Penn's sworn courtroom testimony for Wednesday sunrise.",
                    "new_light_reframe": "Proves why Caldwell is an Act II powerhouse: even blocked on Point A, she takes Points B, C, and D cleanly.",
                    "voice_fingerprint_check": "Silken, ruthless Virginia Supreme Court litigator.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep pulsing heat throbbing quietly inside his bandaged left forearm from the vervain-silver cut, answered by stony stillness and quiet pride watching Isabel hold her own ground on the stand.",
                    "whole_life_pressure": "The faint metallic ache in his left hand makes keeping his fingers relaxed on the oak bench a deliberate act of will.",
                    "sensory_perceptions": {
                        "sight": "Clara laying her brass Founders' Archive keyring calmly onto the bailiff's tray without a single tremor while Galloway clicks the steel clasps of his State Evidence Case shut over the 1864 Charter.",
                        "hearing": "Isabel's crisp invocation of Virginia Journalist Shield Law and the heavy crack of Magistrate Fletcher's wooden gavel.",
                        "touch_and_kinesthetics": "Warmth of Clara's wool sleeve brushing steadily against his good right arm as they rise.",
                        "smell": "Courtroom varnish, dry linen, and the faint bite of red vervain sealed beneath his wool cuff.",
                        "taste": "Bitter iron and sharp resolve.",
                    },
                    "triggered_memories": [
                        "Realizing Arthur Penn's sworn testimony tomorrow bypasses his Signed-Ink compulsion cleanly because of the exact courtroom-oath exception Damian himself built in."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unshaken poise",
                        "hidden_underlying_emotion": "Fierce, quiet gratitude toward Isabel and razor determination to flip Caldwell's own game before Wednesday sunrise",
                    },
                    "needs": [
                        "Get home to wash the vervain poison cleanly out of his arm",
                        "Decode Clara's high-resolution photo of Evelyn Reid's bottom margin and wait for Isabel's Richmond tax-lien drop",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce professional pride carrying her clean through Caldwell's cross-examination without surrendering an inch of her independence.",
                    "whole_life_pressure": "Her phone vibrated once inside her coat pocket from her Richmond courthouse contact—meaning certified Piedmont Heritage lien scans are hours away.",
                    "sensory_perceptions": {
                        "sight": "Caldwell's faint, chilly smile pivoting straight to Clara's archive keys and Damian sitting pale-steady beside Clara without flinching.",
                        "hearing": "Magistrate Fletcher accepting her Shield Law boundary irritably before hammering down the impoundment order.",
                        "touch_and_kinesthetics": "Smooth oak witness rail beneath her knuckles.",
                        "smell": "Old law books and cold autumn air.",
                        "taste": "Sharp defiance.",
                    },
                    "triggered_memories": [
                        "Her journalism professor telling her that the day you let a corporate lawyer hijack your source notebook is the day you stop being a reporter."
                    ],
                    "emotions": {
                        "surface_emotion": "Fearless editorial steel",
                        "hidden_underlying_emotion": "Grim anger watching Caldwell steal Clara's archive keys right in front of the county",
                    },
                    "needs": [
                        "Step off the stand cleanly without giving Caldwell a single usable syllable",
                        "Pull Piedmont Heritage Holdings' Richmond lien ledger tonight and bring it straight to Halvorsen Manor",
                    ],
                    "intentions": "Invoke Virginia Journalist Shield Law crisply, lock eyes once with Clara in quiet solidarity, and hurry straight to her newsroom terminal.",
                    "internal_monologue": "Nice try, Catherine Caldwell. Nobody uses my bad Tuesday night to steal a county estate. Shield Law holds. Now let me get back to my desk and pull those Richmond liens before sunrise.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, quiet outrage watching Magistrate Fletcher confiscate the brass vault keys she earned by merit—balanced by fierce relief knowing Evelyn's margin photograph sits safely in her pocket.",
                    "whole_life_pressure": "She is confined to Bramwell Crossing town limits for twenty-four hours and cannot step inside her own Archive office until after Wednesday 7:15 AM.",
                    "sensory_perceptions": {
                        "sight": "The bright brass ring of her municipal Archive keys clinking quietly onto the clerk's metal tray while Arthur Penn smirks from the back bench.",
                        "hearing": "Fletcher's gravelly voice locking Final Dawn Adjudication for Wednesday seven-fifteen sharp.",
                        "touch_and_kinesthetics": "Weight of her phone resting quietly against her ribs inside her wool blazer pocket.",
                        "smell": "Floor wax and faint vervain oil drifting off Damian's sleeve.",
                        "taste": "Dry determination.",
                    },
                    "triggered_memories": [
                        "Locking Box 14 on her very first solo shift as county archivist two years ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-clear, dignified restraint",
                        "hidden_underlying_emotion": "Fierce protective urgency to get Damian home and flush that vervain-silver burn immediately",
                    },
                    "needs": [
                        "Surrender her archive keys with spotless dignity so Caldwell gets zero excuse for contempt",
                        "Tend Damian's forearm wound at home and read Evelyn Reid's hidden margin line by line",
                    ],
                    "intentions": "Place her brass keys cleanly on the tray, hold Damian's steady arm as court adjourns, and head straight to Henrik's car.",
                    "internal_monologue": "Take my brass keys for nineteen hours, Magistrate. You did not take my eyes, you did not take my photograph of Evelyn's margin, and Damian bled to keep every word he swore to me. Let us get him home and clean that cut.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, quiet distaste watching Catherine Caldwell toss Sheriff Martha overboard in two effortless seconds while pocketing every ounce of Martha's chaos as courtroom leverage.",
                    "whole_life_pressure": "He now holds sole physical chain-of-custody over the original 1864 Sanctuary Charter inside his locked State Evidence Case until 7:15 AM Wednesday.",
                    "sensory_perceptions": {
                        "sight": "Catherine Caldwell's smooth, bloodless smile as Clara surrenders her keys and Arthur Penn's eager nod from the rear row.",
                        "hearing": "The twin steel latches of his State Evidence Case snapping cleanly shut.",
                        "touch_and_kinesthetics": "Heavy steel handle of the locked evidence case resting solid in his gloved hand.",
                        "smell": "Old varnish and cold rain mist near the corridor doors.",
                        "taste": "Sour skepticism.",
                    },
                    "triggered_memories": [
                        "Watching corporate attorneys in Richmond discard local fixers the second handcuffs clicked, right before meeting the real bankers after midnight."
                    ],
                    "emotions": {
                        "surface_emotion": "Impassive state officer",
                        "hidden_underlying_emotion": "Quiet decision to keep his own unmarked SUV parked within sight of the Bramwell Inn tonight to see who Catherine Caldwell really meets after dark",
                    },
                    "needs": [
                        "Secure the original 1864 Sanctuary Charter strictly under Virginia Special Heritage lock",
                        "Verify whether Catherine Caldwell is acting on clean law or dirty Richmond money before 7:15 AM tomorrow",
                    ],
                    "intentions": "Accept custody of the evidence case formally, nod once to Clara without hostility, and watch Caldwell's evening movements closely.",
                    "internal_monologue": "Caldwell dumped Martha in two breaths and used Martha's own ambush to strip Clara Reid's archive keys. Meanwhile the vampire took silver to keep a human alive and never laid a finger on anyone. Something stinks in Richmond, and I am staying awake tonight to smell it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Hollow, bitter stillness settling inside county holding cell two as the steel door bolts behind her.",
                    "whole_life_pressure": "Her defense attorney cannot drive in from Roanoke until tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Pale cinderblock paint and the small brass 1864 portrait tin Deputy Harlan overlooked inside the inner seam of her boot lining.",
                        "hearing": "Keys jangling down the booking hall as Deputy Harlan finishes her intake sheet.",
                        "touch_and_kinesthetics": "Cold painted steel bench beneath her wool coat.",
                        "smell": "Bleach and old concrete.",
                        "taste": "Bitter dust.",
                    },
                    "triggered_memories": [
                        "Catherine Caldwell walking past her in handcuffs without even glancing down—proving Richmond never cared about Bramwell Crossing, only the land."
                    ],
                    "emotions": {
                        "surface_emotion": "Stony, grim resignation",
                        "hidden_underlying_emotion": "Cold spite toward Catherine Caldwell for tossing her aside like scrap paper",
                    },
                    "needs": ["Make sure Clara Reid sees what really sits sealed inside Halvorsen Manor's cornerstone before Richmond steals the whole creek"],
                    "intentions": "Wait for evening shift change and slip the faded 1864 portrait tin and note under the holding-cell door addressed to Clara Reid via Martin Galloway.",
                    "internal_monologue": "Caldwell did not even look back at me once. Used my county badge, used my grudge, and stepped straight over my wrists. Fine. If Richmond wants Mill Creek so badly, let Clara Reid read the last piece of Evelyn's truth before sunrise.",
                    "offscreen_activity": "Booked into County Holding Cell Two by Deputy Harlan, Sheriff Martha realizes Catherine Caldwell coldly discarded her and resolves to pass one final 1864 cornerstone clue to Martin Galloway for Clara Reid.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - MIDDAY\n\n"
                "ISABEL sits straight-backed in the oak witness chair, eyes blazing coolly at CATHERINE CALDWELL. Across the aisle, CLARA rests one quiet hand beside Damian's uninjured right wrist while his bloodstained linen wrap stays hidden beneath his wool sleeve.\n\n"
                "CATHERINE CALDWELL\n"
                "Simple yes or no under penalty of perjury, Miss Isabel. Last Tuesday night behind Creek Tavern, did Damian Halvorsen unlawfully coerce your mind and erase your recollection?\n\n"
                "ISABEL\n"
                "(voice ringing sharp and unmistakable across the quiet room)\n"
                "Under Virginia Code Section Nineteen Point Two, I invoke Journalist Shield Law over every source encounter, notebook, and unpublished interview tied to my Bramwell Crossing reporting. You do not get to hijack a local newspaper to run interference for a Richmond land trust, Miss Caldwell.\n\n"
                "CATHERINE CALDWELL\n"
                "(never blinking, pivoting smoothly toward the bench with chilly grace)\n"
                "Journalistic privilege noted, Your Honor. And let the record also reflect that I utterly disavow suspended Sheriff Martha's reckless stairwell conduct. Yet we now have Garrett Boone's sworn tavern account, blood on courthouse marble, and Councilman Arthur Penn's formal notice to testify under full courtroom oath tomorrow morning. Until then, the Commonwealth cannot leave an eighteen sixty-four charter or municipal vault keys in compromised hands.\n\n"
                "MAGISTRATE FLETCHER\n"
                "(bringing his gavel down with a sharp, heavy crack)\n"
                "Agreed! Investigator Galloway, impound the original eighteen sixty-four Sanctuary Charter inside your locked State Evidence Case until seven-fifteen Wednesday morning. Miss Clara Reid, surrender your county Archive keys to the clerk immediately under twenty-four-hour administrative suspension and town-limits restriction. Final Statutory Forfeiture Adjudication convenes tomorrow at sunrise, seven-fifteen sharp, beginning with Councilman Arthur Penn's sworn courtroom testimony!\n\n"
                "Galloway clicks both steel latches shut over the framed parchment. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_sanctuary_charter",
                    75,
                    {
                        "spatial_location": "galloway_locked_state_evidence_case",
                        "ownership_possession": "npc_investigator_galloway_state_impound",
                        "physical_condition": "impounded_until_wednesday_0715_adjudication",
                    },
                    "Magistrate Fletcher impounds the original 1864 Sanctuary Charter into Investigator Galloway's locked State Evidence Case until Wednesday 7:15 AM",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "role": "suspended_municipal_archivist_town_limits_order",
                        "emotional": "clear_eyed_court_readiness -> ice_clear_dignified_fury",
                    },
                    "Clara is forced to surrender her county Archive keys under a 24-hour administrative suspension and town-limits order",
                )
                + " "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    50,
                    {
                        "alert_level": "state_charter_revocation_clock_48h -> final_19h_dawn_forfeiture_docket",
                    },
                    "Magistrate Fletcher locks Final Statutory Forfeiture Adjudication for Wednesday 7:15 AM with Arthur Penn under formal courtroom oath",
                )
                + " CLARA steps cleanly to the rail, lays her brass Archive keyring onto the tray without flinching, and turns back to Damian and HENRIK.\n\n"
                "CLARA\n"
                "(low, steady, tapping her blazer pocket once where her phone rests)\n"
                "Nineteen hours, no vault keys, Arthur Penn under formal courtroom oath where your ink rule pauses, and they locked away Evelyn's parchment. Come on, Damian. Let us get you home, wash that vervain out of your arm, and read what Caldwell forgot to check."
            )
        },
        "player_handoff": {
            "active_dilemma": "Act II Reversal: Isabel held Shield Law cleanly and Martha is in county cuffs, yet Magistrate Fletcher impounded the original 1864 Sanctuary Charter into Galloway's State Case, stripped Clara's archive keys under a 24-hour town-limits order, and locked Final Forfeiture Adjudication for Wednesday 7:15 AM with Arthur Penn testifying under formal courtroom oath—while vervain poison burns inside your left forearm.",
            "prompt": "Fast-forward ten hours and fifteen minutes to Tuesday night at 10:00 PM inside Halvorsen Manor's quiet lamplit kitchen as Clara washes the vervain-silver burn on your forearm with cold saline and enlarges her high-resolution photo of Evelyn Reid's bottom margin right before Isabel arrives with her certified Richmond tax-lien records. How do you meet Clara's unshielded steadiness at the table and examine what Evelyn Reid hid below the wax seal?",
        },
    }

    # =========================================================================
    # BEAT 39: Fidei Commissum (Tuesday 10:00 PM — Time Skip #4: +10h 15m)
    # =========================================================================
    move_39 = (
        "I fast-forward ten hours and fifteen minutes to ten o'clock Tuesday night inside Halvorsen "
        "Manor's lamplit kitchen, sitting quietly at the heavy oak table with my rolled left linen "
        "sleeve resting on a folded towel while Clara flushes the last traces of red vervain oil "
        "from my silver-scored forearm with cold saline and wraps fresh white gauze smoothly around "
        "my wrist. Holding her unshielded gaze warmly as Henrik carries enlarged prints of her "
        "courthouse photograph down from the library scanner right before Isabel's hatchback crunches "
        "up the gravel with certified Richmond lien files, I tell Clara dryly that taking a silver "
        "slash was honestly a bargain if it meant watching her face stay steady across this table "
        "without reaching once for that brass locket upstairs."
    )
    beat_39 = {
        "turn_metadata": {
            "beat_id": 39,
            "scene_title": "Fidei Commissum",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-11-03T22:00:00Z",
            "in_world_day_label": "Tuesday, Nov 03, 2026 | 10:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 15 minutes",
            "calendar_check": "Advances monotonically +10h 15m via strategic time-skip from 2026-11-03T11:45:00Z to 2026-11-03T22:00:00Z (Tuesday night); returns to Halvorsen Manor lamplit kitchen.",
            "why_cut_here": "Pays off Clara's unshielded devotion after the Act II reversal, marries Clara's enlarged photograph of Evelyn Reid's overlooked 1864 `fidei commissum` self-dealing clause with Isabel's certified Richmond $40M bond-lien proof against Piedmont Heritage Holdings, and cuts sharply on a terse pre-dawn summons text straight from Special Investigator Martin Galloway!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to clean the last burning vervain out of Damian's forearm and prove Evelyn Reid built a self-dealing trap straight into the 1864 parchment; Isabel wants to verify whether Piedmont Heritage Holdings' $40M Mill Creek bond default explains Catherine Caldwell's desperate rush; Henrik wants a lawful weapon before sunrise.",
                    "what_if_they_fail": "Without an impartial Virginia officer willing to read both records before Magistrate Fletcher signs forfeiture at 7:15 AM, their discovery arrives too late to stop a dawn raid.",
                    "why_now": "Nine hours and fifteen minutes remain until Wednesday 7:15 AM Final Forfeiture Adjudication.",
                },
                "value_charge_flip": "hopelessness: deep -> razor_counterstroke_found",
                "active_opposition_and_clock": "9h 15m until Wednesday 7:15 AM Final Forfeiture Adjudication; original 1864 Charter locked in Galloway's State Case, Clara stripped of Archive keys, Penn scheduled to testify under formal courtroom oath.",
                "someone_behaves_badly": "Isabel briskly interrupts Clara and Damian's quiet moment at the kitchen table by slapping certified Richmond bond sheets straight beside the saline bottle, refusing any warm thank-you and reminding Damian coldly that she is burning Catherine Caldwell for journalism and for Clara, not to erase Tuesday night.",
            },
            "core_problem": "After losing the charter and Clara's archive keys at noon, they seemed cornered by Arthur Penn's sworn courtroom oath—until Evelyn Reid's hidden bottom margin and Isabel's Richmond bond liens expose Catherine Caldwell's $40 million commercial conflict of interest.",
            "pressure_and_dilemma": "They now hold a legal silver bullet that strips Catherine Caldwell's bloodline standing under Judge Caldwell's own 1864 text—yet Magistrate Boyd Fletcher is already prejudiced against them, meaning everything depends on whether Special Investigator Martin Galloway truly follows Virginia law over Richmond money.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara flushes the last localized vervain oil out of Damian's left forearm wound cleanly; Clara remains voluntarily unshielded while Martha sits in county holding.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Remains fully suppressed; Isabel's certified Richmond lien delivery is 100% independent investigative journalism.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is on evening courthouse booking watch where Sheriff Martha is preparing her final cell-door envelope.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Stronger than ever: Clara's unshielded steadiness as she bandages Damian's arm anchors their bilateral trust ahead of Wednesday sunrise.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active offscreen; Penn's Richmond banker is preparing a midnight meeting with Catherine Caldwell to lock in Penn's sworn courtroom testimony where the oath exception pauses the compulsion.",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Dormant overnight, set to expire cleanly after Wednesday 7:15 AM.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "HIDDEN CODICIL DECODED: Clara translates Evelyn Reid's `fidei commissum` bottom-margin line proving any Caldwell heir pursuing revocation for concealed private commercial profit forfeits Caldwell signatory standing permanently to the Reid line!",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Evelyn Reid's bottom-margin `fidei commissum` codicil voids any signatory heir's standing if they revoke sanctuary for private commercial profit over Mill Creek land",
                        "Isabel's certified Virginia Corporation Commission bond filings prove Catherine Caldwell's syndicate leveraged $40 million on Mill Creek water and timber rights maturing Friday",
                        "Investigator Martin Galloway just texted Henrik demanding an off-record 4:45 AM meeting on the Courthouse steps with whatever Isabel pulled from Richmond",
                    ],
                    "falsely_believes": [
                        "Evelyn Reid's bottom-margin codicil is the last nineteenth-century secret left inside the 1864 story"
                    ],
                    "hides": [
                        "Deep, quiet tenderness pressing her lips briefly to the warm skin above Damian's newly wrapped wrist before Isabel bursts through the door"
                    ],
                    "must_not_know": [
                        "Arrested Sheriff Martha is about to hand Martin Galloway a tarnished 1864 portrait tin pointing straight to a hidden third diary page sealed inside Halvorsen Manor's own northeast cornerstone"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Piedmont Heritage Holdings holds a $40 million leveraged mineral-and-water bond on Mill Creek collateral that defaults Friday if Halvorsen Manor's sanctuary stands",
                        "Clara's enlarged photograph of Evelyn Reid's bottom margin turns that financial conflict into a fatal legal kill-shot against Catherine Caldwell",
                    ],
                    "falsely_believes": [
                        "Martin Galloway will strictly refuse to meet off the record before 7:15 AM"
                    ],
                    "hides": [
                        "Genuine admiration seeing Damian's bandaged arm and realizing he took Martha's blade quietly to protect Clara without turning the stairwell into a slaughterhouse"
                    ],
                    "must_not_know": [
                        "Damian's wound was slowed specifically by red vervain silver rather than ordinary steel"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Together, Evelyn's `fidei commissum` margin and Isabel's $40M bond lien shatter Catherine Caldwell's standing under Judge Caldwell's own ink",
                        "Investigator Martin Galloway just sent a terse encrypted SMS asking them to meet him alone on the Courthouse stone steps at 4:45 AM",
                    ],
                    "falsely_believes": [
                        "Everything left to settle at 7:15 AM is purely legal and financial"
                    ],
                    "hides": [
                        "A sudden, sharp chill remembering the mortar stone Evelyn Reid sealed behind Halvorsen Manor's northeast corner pillar in November 1864—hoping nobody ever digs that memory back up"
                    ],
                    "must_not_know": [
                        "Sheriff Martha already knows about the northeast cornerstone and is slipping that exact secret into Galloway's hands tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 38 (Magistrate Fletcher impounded the 1864 Charter and stripped Clara's archive keys until Wednesday 7:15 AM) -> Because Clara cleans the vervain poison from Damian's arm and decodes Evelyn Reid's `fidei commissum` self-dealing clause right as Isabel delivers certified Richmond $40M bond liens against Piedmont Heritage Holdings -> They forge a lawful counter-weapon right as Martin Galloway texts an urgent off-record 4:45 AM summons on the Courthouse steps.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Weep anxiously over Damian's bandaged arm and beg him to flee Virginia tonight.",
                    "original_chosen_reaction": "Rinse the wound with brisk, tender focus, brush one unhurried kiss along his jaw when he jokes about taking silver as a bargain, and pivot cleanly into laying Evelyn Reid's translated `fidei commissum` codicil straight across the oak table.",
                    "new_light_reframe": "Balances warm, consenting intimacy with razor archival partnership—neither sentimental nor detached.",
                    "voice_fingerprint_check": "Warm, wry, incisive archivist voice.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Declare all past conflict forgiven in a group hug.",
                    "original_chosen_reaction": "Drop the certified $40M Richmond bond filings beside the saline bottle, glance once with quiet respect at Damian's bandaged forearm, and state crisply that she is taking Caldwell down for Clara and the front page while keeping her own score strictly intact.",
                    "new_light_reframe": "Maintains HBO-grade adult relational honesty without cheap reconciliation.",
                    "voice_fingerprint_check": "Crisp, unsentimental investigative fire.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Immediate physical relief easing up his left arm as cold saline flushes the last sting of red vervain out of the clean gauze wrap, paired with deep quiet steadiness at Clara's unshielded closeness.",
                    "whole_life_pressure": "Less than nine hours remain until Wednesday 7:15 AM Final Forfeiture Adjudication.",
                    "sensory_perceptions": {
                        "sight": "Warm brass lamp glow over white cotton gauze, enlarged black-and-white scans of Evelyn Reid's fine cursive, and Isabel's bold Richmond bond ledger spread across the oak table.",
                        "hearing": "The crisp tear of medical tape, Isabel's brisk boots crossing the sunroom tile, and the sharp ping of Henrik's phone lighting up with Galloway's message.",
                        "touch_and_kinesthetics": "Cool damp saline, Clara's warm lips brushing briefly against the side of his jaw, and clean dry gauze knotting smoothly around his wrist.",
                        "smell": "Clean saline, warm lamp brass, fresh laser printouts, and faint woodsmoke.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": [
                        "Realizing that Evelyn Reid beat Judge Caldwell at his own legal game a hundred and sixty years ago with three lines of fine ink nobody bothered to magnify."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, grounded warmth",
                        "hidden_underlying_emotion": "Fierce surge of tactical clarity seeing Caldwell's $40M Achilles' heel laid bare",
                    },
                    "needs": [
                        "Let his flushed forearm mend completely overnight before Wednesday sunrise",
                        "Meet Investigator Martin Galloway at 4:45 AM with every certified page in hand",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet devotion settling solidly beneath her ribs as she tapes the fresh gauze cleanly over the cut he took for her.",
                    "whole_life_pressure": "Her town-limits suspension forbids her from driving outside Bramwell Crossing until after 7:15 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "The angry red vervain edge finally fading cleanly beneath sterile saline as Henrik spreads the magnified 1864 margin printouts beside the bowl.",
                        "hearing": "Isabel slamming her leather satchel onto the kitchen island and reading the forty-million-dollar maturity date aloud.",
                        "touch_and_kinesthetics": "Warmth of Damian's skin beneath her fingertips as she presses the gauze tape flat.",
                        "smell": "Saline, cotton gauze, and crisp night wind blowing in behind Isabel.",
                        "taste": "Sharp triumph.",
                    },
                    "triggered_memories": [
                        "Translating nineteenth-century Virginia fiduciary Latin in graduate school and swearing she would never actually need `fidei commissum` in real life."
                    ],
                    "emotions": {
                        "surface_emotion": "Tender, razor-bright focus",
                        "hidden_underlying_emotion": "Electric pride seeing Evelyn Reid and Isabel hand them the exact lawful key to shatter Caldwell",
                    },
                    "needs": [
                        "Finish bandaging Damian's arm cleanly",
                        "Lay Evelyn's translated `fidei commissum` codicil straight beside Isabel's Richmond bond liens for Galloway at 4:45 AM",
                    ],
                    "intentions": "Kiss Damian's jaw briefly in unhurried gratitude, translate Evelyn's three hidden lines cleanly for Isabel, and answer Galloway's 4:45 AM summons.",
                    "internal_monologue": "Saline flushed the worst of that red oil out; his skin is already cooling down. And look at Evelyn's ink: `fidei commissum`. Any Caldwell heir who revokes sanctuary for hidden private profit forfeits standing straight to the Reid line. Forty million dollars maturing Friday. Got you, Miss Caldwell.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative exhilaration tempered by sharp, honest refusal to gloss over her boundaries with Damian.",
                    "whole_life_pressure": "Her Wednesday morning Chronicle special edition goes to print at six-thirty AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Fresh white gauze circling Damian's left forearm, Clara's steady hand resting near his wrist, and the magnified 1864 Latin margin glowing beneath the kitchen lamp.",
                        "hearing": "Henrik reading Martin Galloway's terse pre-dawn text aloud.",
                        "touch_and_kinesthetics": "Heavy stack of certified Virginia Corporation Commission bond filings resting solid under her palm.",
                        "smell": "Saline, cold November wind on her jacket, and fresh toner.",
                        "taste": "Bitter vending-machine coffee.",
                    },
                    "triggered_memories": [
                        "Sitting in that oak witness chair ten hours ago refusing to let Catherine Caldwell break her."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental fire",
                        "hidden_underlying_emotion": "Quiet respect seeing Damian actually took Martha's blade to keep Clara safe",
                    },
                    "needs": [
                        "Hand Clara the certified $40M Piedmont Heritage Holdings bond default ledger",
                        "Verify her front-page investigative piece stays airtight for Wednesday's sunrise edition",
                    ],
                    "intentions": "Deliver the Richmond filings, connect them cleanly to Clara's margin translation, and warn them Galloway does not summon people at 4:45 AM unless he saw something dirty tonight.",
                    "internal_monologue": "Forty million in Mill Creek water-and-timber bonds maturing Friday, and Evelyn Reid put an anti-profit forfeiture clause right into the bottom hem of eighteen sixty-four. That is a Pulitzer front page. And Galloway texting four-forty-five AM? He caught Caldwell doing something crooked tonight.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp relief over the legal counterstroke undercut slightly by a deep, quiet flicker of old 1864 memory about what else Evelyn Reid buried at Halvorsen Manor.",
                    "whole_life_pressure": "Six hours and forty-five minutes remain until they must stand on the Courthouse stone steps in freezing mist.",
                    "sensory_perceptions": {
                        "sight": "Galloway's terse text glowing crisp white on his phone screen: 'Courthouse front steps. 4:45 AM. Bring Richmond filings.'",
                        "hearing": "Clara's calm translation of Evelyn's Latin script and Isabel's brisk laugh of disbelief.",
                        "touch_and_kinesthetics": "Cool glass of his phone resting steady in his right hand.",
                        "smell": "Saline, printer ink, and woodsmoke from the library hearth.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid pressing a small brass box into wet limestone mortar beneath Halvorsen Manor's northeast cornerstone while dawn mist rose off Mill Creek."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, quiet urgency",
                        "hidden_underlying_emotion": "Faint dread hoping Galloway's 4:45 AM meeting is strictly about Catherine Caldwell and not anything Martha whispered from a holding cell",
                    },
                    "needs": [
                        "Read Galloway's 4:45 AM text aloud plainly",
                        "Make sure Damian rests his mended arm before they walk into pre-dawn fog",
                    ],
                    "intentions": "Lay the magnified printouts beside Isabel's bond files and show everyone Galloway's summons straight away.",
                    "internal_monologue": "Galloway wants us on the Courthouse steps at four-forty-five sharp with Isabel's Richmond proof. Either he caught Caldwell red-handed tonight, or Martha dropped one last grenade before booking closed. Either way, we face it together.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold prosecutorial anger after watching Catherine Caldwell slide into Arthur Penn's Richmond banker's black Mercedes behind the Bramwell Inn thirty minutes ago.",
                    "whole_life_pressure": "He has not slept since Monday morning and two armed State Heritage Marshals are already driving west from Richmond for 7:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Taillights of the Richmond banker's dark sedan pulling smoothly out of the Bramwell Inn rear alley, and the tarnished 1864 brass portrait tin Sheriff Martha just passed under her holding-cell door sitting on his passenger seat.",
                        "hearing": "Rain mist dripping slowly off his SUV wipers and his dashboard clock glowing 22:00.",
                        "touch_and_kinesthetics": "Cold stainless steel of his vervain thermos resting inside his cup holder.",
                        "smell": "Wet leather and bitter steeped vervain.",
                        "taste": "Flat cold tea.",
                    },
                    "triggered_memories": [
                        "Swearing his Richmond bar oath that the badge serves the Commonwealth's law, never a syndicated land grab."
                    ],
                    "emotions": {
                        "surface_emotion": "Stony, sleepless precision",
                        "hidden_underlying_emotion": "Deep disgust at Catherine Caldwell's midnight back-room deal—tempered by sharp curiosity over the 1864 cornerstone note Martha addressed to Clara Reid",
                    },
                    "needs": ["Review Isabel's Richmond bond proof personally at 4:45 AM before armed State Marshals roll into Bramwell Crossing at sunrise"],
                    "intentions": "Send Henrik the 4:45 AM Courthouse steps summons and keep both the locked Charter case and Martha's sealed tin untouched until pre-dawn.",
                    "internal_monologue": "Caldwell met Penn's Richmond banker behind the inn at nine-thirty, right after telling Magistrate Fletcher she was acting out of pure civic heritage. And Martha passed me a tarnished eighteen sixty-four tin addressed straight to Clara Reid. Four-forty-five AM on the steps. Let us see every card on the table before the marshals arrive.",
                    "offscreen_activity": "Having staked out the Bramwell Inn rear alley and photographed Catherine Caldwell meeting Arthur Penn's Richmond banker—and having collected Martha's sealed cell-door envelope addressed to Clara—Martin Galloway texts Henrik a terse 4:45 AM summons.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - NIGHT\n\n"
                "Warm brass lamp glow pools across the oak table. CLARA rinses the last red vervain oil from Damian's forearm with cold saline, secures fresh white gauze smoothly around his wrist, and leans in once to press a soft, unhurried kiss along the warm line of his jaw. "
                + sc(
                    "W",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "medical_injury": "vervain_flushed_healing_bandaged",
                        "emotional": "steely_bleeding_restraint -> wry_grounded_warmth",
                    },
                    "Clara flushes the red vervain cleanly out of Damian's forearm cut and wraps it in fresh gauze",
                )
                + "\n\n"
                "CLARA\n"
                "(voice low, wry tenderness warming his ear)\n"
                "Do not call taking silver a bargain, Damian. Next time dodge two inches faster. Still, my locket is staying right where it is upstairs, and look what Henrik just enlarged off my courthouse phone.\n\n"
                "HENRIK lays three sharp magnified prints beside the saline bowl right as ISABEL strides briskly through the sunroom doors and slaps a thick certified Virginia Corporation Commission bond stack straight onto the oak.\n\n"
                "ISABEL\n"
                "Hold the victory champagne, Damian. I pulled these for Clara and for Wednesday's front page, not to clear your Tuesday tab. Piedmont Heritage Holdings quietly mortgaged forty million dollars in Mill Creek water and timber development bonds maturing this Friday. If your eighteen sixty-four Sanctuary Charter survives sunrise tomorrow, Catherine Caldwell's Richmond syndicate defaults by the weekend.\n\n"
                "CLARA\n"
                "(sliding her magnified print right beside Isabel's bond sheet, voice electric)\n"
                "Isabel, you just handed us the second half of the lock! Read Evelyn Reid's three tiny lines stitched along the bottom hem of the original charter. 'Fidei commissum: should any Caldwell signatory heir seek revocation for concealed private commercial profit over Mill Creek land, Caldwell bloodline standing forfeits permanently and passes solely to the Reid line.'\n\n"
                "ISABEL\n"
                "(whistling low, scanning both pages side by side)\n"
                "Forty million in hidden development bonds plus an eighteen sixty-four anti-profit forfeiture clause? Catherine Caldwell does not just lose the hearing; she loses her standing before the Virginia Supreme Court.\n\n"
                "HENRIK's phone pings once on the oak table. He lifts the glowing screen, his face turning sober and alert. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "emotional": "ice_clear_dignified_fury -> razor_bright_breakthrough",
                        "knowledge_gained": "evelyn_fidei_commissum_clause_and_caldwell_40m_bond_conflict",
                    },
                    "Clara matches Evelyn Reid's decoded bottom-margin codicil with Isabel's certified $40M Richmond bond filings",
                )
                + " "
                + sc(
                    "W",
                    "object",
                    "obj_caldwell_40m_bond_lien",
                    75,
                    {
                        "ownership_possession": "npc_isabel",
                        "spatial_location": "halvorsen_manor_kitchen_table",
                        "physical_condition": "certified_virginia_commission_lien_scans",
                    },
                    "Isabel delivers certified Richmond corporate bond-lien filings proving Caldwell's $40M self-dealing conflict",
                )
                + "\n\n"
                "HENRIK\n"
                "Direct text from Special Investigator Martin Galloway. 'Courthouse front steps, four-forty-five AM sharp. Alone with Miss Reid and Damian. Bring whatever Isabel pulled from Richmond.'\n\n"
                "CLARA\n"
                "(gathering both certified folders cleanly against her sweater)\n"
                "Four-forty-five AM. Two hours and thirty minutes before Arthur Penn swears his courtroom oath. Whatever Martin Galloway saw tonight, he is ready to listen before the sun comes up."
            )
        },
        "player_handoff": {
            "active_dilemma": "You now hold the exact lawful counter-weapon—Evelyn Reid's `fidei commissum` self-dealing codicil paired with Isabel's certified $40M Richmond bond filings—and Investigator Martin Galloway just summoned you, Clara, and Henrik alone to the Courthouse steps at 4:45 AM.",
            "prompt": "Fast-forward six hours and forty-five minutes to freezing Wednesday pre-dawn at 4:45 AM on the mist-slick granite steps of Bramwell Courthouse, where Martin Galloway stands waiting beside his locked State Evidence Case with two hours and thirty minutes left on the 48-hour clock. How do you step out of the fog beside Clara and Henrik to lay Evelyn's margin photo and Isabel's Richmond lien proof straight into Galloway's gloved hands?",
        },
    }

    # =========================================================================
    # BEAT 40: Two Hours to Sunrise (Wednesday 4:45 AM — Time Skip #5 + Act III Cliffhanger!)
    # =========================================================================
    move_40 = (
        "I fast-forward six hours and forty-five minutes to four-forty-five Wednesday pre-dawn on "
        "the mist-slick granite steps of Bramwell Courthouse, walking cleanly up out of the freezing "
        "November fog beside Clara and Henrik with my newly mended left forearm tucked neatly "
        "inside my wool coat sleeve and two hours and thirty minutes left before seven-fifteen "
        "sunrise. Meeting Special Investigator Martin Galloway's sleepless, vervain-shielded gaze "
        "without a single parlor quip as he sets his stainless-steel thermos visibly onto the stone "
        "balustrade, I nod politely toward the certified forty-million-dollar Richmond bond ledger "
        "and enlarged eighteen sixty-four margin photograph in Clara's hands and ask him plainly "
        "whether he dragged us out into pre-dawn frost to enforce Catherine Caldwell's land grab, "
        "or because he finally saw who is paying for the marshals driving in from Richmond."
    )
    beat_40 = {
        "turn_metadata": {
            "beat_id": 40,
            "scene_title": "Two Hours to Sunrise",
            "location_id": "loc_courthouse_front_steps",
            "in_world_timestamp": "2026-11-04T04:45:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 4:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 45 minutes",
            "calendar_check": "Advances monotonically +6h 45m via strategic time-skip from 2026-11-03T22:00:00Z (Tuesday night) to 2026-11-04T04:45:00Z (Wednesday pre-dawn, 2h 30m before the 48-hour 7:15 AM sunrise ultimatum); relocates to Bramwell Courthouse front granite steps.",
            "why_cut_here": "Pays off Galloway's hidden midnight surveillance (confirming Caldwell met Penn's Richmond banker!), brings back trg_penn_ledger_candor_vow's exact sworn-courtroom scope exception as Caldwell's imminent 7:15 AM weapon alongside two armed State Heritage Marshals, and drops an explosive Act III cliffhanger: arrested Sheriff Martha's final cell-door 1864 portrait tin warning Clara that Evelyn Reid's third diary page is sealed inside Halvorsen Manor's northeast cornerstone—and Henrik never told either of them what Evelyn sacrificed to bind the house!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want Investigator Galloway to verify Caldwell's $40M conflict under Evelyn's `fidei commissum` clause before the 7:15 AM gavel; Galloway wants airtight statutory proof—not excuses—before deciding whether to confront two armed State Marshals and Magistrate Fletcher; Martha's parting envelope wants to force Henrik's deepest 1864 secret into daylight before sunrise.",
                    "what_if_they_fail": "At 7:15 AM sharp—150 minutes from now—Arthur Penn testifies freely under sworn courtroom oath (bypassing trg_penn_ledger_candor_vow), Fletcher signs forfeiture, and armed State Heritage Marshals sweep Halvorsen Manor in broad daylight.",
                    "why_now": "4:45 AM Wednesday: exactly two hours and thirty minutes remain on the 48-hour statutory clock before sunrise adjudication.",
                },
                "value_charge_flip": "pre_dawn_hope: rising -> fractured_by_cornerstone_secret",
                "active_opposition_and_clock": "2h 30m until Wednesday 7:15 AM Final Forfeiture Adjudication; two armed State Heritage Marshals en route from Richmond; Arthur Penn primed to testify under formal courtroom oath (pausing trg_penn_ledger_candor_vow); Henrik's unconfessed 1864 cornerstone sacrifice just landed in Clara's hands.",
                "someone_behaves_badly": "Henrik freezes stony-silent in the pre-dawn mist when Clara reads Martha's cornerstone note aloud, hesitating two seconds too long before speaking—exposing instantly that he still withheld Evelyn Reid's final 1864 sacrifice from both Damian and Clara.",
            },
            "core_problem": "Just as Galloway aligns on clean law over Caldwell's $40M syndicate fraud and warns them of Arthur Penn's courtroom-oath loophole, Martha's parting tin blows open the last buried 1864 secret sealed inside Halvorsen Manor's own cornerstone.",
            "pressure_and_dilemma": "They have exactly 150 minutes to reach Halvorsen Manor's northeast cornerstone, uncover what Evelyn Reid truly sacrificed to bind the house, and return to Bramwell Courthouse by 7:15 AM before Arthur Penn takes the witness stand under sworn oath in front of armed State Marshals!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Galloway remains vervain-protected in his blood even while setting his thermos respectfully on the stone rail; Clara stands completely unshielded in pre-dawn fog.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan holds early morning courthouse perimeter watch while Martha sits booked in holding cell two.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "TESTED ON HENRIK'S 1864 TRANSPARENCY CLAUSE: The covenant requires full transparency on 1864 records from BOTH Halvorsen brothers—putting Henrik squarely on the razor's edge when Martha's tin exposes Evelyn Reid's hidden cornerstone page!",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "blocked_by_exception",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "CRITICAL SCOPE EXCEPTION CALLBACK: Galloway warns explicitly that under sworn oath inside Magistrate Fletcher's formal state courtroom at 7:15 AM, Arthur Penn's compulsion pauses cleanly—meaning Penn will testify fluently unless Caldwell's standing is struck first!",
                },
                {
                    "trigger_id": "trg_hollis_chain_of_custody_tell",
                    "status": "active_latent",
                    "targets": ["npc_clerk_hollis"],
                    "interaction_or_collision": "Set to expire cleanly in two hours and thirty minutes after Wednesday 7:15 AM adjudication.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Galloway examines Clara's magnified `fidei commissum` margin photo against the impounded original inside his State Evidence Case and confirms the anti-profit forfeiture clause is genuine—setting up the 7:15 AM Act III showdown.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Catherine Caldwell met Arthur Penn's Richmond banker behind the Bramwell Inn last night—and Isabel's certified $40M Piedmont Heritage bond ledger matches Clara's genuine `fidei commissum` margin clause on the impounded 1864 Charter",
                        "Two armed Virginia State Heritage Marshals arrive at 7:00 AM under Caldwell's expedited Richmond writ, and Arthur Penn takes the witness stand under sworn oath at 7:15 AM",
                        "He just delivered arrested Sheriff Martha's sealed 1864 brass portrait tin and cornerstone note straight into Clara Reid's hands",
                    ],
                    "falsely_believes": [
                        "The third page of Evelyn Reid's 1864 diary sealed in Halvorsen Manor's cornerstone is simply an extra notarized codicil rather than a deeply personal supernatural bloodline sacrifice"
                    ],
                    "hides": [
                        "Quiet, iron-hard decision to authenticate Clara's `fidei commissum` challenge on the record at 7:15 AM—provided the Halvorsens bring clean truth and zero bloodshed into that courtroom"
                    ],
                    "must_not_know": [
                        "Damian planted trg_penn_ledger_candor_vow on Arthur Penn Sunday night (he merely suspects Penn has been acting oddly outside formal courtrooms)"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Galloway caught Caldwell meeting Penn's Richmond banker at midnight, confirmed Evelyn's `fidei commissum` codicil is genuine on the impounded original, and warned that armed State Marshals roll in at 7:00 AM ahead of Arthur Penn's sworn 7:15 AM testimony",
                        "Arrested Sheriff Martha slipped a tarnished 1864 brass portrait tin to Clara warning that the third page of Evelyn Reid's 1864 diary sits sealed inside Halvorsen Manor's northeast cornerstone—and Henrik's sudden granite silence proves Henrik knew about it all along",
                    ],
                    "falsely_believes": [
                        "She has no idea yet what exact sacrifice Evelyn Reid made to bind Halvorsen Manor's cornerstone in 1864"
                    ],
                    "hides": [
                        "A sharp bolt of hurt and fierce determination turning straight toward Henrik with 150 minutes left on the clock"
                    ],
                    "must_not_know": [
                        "What exact sentence awaits inside Evelyn Reid's third diary page behind the northeast cornerstone mortar"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Martha's parting tin just exposed the one remaining 1864 secret he swore he would carry silently: Evelyn Reid's third diary page sealed inside Halvorsen Manor's northeast cornerstone",
                        "Both Damian and Clara are staring straight at him in the pre-dawn mist with trg_hearth_threshold_covenant's 1864 transparency vow hanging live in the cold air",
                    ],
                    "falsely_believes": [
                        "Reading Evelyn Reid's final sealed page before 7:15 AM might shatter Clara's willingness to stand beside Halvorsen Manor"
                    ],
                    "hides": [
                        "The exact personal sacrifice Evelyn Reid sealed inside that cornerstone in November 1864 so the sanctuary charter would hold for generations"
                    ],
                    "must_not_know": [
                        "Whether Catherine Caldwell already obtained a partial copy of that third page from Martha before Martha's arrest"
                    ],
                },
            },
            "cause_and_effect": "Beat 39 (Clara decoded Evelyn Reid's `fidei commissum` clause, Isabel delivered Caldwell's $40M Richmond bond liens, and Galloway texted a 4:45 AM summons) -> Because Galloway confirms Caldwell's midnight banker meeting, verifies Evelyn's codicil against the impounded charter, warns of armed State Marshals and Arthur Penn's 7:15 AM sworn courtroom testimony, and hands Clara Martha's final cell-door tin exposing Evelyn's hidden cornerstone page -> Henrik's stricken silence launches Chunk 5's explosive 150-minute race to Halvorsen Manor's cornerstone and Wednesday sunrise's Act III courtroom climax.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Abruptly become Damian's best friend and promise to throw out the whole case illegally.",
                    "original_chosen_reaction": "Set his steel thermos calmly on the granite rail, verify Clara's `fidei commissum` proof with spare prosecutorial rigor, warn them flatly that he still enforces Virginia law at 7:15 AM while two armed State Marshals roll in, and hand Clara Martha's sealed tin strictly as documented chain-of-custody property.",
                    "new_light_reframe": "Keeps Galloway razor-authentic, earned, and uncompromisingly lawful right into Act III.",
                    "voice_fingerprint_check": "Dry, sleepless, bone-straight Richmond prosecutor cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Spill the entire cornerstone secret in a rushed monologue right on the courthouse steps.",
                    "original_chosen_reaction": "Go completely stone-still for two telling seconds when Clara reads 'northeast cornerstone' aloud, then meet Clara's and Damian's gazes plainly with quiet, grim accountability—promising they will open the stone mortar together right now before sunrise.",
                    "new_light_reframe": "Delivers an electric HBO episode-ending cliffhanger while respecting Henrik's solemn dignity.",
                    "voice_fingerprint_check": "Austere, heavy-hearted, unmistakable older-brother restraint.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp pre-dawn focus as his newly mended forearm settles cool inside his wool sleeve, shifting instantly from legal triumph to stunned alertness when Henrik goes stone-still over Martha's cornerstone note.",
                    "whole_life_pressure": "The lit Courthouse clock tower above the fog reads 4:45 AM; 150 minutes remain until 7:15 AM Wednesday sunrise adjudication.",
                    "sensory_perceptions": {
                        "sight": "Silver pre-dawn fog curling around granite steps, Galloway's stainless thermos resting on the stone rail beside his locked State Evidence Case, and the tarnished 1864 brass portrait tin glinting in Clara's fingers as Henrik's shoulders lock rigid.",
                        "hearing": "The faint hiss of wet streetlamps, Galloway's dry sleepless baritone, and Clara's crisp voice reading Martha's final handwritten warning aloud.",
                        "touch_and_kinesthetics": "Freezing November mist on his cheeks and fresh gauze sitting dry over a clean healing line on his left arm.",
                        "smell": "Wet granite, cold river fog, and faint vervain leaf from Galloway's thermos.",
                        "taste": "Sharp pre-dawn frost.",
                    },
                    "triggered_memories": [
                        "Realizing Henrik stood alone by the northeast stone pillar of Halvorsen Manor in November 1864 the morning after Evelyn Reid signed the charter—and never once said what he mortared behind the brick."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-still alertness",
                        "hidden_underlying_emotion": "Sudden fierce urgency needing Henrik's full, unedited truth before 7:15 AM marshals hit the courthouse doors",
                    },
                    "needs": [
                        "Get to Halvorsen Manor's northeast cornerstone with Clara and Henrik and be back in court before 7:15 AM",
                        "Strip Catherine Caldwell's standing under `fidei commissum` before Arthur Penn testifies under sworn courtroom oath",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional disgust over Caldwell's midnight banker rendezvous driving him to make sure every single lawful document enters the sunrise docket unobstructed.",
                    "whole_life_pressure": "Two armed Virginia State Heritage Marshals check in at the Bramwell county line in two hours and fifteen minutes.",
                    "sensory_perceptions": {
                        "sight": "Clara's magnified Latin codicil matching the exact bottom border sealed inside his steel evidence case, and Henrik's sudden rigid stillness when Clara lifts Martha's tarnished brass tin.",
                        "hearing": "Cold fog dripping off the courthouse gutter pipes and a distant freight train echoing up the valley.",
                        "touch_and_kinesthetics": "Cold leather briefcase handle against his gloved palm.",
                        "smell": "Frost, wet stone, and bitter vervain tea.",
                        "taste": "Sleepless black coffee.",
                    },
                    "triggered_memories": [
                        "Watching one honest clerk's footnote collapse a thirty-million-dollar corporate foreclosure in Richmond six years ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, sleepless statutory rigor",
                        "hidden_underlying_emotion": "Quiet satisfaction knowing Catherine Caldwell's dirty Richmond syndicate is about to hit a brick wall of Virginia law at 7:15 AM",
                    },
                    "needs": [
                        "Authenticate Clara's `fidei commissum` proof cleanly and warn them of Arthur Penn's sworn 7:15 AM testimony and incoming State Marshals",
                        "Deliver Sheriff Martha's cell-door tin strictly by the book and prepare the courtroom exhibit table",
                    ],
                    "intentions": "Confirm Caldwell's midnight banker meeting, return the certified copies cleanly with a stark warning about 7:15 AM, hand Clara Martha's sealed tin, and walk back up the granite steps.",
                    "internal_monologue": "Caldwell's forty-million-dollar bond default matches Evelyn Reid's bottom hem word for word. At seven-fifteen sharp I put that certified ledger straight onto Magistrate Fletcher's bench—right before Penn swears in. And judging by Henrik Halvorsen's face just now, whatever Martha left in that brass tin is about to cost them the next two hours.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Instant archivist recognition seeing the faint 1864 Reid family crest stamped onto the lid of Martha's tarnished brass portrait tin.",
                    "whole_life_pressure": "Two hours and thirty minutes left on the 48-hour ultimatum, and her town-limits order still holds.",
                    "sensory_perceptions": {
                        "sight": "Martha's cramped, angry pencil handwriting on county jail stationery beside an oxidized brass tin—and Henrik going completely rigid in the mist three feet away.",
                        "hearing": "Galloway's boots retreating steadily up the wet stone steps toward the lit courthouse doors.",
                        "touch_and_kinesthetics": "Freezing cold tarnished brass biting against her ungloved fingertips.",
                        "smell": "Pre-dawn frost, wet limestone, and old metal.",
                        "taste": "Sharp, breathless shock.",
                    },
                    "triggered_memories": [
                        "Henrik swearing in the library Sunday night that every single 1864 secret about Evelyn Reid was finally out in the open."
                    ],
                    "emotions": {
                        "surface_emotion": "Startled, razor-sharp demand",
                        "hidden_underlying_emotion": "Stung frustration mixed with fierce resolve to unearth Evelyn's last page before sunrise no matter what it says",
                    },
                    "needs": [
                        "Confront Henrik directly over what sits behind Halvorsen Manor's northeast cornerstone",
                        "Retrieve Evelyn Reid's third diary page and return to the Courthouse before 7:15 AM",
                    ],
                    "intentions": "Read Martha's warning aloud clearly under the streetlamp and lock eyes squarely onto Henrik.",
                    "internal_monologue": "Galloway is giving us a fair shot at seven-fifteen, and armed marshals hit the county line at seven. Yet Henrik just froze like granite over three words: northeast cornerstone. Whatever Evelyn Reid sacrificed in eighteen sixty-four, we are pulling that stone out right now.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A hundred and sixty years of fiercely guarded silence finally cracking clean open at the mention of Halvorsen Manor's northeast cornerstone.",
                    "whole_life_pressure": "Two hours and thirty minutes to drive back to the manor, break old 1864 mortar, and stand in County Court at 7:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Clara lifting the tarnished 1864 portrait tin beneath the pale mist lamp and Damian turning sharply toward him with cold, unblinking clarity.",
                        "hearing": "Clara reading Martha's words aloud through the freezing valley silence.",
                        "touch_and_kinesthetics": "Cold fog soaking through his dark wool shoulders.",
                        "smell": "Freezing river mist and damp limestone.",
                        "taste": "Old ash and overdue truth.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid pressing her hand gently over his wrist by the northeast stone foundation in November 1864, whispering that Damian must never bear the weight of what she traded to keep both brothers alive."
                    ],
                    "emotions": {
                        "surface_emotion": "Granite, heavy stillness",
                        "hidden_underlying_emotion": "Deep, aching remorse knowing his final protective silence just collided head-on with Clara's covenant",
                    },
                    "needs": [
                        "Stop hiding Evelyn Reid's final 1864 page once and for all",
                        "Take Clara and Damian straight back to Halvorsen Manor's northeast cornerstone right now",
                    ],
                    "intentions": "Meet both Clara's and Damian's gazes without a single evasion and tell them to get in the car so he can open the cornerstone himself before dawn.",
                    "internal_monologue": "Evelyn made me swear Damian would never know what she gave up to seal that house in sixty-four. Martha just broke that promise from a jail cell. No more secrets, Henrik. Open the stone and let them both read her own hand before sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, sleepless certainty reviewing Arthur Penn's sworn courtroom outline under her Bramwell Inn desk lamp.",
                    "whole_life_pressure": "Two armed Virginia State Heritage Marshals just cleared the county line eastbound, and her Richmond managing partner expects forfeiture inked by eight AM.",
                    "sensory_perceptions": {
                        "sight": "Arthur Penn's clean oral-testimony outline beside her silver wrist cuff and a fresh pot of steeped green vervain tea.",
                        "hearing": "Pre-dawn wind rattling the inn window sashes.",
                        "touch_and_kinesthetics": "Heavy fountain pen clicking cleanly shut inside her leather briefcase.",
                        "smell": "Bitter vervain and crisp linen.",
                        "taste": "Sharp herbal certainty.",
                    },
                    "triggered_memories": [
                        "Shaking Arthur Penn's Richmond banker's hand behind the inn five hours ago—completely unaware Martin Galloway photographed every license plate from across the alley."
                    ],
                    "emotions": {
                        "surface_emotion": "Cold, polished triumph",
                        "hidden_underlying_emotion": "Faint impatient hunger to sign the 7:15 AM forfeiture order and leave Bramwell Crossing in her rearview mirror by noon",
                    },
                    "needs": ["Meet the two armed State Heritage Marshals at 7:00 AM and put Arthur Penn under sworn courtroom oath at 7:15 AM sharp"],
                    "intentions": "Finish dressing in her charcoal appellate suit and walk into Bramwell Courthouse expecting an uncontested sunrise victory.",
                    "internal_monologue": "Two hours and thirty minutes. Penn takes the stand under sworn oath, Fletcher signs forfeiture, the marshals walk straight up Halvorsen Manor's gravel drive in daylight, and Piedmont Heritage clears forty million by Friday. Easy.",
                    "offscreen_activity": "Inside her Bramwell Inn suite at 4:45 AM, Catherine Caldwell packs Arthur Penn's sworn courtroom script and confirms two armed State Heritage Marshals arrive at 7:00 AM—wholly unaware Martin Galloway photographed her midnight banker rendezvous.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BRAMWELL COURTHOUSE FRONT STEPS - PRE-DAWN\n\n"
                "Freezing November fog curls across wet granite steps beneath pale streetlamps. INVESTIGATOR GALLOWAY sets his stainless-steel vervain thermos visibly onto the stone rail beside his locked State Evidence Case, flips carefully through CLARA's magnified margin photograph and ISABEL's certified forty-million-dollar bond filings, and exhales a thin white plume of frost. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {
                        "location": "courthouse_front_steps",
                        "emotional": "wintry_distrust_of_caldwell_and_martha -> iron_lawful_alignment",
                        "knowledge_gained": "caldwell_midnight_banker_meeting_and_verified_fidei_commissum_conflict",
                    },
                    "Galloway confirms Caldwell's midnight banker meeting and verifies Evelyn Reid's fidei commissum clause against the impounded charter",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "I stayed awake in the inn alley tonight, Mr. Halvorsen. Photographed Miss Caldwell climbing into Arthur Penn's Richmond banker's Mercedes at nine-thirty. And I already checked your archivist's Latin line under my desk lamp against the original sealed inside this case. Evelyn Reid's anti-profit clause is genuine.\n\n"
                "CLARA\n"
                "Then you can stop her before seven-fifteen, Investigator!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "(voice bone-dry, tapping the steel evidence case once)\n"
                "Not on a sidewalk in the fog, Miss Reid. I serve Virginia law, not favors. Two armed State Heritage Marshals cross the county line at seven AM under Caldwell's Richmond writ. At seven-fifteen sharp, Councilman Arthur Penn takes the witness chair under formal courtroom oath, where whatever little ink hesitation rattled him on Sunday will not save you. Bring these certified filings cleanly onto my exhibit table at seven-fifteen, and I will put Catherine Caldwell's forty-million-dollar conflict straight under Magistrate Fletcher's nose.\n\n"
                "Galloway reaches into his wool overcoat and places a tarnished 1864 brass portrait tin wrapped in folded jail stationery neatly into Clara's palm. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_cornerstone_tin",
                    75,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "courthouse_front_steps",
                        "physical_condition": "tarnished_brass_tin_with_martha_jail_note",
                    },
                    "Galloway hands Clara arrested Sheriff Martha's final cell-door 1864 portrait tin and handwritten cornerstone warning",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Last piece of county business. Arrested Sheriff Martha slid that under cell two addressed straight to you after Caldwell walked past her in cuffs without looking down. See you both in court at seven-fifteen sharp.\n\n"
                "Galloway turns calmly and climbs into the lit courthouse vestibule. CLARA unfolds the cramped pencil note beneath the pale streetlamp, reading aloud as HENRIK goes utterly stone-still beside the granite pillar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    75,
                    {
                        "location": "courthouse_front_steps",
                        "emotional": "austere_alarmed_candor -> stricken_cornerstone_reckoning",
                    },
                    "Henrik freezes as Martha's parting note exposes Evelyn Reid's hidden third diary page sealed in Halvorsen Manor's cornerstone",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    50,
                    {
                        "activation_status": "firing",
                        "intensity_level": "henrik_1864_transparency_clause_challenged",
                    },
                    "Martha's cornerstone revelation directly tests Henrik's 1864 transparency pledge under trg_hearth_threshold_covenant",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "CLARA\n"
                "'Caldwell thinks the third page of Evelyn Reid's eighteen sixty-four diary burned in the cellar. It did not. It is sealed inside Halvorsen Manor's northeast cornerstone, and Henrik Halvorsen never told either of you what Evelyn gave up to bind that house.'\n\n"
                "Dead silence wraps the foggy steps. Clara turns her razor-clear, unshielded gaze straight onto Henrik.\n\n"
                "HENRIK\n"
                "(voice low, raw with a century of held weight)\n"
                "Two hours and thirty minutes until sunrise. Get in the car, both of you. I will break the cornerstone mortar myself, and you will read Evelyn's own hand before we walk back through those doors."
            )
        },
        "player_handoff": {
            "active_dilemma": "Two hours and thirty minutes before Wednesday 7:15 AM Final Forfeiture Adjudication—where armed State Heritage Marshals arrive and Arthur Penn testifies under sworn courtroom oath (pausing trg_penn_ledger_candor_vow)—Martin Galloway aligned behind clean law on Caldwell's $40M `fidei commissum` conflict, while Sheriff Martha's final jail-cell tin just exposed a hidden third page of Evelyn Reid's 1864 diary sealed inside Halvorsen Manor's northeast cornerstone.",
            "prompt": "With 150 minutes left before sunrise, Henrik is waiting by the dark sedan ready to shatter 160 years of mortar and finally show you and Clara what Evelyn Reid sacrificed to bind Halvorsen Manor. What do you say to your brother and to Clara before turning the key toward home?",
        },
    }

    return [
        (move_29, beat_29),
        (move_30, beat_30),
        (move_31, beat_31),
        (move_32, beat_32),
        (move_33, beat_33),
        (move_34, beat_34),
        (move_35, beat_35),
        (move_36, beat_36),
        (move_37, beat_37),
        (move_38, beat_38),
        (move_39, beat_39),
        (move_40, beat_40),
    ]


CHUNK_4_CHRONICLE = (
    "From Monday 8:05 AM to Wednesday 4:45 AM (Beats 29-40), Clara found Box 14 emptied by "
    "Martha's pre-suspension requisition. Isabel exposed Martha's Saturday call to vervain-shielded "
    "Richmond litigator Catherine Caldwell, while Arthur Penn dodged ink via oral proxies. With "
    "Clara's covenant consent, Damian planted the Red-Ink Provenance Scruple on Clerk Walter "
    "Hollis, firing live at dusk to expose Bank Box 19 and defeat Caldwell's default fraud. After "
    "an unarmored Monday night together, Caldwell rushed Tuesday's hearing, activating the 1864 "
    "Sanctuary Charter. In recess, Damian took a vervain-silver slash protecting Clara without "
    "compulsion while Harlan cuffed Martha on Channel One. Despite Isabel's Shield Law stand, "
    "Fletcher impounded the charter and Clara's keys, before Evelyn's margin codicil, Isabel's "
    "$40M lien proof, and Galloway's cornerstone warning set Wednesday's 7:15 AM climax."
)


def _ensure_chunk_3_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 3 checkpoint (beat_count == 28), rebuilding Chunk 3 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 28:
        print("Restoring Chunk 3 checkpoint via build_chunk_03.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_03.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 28, (
        f"Expected reproducible Chunk 3 checkpoint with beat_count == 28, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-11-02T07:15:00Z", (
        f"Expected Chunk 3 ending clock 2026-11-02T07:15:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_3_checkpoint()

    beats = build_chunk_4_beats()
    print(f"=== Building Chunk 4 (Beats 29-40) for {engine.title} ({len(beats)} beats) ===")

    chunk_4_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=29):
        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:02d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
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
        chunk_4_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 40, f"Expected 40 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 4,
        "beat_range": "29-40",
        "time_span": "2026-11-02T07:15:00Z -> 2026-11-04T04:45:00Z",
        "word_count": len(CHUNK_4_CHRONICLE.split()),
        "summary": CHUNK_4_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=5,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_05_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_4_visible_words = sum(b["visible_words"] for b in engine.beat_log[28:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_4_visible_words": chunk_4_visible_words,
        "chunk_4_avg_visible_words": round(chunk_4_visible_words / 12.0, 1),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_4_chronicle_words": len(CHUNK_4_CHRONICLE.split()),
        "qa_items_count": qa_info["total_qa_items"],
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_4_beat_metrics": chunk_4_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_04.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_05_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 4 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
